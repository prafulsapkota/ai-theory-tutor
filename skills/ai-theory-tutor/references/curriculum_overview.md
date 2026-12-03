# AI Systems Theory Curriculum (TrenTorch Subset)

- **Source:** https://trentorch.com/modules/aisys
- **Mode:** Theory-Only (`theory_only`)
- **Submodules:** 8 | **Subtopics:** 116

## 1. Mathematics for ML (`math-ml`) — 13 subtopics
_Mathematical foundations underpinning machine learning: notation, linear algebra, calculus, and probability/statistics._

### Mathematical Notations (`math-ml.notations`)
- **Mathematical Notations** (`math-ml.notations.core`)
  - *Theory focus:* Reading and reasoning with ML notation: index/summation/product conventions, sets, mappings, argmax/argmin, norms, expectations, and matrix/tensor shapes.

### Linear Algebra (`math-ml.linear-algebra`)
- **Basics** (`math-ml.linear-algebra.basics`)
  - *Theory focus:* Vectors, matrices, linear combinations, dot products, matrix multiplication as linear transformations, transpose, trace, and norms.
- **Linear Systems** (`math-ml.linear-algebra.linear-systems`)
  - *Theory focus:* Consistency of Ax = b, rank, invertibility, determinants, Gaussian elimination intuition, overdetermined vs underdetermined systems, and least squares.
- **Subspaces** (`math-ml.linear-algebra.subspaces`)
  - *Theory focus:* Span, linear independence, basis, dimension, column/row/null spaces, and the fundamental theorem of linear algebra.
- **Orthogonalization** (`math-ml.linear-algebra.orthogonalization`)
  - *Theory focus:* Orthogonality, projections onto subspaces, orthonormal bases, Gram-Schmidt intuition, and QR decomposition.
- **Quadratic Forms** (`math-ml.linear-algebra.quadratic-forms`)
  - *Theory focus:* Symmetric matrices, eigenvalues/eigenvectors, spectral theorem, positive (semi-)definiteness, SVD intuition, and curvature of quadratic forms.
- **Implementation in NumPy (Computational Mechanics)** (`math-ml.linear-algebra.computational-mechanics`)
  - *Theory focus:* Theory-only framing: algorithmic complexity of matrix ops, broadcasting semantics conceptually, numerical stability, conditioning, and why explicit matrix inversion is avoided.

### Calculus (`math-ml.calculus`)
- **Sequences & Series** (`math-ml.calculus.sequences-series`)
  - *Theory focus:* Limits, convergence, geometric/power series, Taylor approximations, and how local linear/quadratic approximations drive optimization.
- **Derivatives** (`math-ml.calculus.derivatives`)
  - *Theory focus:* Partial derivatives, gradients, Jacobians, Hessians, directional derivatives, and the multivariate chain rule.
- **Gradient Descent** (`math-ml.calculus.gradient-descent`)
  - *Theory focus:* Steepest descent geometry, convexity, step-size stability, stationary points (minima, maxima, saddle points), and conditioning effects on convergence.

### Statistics (`math-ml.statistics`)
- **Probability** (`math-ml.statistics.probability`)
  - *Theory focus:* Random variables, joint/marginal/conditional distributions, Bayes' theorem, expectation, variance, covariance, common distributions, and LLN/CLT.
- **Information Theory** (`math-ml.statistics.information-theory`)
  - *Theory focus:* Self-information, Shannon entropy, cross-entropy, KL divergence (asymmetry and mode-seeking vs mass-covering), and mutual information.
- **Inference** (`math-ml.statistics.inference`)
  - *Theory focus:* MLE vs MAP estimation, bias-variance of estimators, confidence intervals, hypothesis testing, p-values, and Bayesian updating.

## 2. Classical ML (`classical-ml`) — 24 subtopics
_Core supervised, unsupervised, semi-supervised, sequence/topic models, and rigorous evaluation theory._

### Supervised Models (`classical-ml.supervised`)
- **Linear Regression** (`classical-ml.supervised.linear-regression`)
  - *Theory focus:* OLS assumptions, normal equations vs iterative solving, geometric projection view, residuals, multicollinearity, and probabilistic Gaussian interpretation.
