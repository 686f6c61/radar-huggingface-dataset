# UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-v9

## Resumen

Qwen2.5-7B-Instruct-V-CORE-L1-v9 es una cuantización post-entrenamiento del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por el usuario UniversalMetricMismatch (Efim Sergeevich Markov) bajo el paraguas de un motor propio denominado V-CORE L1 Certified v6.0. El objetivo declarado es comprimir el checkpoint original de 14,53 GB hasta un contenedor binario único de 3,91 GB (ratio 3,73x) manteniendo la capacidad nominal de 7,6B parámetros, de modo que el modelo quepa en GPU de consumo de 6-8 GB.

La propuesta técnica combina tres ideas: cuantización por bloques INT4 (group_size 32) en las 196 matrices densas de atención y MLP, rotaciones de gauge H8 (Walsh-Hadamard) para reducir valores atípicos, y mapeo de las dos tablas de vocabulario (embed_tokens y lm_head, 151.936 x 3.584 cada una) sobre esferas hiperbólicas E8 a aproximadamente 1 bit por peso. Los 141 tensores 1D (RMSNorm y sesgos) se conservan en FP16.

Es relevante ahora porque propone un formato de despliegue alternativo (`.vcore`) con runtime nativo C++17/AVX2 e integración Python, y porque adjunta una supuesta certificación formal en Lean 4 (27 módulos, sin `sorry`) del error de cuantización. Conviene tratar estas afirmaciones con cautela: el modelo se publica sin resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) y con una única descarga verificable en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantización híbrida INT4 / E8 esférico / FP16 |
| Parametros totales | 7,6B nominales (3.740.525.016 según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero la model card no lo confirma para esta cuantización) |
| Tipos de cuantizacion | INT4 blockwise (group_size 32) en 196 matrices; E8 esférico (~1,0 b/peso) en 2 tablas de vocabulario; FP16 en 141 tensores 1D |
| Idiomas soportados | en (inglés, según la model card; el modelo base es multilingüe, pero la ficha declara solo inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en el repo; runtime propietario `.vcore` (contenedor binario único) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only con atención de múltiples cabezas con QKV bias y capas MLP con activación SwiGLU. Sobre él se aplica una cuantización post-entrenamiento sin reentrenamiento ni ajuste fino adicional documentado: no se mencionan pasos de RLHF, DPO ni calibración con datos supervisados más allá del propio proceso de cuantización.

La innovación técnica declarada es el motor V-CORE L1 Certified v6.0, que combina medianas L1 para la selección de puntos de cuantización, compensación de curvatura entre capas (`Cross-Layer curvature compensation`, aunque la propia model card indica `0` pares efectivamente compensados), rotaciones de gauge H8 Walsh-Hadamard aplicadas a las 196 matrices densas, y codificación esférica hiperbólica E8 para las matrices de embeddings y de salida. El autor afirma que el error relativo L1 de pesos es del 10,55% y que la desviación máxima por bloque está acotada en 0,1283, con verificación formal en Lean 4 (27 módulos, `0 sorry`) y comprobación de matrices de Freivalds superada. El runtime incluye decodificación con `VCoreDynamicCache` en modo esférico y un binario nativo C++17 con instrucciones AVX2 y modo `integer-only` Q14.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento multi-paso y respuesta a instrucciones (el modelo base está ajustado por instrucciones).
- Generación de código y matemáticas (capacidad del modelo base; no verificada en esta cuantización).
- Soporte de tool calling / function calling (heredado del modelo base; no confirmado explícitamente en la model card).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base, sin verificación específica).
- Multilingüismo limitado: la model card declara únicamente `en`.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en esta variante.
- Verificación aritmética exacta citada por el autor: `17 * 24 = 408` en inferencia en vivo.

## Casos de uso

- Despliegue en GPU de consumo: con 3,91 GB de huella, el modelo cabe en tarjetas de 6-8 GB (RTX 3060 12 GB, RTX 4060 Ti 8 GB, Tesla T4), lo que permite ejecutar un modelo de 7,6B en hardware de gama media para prototipado y demos.
- Asistente conversacional en inglés para entornos con VRAM limitada: el modelo base está ajustado por instrucciones y la cuantización INT4 conserva la estructura conversacional, adecuado para chatbots de soporte en inglés.
- Generación de código en pipelines locales: el modelo base Qwen2.5-7B-Instruct tiene capacidad de código; esta variante puede integrarse en editores o CI/CD siempre que se valide la calidad tras la cuantización.
- Investigación sobre cuantización: útil como caso de estudio reproducible del motor V-CORE, con certificado Lean 4 y comparativa de kernels AVX2 (FP32 vs BitNet vs V-CORE 1.58-bit vs E8 LUT) publicada por el autor.
- Inferencia en CPU con AVX2: el binario `vcore-run` con modo `integer-only` Q14 permite ejecutar el modelo sin GPU en servidores x86_64, útil para entornos sin acelerador.
- Educación y experimentación con formatos de pesos: el contenedor `.vcore` con tokenizer BPE embebido y pasaporte de drift facilita estudiar el efecto de distintas estrategias de cuantización sobre un mismo modelo base.
- Evaluación comparativa de runtimes: la benchmark A/B de kernels (matriz 4096x4096) sirve para medir latencia de decodificación en distintas configuraciones de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo publica una comparativa de kernels a nivel de matriz y estimaciones de throughput:

