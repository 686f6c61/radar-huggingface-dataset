# swiftbotlabs/done-check-qwen3.5-2b-lora

## Resumen

Done Check es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por swiftbotlabs, que resuelve un problema muy concreto en pipelines de agentes: verificar si el trabajo declarado por un agente esta realmente completado y correcto. El adaptador recibe una TAREA y el RESULTADO producido por un agente de IA, y responde `DONE` o `NOT_DONE: <defecto>`, detectando defectos silenciosos como cifras alteradas, totales incorrectos o elementos inventados que un revisor humano podria pasar por alto.

El modelo se enmarca en el reto Adaption x HackCulture Adaptive Intelligence Challenge y se entreno con las tres herramientas de Adaption: Adaptive Data (reescritura y traduccion de tareas a es/fr/de con verificacion automatica de hechos), AutoScientist (busqueda de la receta LoRA y entrenamiento) y Visualize (analisis de balance de etiquetas y mezcla de defectos antes del entrenamiento). El resultado es un adaptador de 0,2 GB que mejora de forma medible a su modelo base y a un modelo del doble de tamano en la tarea de verificacion.

La relevancia actual del modelo radica en que ataca el fallo mas peligroso de los sistemas agenticos: la confianza infundada. Frente al base Qwen3.5-2B en zero-shot, reduce los resultados erroneos aceptados como `DONE` en un 55% (de 418 a 188 sobre 1.912 filas) y baja las falsas alarmas del 16,98% al 3,14%, manteniendo cero respuestas no parseadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B |
| Parametros totales | 2B (modelo base); adaptador LoRA de 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | en, es, fr, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros, mediante LoRA (Low-Rank Adaptation) gestionado con la libreria PEFT. El adaptador en si ocupa 0,2 GB en el repositorio y se distribuye en formato safetensors. La tarea se formula como clasificacion de texto binaria con etiqueta de defecto: el modelo emite `DONE` o `NOT_DONE` seguido del tipo de defecto detectado.

El entrenamiento se realizo en dos ejecuciones con AutoScientist usando exactamente los mismos hiperparametros, de modo que la unica variable fue el conjunto de datos. La ejecucion 1 uso solo los datos del generador; la ejecucion 2, la publicada, anadio las filas de Adaptive Data. Ese proceso reescribio y tradujo las tareas de entrenamiento a es/fr/de, y un verificador en codigo conservo unicamente las 1.675 reescrituras cuyos hechos sobrevivieron intactos con etiquetas exactas. El conjunto adaptado se publica por separado como swiftbotlabs/done-check-adapted. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura sino en la metodologia de evaluacion: el conjunto de test son 1.912 filas de 10 plantillas de tarea nunca vistas en entrenamiento, y ademas se evalua sobre 1.077 respuestas generadas por agentes LLM reales (allam-2-7b, gpt-oss-20b, qwen3.8-27b), etiquetadas mecanicamente contra la respuesta calculada a partir del texto de la tarea, descartando las respuestas sin respuesta localizable mecanicamente en lugar de adivinarlas.

## Capacidades

