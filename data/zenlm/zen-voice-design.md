# zenlm/zen-voice-design

## Resumen

Zen Voice Design (repositorio `zenlm/zen-voice-design`, slug mantenido por compatibilidad de enlaces) es un modelo de texto a voz (TTS) de pesos abiertos y controlable mediante diseno de voz en lenguaje natural. Forma parte de la suite de especialistas independientes de Zen LM, desarrollada conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (entidad sin animo de lucro 501(c)(3)).

El modelo esta clasificado en el Hub con el pipeline `text-to-speech`, se sirve con la libreria `transformers` y emplea la arquitectura `qwen3_tts` segun los metadatos del repositorio. Cuenta con 1.916.676.352 parametros de pesos completos (aproximadamente 1,9 mil millones) y un repositorio de 4,5 GB en formato safetensors. Su rasgo diferenciador es el "voice design" controlable en lenguaje natural, con una tasa de cuadros de audio de 12 Hz indicada en las etiquetas del autor.

Es relevante ahora porque amplia el ecosistema de TTS abierto bajo licencia Apache-2.0 con un modelo de casi 2B parametros que permite describir la voz deseada con texto en lugar de depender de un catalogo cerrado de voces preentrenadas. El modelo esta orientado a los idiomas ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_tts` (segun metadatos del Hub); detalles internos no disponibles |
| Parametros totales | 1.916.676.352 (aprox. 1,9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Segun las etiquetas y metadatos del repositorio, el modelo utiliza la arquitectura `qwen3_tts`, una familia de modelos de sintesis de voz basada en transformers. La model card indica una tasa de 12 Hz, que corresponde a la frecuencia de cuadros de audio (tokens de audio por segundo) empleada por el decodificador de voz. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones, mecanismo de atencion ni sobre el codec de audio concreto.

Tampoco se documentan en la model card el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla de la capacidad de diseno de voz controlable en lenguaje natural. Cualquier dato adicional sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Sintesis de texto a voz (TTS) en ingles y chino.
- Diseno de voz controlable: el usuario puede describir con lenguaje natural las caracteristicas de la voz deseada en lugar de seleccionar solo entre voces predefinidas.
- Generacion de audio a 12 Hz de tasa de cuadros (segun etiquetas del autor).
- Integracion con el ecosistema `transformers` para carga y ejecucion.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible (el modelo es de sintesis de voz, no de texto).
- Capacidades de vision o audio de entrada: no disponible.
- Modo thinking o capacidades especiales adicionales: no disponible.

## Casos de uso

- **Locucion automatizada para contenido en ingles y chino:** generar narraciones para videos, podcasts o cursos describiendo el tono, la edad percibida y el estilo de la voz mediante prompts en lenguaje natural, sin grabar locutores.
- **Audiolibros y lectura de documentos:** convertir articulos o libros en audio con voces personalizadas por personaje o seccion, aprovechando el control de voz por descripcion textual.
- **Asistentes de voz integrados en aplicaciones:** dotar a una aplicacion de una voz propia y coherente con la marca, definida mediante una descripcion en lugar de un catalogo cerrado de voces.
- **Prototipado rapido de interfaces conversacionales:** generar voces de prueba en fase de diseno de producto para evaluar distintos registros (formal, cercano, juvenil) sin contratar locuciones.
- **Accesibilidad:** convertir texto en voz para usuarios con discapacidad visual o para la lectura de contenidos en pantalla, con voces adaptadas al publico objetivo.
- **Doblaje y localizacion de contenidos breves:** producir pistas de voz en ingles o chino para anuncios, tutoriales o demos, ajustando la voz por descripcion segun el publico.
- **Contenido educativo e idiomas:** generar ejemplos de pronunciacion o dialogos guiados con voces diferenciadas por rol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,9B parametros en safetensors y un repositorio de 4,5 GB, la inferencia en precision completa (fp32) requeriria aproximadamente 8 GB solo para pesos, y en fp16/bf16 alrededor de 4 GB de pesos, mas la memoria del codec y del decodificador de audio (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no indicadas por el autor. Por tamano, GPUs con 8-16 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) serian candidatas razonables; no se dispone de confirmacion oficial.
- Compatibilidad con GPU de consumo: probablemente si en GPUs de 8 GB o mas, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria `transformers` (segun metadatos); el Hub indica `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen Voice Design | aprox. 1,9B | No disponible | Apache-2.0 | Hugging Face (`zenlm/zen-voice-design`) |
| Zen TTS 1.7B | 1,7B (segun nombre) | No disponible | No disponible | Hugging Face (`zenlm/zen-tts-1.7b`) |
| Zen TTS 0.6B | 0,6B (segun nombre) | No disponible | No disponible | Hugging Face (`zenlm/zen-tts-0.6b`) |
| Zen Custom Voice | No disponible | No disponible | No disponible | Hugging Face (`zenlm/zen-custom-voice`) |

Los tres modelos alternativos pertenecen a la misma coleccion de TTS de Zen LM y se citan en la model card como relacionados. No se dispone de datos de rendimiento ni de especificaciones detalladas de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se documenta soporte para ingles y chino; el rendimiento en otros idiomas no esta garantizado ni medido.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion en la sintesis; en TTS el riesgo principal es la generacion de audio defectuoso o ininteligible, no verificable sin pruebas.
- No se detallan requisitos de memoria, latencia ni rendimiento en produccion.
- Aunque la licencia es Apache-2.0 y permite uso comercial, deben revisarse los archivos `LICENSE` y `NOTICE` del repositorio por si contienen condiciones adicionales.
- El modelo tiene pocas descargas (33) y ningun "like" en el momento de la consulta, lo que sugiere un ecosistema y validacion aun incipientes.
- La replicacion del slug (`zen-voice-design` mantenido por compatibilidad de enlaces) indica posibles cambios de nombre; conviene verificar el identificador actual antes de integrarlo en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-voice-design
- Zen LM: https://zenlm.io
- Documentacion de Zen LM: https://docs.zenlm.io
- Blog de Zen LM: https://blog.zenlm.io
- Papers de Zen LM: https://papers.zenlm.io
- Coleccion TTS de Zen LM: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Custom Voice: https://huggingface.co/zenlm/zen-custom-voice
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
