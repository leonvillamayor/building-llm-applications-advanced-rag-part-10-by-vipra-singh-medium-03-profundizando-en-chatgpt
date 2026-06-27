# Bucle conceptual de RLHF (RLHF = SFT + RM + PPO)
for prompt_batch in dataloader:
    responses = policy.generate(prompt_batch)        # y ~ π_θ(·|x)
    rewards   = reward_model.score(prompt_batch, responses)
    kl_pen    = kl_divergence(policy, ref_model, prompt_batch)
    objective = rewards - beta * kl_pen               # β controla el trade-off
    update_ppo(policy, objective)                    # θ ← θ + lr · ∇J