- **Classification (Logistic Regression)** (`classical-ml.supervised.logistic-regression`)
  - *Theory focus:* Log-odds, sigmoid/softmax, binary & multiclass cross-entropy, linear decision boundaries, convexity, calibration, and separability issues.
- **Regularized Linear Models** (`classical-ml.supervised.regularized-linear`)
  - *Theory focus:* L2 (Ridge), L1 (Lasso), Elastic Net; geometric constraint regions, why L1 induces sparsity, MAP prior equivalence (Gaussian vs Laplace), and bias-variance trade-off.
- **Support Vector Machines** (`classical-ml.supervised.svm`)
  - *Theory focus:* Maximum-margin intuition, hard vs soft margin (hinge loss), primal/dual formulation conceptually, support vectors, and the kernel trick (RBF, polynomial).
- **Decision Trees** (`classical-ml.supervised.decision-trees`)
  - *Theory focus:* Recursive partitioning, impurity criteria (Gini, entropy, MSE), greedy splitting, variance/overfitting, pruning, and axis-aligned boundaries.
- **Ensembles** (`classical-ml.supervised.ensembles`)
  - *Theory focus:* Bagging vs boosting vs stacking; Random Forests (decorrelation), AdaBoost, Gradient Boosting (functional gradient descent in residual space), and bias vs variance reduction.
- **Instance-Based and Probabilistic** (`classical-ml.supervised.instance-probabilistic`)
  - *Theory focus:* k-NN (curse of dimensionality, distance metrics, non-parametric trade-offs), Naive Bayes (conditional independence assumption, smoothing), and generative vs discriminative classifiers.
- **Perceptron** (`classical-ml.supervised.perceptron`)
  - *Theory focus:* Linear threshold unit, mistake-driven update rule, perceptron convergence theorem, and linear separability limitations (XOR).
- **Wrapper and Sparse Selection** (`classical-ml.supervised.feature-selection`)
  - *Theory focus:* Filter vs wrapper vs embedded selection, forward/backward stepwise selection, stability, overfitting in feature selection, and sparse recovery intuition.

### Unsupervised Learning (`classical-ml.unsupervised`)
- **Unsupervised Foundations** (`classical-ml.unsupervised.foundations`)
  - *Theory focus:* Latent structure discovery, density estimation, PCA (variance maximization vs reconstruction error), GMMs, and EM algorithm intuition.
- **Clustering Evaluation** (`classical-ml.unsupervised.clustering-eval`)
  - *Theory focus:* Internal vs external validity metrics (Silhouette, Davies-Bouldin, Calinski-Harabasz, ARI, NMI), elbow/gap methods, and why clustering evaluation is inherently ill-posed.
- **Clustering Algorithms** (`classical-ml.unsupervised.clustering-algos`)
  - *Theory focus:* k-Means (assumptions, initialization, local optima), hierarchical clustering (linkage criteria), DBSCAN (density reachability), and spectral clustering.
- **Manifold and Projection** (`classical-ml.unsupervised.manifold-projection`)
  - *Theory focus:* Manifold hypothesis, linear vs nonlinear dimensionality reduction, t-SNE, UMAP, Isomap/LLE, local vs global structure preservation, and interpretation pitfalls.
- **Distance and Metric Learning** (`classical-ml.unsupervised.distance-metric`)
  - *Theory focus:* Metric axioms, Euclidean vs cosine vs Mahalanobis distance, metric concentration in high dimensions, and learning task-specific similarity spaces.

### Evaluation & Model Selection (`classical-ml.evaluation`)
- **Evaluation and Model Selection** (`classical-ml.evaluation.model-selection`)
  - *Theory focus:* Generalization, bias-variance decomposition, train/val/test discipline, cross-validation schemes (k-fold, stratified, grouped, time-series), and data leakage.
- **Regression Metrics** (`classical-ml.evaluation.regression-metrics`)
  - *Theory focus:* MSE, RMSE, MAE, Huber, MAPE, R-squared; outlier sensitivity, optimal point predictions (mean vs median), and scale dependence.
