# rezraf/Qwen4-35B-A3B-Cyber-FP8

## Resumen

Qwen4-35B-A3B-Cyber-FP8 es una cuantización en FP8 dinámico del modelo Qwen4-35B-A3B-Cyber (v4), un modelo de lenguaje y visión de arquitectura MoE especializado en ciberseguridad defensiva. Lo publica el usuario rezraf en Hugging Face y deriva de la familia Qwen4-35B-A3B (Apache 2.0), parcheada con la cabeza MTP 1207 de Alibaba y afinada sobre datasets de código, SecOps y razonamiento.

El modelo emplea una arquitectura híbrida que combina 30 capas de Gated DeltaNet (atención lineal) con atención estándar, 256 expertos enrutados por capa a lo largo de 40 capas, y un módulo de embeddings de 20B parámetros denominado PLE (Engram). La cuantización FP8_DYNAMIC se realizó con la receta oficial de `vllm-project/llm-compressor`, manteniendo en BF16 las capas críticas (linear_attn, PLE, visión, routers, hyper-connections y lm_head) para preservar la precisión.

Su relevancia radica en que ofrece un despliegue listo para producción en GPUs de centro de datos (H100, B200, L40S) con vLLM o SGLang, con soporte nativo de tool calling, modo de razonamiento y decodificación especulativa mediante la cabeza MTP integrada o el drafter opcional Cyber-DFlash2, todo bajo licencia MIT para los scripts y deltas, con pesos base Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención estándar), 40 capas, 256 expertos enrutados |
| Parametros totales | 56.823.261.843 (metadatos Hub) |
| Parametros activos | 35B (según nomenclatura A3B del modelo base; no se detalla el desglose exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinámico (FP8_DYNAMIC, llm-compressor); BF16 para capas críticas |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | MIT (scripts, deltas, harness); pesos base Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 74.77 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-Cyber (v4) es una mezcla de expertos con 256 expertos enrutados por capa y 40 capas, donde 30 de ellas usan Gated DeltaNet (atención lineal) y el resto atención estándar, complementado con un módulo PLE (Engram) de 20B parámetros y hyper-connections. La cuantización FP8_DYNAMIC aplica 31.655 tensores de escala FP8 sobre todos los expertos enrutados, self_attn, shared_expert y la cabeza MTP 1207, mientras que las capas linear_attn, PLE, visual, routers, hyper-connections y lm_head permanecen en BF16 exacto como salvaguarda de pérdida nula.

El entrenamiento del modelo base combina datasets como `DSFFGFG456/fable-5-coding-and-debugging-traces` (CC BY 4.0), `nuhmanpk/rook-secops-decisions` (Apache 2.0), `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`, `Archangel-system/glaive-function-calling-v2-openai-native`, `HuggingFaceTB/smoltalk`, `secbench-hf/SecBench` y `SecLog-Bench-216` (CC BY 4.0). Se menciona una metodología de entrenamiento denominada Frozen-GDN zero-loop y una evaluación estrictamente held-out, aunque no se especifica el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO.

La innovación técnica destacable es la decodificación especulativa: el modelo incorpora la cabeza MTP 1207 de Alibaba y puede emparejarse con el drafter opcional Cyber-DFlash2 (subcarpeta `dflash2/`), con una aceptación reportada de 5.19 en held-out y una mejora del 22,0 % frente a la configuración estándar.

## Capacidades

- Generación de texto y razonamiento en inglés y ruso, con modo de razonamiento configurable mediante parser qwen3.
- Capacidades de visión (pipeline image-text-to-text), con capas visuales mantenidas en BF16.
- Generación de código y depuración, con énfasis en ciberseguridad defensiva, auditoría AppSec y remediación de vulnerabilidades.
- Soporte de tool calling y function calling mediante `--enable-auto-tool-choice` y parser qwen4.
- Razonamiento multi-paso y soporte de agentes, con evaluaciones en Rook-SecOps y SecLog-Bench.
- Detección Blue Team: generación de reglas YARA, Sigma y triaje SOC.
- Decodificación especulativa mediante cabeza MTP integrada o drafter Cyber-DFlash2.
- Capacidad multilingüe limitada a inglés y ruso (Zero-Leak nativo según la model card).

## Casos de uso

- Auditoría de seguridad de aplicaciones (AppSec): el modelo puede revisar código fuente y señalar vulnerabilidades, con remediación asistida, gracias a su entrenamiento específico en trazas de depuración y decisiones SecOps.
- Generación de reglas de detección: producción de reglas YARA y Sigma para equipos Blue Team, con validación de falsos positivos apoyada en el benchmark Rook-SecOps (97,4 % BF16 / 100 % Q4 reportado).
- Triaje de alertas SOC: análisis de logs de seguridad y clasificación de incidentes, con SecLog-Bench reportado en 38,9 % (7,0× respecto a la base).
- Asistente de ingeniería segura en IDE: integración vía tool calling y function calling para sugerir parches y explicar vulnerabilidades en pipelines de desarrollo.
- Procesamiento de documentación técnica con imágenes: al soportar image-text-to-text, puede analizar capturas de paneles de seguridad, diagramas de red o informes escaneados junto a texto.
- Despliegue en centro de datos con vLLM o SGLang: servicio de inferencia de baja latencia en H100, B200 o L40S con decodificación especulativa MTP activada para maximizar throughput.
- Análisis de código en ruso e inglés: equipos bilingües pueden auditar repositorios y documentación en ambos idiomas sin degradación reportada (Zero-Leak).

## Benchmarks y rendimiento

| Benchmark | Resultado reportado (modelo base v4) | Notas |
|---|---|---|
| SecBench EN (BF16) | 80,0 % | Modelo base BF16 |
| SecBench EN (Q4) | 82,5 % | Cuantización Q4_K_M |
| Rook-SecOps (BF16) | 97,4 % | Modelo base BF16 |
| Rook-SecOps (Q4) | 100 % | Cuantización Q4_K_M |
| SecLog-Bench | 38,9 % | 7,0× respecto a la base |
| Bucles reales | 0/18 | Modelo base BF16 |
| Throughput conversacional | 745 t/s | Configuración BF16 + NVFP4 + DFlash2 |

No se han publicado resultados de benchmarks específicos para la variante FP8 en la información disponible; los datos anteriores corresponden al modelo base v4 en BF16 y Q4.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repo ocupa 74,77 GiB en 3 shards, por lo que se requiere al menos ~80 GB de VRAM para cargar los pesos completos en FP8.
- GPUs recomendadas: H100 (80 GB), B200, L40S y RTX PRO 6000 96 GB, según la model card.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en esta variante FP8; para esos casos el autor ofrece variantes GGUF Q4_K_M (20,42 GiB), IQ4_XS (18,14 GiB) e IQ3_XXS (13,34 GiB), o la versión REAP192 con 192 expertos.
- Opciones de despliegue: vLLM y SGLang con `--trust-remote-code`, parser de tool calling qwen4, parser de razonamiento qwen3 y configuración especulativa `qwen4_mtp`. Para otras plataformas existen variantes GGUF (llama.cpp, LM Studio) y MLX (Apple Silicon).
- Latencia y throughput: 745 t/s en configuración conversacional con BF16 + NVFP4 + DFlash2 según la model card; no se proporciona latencia específica para FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-FP8 (este) | 56,8B totales, 35B activos | No disponible | No publicado para FP8; base v4: 80,0 % SecBench BF16 | MIT (deltas) / Apache 2.0 (base) | Hugging Face, vLLM, SGLang |
| Qwen4-35B-A3B-Cyber (BF16) | 56,8B totales, 35B activos | No disponible | 80,0 % SecBench BF16, 97,4 % Rook BF16 | MIT / Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Cyber-GGUF (Q4_K_M) | 56,8B totales, 35B activos | No disponible | 82,5 % SecBench, 100 % Rook, 21/24 Python | MIT / Apache 2.0 | Hugging Face, llama.cpp |
| Qwen4-REAP192-Cyber-MLX-4bit | 192 expertos (-25 %) | No disponible | 81,0 % SecBench Q4_K_M, 0/12 bucles | MIT / Apache 2.0 | Hugging Face, MLX |
| Cyber-Mini-9B | 9,4B denso | No disponible | 80,5 % SecBench EN, 17/18 BF16 | MIT | Hugging Face, MLX, GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el modelo deriva de una base "Uncensored" (AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF), lo que puede implicar menor alineación de seguridad en dominios ajenos a ciberseguridad defensiva.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el uso en auditorías de seguridad requiere validación humana de las recomendaciones generadas.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada; los idiomas soportados se limitan a inglés y ruso, sin cobertura documentada de castellano.
- Restricciones de licencia: los scripts, deltas y harness son MIT, pero los pesos base derivan de Qwen/Qwen4-35B-A3B bajo Apache 2.0, por lo que el uso comercial está permitido con atribución; el modelo se distribuye desde una base "Uncensored" cuya licencia original debe verificarse.
- Uso previsto restringido: la model card indica uso estrictamente defensivo (auditoría AppSec, remediación, Blue Team, ingeniería segura); no se recomienda su empleo ofensivo.
- Caveat de producción: la cuantización FP8_DYNAMIC mantiene capas críticas en BF16, pero no hay benchmarks publicados específicos para FP8, por lo que la degradación real frente a BF16 no está cuantificada en la información disponible.
- Requiere `--trust-remote-code` en vLLM/SGLang, lo que implica ejecutar código del repositorio; conviene auditar antes de desplegar en entornos sensibles.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante GGUF: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante MLX 4-bit: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante REAP192 MLX: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Variante REAP192 GGUF: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Cyber-Mini-9B: https://huggingface.co/rezraf/Cyber-Mini-9B
- Cyber-Mini-9B MLX: https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Cyber-Mini-9B GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Base upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base upstream Uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
