# Xylolabs/clef-2-GGUF

## Resumen

Clef-2 GGUF es la version cuantizada en formato GGUF de Clef-2, un modelo multimodal de decision desarrollado por Cloudflare y cuantizado por Xylolabs. A diferencia de un LLM generativo convencional, Clef-2 no produce texto libre: recibe un estado (texto, JSON, imagenes o video) junto con un esquema de preguntas tipadas y devuelve, en un unico forward pass, probabilidades sobre las opciones permitidas para cada pregunta. El backbone es Qwen/Qwen4-35B-A3B en BF16 (incluido su codificador de vision), sobre el que se anade una cabeza transformer conjunta que lee los estados ocultos finales y puntua todas las preguntas de forma simultanea.

La relevancia practica de esta release es que traslada un modelo de decision de 55.518.065.792 parametros a llama.cpp mediante cuantizaciones de 8 a 4 bits, con tamanos de repositorio de entre 31,46 GB (IQ4_XS) y 59,08 GB (Q8_0). El autor publica metricas de divergencia KL frente al modelo original en tareas de texto y de decision, lo que permite evaluar el coste de la cuantizacion antes de desplegar. La model card advierte de que los proyectores de vision y la cabeza de decision original en BF16 son ficheros separados y de que la suite de evaluacion de decision (75 registros en ingles, chino y coreano) no mide calidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen/Qwen4-35B-A3B (BF16, con codificador de vision) mas cabeza transformer conjunta de esquema |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (generadas con imatrix) |
| Idiomas soportados | no disponible en metadatos; la suite de evaluacion cubre ingles, chino y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (backbone); la cabeza de decision original y los proyectores de vision se distribuyen como ficheros separados en BF16 |

## Arquitectura y entrenamiento

Clef-2 se construye sobre el backbone Qwen/Qwen4-35B-A3B en BF16, que aporta tanto el modelo de lenguaje como el codificador de vision. Sobre ese backbone se anade una cabeza transformer conjunta ("joint schema head") que lee los estados ocultos finales de todos los tokens y los embeddings de salida del backbone, y puntua de forma conjunta las opciones de todas las preguntas del esquema. La salida es un logit por opcion permitida; aplicando softmax por pregunta se obtienen las probabilidades. No hay generacion de texto libre ni parseo de salida.

La release GGUF de Xylolabs mantiene el backbone en llama.cpp y separa los proyectores de vision y la cabeza de decision original en BF16 como ficheros independientes. Las cuantizaciones se han generado con imatrix y se acompanan de una tabla de divergencia KL frente al modelo de referencia en cuatro conjuntos (Wiki, Chat, Held y Decision), ademas de metricas de coincidencia de opcion top, brecha media de probabilidad y aciertos en la suite de decision. La model card indica que se debe usar el tokenizer original fijado y el runtime de esquema en Python incluido. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decision estructurada multimodal: recibe un estado (texto, JSON, imagenes o video) y un esquema de preguntas tipadas, y devuelve probabilidades por opcion en un solo forward pass.
- Tipos de pregunta soportados: `choice` (seleccion de opcion con confianza y probabilidades por opcion), `score` (puntuacion esperada, confianza, leyenda y probabilidades por nivel) y `noul` (probabilidad de verdadero).
- Procesamiento conjunto de varias preguntas en un mismo registro, con puntuacion conjunta mediante la cabeza de esquema.
- Entrada multimodal: imagenes (PIL) y video (array de frames) mediante el processor de Qwen4; los registros solo texto y visuales pueden compartir batch.
- Interfaz Jev/SystemOne: `systemone` acepta un cuerpo `POST /v1/systemone` y devuelve `model`, `answers` indexado por ID de pregunta y `usage`.
- Sin generacion de texto libre ni tool calling generico: el modelo no es un asistente conversacional, sino un clasificador/puntuador condicionado por esquema.
- Capacidades multilingues: la suite de evaluacion cubre ingles, chino y coreano; no hay lista oficial de idiomas soportados en los metadatos.

## Casos de uso

- Enrutamiento de tickets de soporte: se envia el texto del mensaje como `state` y un esquema con preguntas `choice` (departamento: billing, technical), `score` (urgencia) y `noul` (si hay caida de servicio). El modelo devuelve probabilidades por opcion en un unico paso, lo que permite aplicar umbrales de confianza y escalar a revision humana los casos ambiguos.
- Validacion de facturas y documentos: con el JSON de la factura como `state` y preguntas como "esta pagada", "supera 1000 USD" o "cual es el estado", se obtienen decisiones tipadas sin necesidad de parsear texto generado, lo que reduce errores de formato en pipelines de cuentas a pagar.
- Triaje de imagenes en inspeccion: usando el codificador de vision, se pueden clasificar capturas o frames con preguntas `choice` sobre defectos o categorias y `score` sobre severidad, compartiendo batch con registros solo texto.
- Moderacion y clasificacion de contenido: preguntas `noul` y `score` sobre politicas permiten obtener probabilidades calibradas por criterio y combinar varios criterios en un mismo forward pass.
- Analisis de video para monitorizacion: los frames se pasan en `videos` y el esquema pregunta por eventos concretos; al no requerir generacion de texto, el coste por decision es acotado y predecible.
- Integracion como endpoint tipo SystemOne: el runtime `systemone` expone la semantica de preguntas tipadas detras de una API HTTP, lo que facilita sustituir heuristicas o clasificadores ligeros por un unico modelo multimodal en servicios internos.
- Evaluacion de calidad de cuantizacion en produccion: las metricas KL publicadas por cuantizacion permiten elegir entre Q8_0 (59,08 GB) y Q4_K_M (32,90 GB) segun la precision exigida por la tarea de decision.

