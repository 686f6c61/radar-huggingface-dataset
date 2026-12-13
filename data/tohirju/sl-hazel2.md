# Tohirju/sl-hazel2

## Resumen

Tohirju/sl-hazel2 es un modelo de lenguaje publicado en Hugging Face por el usuario Tohirju, con un total de 8.953.803.264 parametros (aproximadamente 8,95 mil millones) segun los pesos en formato safetensors. La etiqueta de arquitectura `qwen3_5_text` sugiere que se trata de un modelo derivado o ajustado a partir de la familia Qwen, concretamente de una variante textual de Qwen 3.5, aunque no se dispone de documentacion oficial que lo confirme. El repositorio ocupa 17,9 GB, un tamano coherente con pesos en precision bf16/fp16 para ese numero de parametros.

El modelo esta alojado con acceso restringido (gated), lo que obliga a aceptar condiciones adicionales en Hugging Face antes de poder descargarlo. No se ha publicado informacion sobre el pipeline de inferencia, los idiomas soportados, la longitud de contexto ni los datos de entrenamiento. Tampoco consta ninguna descarga ni interaccion en el momento de redactar esta ficha, por lo que se trata de una publicacion practicamente sin validacion por parte de la comunidad.

Por su tamano, el modelo se situa en la categoria de 8-9B parametros, un rango que permite despliegue en GPUs de consumo con cuantizacion agresiva y en GPUs profesionales con cuantizaciones de 8 o 16 bits. La licencia es de tipo "other", lo que implica condiciones no estandar que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (etiqueta del repositorio; sin confirmacion documental) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,9 GB |
| Pipeline declarado | no disponible |
| Acceso | gated (restringido) |

## Arquitectura y entrenamiento

La unica informacion estructural disponible es la etiqueta `qwen3_5_text` y el recuento de parametros en safetensors. Esto apunta a un transformer decoder-only de la familia Qwen 3.5 en su variante exclusivamente textual, con aproximadamente 8,95B de parametros. No se dispone de datos sobre el numero de capas, dimensiones ocultas, configuracion de atencion, uso de atencion lineal o hibrida, ni sobre la presencia de mezcla de expertos.

Tampoco hay informacion publicada sobre el volumen de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF, DPO o ajuste supervisado, ni sobre innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido. Cualquier afirmacion al respecto seria especulativa y no se incluye en esta ficha.

## Capacidades

- Generacion de texto: capacidad esperable por la arquitectura declarada, aunque no verificada con documentacion oficial.
- Razonamiento y matematicas: no disponible; no hay model card que detalle el comportamiento en tareas de razonamiento.
- Generacion de codigo: no disponible; no se documenta soporte ni rendimiento en lenguajes de programacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion comparativa de modelos de ~9B: el modelo puede emplearse como punto adicional en pruebas internas de calidad frente a otros modelos de tamano similar, siempre que se acepten las condiciones de acceso y se valide su comportamiento con un conjunto de evaluacion propio.
- Prototipado de asistentes conversacionales: con 8,95B de parametros es viable ejecutarlo en una GPU unica para experimentar con dialogos multi-turno, aunque la ausencia de datos sobre contexto maximo obliga a medir empiricamente el limite practico.
- Fine-tuning especifico de dominio: al publicarse pesos safetensors completos, puede servir como base para ajuste supervisado en tareas verticales (clasificacion, extraccion, resumen) una vez revisada la licencia "other".
- Investigacion sobre modelos derivados de Qwen: util para estudiar diferencias de comportamiento entre checkpoints de la misma familia, comparando salidas con el modelo base original.
- Despliegue en entornos con GPU de consumo: con cuantizacion a 4 bits el modelo deberia caber en GPUs de 8-12 GB de VRAM, lo que permite probarlo en estaciones de trabajo modestas.
- Generacion de texto offline en local: mediante conversion a GGUF y ejecucion con llama.cpp u Ollama, para escenarios con requisitos de privacidad y sin conexion.
- Base para pipelines de evaluacion automatizada: integrable en arneses de benchmarks propios para medir latencia, throughput y calidad antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 18 GB solo para pesos, mas overhead de activaciones y cache KV; requiere GPU de 24 GB o superior (RTX 3090, RTX 4090, A10G, L4 con margen limitado).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos, viable en RTX 4070 Ti, RTX 4080 o GPUs de 16 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 5-6 GB de pesos, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y GPUs de 8 GB con contexto reducido.
- GPUs profesionales: A100 40/80 GB y H100 permiten inferencia en fp16 con contexto largo y mayor batch.
- Opciones de despliegue: vLLM y TGI para safetensors en fp16; llama.cpp y Ollama tras conversion a GGUF; no se dispone de ficheros GGUF publicados en el repositorio.
- Latencia y throughput: no disponibles; no hay mediciones publicadas ni datos de configuracion que permitan estimarlas con rigor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tohirju/sl-hazel2 | 8,95B | no disponible | other (gated) | Hugging Face, acceso restringido |
| Qwen 2.5 7B Instruct | 7,6B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 (segun version) | Hugging Face, acceso abierto |
| Llama 3.1 8B Instruct | 8,0B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, acceso abierto con aceptacion |
| Mistral 7B Instruct v0.3 | 7,2B | 32.000 tokens | Apache 2.0 | Hugging Face, acceso abierto |

La comparacion se limita a parametros y condiciones de licencia, ya que no existen datos publicados de rendimiento para sl-hazel2. Frente a las alternativas citadas, la principal desventaja es la falta de documentacion y de validacion comunitaria; la principal ventaja potencial seria su condicion de derivado de Qwen 3.5, cuya arquitectura base no esta confirmada en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni comportamiento esperado.
- Riesgo elevado de alucinacion no caracterizada: sin evaluaciones publicadas no es posible acotar la tasa de errores facticos.
- Licencia "other": las condiciones concretas no se detallan en la informacion disponible; es imprescindible revisarlas antes de cualquier uso comercial o redistribucion.
- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la integracion en pipelines automatizados.
- Cero descargas y cero interacciones: no existe evidencia de uso real ni de validacion por terceros.
- Contexto e idiomas desconocidos: no se puede garantizar el comportamiento en conversaciones largas ni en castellano.
- Sin ficheros GGUF ni cuantizaciones publicadas: el despliegue en hardware de consumo exige conversion manual y validacion propia.
- Fecha de actualizacion del repositorio (2026-10-20) sin changelog: se desconoce que cambios se introdujeron respecto a versiones anteriores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-hazel2
- Perfil del autor: https://huggingface.co/Tohirju
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados a este modelo en la informacion disponible.