- **Classification Metrics** (`classical-ml.evaluation.classification-metrics`)
  - *Theory focus:* Confusion matrix, precision/recall/F1, ROC-AUC vs PR-AUC under class imbalance, log-loss, Brier score, calibration curves, and threshold selection.
- **Baselines and Pipelines** (`classical-ml.evaluation.baselines-pipelines`)
  - *Theory focus:* Theory-only framing: why strong simple baselines matter, conceptual separation of fit vs transform to prevent leakage, and nested CV for hyperparameter tuning.
- **Statistical Comparison** (`classical-ml.evaluation.statistical-comparison`)
  - *Theory focus:* Comparing models reliably: bootstrap confidence intervals, paired tests (McNemar, paired t-test caveats on CV folds), multiple-testing correction, and practical vs statistical significance.

### Semi-Supervised Learning (`classical-ml.semi-supervised`)
- **Generative and Graph Methods** (`classical-ml.semi-supervised.generative-graph`)
  - *Theory focus:* Smoothness/cluster/manifold assumptions, generative semi-supervised mixtures, label propagation, and graph Laplacian regularization.
- **Self-Training and Margin Methods** (`classical-ml.semi-supervised.self-training-margin`)
  - *Theory focus:* Pseudo-labeling, confirmation bias, consistency regularization, entropy minimization, and low-density separation (transductive/semi-supervised margin methods).
- **Semi-Supervised Clustering** (`classical-ml.semi-supervised.clustering`)
  - *Theory focus:* Must-link and cannot-link constraints, seeded clustering, and how weak supervision reshapes cluster boundaries.

### Sequence and Topic Models (`classical-ml.sequence-topic`)
- **Hidden Markov Models** (`classical-ml.sequence-topic.hmm`)
  - *Theory focus:* Markov assumption, latent state transitions & emissions, and conceptual understanding of Forward-Backward (inference), Viterbi (decoding), and Baum-Welch (learning).
- **Topic Models** (`classical-ml.sequence-topic.topic-models`)
  - *Theory focus:* Bag-of-words representations, LSA/NMF vs probabilistic topic models (pLSA, LDA), Dirichlet priors, and topic coherence vs perplexity.

## 3. Deep Learning (`deep-learning`) — 29 subtopics
_Neural network mechanics, optimization dynamics, architectures, generative models, GNNs, and ML compiler theory._

### Core Mechanics (`deep-learning.core-mechanics`)
- **Tensors** (`deep-learning.core-mechanics.tensors`)
  - *Theory focus:* Multi-dimensional array abstractions, shapes, strides, broadcasting semantics, contiguous vs strided views, and memory layout implications.
- **Activations** (`deep-learning.core-mechanics.activations`)
  - *Theory focus:* Why nonlinearity is essential; sigmoid, tanh, ReLU, LeakyReLU, GELU, SiLU/Swish, SwiGLU; saturation, dying ReLUs, and gradient flow.
- **Loss Functions** (`deep-learning.core-mechanics.loss-functions`)
  - *Theory focus:* Connecting losses to probabilistic assumptions (MSE, cross-entropy, focal, contrastive/InfoNCE, KL), gradient behavior, and numerical stability (log-sum-exp).
- **Autograd** (`deep-learning.core-mechanics.autograd`)
  - *Theory focus:* Computation graphs, forward-mode vs reverse-mode automatic differentiation, vector-Jacobian products (VJPs), activation memory vs recomputation (checkpointing).

### Training & Sequence Models (`deep-learning.training-sequence`)
- **Optimizers** (`deep-learning.training-sequence.optimizers`)
  - *Theory focus:* SGD, momentum, Nesterov, AdaGrad, RMSProp, Adam, AdamW (decoupled weight decay), second-moment scaling, and optimizer state memory.
- **Learning Rate & Clipping** (`deep-learning.training-sequence.lr-clipping`)
  - *Theory focus:* Warmup, cosine/linear decay, cyclical schedules, batch-size scaling rules, and gradient clipping (by norm vs by value) for stability.
