import subprocess
import json
import shutil
import os

# Load config
if os.path.exists("result.jtl"):
    os.remove("result.jtl")

if os.path.exists("jmeter.log"):
    os.remove("jmeter.log")

if os.path.exists("html_report"):
        shutil.rmtree("html_report")

#with open("config_data.json") as f:
with open("./jmeter_runner/config_data.json") as f:
    config = json.load(f)

# Clean report dir
report_dir = "html_report"
if os.path.exists(report_dir):
    shutil.rmtree(report_dir)

cmd = [
    "jmeter", "-n",
    "-t", "jmeter3.jmx",
    "-l", "result.jtl",
    "-e",
    "-o", report_dir,
    f"-Jusers={config['users']}",
    f"-Jrampup={config['rampup']}",
    f"-Jloops={config['loops']}",
    f"-Jparam1={config['param1']}"
]

print("Running JMeter with:", cmd)
subprocess.run(cmd, check=True)