- Verificacion de completitud de tareas de agentes: clasifica un par TAREA + RESULTADO como `DONE` o `NOT_DONE` con identificacion del tipo de defecto.
- Deteccion de defectos silenciosos: cifras alteradas, totales incorrectos, conversiones de unidades erroneas, fechas mal calculadas y elementos inventados con precios fabricados.
- Robustez ante salidas reales de agentes: maneja respuestas con razonamiento previo visible, markdown, bloques de codigo y espacios finos de no separacion.
- Capacidades multilingues: entrenado y evaluado con tareas en ingles, espanol, frances y aleman.
- Tareas de lectura y filtrado: filtrado, ordenacion y validacion de salidas JSON, con balanced accuracy de 0,907 en las familias de lectura sobre respuestas reales.
- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base Qwen3.5-2B.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Verificacion en pipelines de agentes autonomos: antes de entregar el resultado de un agente a un humano o a un sistema downstream, Done Check actua como puerta de calidad que detecta cifras alteradas o elementos inventados, reduciendo los defectos aceptados en un 55% frente al base.
- Auditoria de resumenes financieros y de negocio: un agente resume un informe trimestral y escribe "los ingresos subieron un 5%" cuando la fuente dice 3%; el adaptador marca `NOT_DONE: changed_number` antes de que el documento se reenvie.
- Validacion de salidas estructuradas en produccion: en pipelines que generan JSON, listados filtrados u ordenaciones, el modelo alcanza 0,907 de balanced accuracy en las familias de lectura sobre respuestas reales, con solo un 1,9% de falsas alarmas, lo que lo hace apto para bloquear entregas defectuosas sin frenar el flujo.
- Control de calidad en atencion al cliente automatizada: verificar que la respuesta de un agente de soporte contiene los datos correctos de pedido, importe o plazo antes de enviarla al cliente.
- Evaluacion de sistemas RAG: comprobar si la respuesta generada a partir de documentos recuperados se mantiene fiel a los hechos del contexto, detectando numeros o entidades que no aparecen en la fuente.
- Filtrado previo en revision humana: priorizar las salidas marcadas como `NOT_DONE` para revision manual, dado que el modelo deja pasar solo 188 de los resultados erroneos frente a los 418 del base, reduciendo la carga de revision.
- Verificacion multilingue: al estar entrenado en en/es/fr/de, puede aplicarse a agentes que operan en cualquiera de esos idiomas sin adaptacion adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.912 filas de test con 10 plantillas de tarea no vistas en entrenamiento (modelo solo, sin herramientas):

| Metrica | Base Qwen3.5-2B (zero-shot) | Done Check |
|---|---|---|
| Balanced accuracy (IC 95%) | 0,6969 (0,677-0,717) | 0,8862 (0,872-0,900) |
| Recall de defectos | 0,5637 | 0,8038 |
| Resultados erroneos aceptados como DONE | 418 | 188 (-55%) |
| Falsas alarmas (trabajo correcto rechazado) | 16,98% | 3,14% |
| Respuestas no parseadas | 0 | 0 |

Comparacion con Qwen3.5-4B zero-shot, mismo prompt y mismas filas: balanced accuracy 0,7934 (0,775-0,811), 212 resultados erroneos aceptados y 19,18% de trabajo correcto rechazado. Done Check (2B) supera al 4B en +0,093 (IC bootstrap pareado +0,073 a +0,113; McNemar 292 vs 115, p = 7e-19), y mantiene la ventaja en el test reescrito (0,8714 vs 0,7786). En el test pareado sobre las mismas filas, donde ambos modelos discrepan, Done Check acierta 429 veces frente a 67 del base (McNemar exacto p = 1e-65; IC bootstrap del 95% de la ganancia +0,169 a +0,210, 10.000 remuestreos). Una linea base trivial "siempre DONE" obtiene 0,50.

Sobre 1.077 respuestas de agentes LLM reales (693 DONE, 384 NOT_DONE):

| Metrica | Base 2B | Qwen3.5-4B zero-shot | Run 1 | Run 2 (publicada) |
|---|---|---|---|---|
| Seis familias: balanced accuracy (IC 95%) | 0,603 (0,576-0,631) | 0,649 (0,620-0,678) | 0,701 (0,677-0,726) | 0,674 (0,648-0,699) |
| Familias de lectura (540 respuestas) | 0,736 | 0,846 | 0,897 | 0,907 (0,870-0,940) |
| Respuestas erroneas aceptadas (de 113) | 58 | 19 | 22 | 19 |
| Falsas alarmas (de 427 correctas) | 1,4% | 14,1% | 1,2% | 1,9% |

