# ninhnv/chon-1.0-e4b

## Resumen

Chon-1.0-E4B es un adaptador LoRA de tipo "typed-decision" construido sobre el modelo base google/gemma-4-E4B-it (Gemma 4 E4B, aproximadamente 4.000 millones de parametros efectivos). Lo desarrolla el autor independiente ninhnv y su proposito no es la generacion libre de texto, sino la toma de decisiones estructuradas: dado un estado (texto, JSON o una conversacion) y una pregunta con un conjunto cerrado de opciones, el modelo devuelve una probabilidad calibrada para cada opcion. Soporta tres tipos de pregunta: eleccion entre 2 y 256 opciones etiquetadas, si/no (P(yes)) y puntuacion sobre niveles ordenados.

El modelo se sirve mediante el formato de cable TypeSafe `/v1/systemone` que utiliza JevBench, con codigo de servicio, guia completa e imagen Docker publicados en el repositorio github.com/xoai/chon bajo licencia MIT. El adaptador pesa aproximadamente 558 MB y se carga junto al modelo base sin modificarlo.

Es relevante porque aborda un nicho poco cubierto: la clasificacion calibrada y la decision con opciones cerradas en entornos de produccion, donde se necesita una probabilidad interpretable en lugar de texto generado. Su licencia Apache-2.0 y su capacidad de ejecutarse en una sola GPU (o incluso en CPU con `--no-think`) lo hacen accesible para despliegues modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parametros totales | no disponible (modelo base de aproximadamente 4B efectivos; adaptador de aproximadamente 558 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | estado de hasta 6.000 tokens (los estados mas largos se truncan conservando el inicio); prompt de hasta 8.192 tokens |
| Tipos de cuantizacion | no disponible (el modelo base se sirve en FP8 cuando se usa la ruta vLLM) |
| Idiomas soportados | ingles; vietnamita tambien soportado |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre google/gemma-4-E4B-it, que se carga sin modificar junto al adaptador. La innovacion principal no reside en la arquitectura del transformer subyacente, sino en la formulacion de la tarea: el modelo produce distribuciones de probabilidad calibradas sobre conjuntos cerrados de opciones en lugar de texto libre. Para preguntas con mas de 16 opciones, estas se leen en grupos y se realiza una ronda final, lo que permite manejar hasta 256 alternativas.

El proceso de inferencia tiene dos modos. En el modo estandar, para las preguntas en las que el modelo no esta seguro (aproximadamente una cuarta parte de ellas), primero genera hasta 512 tokens de razonamiento con el modelo base en texto plano y despues lee su respuesta; este paso de escritura puede delegarse a un servidor vLLM de Gemma 4 E4B con pesos FP8. En el modo `--no-think`, cada decision se resuelve en un unico pase hacia delante. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion con opciones cerradas: eleccion entre 2 y 256 opciones etiquetadas, con probabilidades calibradas por opcion.
- Decisiones binarias: devuelve P(yes) mediante el tipo de pregunta `noul` (tambien expuesto como probabilidades con claves `true`/`false`).
- Puntuacion sobre niveles ordenados: distribucion de probabilidad sobre escalas de niveles.
- Entrada de estado flexible: acepta texto, JSON o conversaciones como contexto de la decision.
- Razonamiento interno opcional: genera hasta 512 tokens de razonamiento en preguntas inciertas antes de emitir la respuesta (modo con thinking, desactivable con `--no-think`).
- Soporte multilingue limitado: ingles y vietnamita.
- Ocultacion de etiquetas de opcion: con `"option_keys": "hide"` el modelo ve solo las descripciones de las opciones cuando las etiquetas son identificadores numericos.
- Servicio mediante API HTTP en el formato `/v1/systemone` de TypeSafe/JevBench, con informes de `input_tokens` y `output_tokens`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia (por ejemplo, un pedido danado), el modelo devuelve la probabilidad de cada categoria de destino (reembolso, envio, otros), lo que permite automatizar la triage con umbrales de confianza configurables.
- Moderacion de contenido con decisiones calibradas: clasificar publicaciones en categorias cerradas y usar la probabilidad resultante para decidir entre accion automatica y revision humana, aprovechando la calibracion del modelo.
- Encuestas y formularios estructurados: mapear respuestas de texto libre a opciones predefinidas de un cuestionario, con distribucion de probabilidad sobre los niveles de una escala ordenada.
- Extraccion de decisiones en pipelines de datos: procesar estados en JSON y obtener una etiqueta con su probabilidad para cada registro, integrrable en procesos batch o en servicios HTTP.
- Triaje en atencion al cliente: conversaciones multi-turno de hasta 6.000 tokens de estado permiten decidir la siguiente accion (escalar, responder, cerrar) con una probabilidad asociada.
- Clasificacion de documentos en idioma ingles o vietnamita: asignar documentos a un conjunto cerrado de hasta 256 categorias mediante la lectura en grupos y la ronda final.
- Sistemas de decision con umbral de confianza: en cualquier flujo donde se requiera P(yes) o una distribucion sobre opciones para derivar reglas de negocio, el modelo ofrece una salida directamente consumible por codigo.

## Benchmarks y rendimiento

La model card reporta resultados del arnes oficial y de evaluaciones de capacidad, pero no detalla la composicion de cada metrica. Los datos disponibles son:

| Metrica | Version inicial | Revision 23 oct 2026 |
|---|---|---|
| Capacidad en held-out | 77,9 | 77,7 |
| Capacidad publica | 81,8 | 83,3 |
| Arnes oficial, split hard | 78,4% | 76,6% |
| Arnes oficial, split easy | sin cambios | sin cambios |
| Arnes oficial, split original | sin cambios | sin cambios |

En latencia, medido en una H100 de 80 GB: la respuesta p95 paso de 21,4 s a 3,2 s con la ruta vLLM en FP8. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: una GPU con 40 GB o mas para el paso de razonamiento con vLLM; 24 GB sin dicho paso (medido en una H100 de 80 GB).
- GPU recomendadas: H100 de 80 GB para el modo completo con vLLM; GPUs con 24 GB para el modo sin reasoning.
- Apple silicon: Mac con 24 GB o mas, usando `--device mps --no-think`.
- CPU: ejecutable con `--device cpu --no-think`.
- Opciones de despliegue: `chon.serve` (incluye arranque automatico de vLLM cuando hay memoria libre), servidor vLLM externo via `$CHON_VLLM_URL`, imagen Docker `docker/Dockerfile.serve`, y la libreria Python `chon.infer.DecisionModel`.
- Latencia: p95 de 3,2 s en H100 con la ruta vLLM; 21,4 s con generacion clasica de transformers. El arranque de vLLM tarda unos 5 minutos la primera vez (2 minutos con kernels compilados en cache, hasta 20 en discos lentos).
- La mayoria de decisiones son un unico pase hacia delante sin tokens de salida; solo las preguntas inciertas generan tokens adicionales contabilizados en `output_tokens`.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el modelo base google/gemma-4-E4B-it es la alternativa directa para generacion de texto, pero no ofrece la formulacion de decision tipada ni la calibracion de Chon-1.0-E4B. La model card menciona Chon-1.0-E2B como variante mas adecuada para Macs con menos memoria, aunque no se detallan sus especificaciones.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para decisiones con opciones cerradas; no es un modelo de generacion libre de texto.
- Los estados superiores a 6.000 tokens se truncan conservando el inicio, lo que puede eliminar informacion relevante al final del contexto.
- Solo soporta ingles y vietnamita; no hay soporte documentado para castellano.
- El modo con razonamiento requiere hardware considerable (40 GB de VRAM con vLLM); en Mac o CPU debe usarse `--no-think`, con la consiguiente perdida de calidad en preguntas inciertas.
- La calibracion de probabilidades puede degradarse fuera de la distribucion de datos de entrenamiento; no se documentan sesgos conocidos ni tasas de alucinacion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it debe cumplir sus propios terminos, que no se detallan en la informacion disponible.
- El rendimiento en el split hard del arnes oficial empeoro en la revision de octubre de 2026 (78,4% a 76,6%), lo que sugiere cierta sensibilidad a cambios en el pipeline de servicio.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninhnv/chon-1.0-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Codigo de servicio, guia y Docker: https://github.com/xoai/chon
- Paquete Python: `chon[serve]` desde git+https://github.com/xoai/chon@v1.1.1