- **Normalization** (`deep-learning.training-sequence.normalization`)
  - *Theory focus:* BatchNorm, LayerNorm, RMSNorm, GroupNorm; train vs eval behavior, why normalization stabilizes optimization, and pre-norm vs post-norm.
- **Layers** (`deep-learning.training-sequence.layers`)
  - *Theory focus:* Linear/MLP layers, embeddings, residual connections, gating, parameter counts, and inductive biases of core building blocks.
- **Training Loop (Conceptual Dynamics)** (`deep-learning.training-sequence.training-loop`)
  - *Theory focus:* Theory-only framing: forward/loss/backward/step lifecycle, gradient accumulation, mini-batch stochasticity, mixed precision dynamics, and diagnosing loss curves.
- **Regularization** (`deep-learning.training-sequence.regularization`)
  - *Theory focus:* Weight decay, dropout (inverted dropout & ensemble view), label smoothing, stochastic depth, early stopping, and data augmentation as implicit regularization.
- **Why Deep Networks Work** (`deep-learning.training-sequence.why-deep-works`)
  - *Theory focus:* Universal approximation, depth vs width expressivity, loss landscapes, initialization (Xavier/He), residual gradient highways, double descent, and implicit bias of SGD.
- **Recurrent Neural Networks** (`deep-learning.training-sequence.rnn`)
  - *Theory focus:* Recurrent state transitions, BPTT, vanishing/exploding gradients, LSTM/GRU gating mechanics, and sequential bottleneck vs attention.

### Architectures (`deep-learning.architectures`)
- **Architectures** (`deep-learning.architectures.core`)
  - *Theory focus:* Architectural inductive biases across MLPs, CNNs, RNNs, Transformers, Mixture-of-Experts (MoE), and State Space Models (SSMs).

### Generative Models (`deep-learning.generative`)
- **Variational Models** (`deep-learning.generative.variational`)
  - *Theory focus:* Latent variable models, ELBO derivation and trade-off (reconstruction vs KL), amortized variational inference, reparameterization trick, and posterior collapse.
- **Adversarial Models** (`deep-learning.generative.adversarial`)
  - *Theory focus:* Minimax game between generator and discriminator, Jensen-Shannon / Wasserstein divergence view, mode collapse, and training instability.
- **Discrete Latent Models** (`deep-learning.generative.discrete-latent`)
  - *Theory focus:* Vector quantization (VQ-VAE), codebook learning, straight-through estimator, codebook collapse, and discrete tokenization for generation.
- **Masked & Iterative Models** (`deep-learning.generative.masked-iterative`)
  - *Theory focus:* Iterative refinement and masked generative modeling (masked token prediction, denoising/diffusion intuition) vs single-pass or strictly autoregressive generation.

### Graph Neural Networks (`deep-learning.gnn`)
- **Spectral Methods** (`deep-learning.gnn.spectral`)
  - *Theory focus:* Graph Laplacian, graph Fourier transform, spectral filtering, Chebyshev approximations, and GCN derivation.
- **Message Passing & Aggregation** (`deep-learning.gnn.message-passing`)
  - *Theory focus:* MPNN framework (message, aggregate, update), permutation equivariance/invariance, and sum vs mean vs max aggregators.
- **Sampling & Random Walk Methods** (`deep-learning.gnn.sampling-random-walk`)
  - *Theory focus:* Neighbor explosion problem, GraphSAGE neighborhood sampling, DeepWalk/Node2Vec random-walk embeddings, and scalability trade-offs.
- **Attention Mechanisms** (`deep-learning.gnn.attention`)
  - *Theory focus:* Graph Attention Networks (GAT), learned anisotropic neighbor weighting, and graph transformers.
- **Discrete & Equivalence Methods** (`deep-learning.gnn.discrete-equivalence`)
  - *Theory focus:* Weisfeiler-Lehman (1-WL) graph isomorphism test, GIN expressivity, and structural equivalence limits.
- **Knowledge Graphs & Embeddings** (`deep-learning.gnn.knowledge-graphs`)
  - *Theory focus:* Multi-relational triples (head, relation, tail), TransE/DistMult/ComplEx/RotatE scoring intuition, and symmetry/composition modeling.
