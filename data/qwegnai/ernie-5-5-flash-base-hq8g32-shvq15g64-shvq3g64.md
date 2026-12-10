# qwegnai/ERNIE-5.5-Flash-Base-hq8g32-shvq15g64-shvq3g64

## Resumen

ERNIE-5.5-Flash-Base en el pack `HQ8_G32 + SHVQ15_G64 + SHVQ3_G64` es una cuantización mixta del checkpoint preentrenado (no instructivo) `baidu/ERNIE-5.5-Flash-Base-BF16`, publicada por el usuario `qwegnai` para su motor de inferencia propietario Qwegn, un runtime en Swift + Metal 4 para Apple Silicon. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 280.000 millones de parámetros totales y 14.000 millones activos por token, más una capa compartida ECHO de 0,36 mil millones, y una ventana de contexto nativa de 1.048.576 tokens.

La aportación de este pack no es el modelo en sí, sino la compresión: reduce los 533,59 GiB en BF16 a 81,61 GiB mediante cuantización vectorial esférica con transformada de Hadamard (SHVQ) sobre los expertos enrutados y cuantización de 8 bits por grupo de 32 (HQ8_G32) sobre el tronco denso, la atención y la cabeza de salida. El resultado son 2,52 bits por parámetro de media, lo que permite mantener el modelo íntegramente residente en memoria unificada de un Mac de 128 GB incluso con 1M de tokens de contexto, sin recurrir a SSD.

