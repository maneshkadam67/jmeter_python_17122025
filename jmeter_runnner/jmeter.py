import subprocess

cmd = [
    "jmeter", "-n",
    "-t", "/Users/maneshmohankadam/Downloads/jmeter_scripts/jmeter3.jmx",
    "-l", "result.jtl",
    "-e",
    "-o", "html_report",
    "-Jusers=1",
    "-Jrampup=1",
    "-Jloops=2"
]

subprocess.run(cmd, check=True)
