# SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-UD-GGUF es una cuantizacion GGUF modificada del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario SC117 sobre los archivos oficiales de Unsloth Dynamic (UD-GGUF). Se trata de una variante "abliterated": 104 de los 731 tensores del modelo (concretamente las proyecciones `attn_output` y `ffn_down` de los bloques `blk.0` a `blk.51`) se han re-codificado en su sitio desde BF16 bit-exacto al tipo GGML por capa oficial, eliminando la direccion de rechazo para reducir los sesgos de censura del modelo base.

El modelo original es un transformer de 27.854.794.240 parametros (etiquetado comercialmente como 30B) con capacidad de vision (pipeline `image-text-to-text`), razonamiento y contexto largo, y soporte de los idiomas ingles y chino. La relevancia de esta publicacion radica en que permite desplegar un modelo de casi 28B parametros con vision en hardware de consumo mediante cuantizacion dinamica por capas, manteniendo el resto de tensores, metadatos, padding y tamanos de archivo byte-exactos respecto a los archivos oficiales de Unsloth.

El modelo se distribuye en 9 niveles UD (mas 2 variantes), con el tier UD-Q4_K_XL ocupando 14.609 GiB, dentro de un repositorio de 163,3 GB. La licencia es Apache 2.0 y acumula 54.580 descargas y 23 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna detallada no disponible |
| Parametros totales | 27.854.794.240 (~27,85B; etiquetado como 30B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (etiqueta `long-context` sin cifra publicada) |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica UD (9 tiers + 2 variantes); recomendado UD-Q4_K_XL (14,609 GiB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con `llama-cpp`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de atencion, capas, dimensiones, cabezas) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Si se conocen los detalles de la modificacion aplicada por SC117: se parte de los archivos oficiales Unsloth Dynamic GGUF, y se re-codifican en el sitio 104 tensores de un total de 731, correspondientes a las proyecciones `attn_output` y `ffn_down` de los bloques 0 a 51, pasando de BF16 bit-exacto al tipo GGML por capa definido oficialmente.

La tecnica de abliteration consiste en proyectar fuera la direccion de rechazo en las matrices de salida de atencion y de las capas feed-forward, lo que reduce la tendencia del modelo a declinar peticiones. Como el resto de los 627 tensores, los metadatos, el padding y los tamanos de archivo permanecen byte-exactos, la modificacion es quirurgica y trazable respecto al modelo base.

## Capacidades

- Generacion de texto conversacional y multiturno.
- Razonamiento (etiqueta `reasoning`; la model card no detalla el formato de las etiquetas think).
- Vision: entrada de imagen y texto (`image-text-to-text`).
- Contexto largo (etiqueta `long-context`, sin cifra publicada).
- Soporte multilingue en ingles y chino.
- Comportamiento "uncensored" / abliterated orientado a red-teaming y evaluacion de seguridad.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`) y con `llama.cpp`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o audio: no disponible.

## Casos de uso

- Despliegue local de un modelo multimodal de ~28B en GPU de consumo: el tier UD-Q4_K_XL ocupa 14,609 GiB, lo que permite ejecutarlo en una unica GPU de 24 GB (RTX 4090, RTX 3090) con margen para el contexto mediante `llama.cpp`.
- Aplicaciones de vision por computador con descripcion de imagenes en produccion interna: el pipeline `image-text-to-text` permite generar captions, responder preguntas sobre imagenes y extraer informacion de documentos escaneados en flujos offline.
- Investigacion en seguridad y red teaming: la naturaleza abliterated del checkpoint permite estudiar el comportamiento de un modelo sin rechazos sistematicos, comparando respuestas frente al modelo base no modificado.
- Evaluacion de cuantizacion: los 9 tiers UD y las 2 variantes permiten medir el impacto de la cuantizacion por capas sobre calidad y rendimiento en una tarea concreta antes de fijar el tier de despliegue.
- Atencion al cliente bilingue ingles/chino en entornos con requisitos de datos que impiden usar APIs en la nube: la licencia Apache 2.0 habilita el uso comercial y el despliegue on-premise.
- Procesamiento de conversaciones multi-turno con contexto extenso: la etiqueta `long-context` indica que el modelo esta pensado para ventanas amplias, adecuado para analisis de hilos largos o documentos extensos (la longitud exacta no esta publicada).
- Prototipado de aplicaciones que combinan imagen y texto en pipelines de `llama.cpp` integrados en aplicaciones de escritorio o servidores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tier recomendado UD-Q4_K_XL ocupa 14,609 GiB de pesos, por lo que se requieren aproximadamente 15-18 GB de VRAM segun la longitud de contexto y el overhead de KV cache. El resto de tiers (9 en total, mas 2 variantes) permite ajustar el consumo al hardware disponible; los tamanos de los demas tiers no se detallan en la informacion proporcionada.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para UD-Q4_K_XL con contexto moderado; GPUs de 32 GB o superiores (A100 40 GB, H100) para contextos largos o tiers de mayor precision.
- Compatibilidad con GPU de consumo: si, con una RTX 4090/3090 para el tier cuantizado recomendado; para tiers de menor tamano no se especifican requisitos, aunque el diseno UD permite escalar en GPUs de menor VRAM.
- Opciones de despliegue: `llama-cpp` (`llama.cpp`) y formatos GGUF compatibles con Ollama y otros runners GGUF; el repo indica `endpoints_compatible`. No se menciona soporte especifico de vLLM o TGI para estas cuantizaciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF | 27,85B | No disponible (long-context) | Imagen + texto | Apache 2.0 | GGUF, specs distribuidas en 9 tiers UD |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (modelo base) | 27,85B | No disponible | Imagen + texto | Apache 2.0 | GGUF oficial (base de este checkpoint) |
| SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt | No disponible | No disponible | No disponible | No disponible | Variante alternativa del mismo autor |

No se han encontrado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El proceso de abliteration degrada intencionadamente los mecanismos de rechazo del modelo: puede generar contenido danino, sesgado o inapropiado, y su uso en produccion con usuarios finales requiere filtros y evaluacion propios.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar la tasa de alucinacion.
- La cuantizacion introduce perdida de precision y la abliteration introduce cambios de comportamiento; no hay evaluacion publicada del impacto combinado en calidad.
- Solo se declaran soporte de ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud exacta de contexto no esta publicada, lo que dificulta planificar el diseno de prompts y el consumo de KV cache.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, la responsabilidad legal por contenido generado por un modelo abliterated recae en el desplegador.
- El repositorio ocupa 163,3 GB por incluir 9 tiers UD y 2 variantes: descargar el tier correcto (por ejemplo, UD-Q4_K_XL) en lugar de clonar el repositorio completo.
- Checkpoint secundario de un modelo base de terceros: la procedencia de los archivos de Unsloth y la reproducibilidad de la modificacion dependen de la documentacion aportada por el autor (TECHNICAL.md y SHA256SUMS.txt).

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Variante alternativa del mismo autor: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-Basalt
- Model card en chino: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
- Documentacion tecnica: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF/blob/main/TECHNICAL.md
- Sumas de verificacion: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF/blob/main/SHA256SUMS.txt
- Sitio del autor: https://sc117.org
