
import json
from pathlib import Path
from retaudit.core import *
out=Path("diagnostic_output"); out.mkdir(exist_ok=True)
r=audit(controlled_catalog()); r["petabyte_projection"]=projection(r["total_tb"])
report={"evidence_mode":"controlled_petabyte_scale_retention_catalog_fixture",
        "actual_data_lake_inventory_found":False,"actual_policy_documents_found":False,**r,
        "interpretation":"Controlled inventory/policies only. Read-only audit; no deletion performed."}
(out/"retention_compliance_report.json").write_text(json.dumps(report,indent=2))
print(json.dumps({k:report[k] for k in ("assets","total_tb","status_counts","status_tb","delete_candidates_tb","auto_delete_actions","petabyte_projection")},indent=2))
