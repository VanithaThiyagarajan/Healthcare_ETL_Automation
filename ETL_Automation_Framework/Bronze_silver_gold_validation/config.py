catalog = "workspace"
schema = "default"

#***using nested dictionary to keep differenent columns in one place***

source_files = {
    "members_bronze": "/Volumes/workspace/default/pandas_test_file/members.csv",
    "claims_bronze": "/Volumes/workspace/default/pandas_test_file/claims.csv",
    "claims_tnx_bronze": "/Volumes/workspace/default/pandas_test_file/claim_lines.csv"
}
bronze_technical_columns = {
    "claims_bronze": ["_rescued_data"],
    "claims_tnx_bronze": ["_rescued_data"]
}
bronze_tables = {
    "members_bronze": {
        "target_table": "members_silver",
        "primary_key": ["member_id"],
        "remove_duplicates": True,
        "remove_future_dob": True
    },

    "claims_bronze": {
    "target_table": "claims_silver",
    "primary_key": ["claim_id"],
    "remove_duplicates": True,
    "remove_future_dob": False
    },

    "claims_tnx_bronze": {
        "target_table": "claims_tnx_silver",
        "primary_key": ["claim_line_id"],
        "remove_duplicates": True,
        "remove_future_dob": False
    }
}

silver_tables = {
    "members_silver":{"primary_key":["member_id"],
                      "expected_schema": {
                'member_id':"string",
                'first_name':"string", 
                'last_name':"string",
                'date_of_birth':"date",
                'gender':"string",
                'state':"string", 
                'zip_code':"string",
                'plan_type':"string",
                'effective_date':"date",
                'termination_date':"date",
                'annual_deductible_limit':"float"
               ,'oop_max_limit':"float"
              },
            "duplicate_columns":["member_id","first_name","last_name"]
                    },

    "claims_silver": {"primary_key": ["claim_id"],
                      "duplicate_columns": ["claim_id"],
                         "expected_schema" : {
    "claim_id": "string",
    "member_id": "string",
    "provider_id": "string",
    "claim_type": "string",
    "network_status": "string",
    "place_of_service": "string",
    "primary_diagnosis_code": "string",
    "service_start_date": "string",
    "service_end_date": "string",
    "received_date": "string",
    "paid_date": "string",
    "claim_status": "string",
    "denial_reason_code": "string",
    "total_lines": "bigint",
    "billed_amount": "double",
    "allowed_amount": "double",
    "deductible_amount": "double",
    "copay_amount": "double",
    "coinsurance_amount": "double",
    "patient_responsibility": "double",
    "paid_amount": "double"},
     "decimal_columns": [
            "billed_amount",
            "allowed_amount",
            "deductible_amount",
            "copay_amount",
            "coinsurance_amount",
            "patient_responsibility",
            "paid_amount"]                    
                      },

    "claims_tnx_silver": {"primary_key": ["claim_line_id"],
                          "duplicate_columns": ["claim_line_id"],
                          "expected_schema" : {
    "claim_line_id": "string",
    "claim_id": "string",
    "line_number": "bigint",
    "service_date": "string",
    "procedure_code": "bigint",
    "revenue_code": "double",
    "units": "bigint",
    "billed_amount": "double",
    "allowed_amount": "double",
    "deductible_amount": "double",
    "copay_amount": "double",
    "coinsurance_amount": "double",
    "patient_responsibility": "double",
    "paid_amount": "double",
    "line_status": "string"}
                          }



}


expected_null_count = 0
expected_duplicate_count = 0
expected_schema_mismatch_count=0
expected_mismatch_count=0