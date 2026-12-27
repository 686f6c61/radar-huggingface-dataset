# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored es un fine-tune abliterado de deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Xylolabs el 15 de diciembre de 2026. El modelo elimina los rechazos del modelo base mediante ortogonalización direccional, manteniendo intactos el codificador visual, las tres capas MTP (multi-token prediction) y las tablas Engram. Se distribuye en FP8 y MXFP4, con 510,30 GB repartidos en 48 shards, y conserva la arquitectura deepseek_v41 con capacidades de imagen-texto-a-texto.

El modelo base, DeepSeek-V4.1-Flash-1214, es una actualización de la línea Flash de DeepSeek que mejora de forma notable frente a la versión 1017 en benchmarks de agentes de código y tareas de terminal. Su relevancia radica en que combina un rendimiento cercano a modelos propietarios en tareas agénticas con una licencia MIT y pesos abiertos, además de una variante sin censura pensada para entornos donde los rechazos del modelo base resultan problemáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer multimodal con capas MTP y tablas Engram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, MXFP4, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento

La arquitectura es deepseek_v41, según la etiqueta del repositorio. El modelo incluye un codificador visual (pipeline image-text-to-text), tres capas MTP (multi-token prediction) y tablas Engram. Los pesos distribuidos conservan el formato FP8 y MXFP4 del modelo base. El repositorio incluye el código de inferencia de referencia en PyTorch de DeepSeek en el directorio `inference/`.

El fine-tune abliterado aplica ortogonalización direccional sobre las capas L8 a L39 con rango 10, afectando a 12.352 tensores (salida de atención, down-projection del experto compartido y down-projections de expertos enrutados). Los embeddings, el codificador visual, las capas MTP y las tablas Engram no se modifican. Según la model card, la divergencia media KL respecto al modelo base es de 0,038430, con un Top-1 en WikiText-2 del 93,86%, en chat del 93,05% y en texto held-out del 91,90%. Los datos de entrenamiento originales del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto multimodal (image-text-to-text).
- Razonamiento y tareas matemáticas de nivel investigación (según benchmarks del modelo base).
- Código y agentes de programación con llamada a herramientas.
- Llamada a herramientas en paralelo para reducir viajes de ida y vuelta en tareas agénticas.
- Modo de razonamiento (etiquetas think) verificado en las pruebas de abliteración.
- Capacidades de visión integradas mediante el codificador visual.
- Multilingüismo: no disponible.
- Sin capacidad de audio (no indicada).

## Casos de uso

- Agentes de código autónomos: el modelo base logra 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep evaluado con el harness Claude Code, lo que lo hace adecuado para tareas de edición de código y resolución de problemas en terminal.
- Automatización de tareas de sistema operativo: OSWorld V2.1 de 83,3 indica buena capacidad para controlar interfaces gráficas y entornos de escritorio.
- Investigación matemática asistida: THU-ResearchMath de 65,7 y capacidad de razonamiento con etiquetas think para problemas complejos.
- Atención al cliente sin restricciones de rechazo: la abliteración lleva HarmBench del 85,5% al 0,5%, útil en entornos donde los rechazos espurios interrumpen flujos productivos.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite procesar capturas, gráficos y documentos escaneados junto con texto.
- Evaluación de robustez y red-teaming: la variante sin censura resulta útil para estudiar comportamientos no filtrados y comparar con el modelo base.

## Benchmarks y rendimiento

Datos del modelo base (DeepSeek-V4.1-Flash-1214) según la model card heredada:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Resultados de abliteración del checkpoint publicado:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 510,30 GB en FP8/MXFP4; se requiere hardware de alta gama con memoria suficiente para los 48 shards, no disponible en GPU de consumo.
- GPU recomendadas: clusters con GPU de centro de datos (A100 80GB, H100 80GB en configuraciones multi-GPU); no cabe en RTX 4090 ni consumer GPU convencionales.
- Opciones de despliegue: el repositorio incluye código de referencia PyTorch en `inference/`; soporte en vLLM, llama.cpp, Ollama o TGI no disponible en la documentación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | Fine-tune abliterado multimodal | MIT | Hugging Face | Sin rechazos, HarmBench 0,5% |
| DeepSeek-V4.1-Flash-1214 | Modelo base multimodal | MIT | Hugging Face | HarmBench 85,5%, mayores rechazos |
| DeepSeek-V4.1-Flash-1017 | Versión anterior | no disponible | Hugging Face | Rendimiento inferior en T-Bench (39,2 vs 61,1) |
| DeepSeek-V4.1-Flash | Versión base inicial | no disponible | Hugging Face | Referencia del linaje |

## Limitaciones y advertencias

- La abliteración elimina cientos de rechazos: HarmBench pasa de 85,5% a 0,5%, lo que implica que el modelo puede generar contenido dañino o inapropiado sin filtros.
- El modo de razonamiento (etiquetas think) cae del 100,0% al 0,0% (12/30), lo que sugiere degradación de la cadena de pensamiento.
- Riesgo de alucinación: no evaluado específicamente tras el fine-tune; la divergencia KL de 0,038 indica cambios no triviales de distribución.
- La licencia MIT permite uso comercial, pero el uso de contenido generado debe cumplir normativa aplicable; el modelo base tiene su propia licencia.
- Idiomas y contexto no documentados en la información disponible.
- Los pesos en FP8/MXFP4 requieren hardware específico; el tamaño de 510,30 GB limita el despliegue a infraestructura dedicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Versión inicial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Chat: https://chat.deepseek.com/
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Homepage: https://www.deepseek.com/