Es relevante ahora porque demuestra que un MoE de clase 280B puede ejecutarse en hardware de consumo de gama alta (Apple M5 Max) con velocidades de decodificación de 40 tok/s gracias a decodificación especulativa integrada, algo impensable con pesos BF16. La contrapartida es fuerte: el formato `QWP1` solo carga en Qwegn, la licencia es específica del modelo base de Baidu y el checkpoint es Base, no ajustado por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 43 capas de backbone (1 FFN densa + 42 Latent-MoE), atención híbrida: 37 capas HCA (Heavily Compressed Attention) + 6 capas MLA-DSA con RoPE desacoplado |
| Parametros totales | 280B (más 0,36B de la capa compartida ECHO) |
| Parametros activos | 14B por token (top-10 de 512 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos; YaRN theta=160.000 |
| Tipos de cuantizacion | SHVQ15_G64 (1,75 bpw) para w1/w3 de expertos, SHVQ3_G64 (3,25 bpw) para w2, HQ8_G32 (8,50 bpw) para tronco/atención/cabeza; media 2,52 bpw |
| Idiomas soportados | no disponible |
| Licencia | ernie-5.5-flash-base-model-license-v1.0 (other) |
| Formato de pesos | QWP1 (contenedor propio de Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El backbone consta de 43 capas: una capa con FFN densa y 42 capas Latent-MoE con `moe_latent_size=2048`, 512 expertos enrutados con enrutamiento sigmoide dual-split (`moe_split_feature_routing`) y top-10, más un experto compartido. La activación es `SituAndMul` con `beta=4.0` y `linear_beta=25.0`. La atención es híbrida: 37 capas HCA con compresión KV 128:1, anillo SWA de 128 tokens, YaRN theta=160.000, `o_groups=8`, `o_lora_rank=1024` y VHA; y 6 capas MLA-DSA con RoPE desacoplado, 64 cabezas e `index_topk=2048` con Walsh-Hadamard H_128. Se añade un mecanismo `mHC` de 4 flujos con Sinkhorn-20 (`hc_eps=1e-6`, `hc_head`) y una cabeza `MultiMax` con vocabulario de 201.216 tokens. La capa 43 se comparte como ECHO.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el checkpoint Base original. La innovación destacable de este pack es la cuantización: rotación ortonormal de Walsh-Hadamard seguida de codebooks esféricos 4D para los expertos enrutados, y cuantización de 8 bits por grupo de 32 para el resto. La fidelidad medida frente al oráculo BF16 es de 0,1757 nats/token de KL medio (p95 0,6654, máximo 0,9323) con un 79,69% de acuerdo top-1 sobre vocabulario completo de 201.216 tokens en 64 posiciones.

## Capacidades

- Generación de texto autoregresiva y modelado de lenguaje base (checkpoint preentrenado, sin ajuste por instrucciones).
- Razonamiento y conocimiento factual heredados del modelo Baidu subyacente, aunque mermados por la cuantización y por la ausencia de alineación instructiva.
- Capacidad de contexto largo verificada: recuperación de 3 agujas a 18,8K, 149,5K y 300K tokens con 3/3 aciertos.
- Decodificación especulativa ECHO integrada en el motor (no es una capacidad del modelo, sino del runtime Qwegn).
- Soporte de tool calling y function calling: no disponible (no documentado para este checkpoint Base).
- Soporte de agentes y razonamiento multi-paso: no disponible (requiere ajuste instructivo).
- Capacidades multilingües: no disponible (idiomas no declarados en la model card).
- Capacidades especiales: modo thinking, visión y audio no disponibles en este pack; el script de referencia usa `--no-load-vision`.

## Casos de uso

- Investigación sobre cuantización extrema en MoE: el pack sirve como banco de pruebas para medir el impacto de SHVQ a 2,26 bpw en expertos enrutados frente a BF16, con métricas de KL y acuerdo top-1 ya publicadas.
- Evaluación de inferencia en Apple Silicon: permite estudiar el rendimiento de un 280B en memoria unificada de 128 GB con 1M de contexto, midiendo prefill, decodificación y residencia UMA en un M5 Max.
- Fine-tuning posterior sobre base cuantizada (si el runtime lo soporta): el checkpoint Base puede servir de punto de partida para ajustes específicos de dominio antes de cuantizar de nuevo.
- Recuperación de información en documentos muy largos: los 3/3 aciertos de needle a 300K lo hacen adecuado para experimentos de question answering sobre corpus de cientos de miles de tokens, siempre que se acepte la ausencia de alineación instructiva.
- Generación de texto en local sin conexión: al caber íntegramente en un Mac de 128 GB, permite prototipos de generación de texto sin dependencia de la nube, con la latencia de 40 tok/s medida.
- Benchmarking de motores de inferencia: útil para comparar Qwegn con vLLM, llama.cpp o MLX en términos de throughput y residencia de memoria para modelos de esta escala.
- Estudio de decodificación especulativa: el ECHO integrado con 89,5–100% de aceptación y 1,88–1,96 tokens por ronda es un caso práctico para analizar el trade-off entre velocidad y fidelidad.

## Benchmarks y rendimiento

Medidos en un Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos, macOS 26+) con `--kv-mode q4 --temperature 0 --no-load-vision --prefill-chunk-size 4096`:

| Metrica | Resultado |
|---|---|
| Prefill @4K / 16K / 18,8K / 149,5K / 300K | 989 (pico 992) / 909 / 855,9 med (898,9) / 603,6 / 302,6 tok/s |
| TTFT prompt corto en frío / con `.qwcache` (19,3K tok) | 90–130 ms (5–11 tok) / 22,79 s → 0,29 s (78,59×) |
| Decodificación serial (d=0, barrido de 5 prompts) | 31,39 tok/s (37,24 tok/s prompt corto con tope 1M) |
| Decodificación especulativa ECHO (`--mtp-drafts 1`) | 40,22 tok/s (+28,1%), pico 42,42–42,57 tok/s, aceptación 89,5–100%, 1,88–1,96 tok/ronda |
| `llmprobe --bench-only` (servidor `qwg serve`, ECHO d=1) | 37,0 tok/s mediana (35,6–39,4), +15,4% por mejora de deriva de carga, 682 tok/s prefill @8K |
| KL offline 64 posiciones vs BF16 (vocab completo) | 0,1757 nats/tok (p95 0,6654, máx 0,9323), 79,69% acuerdo top-1 |
| Recuperación de 3 agujas (10%/50%/90% de profundidad) | 3/3 @18,8K (86,35 GiB), 3/3 @149,5K (86,97 GiB), 3/3 @300K (87,77 GiB) |
| Residencia UMA a 1M tokens (KV q4, 4.925 B/tok) | 100% residente (87,59 GiB planificado / 91,31 GiB RSS ≤ 107,46 GiB de presupuesto, 0 asignaciones) |
| `llmprobe --eval-suite code --eval-questions 10` | 3/10 (esperado para un checkpoint Base sin instrucciones) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 81,61 GiB de pesos (87.623.791.846 bytes, 65.613 tensores); residencia planificada de 85,74 GiB a 20K de contexto y 87,59 GiB a 1M, con RSS de 91,31 GiB.
- GPU recomendadas: Apple Silicon de 128 GB de memoria unificada; el benchmark se realizó en un M5 Max (Mac17,6) con GPU de 40 núcleos. No hay datos para A100, H100 ni RTX 4090, y el formato QWP1 no carga en esas plataformas.
- Cabe en GPU de consumo: solo en Apple Silicon de gama alta con 128 GB; no cabe en RTX 4090 (24 GB) ni en configuraciones de 64 GB, dado que el pack ocupa 81,61 GiB.
- Opciones de despliegue: exclusivamente el motor Qwegn (versión recomendada v0.20.5+, mínima v0.18.0+). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: prefill de 989 tok/s a 4K y 302,6 tok/s a 300K; decodificación de 40,22 tok/s con ECHO y 31,39 tok/s en serie; TTFT de 90–130 ms en frío para prompts cortos y 0,29 s con caché `.qwcache` a 19,3K tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato y licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Base (este pack) | 280B / 14B | 1M | QWP1, licencia ernie-5.5-flash-base-model-license-v1.0 | Solo Qwegn en Apple Silicon |
| baidu/ERNIE-5.5-Flash-Base-BF16 | 280B / 14B | 1M | safetensors BF16, misma licencia | Cualquier runtime compatible con safetensors; requiere 533,59 GiB |
| Alternativas de clase 200–300B MoE (p. ej. DeepSeek, Qwen) | no disponible en esta busqueda | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint Base sin ajuste por instrucciones: no sigue instrucciones de forma fiable; el propio autor reporta 3/10 en la suite de código en formato chat.
- Fidelidad degradada por cuantización: 0,1757 nats/token de KL medio y 79,69% de acuerdo top-1 frente a BF16; un 20% de tokens puede diferir en la predicción principal.
- Formato propietario QWP1: no es portable a safetensors, GGUF ni MLX; queda atado al motor Qwegn y a Apple Silicon.
- Licencia específica del modelo base de Baidu (`ernie-5.5-flash-base-model-license-v1.0`): es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia open source estándar.
- Idiomas soportados no declarados: no hay garantía de cobertura multilingüe más allá de lo que herede el modelo base.
- Riesgo de alucinación: inherente a un modelo base preentrenado sin alineación; la cuantización puede amplificarlo en dominios especializados.
- Sesgos conocidos: no documentados en la información disponible.
- Sin soporte documentado de tool calling, agentes ni visión en este pack; el script de referencia desactiva la visión explícitamente.
- Dependencia de hardware muy concreta: requiere un Mac con 128 GB de memoria unificada para residencia completa a 1M de contexto; por debajo, se producirían fallos de SSD y caídas de rendimiento no medidas.
- Repositorio con 26 descargas y 0 likes: ecosistema muy pequeño, sin validación independiente de las métricas publicadas.

## Enlaces

- Hugging Face del pack: https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Base-hq8g32-shvq15g64-shvq3g64
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Base-BF16
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