| Metodo | Bits/peso | Memoria (MB) | Error rel. L1 | Latencia (ms) | Speedup vs FP32 |
|---|---|---|---|---|---|
| PyTorch FP32 (baseline) | 32,00 | 64,00 | 0,0000 | 5,897 | 1,00x |
| BitNet (absmean) | 1,58 | 5,00 | 0,5097 | 5,703 | 1,03x |
| V-CORE 1.58-bit (L1-median) | 1,58 | 5,00 | 0,4089 | 5,339 | 1,10x |
| V-CORE E8 LUT (sub-1-bit) | 0,99 | 6,00 | 0,5476 | 3,792 | 1,56x |

Throughput estimado por el autor (decodificación single-batch, limitada por ancho de banda):

| GPU | Ancho de banda | Tokens/s estimados |
|---|---|---|
| Tesla T4 | 320 GB/s | ~52 |
| RTX 3060 12 GB | 360 GB/s | ~62 |
| RTX 4090 | 1.008 GB/s | ~160 |

Tiempo de carga en frío en CPU: 21,14 s (según texto) y 7,98 s con `mmap` zero-copy en `vcore-run v6.0.5`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4 GB para los pesos en el formato `.vcore`; añadir KV cache según contexto y batch (no cuantificado, no disponible el tamaño exacto).
- GPU recomendadas: Tesla T4, RTX 3060 12 GB, RTX 4090; cualquier GPU con 6-8 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 y superiores; en 6 GB con margen ajustado.
- Opciones de despliegue: runtime propio `vcore-l1-certified` (Python/PyTorch con `VCoreModelForCausalLM` y `VCoreDynamicCache`) y binario nativo C++17/AVX2 `vcore-run` con modo `--integer-only`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la sección anterior (~52 tok/s en T4, ~62 tok/s en RTX 3060, ~160 tok/s en RTX 4090, estimaciones del autor).
- CPU: ejecución posible con AVX2 en x86_64; carga en frío 7,98 s con `mmap`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-V-CORE-L1-v9 | 7,6B (3,74B safetensors) | no disponible | INT4 + E8 + FP16 | apache-2.0 | safetensors / `.vcore` | HF, runtime propio |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | 131.072 tokens (documentado en el modelo base) | FP16/BF16 | apache-2.0 | safetensors | HF, vLLM, TGI, llama.cpp, Ollama |
| Qwen2.5-7B-Instruct-GGUF (cuantizaciones comunitarias) | 7,6B | 131.072 tokens | Q4_K_M, Q5_K_M, Q8_0, etc. | apache-2.0 | GGUF | HF, llama.cpp, Ollama |
| Qwen2.5-7B-Instruct-AWQ / GPTQ | 7,6B | 131.072 tokens | INT4 AWQ/GPTQ | apache-2.0 | safetensors | HF, vLLM, TGI |

La ventaja declarada de esta variante es la huella de 3,91 GB y la certificación formal del error de cuantización; la desventaja es la falta de benchmarks de calidad publicados, el soporte limitado a un runtime propietario y la ausencia de contexto documentado.

## Limitaciones y advertencias

- No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan verificar la degradación real frente al modelo base.
- El error relativo L1 de pesos declarado es del 10,55%, con desviación máxima por bloque de 0,1283; el impacto en precisión de tareas no está cuantificado.
- La model card declara únicamente inglés; el multilingüismo del modelo base no está confirmado para esta cuantización.
- La longitud de contexto no se documenta; no se debe asumir la ventana de 131.072 tokens del modelo base sin verificación.
- El runtime es propietario (`vcore-l1-certified`); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a producción.
- Las afirmaciones de verificación formal en Lean 4 y de comparativas de kernels provienen exclusivamente del autor y no han sido replicadas de forma independiente en la información disponible.
- El número de parámetros reportado por safetensors (3.740.525.016) no coincide con los 7,6B nominales del modelo base; el autor lo atribuye al empaquetado cuantizado, pero conviene verificarlo antes de asumir capacidades.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-7B-Instruct, no evaluados en esta variante.
- Licencia apache-2.0 permite uso comercial, pero la licencia del runtime y del contenedor `.vcore` debe revisarse por separado en el repositorio del autor.
- Fecha de creación del repo (2026-12-03) y bajo número de likes (1) sugieren un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-v9
- Repositorio del motor V-CORE: https://github.com/fomamarkov-creator/vcore-l1-certified
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