En las familias de lectura, Done Check supera al base (45 vs 8 en discrepancias, McNemar p = 2e-7) y al 4B (61 vs 9, p = 1e-10), capturando 94 de 113 respuestas erroneas con solo un 1,9% de falsas alarmas. En las familias donde decide la aritmetica (csv 0,57, unit 0,58, date 0,58 de balanced accuracy) el modelo solo falla tambien sobre respuestas reales, porque totales, conversiones y fechas erroneas escritas como numero desnudo son indistinguibles de las correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo de 2B, el requisito depende del base; en fp16 el modelo completo ronda los 4 GB de pesos, y el adaptador anade 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM para el base en precision reducida; A100 o H100 solo necesarias para despliegues de alto throughput.
- Cabe en GPU consumer: si, el base de 2B es apto para tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y el adaptador es un fichero de 0,2 GB.
- Opciones de despliegue: al ser un adaptador PEFT, se carga sobre Qwen/Qwen3.5-2B con la libreria transformers y PEFT; el autor demuestra inferencia en CPU gratuita de Kaggle, por lo que es viable en entornos sin GPU. No se documentan integraciones especificas con vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que la evaluacion completa se ejecuta en CPU gratuita de Kaggle, lo que sugiere un coste de inferencia bajo para el volumen de 1.912 filas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Balanced accuracy (test 1.912) | Recall de defectos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Done Check (LoRA sobre Qwen3.5-2B) | 2B | no disponible | 0,8862 | 0,8038 | apache-2.0 | Hugging Face |
| Qwen3.5-2B (base, zero-shot) | 2B | no disponible | 0,6969 | 0,5637 | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B (zero-shot) | 4B | no disponible | 0,7934 | no disponible | no disponible en la informacion | Hugging Face |

Done Check supera tanto a su base como a un modelo del doble de tamano en la tarea especifica de verificacion, con una ventaja estadisticamente significativa (McNemar p = 7e-19 frente al 4B). La comparacion es valida porque los tres se evaluan con el mismo prompt, decodificacion greedy y thinking desactivado sobre las mismas filas.

## Limitaciones y advertencias

- La aritmetica es el punto debil: cuando el defecto depende de totales, conversiones de unidades o fechas escritas como numero desnudo, el modelo solo obtiene balanced accuracy en torno a 0,57-0,58, indistinguible del azar en la practica. Estos casos requieren verificacion determinista en codigo.
- Sobre respuestas reales de agentes, la balanced accuracy global cae a 0,674 (frente a 0,8862 en el test sintetico), por lo que el rendimiento en produccion sera inferior al de los benchmarks controlados.
- Las etiquetas del conjunto de respuestas reales se generaron mecanicamente contra la respuesta calculada; las respuestas sin respuesta localizable mecanicamente se descartaron, lo que puede sesgar la distribucion del test.
- Riesgo de alucinacion inherente al modelo base de 2B: el adaptador clasifica, pero el base puede generar texto no solicitado si se usa fuera de la tarea de verificacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: solo se declaran en, es, fr y de; el rendimiento fuera de esos idiomas no esta evaluado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B, que no se detalla en la informacion proporcionada.
- Los resultados declarados por el autor no estan verificados (`verified: false` en el model-index); la reproducibilidad depende de los ficheros `eval_results/*.predictions.jsonl` y del notebook publicado.
- El adaptador esta disenado para una unica tarea de clasificacion; no debe emplearse como modelo generativo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swiftbotlabs/done-check-qwen3.5-2b-lora
- Dataset adaptado: https://huggingface.co/datasets/swiftbotlabs/done-check-adapted
- Fichero de test: https://huggingface.co/datasets/swiftbotlabs/done-check-adapted/blob/main/test.jsonl
- Demo interactiva (base vs Done Check, fila a fila): https://huggingface.co/spaces/swiftbotlabs/done-check
- Notebook de reproduccion de numeros (Kaggle CPU): https://www.kaggle.com/code/swiftbotlabs/done-check-reproduce-the-numbers
- Evaluacion sobre respuestas reales de agentes (Kaggle CPU): https://www.kaggle.com/code/swiftbotlabs/aic-realagent-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