- **Analysis & Limitations** (`deep-learning.gnn.analysis-limitations`)
  - *Theory focus:* Over-smoothing, over-squashing, heterophily vs homophily, and expressive power bottlenecks in deep GNNs.

### ML Compilers (`deep-learning.ml-compilers`)
- **Compiler Fundamentals** (`deep-learning.ml-compilers.fundamentals`)
  - *Theory focus:* Eager vs graph execution, IR levels (high-level graph IR vs loop/hardware IR), static vs dynamic shapes, and lowering passes.
- **Memory & Operator Fusion** (`deep-learning.ml-compilers.fusion`)
  - *Theory focus:* Arithmetic intensity, roofline model (compute-bound vs memory-bandwidth-bound), kernel launch overhead, and how vertical/horizontal fusion cuts HBM traffic.
- **Quantization & Compression** (`deep-learning.ml-compilers.quantization`)
  - *Theory focus:* Uniform affine/symmetric quantization, scale & zero-point, PTQ vs QAT, outlier channels, and precision vs accuracy/bandwidth trade-offs.
- **Structured & Unstructured Sparsity** (`deep-learning.ml-compilers.sparsity`)
  - *Theory focus:* Magnitude/movement pruning, unstructured vs 2:4 semi-structured vs structured sparsity, and why hardware utilization determines real speedup.
- **Automatic Differentiation** (`deep-learning.ml-compilers.autodiff`)
  - *Theory focus:* Compiler-level source-to-source AD vs tape-based AD, joint forward-backward graph optimization, and rematerialization.

## 4. Modern NLP (`modern-nlp`) — 13 subtopics
_Language modeling, tokenization, attention, modern Transformer/LLM architectures, scaling laws, fine-tuning, and evaluation._

### Language Modeling Foundations (`modern-nlp.lm-foundations`)
- **Language Modeling Foundations** (`modern-nlp.lm-foundations.core`)
  - *Theory focus:* Autoregressive factorization of sequence probability, n-grams & smoothing, perplexity, bits-per-byte, and why neural LMs overcome data sparsity.

### Tokens, Embeddings & Attention (`modern-nlp.tokens-embeddings-attention`)
- **Tokenization** (`modern-nlp.tokens-embeddings-attention.tokenization`)
  - *Theory focus:* Character vs word vs subword tokenization (BPE, WordPiece, Unigram), vocabulary size trade-offs, byte-level fallback, and tokenization failure modes (arithmetic, multilingual fertility).
- **Embeddings** (`modern-nlp.tokens-embeddings-attention.embeddings`)
  - *Theory focus:* Distributional hypothesis, static vs contextual embeddings, weight tying between input/output embeddings, and geometric properties of embedding spaces.
- **Attention** (`modern-nlp.tokens-embeddings-attention.attention`)
  - *Theory focus:* Query-Key-Value intuition, scaled dot-product (why 1/sqrt(d_k) matters), causal masking, multi-head subspaces, and quadratic O(N^2) complexity.
- **Embeddings & Pretraining Objectives** (`modern-nlp.tokens-embeddings-attention.pretraining-objectives`)
  - *Theory focus:* Causal LM (CLM) vs Masked LM (MLM) vs span corruption vs contrastive objectives; encoder-only, decoder-only, and encoder-decoder trade-offs.

### Transformers & LLM Engineering (`modern-nlp.transformers-llm`)
- **Transformer Block** (`modern-nlp.transformers-llm.block`)
  - *Theory focus:* Residual stream view, attention + FFN roles (routing vs key-value memory), pre-norm vs post-norm, and positional information flow.
- **Modern Transformer Architecture** (`modern-nlp.transformers-llm.modern-arch`)
  - *Theory focus:* RoPE (and length extrapolation), GQA/MQA, SwiGLU, RMSNorm, MoE routing & load balancing, and sliding-window/sparse attention.
- **Language Model Assembly** (`modern-nlp.transformers-llm.assembly`)
  - *Theory focus:* End-to-end decoder-only architecture budgeting: depth vs width, parameter allocation (embeddings vs attention vs FFN), context length bottlenecks, and logit projection.
