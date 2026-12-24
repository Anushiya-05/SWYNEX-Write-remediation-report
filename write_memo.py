import csv
PLAN={"allow":("Confirm the change was authorized; roll it back if not","Approval record, or settings before and after rollback"),
      "review":("Hold the change until a reviewer approves or rejects it","Signed reviewer decision and current settings"),
      "deny":("Confirm the change stayed blocked and find the source","Log showing the block and unchanged settings")}
WHEN={"P1":"within 24 hours","P2":"within 7 days","P3":"within 30 days"}

def priority(r):
    if any(not v.strip() for v in r.values()): return "rejected: missing value"
    if r["severity"] not in ("low","medium","high"): return "rejected: invalid severity"
    if r["decision"] not in PLAN: return "rejected: invalid decision"
    if r["severity"]=="high" and r["decision"]!="deny": return "P1"
    if r["severity"] in ("high","medium"): return "P2"
    return "P3"

data=list(csv.DictReader(open("practice-data.csv")))
obs=sorted([r for r in data if r["event_type"]=="configuration_change"],key=lambda r:(priority(r),r["event_id"]))
memo=["# Remediation memo: simulated practice lab","",
 "Scope: 11 configuration observations from synthetic data. No real systems were accessed.",
 "Status of every item: open, not yet retested."]
for p in WHEN:
    memo+=["",f"## {p}: fix {WHEN[p]}"]
    for r in obs:
        if priority(r)==p:
            a,e=PLAN[r["decision"]]
            memo+=["",f"**{r['event_id']}** ({r['asset']}, {r['severity']}, {r['decision']})",f"- Action: {a}.",f"- Retest evidence: {e}."]
open("remediation-memo.md","w").write("\n".join(memo)+"\n")
n="/".join(str(sum(priority(r)==p for r in obs)) for p in WHEN)
print("Memo items:",len(obs),"| P1/P2/P3:",n)

def test(i,name,exp,seen):
    return {"test_id":i,"test_case":name,"expected":exp,"observed":seen,"pass_fail":"PASS" if exp==seen else "FAIL","evidence":"test-log.txt"}
tests=[
 test("T01","Normal input: priorities match Task 3","3/4/4",n),
 test("T02","Missing input (synthetic: blank asset)","rejected: missing value",priority(dict(obs[0],asset=""))),
 test("T03","Constraint violation (synthetic: severity=critical)","rejected: invalid severity",priority(dict(obs[0],severity="critical")))]
with open("validation-results.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(tests[0]));w.writeheader();w.writerows(tests)
for t in tests: print(t["test_id"],t["pass_fail"],"| expected:",t["expected"],"| observed:",t["observed"])
