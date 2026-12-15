cd /home/puzzz/uni/SWE-bench
source .venv/bin/activate
export OPENAI_API_KEY=lm-studio
B=.venv/lib/python3.14/site-packages/minisweagent/config/benchmarks/swebench_backticks.yaml
swebench infer verified -w 1 --run-id test1 \
  -c $B -c local_model.yaml \
  -- --slice 0:1
https://docs.litellm.ai/docs/providers


python3 log_reader.py logs/inference/qwen25-coder-7b-text-two/astropy__astropy-13033/astropy__astropy-13033.traj.json
python3 log_reader.py logs/inference/test1/astropy__astropy-12907/astropy__astropy-12907.traj.json