- **LLM Engineering (Systems & Failure Modes)** (`modern-nlp.transformers-llm.llm-engineering`)
  - *Theory focus:* Theory-only framing: training stability (z-loss, QK-norm, spikes), data mixtures & deduplication, long-context adaptation, and hallucination/calibration mechanics.
- **Scaling & Compute Planning** (`modern-nlp.transformers-llm.scaling-compute`)
  - *Theory focus:* Kaplan vs Chinchilla scaling laws, 6ND training FLOPs approximation, compute-optimal vs inference-optimal over-training, and emergent vs smooth metrics.

### Fine-tuning (`modern-nlp.fine-tuning`)
- **Fine-tuning** (`modern-nlp.fine-tuning.sft`)
  - *Theory focus:* Instruction tuning (SFT), catastrophic forgetting, PEFT intuition (LoRA low-rank adaptation, adapters, prefix tuning), and data quality vs quantity.
- **Preference Alignment** (`modern-nlp.fine-tuning.preference-alignment`)
  - *Theory focus:* Bradley-Terry preference modeling, RLHF vs DPO/ORPO/GRPO intuition, KL penalty against reference policy, and reward hacking.

### Evaluation (`modern-nlp.evaluation`)
- **Evaluation** (`modern-nlp.evaluation.core`)
  - *Theory focus:* Perplexity vs downstream capability, benchmark contamination, LLM-as-a-judge biases, pass@k, and human/arena Elo evaluation.

## 5. Inference (`inference`) — 7 subtopics
_LLM inference mechanics, KV caching, quantization, serving/batching math, decoding strategies, optimization, and interpretability._

### Core Inference Systems (`inference.core`)
- **Attention Mechanisms** (`inference.core.attention-mechanisms`)
  - *Theory focus:* IO-aware attention (FlashAttention tiling & online softmax), MHA vs MQA vs GQA vs MLA memory bandwidth trade-offs.
- **KV Cache and Decoding** (`inference.core.kv-cache-decoding`)
  - *Theory focus:* Prefill (compute-bound) vs decode (memory-bandwidth-bound), KV cache memory formula, PagedAttention fragmentation reduction, and prefix caching.
- **Quantization and Numerical Efficiency** (`inference.core.quantization-efficiency`)
  - *Theory focus:* FP16/BF16/FP8/INT8/INT4 weight-only vs weight+activation quantization, KV-cache quantization, activation outliers (SmoothQuant/AWQ/GPTQ intuition).
- **Batching and Serving Metrics** (`inference.core.batching-serving`)
  - *Theory focus:* TTFT, TPOT/ITL, throughput vs latency Pareto frontier, static vs continuous (iteration-level) batching, chunked prefill, and disaggregated prefill/decode.
- **Decoding Control** (`inference.core.decoding-control`)
  - *Theory focus:* Greedy, beam search, temperature, top-k, top-p (nucleus), min-p, repetition penalties, and constrained/structured decoding (FSM/grammar masking).

### Inference Optimization (`inference.optimization`)
- **Inference Optimization** (`inference.optimization.core`)
  - *Theory focus:* Speculative decoding (draft-verify lossless acceptance math), Medusa/EAGLE, distillation, pruning, and tensor/pipeline parallelism latency trade-offs at inference.

### Interpretability (`inference.interpretability`)
- **Interpretability** (`inference.interpretability.core`)
  - *Theory focus:* Mechanistic interpretability: residual stream, superposition & polysemanticity, sparse autoencoders (SAEs), linear probes, logit lens, and activation patching/causal tracing.

## 6. Reinforcement Learning (`reinforcement-learning`) — 11 subtopics
_MDPs, bandits, Monte Carlo and TD control, and modern LLM post-training & alignment via RL._

### Tabular Methods (`reinforcement-learning.tabular`)
- **Bandits & Fundamentals** (`reinforcement-learning.tabular.bandits-fundamentals`)
  - *Theory focus:* Agent-environment loop, exploration vs exploitation, regret, MDPs, returns, discounting (gamma), and Markov property.
- **Reinforcement Learning Foundations** (`reinforcement-learning.tabular.rl-foundations`)
  - *Theory focus:* Value functions (V, Q), Bellman expectation & optimality equations, and dynamic programming (policy iteration vs value iteration).
