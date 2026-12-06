# Solstice-AI/Qwopus3.8-27B-Flash-NVFP4-1M

## Resumen

Qwopus3.8-27B-Flash-NVFP4-1M es una cuantizacion oficial en formato NVIDIA NVFP4 del modelo Qwopus3.8-27B-Flash, publicada por Solstice-AI. Se trata de un modelo denso de 27.781.427.952 parametros (27B) construido sobre la arquitectura Qwen3.5, con capacidad multimodal de vision (pipeline image-text-to-text) y una ventana de contexto nativa de 1.048.576 tokens (1M) gracias a un escalado YaRN con factor 4.0 preintegrado en los pesos.

El modelo resuelve el problema de desplegar un LLM multimodal de gran contexto en hardware NVIDIA moderno con precision de 4 bits, sin necesidad de pasar flags de configuracion en tiempo de ejecucion. Al emplear el formato NVFP4 (W4A4 con escalado de grano fino) orientado a los Tensor Cores de Blackwell, reduce el peso del repositorio a 23,8 GB frente a los aproximadamente 55 GB que ocuparia en BF16, lo que facilita su servicio en GPUs de una sola placa.

Es relevante ahora porque combina tres tendencias simultaneas: contexto ultralargo (1M tokens), multimodalidad de vision y cuantizacion de 4 bits nativa para aceleradores Blackwell (B200, GB200, DGX Spark), con soporte declarado tambien en Ada y Hopper. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 / Qwopus Conditional Generation con vision multimodal (transformer denso) |
| Parametros totales | 27.781.427.952 (27B densos) |
| Parametros activos | no aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M, YaRN factor 4.0 integrado) |
| Tipos de cuantizacion | NVFP4 (W4A4, Tensor Core, escalado de grano fino); el modelo base admite otras cuantizaciones |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 via NVIDIA ModelOpt) |
| Modelo base | Jackrong/Qwopus3.8-27B-Flash |
| Tamano del repositorio | 23,8 GB |
| Motores objetivo | TensorRT-LLM, vLLM |
| Hardware objetivo | NVIDIA Blackwell (B200 / GB200 / DGX Spark); Ada y Hopper |
| Precisión declarada | 8-bit (tag) y NVFP4 (4-bit) segun artefacto |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5, con modificaciones propias del linaje Qwopus (conditional generation) y una torre de vision que habilita la entrada image-text-to-text. No es un modelo MoE: los 27B parametros se activan en cada pasada. La ventana de contexto de 1M tokens se obtiene mediante escalado YaRN con factor 4.0, aplicado de forma que el modelo funcione sin flags de runtime adicionales, lo que simplifica el despliegue.

La cuantizacion NVFP4 se ha realizado con la suite de NVIDIA ModelOpt, generando pesos W4A4 con escalado de grano fino optimizados para los Tensor Cores de cuarta generacion de Blackwell. El repositorio incluye un directorio `reproduce/` con las notas de construccion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada; esos datos corresponden al modelo base Jackrong/Qwopus3.8-27B-Flash, no documentados aqui.

## Capacidades

- Generacion de texto y razonamiento de proposito general en ingles y chino.
- Vision multimodal: entrada de imagenes junto con texto (pipeline image-text-to-text).
- Razonamiento cientifico de nivel avanzado, con resultados declarados en ARC-C.
- Generacion y resolucion de codigo algoritmico (LiveCodeBench v6) y refactorizacion de arquitecturas complejas (QwenSWEBench).
- Ingenieria de software agentica (SWE-bench Pro), incluyendo tareas multi-paso.
- Automatizacion de escritorio y sistemas operativos (OSWorld-Verified).
- Recuperacion en contexto ultralargo: needle-in-a-haystack con 100% de acierto declarado de 256K a 1M tokens.
- Soporte de contexto de 1M tokens sin configuracion adicional en el motor de inferencia.
- Capacidad de tool calling y function calling: no confirmada explicitamente en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un monorepo de tamano medio y responder preguntas de arquitectura o dependencias cruzadas sin trocear el codigo, lo que reduce perdida de contexto entre fragmentos.
- Refactorizacion asistida en CI/CD: integrado via vLLM o TensorRT-LLM en un pipeline, puede generar parches y validar cambios estructurales; los resultados declarados en QwenSWEBench (79,0%) lo hacen adecuado para tareas de reescritura de modulos.
- Agentes de automatizacion de escritorio: su rendimiento declarado en OSWorld-Verified (84,3%) permite construir agentes que operen interfaces graficas y flujos de sistema operativo en entornos controlados.
- Revision de documentacion tecnica con imagenes: al ser multimodal, puede procesar diagramas de arquitectura, capturas de pantalla y tablas escaneadas junto con el texto circundante en un mismo prompt.
- Analisis de contratos o expedientes largos: la ventana de 1M tokens permite procesar documentos de cientos de paginas en una sola llamada, util para extraccion de clausulas y comparacion entre versiones.
- Despliegue en DGX Spark o B200: al estar cuantizado en NVFP4 (23,8 GB), cabe en memoria de una sola GPU Blackwell, lo que habilita inferencia de un modelo de 27B multimodal con contexto largo en hardware de escritorio profesional.
- Soporte tecnico multilingue en ingles y chino: conversaciones multi-turno con contexto largo para bases de conocimiento extensas, limitado a esos dos idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card:

| Benchmark | Disciplina | Qwopus3.8-27B-Flash (1M) | Claude Opus 4.6 Max | GPT-4o |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agentica | 61,7% | 53,4% | 48,9% |
| LiveCodeBench v6 | Resolucion algoritmica | 90,3% | 88,8% | 72,8% |
| QwenSWEBench | Refactorizacion de arquitectura compleja | 79,0% | 63,8% | 61,2% |
| OSWorld-Verified | Automatizacion de escritorio y SO | 84,3% | 72,7% | 58,7% |
| ARC-C (Challenge) | Razonamiento cientifico | 735 (8-bit) / 719 (4-bit) | ~710-720 | 63,8% |
| Long-Context Needle | Recuperacion 256K a 1M | 100% (bit-exact) | Pass | Pass |

Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB para los pesos NVFP4; con cache KV para 1M tokens el consumo crece de forma significativa y requiere planificacion de memoria (el contexto completo no cabe en GPUs de consumo).
- GPU recomendadas: NVIDIA B200, GB200 y DGX Spark para aprovechar los Tensor Cores NVFP4; tambien declaradas compatibles Ada (RTX 4090, L40S) y Hopper (H100, H200), aunque en estas el formato NVFP4 puede no tener aceleracion nativa y degradar el rendimiento.
- GPU de consumo: los pesos caben en una RTX 4090 (24 GB) en el limite, pero el contexto util sera muy inferior a 1M; para contexto largo se necesita memoria unificada o multiples GPUs.
- Opciones de despliegue: TensorRT-LLM y vLLM son los motores objetivo declarados. No se menciona soporte de llama.cpp, Ollama ni TGI para este artefacto NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Flash-NVFP4-1M | 27B densos | 1M | Si (vision) | Apache 2.0 | NVFP4 safetensors |
| Jackrong/Qwopus3.8-27B-Flash (base) | 27B densos | no disponible | Si (vision) | no disponible | safetensors |
| Modelos Qwen3.5 de 27B (familia) | ~27B | variable | variable | variable | safetensors, GGUF |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta garantizado ni evaluado.
- Sesgos: no se documentan evaluaciones de sesgo o toxicidad en la informacion disponible.
- Alucinacion: sin datos especificos; como todo LLM, presenta riesgo de generar contenido plausible pero incorrecto, especialmente en contexto muy largo donde la recuperacion puede fallar fuera de las condiciones del test needle.
- Contexto: aunque se declara 1M tokens, el coste de memoria de la cache KV hace que el contexto completo sea impracticable en GPUs de consumo; el rendimiento real decae con longitudes extremas.
- Cuantizacion: NVFP4 reduce precision; los benchmarks declarados muestran una caida en ARC-C de 735 (8-bit) a 719 (4-bit), lo que indica una perdida medible frente a la version de 8 bits.
- Hardware: el formato NVFP4 esta optimizado para Blackwell; en Ada y Hopper el rendimiento puede no ser el esperado y en GPUs sin soporte puede requerir conversion.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Jackrong/Qwopus3.8-27B-Flash, no documentada en esta ficha.
- Madurez: el repositorio tiene 129 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad; los benchmarks son autodeclarados.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-NVFP4-1M
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash
- Notas de reproduccion: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-NVFP4-1M/tree/main/reproduce
- Organizacion Solstice-AI: https://huggingface.co/Solstice-AI
- Qwen AI: https://huggingface.co/Qwen
