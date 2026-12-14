cd /home/puzzz/uni/SWE-bench
source .venv/bin/activate
export OPENAI_API_KEY=lm-studio
B=.venv/lib/python3.14/site-packages/minisweagent/config/benchmarks/swebench_backticks.yaml
swebench infer verified -w 1 --run-id qwen25-coder-7b-text-two \
  -c $B -c local_model.yaml \
  -- --slice 0:1



  python3 log_reader.py logs/inference/qwen25-coder-7b-text-two/astropy__astropy-13033/astropy__astropy-13033.traj.json