- **K-Armed Bandits** (`reinforcement-learning.tabular.k-armed-bandits`)
  - *Theory focus:* Epsilon-greedy, optimistic initial values, UCB (optimism under uncertainty), Thompson sampling, and non-stationary bandits.
- **Monte Carlo Methods** (`reinforcement-learning.tabular.monte-carlo`)
  - *Theory focus:* Model-free learning from complete episodes, first-visit vs every-visit MC, exploring starts, on-policy vs off-policy importance sampling, and high-variance/zero-bias trade-off.
- **Monte Carlo and Temporal Difference** (`reinforcement-learning.tabular.mc-and-td`)
  - *Theory focus:* Bootstrapping vs sampling, bias-variance spectrum between MC and TD(0), n-step returns, and eligibility traces (TD(lambda)).
- **Temporal Difference Learning** (`reinforcement-learning.tabular.td-learning`)
  - *Theory focus:* TD error, SARSA (on-policy) vs Q-learning (off-policy), Expected SARSA, maximization bias, and Double Q-learning.
- **Advanced Tabular Methods** (`reinforcement-learning.tabular.advanced-tabular`)
  - *Theory focus:* Model-based vs model-free planning (Dyna-Q), prioritized sweeping, dead-ends/function approximation preview (deadly triad).

### Post-Training & Alignment (`reinforcement-learning.post-training`)
- **RLHF Pipeline** (`reinforcement-learning.post-training.rlhf-pipeline`)
  - *Theory focus:* End-to-end SFT -> Reward Model -> RL optimization pipeline, preference data collection, reward modeling pitfalls, and reference KL regularization.
- **Policy Optimization Algorithms** (`reinforcement-learning.post-training.policy-optimization`)
  - *Theory focus:* Policy gradients (REINFORCE), variance reduction & baselines/GAE, trust regions (TRPO), PPO clipped objective, GRPO (critic-free group relative advantage), and DPO.
- **Alignment Considerations** (`reinforcement-learning.post-training.alignment-considerations`)
  - *Theory focus:* Goodhart's law & reward hacking, sycophancy, specification gaming, Constitutional AI / RLAIF, and helpfulness-harmlessness-honesty trade-offs.
- **Efficient Fine-Tuning** (`reinforcement-learning.post-training.efficient-ft`)
  - *Theory focus:* Parameter- and memory-efficient RL/post-training trade-offs (LoRA in RLHF, critic-free methods, online vs offline preference optimization).

## 7. Agentic & GenAI (`agentic-genai`) — 11 subtopics
_Agent loops, orchestration, durable state, tools/protocols, memory/retrieval, streaming/self-improvement, and agent safety/eval._

### Real-Time & Self-Improving Agents (`agentic-genai.realtime-self-improvement`)
- **Streaming and Real-Time Agents** (`agentic-genai.realtime-self-improvement.streaming`)
  - *Theory focus:* Latency budgets, turn-taking/barge-in, speculative tool execution, streaming state updates, and voice/multimodal real-time constraints.
- **Synthetic Data and Self-Improvement** (`agentic-genai.realtime-self-improvement.synthetic-data`)
  - *Theory focus:* Self-play, verifier-guided filtering (rejection sampling/STaR), model collapse risks from recursive synthetic training, and trajectory distillation.

### Orchestration (`agentic-genai.orchestration`)
- **The Agent Loop** (`agentic-genai.orchestration.agent-loop`)
  - *Theory focus:* Observe-Think-Act (ReAct) cycle, stopping conditions, context window management, compounding error probabilities across steps, and human-in-the-loop checkpoints.
- **Multi-Agent Orchestration** (`agentic-genai.orchestration.multi-agent`)
  - *Theory focus:* Supervisor/worker, debate, handoff, and peer topologies; when multi-agent helps (context isolation, specialization) vs when single-agent is superior (coordination tax).
- **Agent State and Durable Execution** (`agentic-genai.orchestration.state-durable`)
  - *Theory focus:* Checkpointing, idempotency of side-effecting tools, replayability, long-running workflows, and recovery from partial failures.
