# QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF

## Resumen

Muse-Glimmer-30B-QUASAR-Q4_0-GGUF es una cuantizacion nativa en Q4_0 del modelo Muse-Glimmer-30B de meta-models, publicada por QUASAR-QAT. No es una cuantizacion posexplotacion al uso: las 416 proyecciones del decodificador se entrenaron directamente sobre la rejilla Q4_0 mediante Quantization-Aware Training (QAT) con el metodo QUASAR, de modo que el GGUF empaqueta directamente los codigos y escalas entrenados. El checkpoint ocupa 19,6 GB y esta pensado para su despliegue en llama.cpp, Ollama y LM Studio.

El modelo base tiene 27.854.794.240 parametros (30B nominales) y es de tipo decoder-only orientado a generacion de texto, con soporte declarado de razonamiento, tool calling y contextos largos de 131.072 tokens. La relevancia de esta version radica en que iguala o supera a la cuantizacion oficial Q4_K_M de Meta en fidelidad respecto a BF16 y en benchmarks de razonamiento y contexto largo, manteniendo el formato estandar Q4_0 de llama.cpp sin sobrecoste de inferencia.

La licencia es Apache-2.0, lo que facilita su uso comercial, y el repositorio esta etiquetado como compatible con endpoints y con la plantilla de chat de Muse embebida para razonamiento y llamadas a herramientas. El modelo es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles de capas y atencion no disponibles) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_0 nativa (INT4, una escala por bloque de 32 pesos); embeddings y cabeza de salida en F16; normas en F32 |
| Idiomas soportados | Multilingue (sin lista detallada disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 19,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 30B nominales, orientado a generacion de texto con capacidades de razonamiento y tool calling. La cuantizacion se ha realizado con QUASAR, un metodo de QAT que incorpora reconstruccion sensible a la perdida durante el entrenamiento: las 416 proyecciones del decodificador se entrenaron directamente sobre la rejilla Q4_0 (codigos INT4 con una escala por bloque de 32 pesos) en lugar de aplicar una pasada de cuantizacion posterior. El GGUF empaqueta los codigos y escalas entrenados, con embeddings de tokens y cabeza de salida en F16 y normas en F32, y con la plantilla de chat de Muse embebida.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se detallan innovaciones de arquitectura del modelo original (por ejemplo, atencion lineal o decodificacion especulativa) en la informacion disponible. La fidelidad de exportacion del checkpoint esta documentada en el fichero `native_q4_0_receipt.json` del repositorio.

## Capacidades

- Generacion de texto en modo conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) y cadenas de razonamiento.
- Matematicas y resolucion de problemas (evaluado en GSM8K, AIME 2025 y GPQA-Diamond).
- Generacion de codigo (etiqueta `coding` en la model card).
- Tool calling y function calling.
- Uso agentico y razonamiento multi-paso (etiquetas `agentic`, `tool-use`).
- Contexto largo de hasta 131.072 tokens (evaluado con RULER hasta 128K).
- Capacidades multilingues (idioma declarado como multilingue, sin detalle de idiomas).
- Compatibilidad con endpoints y con la plantilla de chat de Muse para razonamiento y llamadas a herramientas.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite mantener historial extenso y documentacion de producto en la misma ventana.
- Agentes con uso de herramientas: al soportar tool calling y razonamiento multi-paso, puede orquestar llamadas a APIs y funciones en flujos agenticos de varias etapas.
- Generacion de codigo en produccion: la etiqueta `coding` y el soporte de function calling permiten integrarlo en pipelines de CI/CD o asistentes de codigo que invocan herramientas externas.
- Analisis de documentos largos: con 128K de contexto evaluado en RULER, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas.
- Razonamiento matematico y cientifico asistido: los resultados en GSM8K (93,2), AIME 2025 (86,7) y GPQA-Diamond (67,7) lo hacen util para tutoria o resolucion de problemas paso a paso con modo de pensamiento.
- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_0 de 19,6 GB, se puede ejecutar con Ollama o LM Studio en equipos con GPU de consumo alta gama o incluso solo CPU, para prototipado y uso privado sin enviar datos a la nube.
- Asistentes de investigacion multilingues: el soporte multilingue declarado permite responder y resumir en varios idiomas dentro de un mismo flujo de trabajo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos con el mismo build de llama.cpp, mismos prompts y misma decodificacion para ambos modelos:

| Tarea | QUASAR Q4_0 | Meta Q4_K_M |
|---|---:|---:|
| GSM8K, 5-shot | 93,2 | 92,4 |
| GPQA-Diamond, 0-shot CoT | 67,7 | 64,6 |
| AIME 2025, greedy pass@1 | 86,7 | 83,3 |
| RULER 32K | 87,6 | 83,0 |
| RULER 64K | 86,6 | 79,7 |
| RULER 128K | 80,8 | 77,3 |

Fidelidad respecto a BF16, medida en 948 prompts agenticos retenidos y 1,19M tokens de respuesta:

| Modelo | Formato del decodificador | KL a BF16 (menor es mejor) | Concordancia top-1 |
|---|---|---:|---:|
| QUASAR Q4_0 (este modelo) | 416 x Q4_0 | 0,0213 | 95,9% |
| Meta Q4_K_M | 365 x Q4_K + 52 x Q6_K | 0,0228 | 95,6% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 19,6 GB en Q4_0; con cache KV para contexto largo (hasta 131.072 tokens) el consumo adicional puede ser considerable y no se detalla en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos en la model card; por tamano, encaja en GPUs con 24 GB o mas de VRAM (por ejemplo, RTX 4090, A6000, A100, H100) si se deja margen para la cache KV.
- GPU de consumo: cabe en GPUs de consumo de 24 GB en cuantizacion Q4_0 con contexto moderado; para contexto muy largo puede requerir offload a CPU o GPUs con mas memoria.
- Opciones de despliegue: llama.cpp (llama-server con `-c 131072 -fa on --jinja`), Ollama (`ollama run hf.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF`) y LM Studio (buscar `QUASAR-QAT Muse-Glimmer`). Requiere un build de llama.cpp con soporte de Muse Glimmer (commit `9a4843c`, septiembre de 2026, o posterior).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | KL a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QUASAR Q4_0 (este modelo) | 27,85B | 131.072 | Q4_0 nativa | 0,0213 | Apache-2.0 | GGUF en Hugging Face |
| Meta Q4_K_M (Muse-Glimmer-30B) | 30B nominales | 131.072 (segun modelo base) | Q4_K + Q6_K | 0,0228 | Apache-2.0 | GGUF en Hugging Face |
| Muse-Glimmer-30B (BF16) | 27,85B | 131.072 | BF16 | referencia | Apache-2.0 | Repositorio del modelo base |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es solo texto: no procesa imagenes ni audio.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier LLM, puede generar contenido incorrecto, especialmente en contextos largos.
- Idiomas soportados declarados como multilingues, pero sin lista detallada ni evaluaciones por idioma.
- La cuantizacion Q4_0 introduce perdida respecto a BF16 (KL de 0,0213 y 95,9% de concordancia top-1), aceptable pero no nula.
- Requiere un build reciente de llama.cpp con soporte de Muse Glimmer (commit `9a4843c` o posterior); versiones anteriores pueden no cargar el modelo o la plantilla de chat.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base en `meta-models/Muse-Glimmer-30B` y los terminos de la licencia enlazada.
- El consumo de memoria con contexto de 131.072 tokens puede ser elevado por la cache KV; no se proporcionan cifras exactas.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper QUASAR (arXiv): https://arxiv.org/abs/2608.13966
- Pagina del proyecto: https://quasar-qat.github.io/
- Codigo en GitHub: https://github.com/vincentcounathe/quasar-qat
- Coleccion Muse Glimmer: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-muse-glimmer-6aa4736ca711a87d471e807d
- Variante NVFP4 / vLLM: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-NVFP4
- Variante NVFP4 W4A4 / Blackwell: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-NVFP4-W4A4
- Resultados de evaluacion: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF/tree/main/eval
- Recibo de fidelidad de exportacion: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF/blob/main/native_q4_0_receipt.json
