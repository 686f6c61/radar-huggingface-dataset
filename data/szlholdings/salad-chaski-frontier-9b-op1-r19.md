# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r19

## Resumen

salad-chaski-frontier-9b-op1-r19 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador en formato safetensors que debe cargarse junto con el modelo base mediante la libreria `peft` de Hugging Face. El repositorio ocupa aproximadamente 0,1 GB y contiene cuatro ficheros de pesos distribuidos en la carpeta `final/`.

El autor lo describe como un artefacto historico de su programa interno "frontier" (denominado salad-chaski-frontier-9b-op1), ya superado por la ronda posterior r20-shrink25. Forma parte de la linea de trabajo "ouroboros" del estate de SZL Holdings, y su model card indica que fue auditado en la lap105 y verificado operativamente en la lap108 con una generacion ejecutada en CPU. El modelo no registra descargas ni likes en el momento de la consulta, lo que es coherente con un artefacto de uso interno.

La relevancia practica es limitada para terceros: se trata de un adaptador sin datos publicados de evaluacion, sin idiomas declarados y sin documentacion sobre el dataset de ajuste. Su interes es principalmente de trazabilidad y reproducibilidad dentro del ecosistema del autor, o como ejemplo de adaptador LoRA sobre Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer Qwen3.5-9B; arquitectura del adaptador no detallada |
| Parametros totales | no disponible (el adaptador ocupa ~0,1 GB; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite bfloat16 segun el quickstart) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, subcarpeta `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT del tipo LoRA (o variante equivalente) que se aplica sobre el modelo base Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parametros. El repositorio contiene cuatro ficheros de pesos y 29 ficheros en total, con el adaptador alojado en la subcarpeta `final/`. La carga se realiza con `PeftModel.from_pretrained` sobre el modelo base cargado en bfloat16, segun el ejemplo de la model card.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. La model card menciona un "programa frontier con conciencia de abstencion" (abstention-aware frontier program), lo que sugiere que el ajuste pudo orientarse a que el modelo reconozca cuando no sabe algo, pero no se aportan detalles tecnicos ni metricas que lo confirmen. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: el adaptador se usa con la pipeline `text-generation` sobre Qwen3.5-9B.
- Razonamiento: la generacion de ejemplo de la model card muestra una salida con estructura de proceso de razonamiento ("Thinking Process"), lo que indica que el modelo base y el adaptador producen cadenas de pensamiento; no se detalla si el adaptador refuerza este comportamiento.
- Codigo y matematicas: no disponible de forma especifica para el adaptador.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no declaradas; los idiomas figuran como no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponible; solo se observa la estructura de razonamiento en la muestra.

## Casos de uso

- Reproduccion de linaje interno: cargar el adaptador con `peft` sobre Qwen3.5-9B para verificar la trazabilidad de la ronda r19 dentro del programa ouroboros del autor, usando los receipts de SZLHOLDINGS/wave-logs como referencia.
- Experimentacion con adaptadores LoRA sobre Qwen3.5-9B: servir como punto de partida para comparar el efecto de distintas rondas de ajuste (r19 frente a r20-shrink25) sobre el mismo modelo base.
- Evaluacion de comportamiento de abstencion: si el programa "abstention-aware" es el objetivo, usar el adaptador para probar como responde el modelo ante preguntas fuera de dominio, aunque sin metricas publicadas el resultado seria exploratorio.
- Generacion de texto en CPU: el quickstart verificado en CPU permite desplegar el adaptador en entornos sin GPU para pruebas de humo y validacion de carga, no para produccion.
- Docencia y formacion: ilustrar el flujo completo de carga de un adaptador PEFT (modelo base, tokenizer y adaptador en subcarpeta) en un curso de ajuste fino.
- Archivado y auditoria de artefactos: conservar el repositorio como evidencia historica de una ronda superada, util para equipos que gestionan estates de modelos y necesitan reconstruir decisiones pasadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma ~0,1 GB; el modelo base Qwen3.5-9B en bfloat16 requiere aproximadamente 18 GB de VRAM. Con cuantizacion de 8 bits, en torno a 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones para el base, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16 justo o cuantizacion 8 bits; RTX 3090/4080 para cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, con cuantizacion del modelo base en GPUs de 8-24 GB; el adaptador en si es minimo.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado), y previsiblemente vLLM o TGI si se fusiona el adaptador con el base; llama.cpp/Ollama requeririan convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles; la unica referencia es una generacion de prueba en CPU sin metricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r19 | Adaptador sobre 9B | no disponible | apache-2.0 | safetensors (PEFT) | Artefacto historico, sin benchmarks ni descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible en esta ficha | no disponible | safetensors | Modelo completo sobre el que se aplica el adaptador |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | Adaptador sobre 9B | no disponible | no disponible | safetensors (PEFT) | Ronda sucesora declarada como incumbente operativa |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el modelo base Qwen3.5-9B no funciona, y la licencia y condiciones del base aplican en la practica.
- Estado historico y superado: el propio autor lo marca como artefacto reemplazado por la ronda r20-shrink25; no debe usarse como version de referencia.
- Ausencia total de evaluacion: no hay benchmarks, ni datos de entrenamiento, ni idiomas declarados, lo que impide valorar su calidad o sus sesgos.
- Riesgo de alucinacion: no cuantificado; la muestra de generacion con estructura de razonamiento no garantiza correccion factual.
- Idiomas: al no declararse, no se puede confirmar soporte del castellano ni de otras lenguas mas alla de lo que herede el modelo base.
- Uso comercial: la licencia apache-2.0 del adaptador es permisiva, pero la del modelo base debe verificarse por separado antes de un despliegue productivo.
- Cero descargas y cero likes: no hay evidencia de uso externo ni de validacion por la comunidad.
- La model card contiene referencias internas (wave-logs, ouroboros, lap105/lap108) que no son verificables de forma independiente desde el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r19
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de receipts y auditoria citado por el autor: https://huggingface.co/SZLHOLDINGS/wave-logs
- Ronda sucesora citada: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25