- **Agent Learning and Experience** (`agentic-genai.orchestration.learning-experience`)
  - *Theory focus:* In-context adaptation, episodic experience replay, reflection/critique loops, skill libraries, and limits of non-parametric self-correction without external feedback.
- **Planning & Workflows** (`agentic-genai.orchestration.planning-workflows`)
  - *Theory focus:* Deterministic workflows vs autonomous agents, plan-and-execute, tree/graph search over thoughts, dynamic replanning, and cost/reliability trade-offs.

### Tools & Protocols (`agentic-genai.tools-protocols`)
- **Tools & Protocols** (`agentic-genai.tools-protocols.core`)
  - *Theory focus:* Function calling schemas, tool selection ambiguity at scale, MCP/A2A protocol abstractions, sandboxing/least-privilege boundaries, and error-recovery contracts.

### Memory & Retrieval (`agentic-genai.memory-retrieval`)
- **Memory & Retrieval** (`agentic-genai.memory-retrieval.core`)
  - *Theory focus:* Working vs episodic vs semantic memory; RAG architecture (chunking, dense vs sparse/BM25 hybrid retrieval, reranking, query rewriting) and retrieval failure modes.

### Safety & Evaluation (`agentic-genai.safety-eval`)
- **Guardrails** (`agentic-genai.safety-eval.guardrails`)
  - *Theory focus:* Input/output/tool-call guardrails, defense-in-depth, prompt injection (direct & indirect), privilege separation, and precision-recall trade-offs of safety filters.
- **Agent Evaluation** (`agentic-genai.safety-eval.agent-eval`)
  - *Theory focus:* Outcome vs trajectory evaluation, non-determinism (pass@k vs pass^k), simulated environments, rubric graders, and regression testing.

## 8. Production & Reliability (`production-reliability`) — 8 subtopics
_End-to-end production ML lifecycle, deployment, drift monitoring, reliability guardrails, agent security, observability, and benchmarking._

### Production ML (`production-reliability.production-ml`)
- **Experiment Tracking & Versioning** (`production-reliability.production-ml.experiment-tracking`)
  - *Theory focus:* Reproducibility triad (code, data, model/config lineage), model registries, artifact immutability, and train-serve skew prevention.
- **Deployment & Serving** (`production-reliability.production-ml.deployment-serving`)
  - *Theory focus:* Batch vs online vs streaming inference, shadow/canary/blue-green rollouts, autoscaling bottlenecks, SLA/SLO budgets, and graceful degradation.
- **Monitoring & Drift** (`production-reliability.production-ml.monitoring-drift`)
  - *Theory focus:* Covariate shift, label shift, concept drift; statistical drift detectors (PSI, KS, Wasserstein), delayed ground-truth labels, and retraining triggers.
- **Inference Optimization for Applications** (`production-reliability.production-ml.inference-opt-apps`)
  - *Theory focus:* Application-level cost/latency levers: semantic caching, model routing/cascading, prompt compression, batching policies, and quality-cost-latency triangles.

### Reliability, Safety & Evaluation (`production-reliability.reliability-safety`)
- **Guardrails, Retry and Evaluation** (`production-reliability.reliability-safety.guardrails-retry`)
  - *Theory focus:* Structured-output validation, bounded retries with backoff & fallback models, circuit breakers, and online vs offline evaluation loops.
- **Agent Security** (`production-reliability.reliability-safety.agent-security`)
  - *Theory focus:* Threat modeling for AI agents: data exfiltration, confused-deputy attacks, indirect prompt injection, tool sandboxing, and blast-radius minimization.
- **Agent Observability** (`production-reliability.reliability-safety.agent-observability`)
  - *Theory focus:* Traces, spans, token/cost/latency attribution, failure-mode taxonomy, online anomaly detection, and feedback loops from production traces to eval sets.
- **Benchmarking and Capstone** (`production-reliability.reliability-safety.benchmarking-capstone`)
  - *Theory focus:* Designing end-to-end system benchmarks, load/stress testing, tail latency (p95/p99), total cost of ownership, and architectural trade-off synthesis.

