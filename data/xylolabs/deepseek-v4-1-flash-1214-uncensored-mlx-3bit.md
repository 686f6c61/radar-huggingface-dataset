# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es un checkpoint cuantizado a 3 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, publicado por Xylolabs. Se trata de una variante "abliterated" (sin mecanismos de rechazo) pensada para ejecutarse en Apple Silicon mediante la libreria oMLX, con un peso total en disco de 381,07 GB. El modelo base, desarrollado por DeepSeek AI, es un modelo multimodal de tipo image-text-to-text orientado a tareas de razonamiento, agentes y codigo.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo original: cuantizacion agresiva a 3 bits (por debajo de 4,5 bits por peso) para reducir requisitos de memoria, eliminacion selectiva de direcciones de rechazo mediante ortogonalizacion direccional en las capas L8 a L39, y un layout especifico de oMLX con soporte de capas MTP. El resultado es un modelo de 112.073.615.154 parametros totales que conserva una fidelidad alta respecto a su version sin cuantizar (KL medio de 0,093342) pero con tasas de rechazo practicamente nulas (0,5 % en HarmBench).

Es importante senalar que este checkpoint no es compatible con mlx-lm estandar ni con mlx-vlm, y requiere oMLX 0.8.6rc2 o superior. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados (MoE), capas MTP y tablas Engram; layout omlx_deepseek_v41 v1 |
| Parametros totales | 112.073.615.154 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afines en expertos enrutados; 4 bits afines en tablas Engram; proyecciones densas, capas MTP y codificador de vision en precision original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 381,1 GB; 240,16 GiB sin Engram) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolucion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura combina un transformer con mezcla de expertos (MoE) enrutados, capas de prediccion multi-token (MTP) y tablas Engram, ademas de un codificador de vision que habilita la entrada de imagenes. El checkpoint de Xylolabs aplica cuantizacion afin de 3 bits a los expertos enrutados y de 4 bits a las tablas Engram, manteniendo en precision original las proyecciones densas, las capas MTP y el codificador de vision.

La transformacion de abliteracion consiste en una ortogonalizacion direccional aplicada en las capas L8 a L39 con rango 10, afectando a 12.352 tensores en la salida de atencion, la proyeccion descendente del experto compartido y las proyecciones descendentes de los expertos enrutados. Los embeddings, el codificador de vision, las capas MTP y las tablas Engram no se modifican. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento de varios pasos con modo "think" (etiquetas think), segun los datos de evaluacion del checkpoint.
- Capacidades de agente y resolucion de tareas de terminal y ciencia (evaluadas en Terminal-Bench 4.1 y Terminal-Bench Science 0.1).
- Tareas de ingenieria de software y barrido de repositorios (SWE-sweep).
- Interaccion con entornos de escritorio (OSWorld V2.1).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidad especial: checkpoint abliterated con tasas de rechazo reducidas (HarmBench 0,5 %, Think 0,0 %).

## Casos de uso

- Agentes de terminal automatizados: el modelo obtiene 61,1 en Terminal-Bench 4.1, por lo que es adecuado para tareas de linea de comandos multi-paso en entornos controlados donde se requiera ejecucion autonoma de comandos.
- Automatizacion de tareas cientificas: con 46,5 en Terminal-Bench Science 0.1, puede emplearse en pipelines de analisis y experimentacion reproducible donde el modelo interprete instrucciones y ejecute scripts.
- Ingenieria de software asistida: el resultado de 13,1 en SWE-sweep indica utilidad en tareas de modificacion de repositorios y resolucion de incidencias, integrable en flujos de revision de codigo.
- Control de entornos de escritorio: con 83,3 en OSWorld V2.1, es candidato para automatizacion de interfaz grafica y pruebas end-to-end en maquinas virtuales.
- Analisis de imagenes y documentos: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados en flujos de back-office.
- Investigacion sobre alineacion y seguridad: la variante abliterated, con HarmBench al 0,5 %, es util como objeto de estudio para medir el efecto de la ortogonalizacion direccional sobre la fidelidad (KL medio 0,093342) y la utilidad.
- Despliegue en Apple Silicon con memoria limitada: al ocupar 381,07 GB (240,16 GiB sin Engram), permite ejecutar un modelo de 112.000 millones de parametros en equipos Mac de gama alta donde no cabria la version sin cuantizar.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas, segun la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |

Metricas de abliteracion del checkpoint:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

Metricas de fidelidad de la cuantizacion MLX 3-bit frente a la version sin cuantizar:

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers |
|---|---:|---:|---|---|---|---|
| MLX 3-bit | 381,07 GB | 0,093342 | 0,127392 / 89,59 % | 0,057734 / 90,40 % | 0,094901 / 87,52 % | off 33/33, think 7/7 |

Tasas de rechazo del checkpoint cuantizado: HarmBench 0/200 (0,0 %), Think 0,0 % (13/30 cerrados).

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 381,07 GB en disco; sin tablas Engram, 240,16 GiB. La memoria unificada necesaria en Apple Silicon debe cubrir el peso del modelo mas el overhead de contexto y el codificador de vision.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M). No es ejecutable en GPUs NVIDIA con el runtime indicado.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; requiere equipos Apple Silicon con memoria unificada de al menos 256 GB para la variante sin Engram y alrededor de 384 GB para la version completa.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (con soporte deepseek_v41 y MTP habilitado). No es compatible con mlx-lm estandar (sin capas Engram) ni con mlx-vlm (layout de hiperconexion distinto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit | 112.073.615.154 | no disponible | MIT | Hugging Face (Xylolabs) | Cuantizado 3 bits, abliterated, solo Apple Silicon via oMLX |
| DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) | Modelo base sin cuantizar ni abliterar |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) | Version anterior; peor en Terminal-Bench 4.1 (39,2) y SWE-sweep (4,9) |
| Minimax M4 | no disponible | no disponible | no disponible | no disponible | Resultados de referencia en la model card (Terminal-Bench 4.1: 56,6) |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | Resultados de referencia (Terminal-Bench 4.1: 68,2) |

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo (HarmBench 0,5 %), lo que implica que el modelo puede generar contenido danino o inapropiado; no es apto para despliegues de cara al publico sin filtros adicionales.
- La cuantizacion a 3 bits introduce divergencia respecto al modelo sin cuantizar (Mean KL 0,093342; Top-1 de 87,52 % en texto held-out), con degradacion perceptible en tareas sensibles a la precision.
- Requiere un runtime especifico (oMLX 0.8.6rc2 o superior) y no funciona con mlx-lm ni mlx-vlm; esto limita la portabilidad y el soporte comunitario.
- El requisito de memoria (381,07 GB, o 240,16 GiB sin Engram) restringe el despliegue a equipos Apple Silicon de gama muy alta.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto, parametros activos ni datos de entrenamiento, lo que dificulta evaluar el comportamiento multilingue y el coste por token.
- La licencia MIT se declara sobre el checkpoint modificado; conviene revisar el archivo NOTICE y la licencia del modelo base antes de uso comercial.
- No hay datos de latencia ni throughput publicados para estimar costes de produccion.
- El modelo base declara rendimiento inferior a modelos propietarios lideres en varios benchmarks (por ejemplo, Terminal-Bench Science 0.1: 46,5 frente a 67,1 de GPT 6.2 Sol).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-3bit/
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
