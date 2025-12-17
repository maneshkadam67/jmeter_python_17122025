import pandas as pd
import sys

# Load JTL
df = pd.read_csv("result.jtl")

# Convert success column to boolean if needed
df['success'] = df['success'].astype(str).str.lower() == 'true'

# SLAs
MAX_AVG_RESPONSE = 2000     # ms
MAX_P95_RESPONSE = 3000     # ms
MAX_ERROR_RATE = 0.0        # %
MIN_THROUGHPUT = 1          # req/sec (adjust)

# Calculations
avg_response = df['elapsed'].mean()
p95_response = df['elapsed'].quantile(0.95)
error_rate = (len(df[~df['success']]) / len(df)) * 100

# Throughput
test_duration_sec = (df['timeStamp'].max() - df['timeStamp'].min()) / 1000
throughput = len(df) / test_duration_sec if test_duration_sec > 0 else 0

# Report
print("\n===== JMETER SLA REPORT =====")
print(f"Avg Response Time   : {avg_response:.2f} ms")
print(f"95th Percentile     : {p95_response:.2f} ms")
print(f"Error Rate          : {error_rate:.2f}%")
print(f"Throughput          : {throughput:.2f} req/sec")

# Validation
FAILED = False

if avg_response > MAX_AVG_RESPONSE:
    print("❌ Avg response time SLA FAILED")
    FAILED = True

if p95_response > MAX_P95_RESPONSE:
    print("❌ P95 response time SLA FAILED")
    FAILED = True

if error_rate > MAX_ERROR_RATE:
    print("❌ Error rate SLA FAILED")
    FAILED = True

if throughput < MIN_THROUGHPUT:
    print("❌ Throughput SLA FAILED")
    FAILED = True

if FAILED:
    print("\n❌ PERFORMANCE TEST FAILED")
    sys.exit(1)
else:
    print("\n✅ PERFORMANCE TEST PASSED")
    sys.exit(0)
