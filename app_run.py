import os
import sys
import subprocess

python_executable = sys.executable
sys.path.append(os.path.dirname(__file__))


# 1. Δημιουργία βάσης δεδομένων
subprocess.run([python_executable, "db.py"], check=True)

# 2. Εκπαίδευση μοντέλου
subprocess.run([python_executable, "models.py"], check=True)

# 3. Δημιουργία συστάσεων για όλους τους αθλητές
subprocess.run([python_executable, "recommend.py"], check=True)

# 4. Γραφήματα / visualization
subprocess.run([python_executable, "visualize.py"], check=True)