## Benchmarks y rendimiento

La model card publica metricas de divergencia KL frente al modelo de referencia y resultados en la suite de decision (75 registros en ingles, chino y coreano; 81 decisiones evaluadas):

| Cuantizacion | GB | Wiki KL | Chat KL | Held KL | Mean KL | Decision KL | Same top option | Mean prob gap | Correct decisions |
|---|---|---|---|---|---|---|---|---|---|
| Xylolabs Q8_0 | 59.078 | 0.043894 | 0.064434 | 0.044541 | 0.050956 | 0.004893 | 98.77% | 0.006080 | 79/81 |
| Xylolabs Q6_K | 50.821 | 0.056144 | 0.082000 | 0.057095 | 0.065080 | 0.006265 | 97.53% | 0.006328 | 79/81 |
| Xylolabs Q5_K_M | 40.152 | 0.066887 | 0.086345 | 0.068001 | 0.073744 | 0.007662 | 97.53% | 0.007047 | 78/81 |
| Xylolabs Q4_K_M | 32.898 | 0.085686 | 0.091158 | 0.088593 | 0.088479 | 0.015594 | 95.06% | 0.008053 | 77/81 |
| Xylolabs IQ4_XS | 31.462 | 0.097960 | 0.109181 | 0.100478 | 0.102540 | 0.015826 | 96.30% | 0.007219 | 77/81 |

La model card indica que las condiciones de medida y la comparativa de tamanos estan en BENCHMARKS.md, y advierte de que estas puntuaciones de replay no constituyen una medicion de calidad multimodal. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 31,5 GB (IQ4_XS) y 59,1 GB (Q8_0) solo para los pesos del backbone en GGUF, mas el espacio de la cabeza de decision en BF16 y los proyectores de vision, que se distribuyen como ficheros separados.
- GPU recomendadas: para Q8_0 y Q6_K se necesita una GPU de 80 GB (A100 80GB, H100) o reparto entre varias; Q5_K_M (40,15 GB) y Q4_K_M (32,90 GB) encajan en A100 80GB con margen amplio y en configuraciones de 48 GB.
- GPU de consumo: las cuantizaciones de 4 bits (31,46-32,90 GB) no caben en GPUs de consumo de 24 GB (RTX 4090) sin offload a CPU o reparto multi-GPU; el modelo no esta pensado para una unica GPU de consumo.
- Opciones de despliegue: llama.cpp para el backbone GGUF, con el runtime de esquema en Python incluido (`joint_schema_model.py`) para codificacion de registros, batching y la interfaz `systemone`. La model card indica que el soporte de SGLang esta "coming soon". No se mencionan Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 GGUF (Xylolabs) | 55.518.065.792 | no disponible | Decision multimodal con esquema tipado, cuantizado en GGUF | Apache-2.0 | Hugging Face (Xylolabs/clef-2-GGUF) |
| Clef-2 (Cloudflare) | no disponible en la informacion | no disponible | Decision multimodal con esquema tipado, BF16 | Apache-2.0 | Hugging Face (Cloudflare/clef-2) |
| Clef (Cloudflare) | no disponible en la informacion | no disponible | Version anterior del modelo de decision, mismas interfaces Python y Jev/SystemOne | no disponible | Hugging Face (Cloudflare/clef) |
| Qwen/Qwen4-35B-A3B | no disponible en la informacion | no disponible | Backbone multimodal generativo sobre el que se construye Clef-2 | no disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |

La comparativa con alternativas de la misma categoria (modelos de decision multimodal con salida estructurada) no esta disponible en la informacion proporcionada; las unicas referencias directas son la version BF16 de Cloudflare y la generacion anterior Clef.

## Limitaciones y advertencias

- El modelo no genera texto libre ni realiza tool calling generico; cualquier caso de uso que requiera respuestas abiertas o razonamiento en lenguaje natural queda fuera de su diseno.
- Las metricas publicadas de la release GGUF corresponden a una suite de decision de 75 registros en ingles, chino y coreano; la propia model card advierte de que no son una medicion de calidad multimodal.
- La cabeza de decision original en BF16 y los proyectores de vision son ficheros separados: hay que usar el tokenizer original fijado y el runtime de esquema en Python incluido, y no una carga estandar de GGUF en llama.cpp sin esa capa.
- El soporte de SGLang esta anunciado como "coming soon"; no hay confirmacion de soporte en vLLM, TGI u Ollama.
- El tamano de pesos (31,46-59,08 GB solo en el backbone) impide el despliegue en una unica GPU de consumo de 24 GB.
- Los sesgos conocidos, el riesgo de alucinacion en el sentido habitual y las limitaciones de contexto o idioma no estan documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Cloudflare/clef-2 y del backbone Qwen/Qwen4-35B-A3B, cuyos terminos no se detallan en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Revision concreta de pesos referenciada: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Modelo Clef (generacion anterior): https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio Xylolabs/clef-2-GGUF (no se proporciona URL directa en la informacion disponible)
