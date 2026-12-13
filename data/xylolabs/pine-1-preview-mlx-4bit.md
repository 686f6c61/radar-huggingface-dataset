# Xylolabs/Pine-1-Preview-MLX-4bit

## Resumen

Pine-1-Preview-MLX-4bit es una cuantizacion de 4 bits en formato MLX affine del modelo multimodal Pine-1-Preview, desarrollada por Xylolabs para ejecucion en Apple Silicon. Pine-1-Preview es un modelo Mixture-of-Experts (MoE) multimodal de aproximadamente 35B parametros totales con unos 3B activos por token, afinado a partir de Qwen4-35B-A3B y orientado a razonamiento, codigo y uso de herramientas en coreano e ingles. Esta version concreta pesa 36,15 GB en safetensors y esta pensada para Macs con 48-64 GB o mas de memoria unificada.

La relevancia de esta ficha radica en dos aspectos. Primero, aplica una pipeline de cuantizacion poco habitual (Full-Hessian OBS con refit Gauss-Seidel, capas sensibles en 8 bits y torre de vision intacta en BF16) que mantiene una divergencia KL de 0,0359 frente a la referencia BF16 en WikiText-2, con un 92,10% de acuerdo top-1. Segundo, incluye artefactos especificos del ecosistema Xylolabs: tablas PLE de n-gramas en capas 2, un drafter MTP nativo de 31 tensores para decodificacion especulativa y soporte de offload SSD.

El modelo base combina atencion densa, capas Gated DeltaNet y expertos enrutados, con una torre de vision lossless de 893,2 MB y 333 tensores. La licencia es Apache 2.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion densa, Gated DeltaNet y PLE (n-gramas en capa 2); derivado de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (segun safetensors del repo); el autor describe el modelo base como 35B-A3B |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) en expertos enrutados; 5-bit en down_proj; 8-bit en atencion densa, Gated DeltaNet, expertos compartidos, PLE key_proj/value_proj, embed_tokens y lm_head; BF16/FP32 en tensores de control y torre de vision; MTP drafter en 8-bit oMLX |
| Idiomas soportados | coreano e ingles (segun model card del modelo base); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine), con model-vision.safetensors, model-mtp.safetensors y shards.0..127 para PLE |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal derivado de Qwen4-35B-A3B mediante fine-tuning. La arquitectura combina capas de atencion densa con capas Gated DeltaNet (un mecanismo de estado recurrente lineal), expertos enrutados con router MoE, expertos compartidos y un modulo PLE (Probabilistic Layer Embedding) que almacena tablas de n-gramas en la capa 2, distribuidas en 128 shards. Incorpora ademas una torre de vision con 333 tensores y una cabeza MTP (Multi-Token Prediction) de 31 tensores que actua como drafter para decodificacion especulativa.

El proceso de cuantizacion de esta version MLX-4bit aplica Full-Hessian OBS en dos pasadas con refit Gauss-Seidel de dos barridos para los expertos enrutados (4 bits en gate_proj y up_proj, 5 bits en down_proj, group_size=64), y L2-MSE optimal affine con refit ALS para las tablas PLE. Los tensores ultra-sensibles (hyper_connection, in_proj_a/in_proj_b, indexer QSA, router mlp.gate, shared_expert_gate, conv1d y normas) permanecen en BF16/FP32 exactos, igual que la torre de vision completa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento en coreano e ingles.
- Generacion de codigo y resolucion de problemas de programacion.
- Vision multimodal: procesamiento de imagenes mediante torre de vision BF16 lossless.
- Tool calling y function calling, segun la orientacion del modelo base.
- Razonamiento multi-paso y uso en agentes.
- Decodificacion especulativa mediante drafter MTP nativo (Lightning MTP en oMLX).
- Soporte de PLE con offload a SSD en Macs con memoria unificada limitada.
- Capacidades multilingues limitadas a los idiomas declarados (coreano e ingles); no se documentan otros.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar y revisar codigo en un entorno MLX sin depender de la nube, aprovechando el drafter MTP para reducir latencia en autocompletado.
- Atencion al cliente bilingue coreano-ingles: conversaciones multi-turno con capacidad de tool calling para consultar sistemas internos.
- Analisis de documentos e imagenes: la torre de vision BF16 permite extraer informacion de capturas, diagramas o formularios en flujos de oficina.
- Agentes automatizados de varias etapas: el soporte de function calling y razonamiento multi-paso permite orquestar tareas como busqueda, calculo y sintesis en pipelines locales.
- Prototipado de investigación en Apple Silicon: util para evaluar modelos MoE multimodales en hardware de consumo con memoria unificada de 48-64 GB.
- Generacion asistida de codigo en CI/CD: integrable mediante mlx-lm u oMLX en scripts de revision o generacion de tests, con licencia Apache 2.0 para uso comercial.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en Mac, evita enviar datos sensibles a APIs externas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la fidelidad de la cuantizacion frente a la referencia BF16, no a benchmarks de tareas estandar.

| Metrica | MLX-8bit | MLX-4bit |
|---|---:|---:|
| Tamano | 61,15 GB | 36,15 GB |
| WikiText-2 KL | 0,021141 | 0,035871 |
| WikiText-2 top-1 | 93,76% | 92,10% |
| Chat KL | 0,027666 | 0,041362 |
| Held-out KL | 0,020919 | 0,043594 |
| Held-out top-1 | 94,16% | 92,02% |
| Comprobacion 7-Q | 7/7 | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 36,15 GB de pesos; se recomienda Mac con 48-64 GB o mas de memoria unificada para el checkpoint 4-bit.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no se documenta soporte CUDA para este checkpoint MLX.
- Cabe en GPU de consumo: si, en Macs con 48-64 GB unificados; para 96 GB o mas existe la variante MLX-8bit de 61,15 GB.
- Opciones de despliegue: mlx-lm (>= 0.32.3 con soporte Qwen4), oMLX (>= 0.8.6rc1) para vision, offload PLE y decodificacion especulativa MTP.
- Latencia y throughput: no disponibles; el uso de MTP y del offload SSD puede afectar al rendimiento segun la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-Preview-MLX-4bit | 56,8B totales (aprox. 3B activos) | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Pine-1-Preview-MLX-8bit | 56,8B totales (aprox. 3B activos) | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (base) | 35B totales (3B activos) | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones de fiabilidad.
- La cuantizacion 4-bit introduce divergencia respecto a BF16 (KL de 0,0359 en WikiText-2); para tareas sensibles puede ser preferible la variante 8-bit.
- El checkpoint esta en formato MLX y depende de versiones concretas de mlx-lm y oMLX; la compatibilidad con otras herramientas no esta garantizada.
- La longitud de contexto no esta documentada en la informacion disponible.
- Requiere hardware Apple Silicon; no hay soporte CUDA documentado para esta version.
- Aunque la licencia es Apache 2.0, conviene revisar el NOTICE y las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Variante 8-bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Xylolabs: https://xylolabs.com/en/
- Perfil de Hugging Face: https://huggingface.co/Xylolabs
- GitHub: https://github.com/XylolabsInc
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
