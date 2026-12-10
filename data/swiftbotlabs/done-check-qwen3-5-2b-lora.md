# swiftbotlabs/done-check-qwen3.5-2b-lora

## Resumen

Done-check-qwen3.5-2b-lora es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por swiftbotlabs. Su funcion es actuar como verificador de resultados producidos por agentes de IA: recibe una tarea (TASK) y el resultado entregado por un agente (RESULT), y responde DONE si el resultado cumple exactamente la tarea o NOT_DONE seguido del defecto detectado. Resuelve un problema concreto y caro en produccion: el fallo silencioso, es decir, un resultado que parece terminado pero contiene un error sutil (un total desviado, una fila omitida, una unidad sin convertir, una negacion perdida en la traduccion o una fecha desfasada un dia).

El modelo se entrena sobre Adaption con la herramienta AutoScientist y se publica para el reto Adaption x HackCulture Adaptive Intelligence Challenge. Al ser un adaptador de 2B parametros, puede ejecutarse en local, responde en pocos tokens y mantiene una tasa de falsas alarmas muy baja (1,47%), lo que lo hace viable como comprobador previo a cada entrega marcada como "done" sin generar ruido operativo.

La relevancia actual reside en el despliegue masivo de agentes que devuelven hojas de calculo, traducciones, transformaciones de datos y codigo de forma continua. Un modelo grande puede revisar cada resultado, pero es lento y costoso en cada paso; este adaptador ofrece una alternativa ligera y especializada con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-2B |
| Parametros totales | 2B (modelo base); adaptador LoRA r=32, alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5) |
| Idiomas soportados | en, es, fr, de |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2B parametros. El LoRA usa rango 32, alpha 64, dropout 0,05 y cubre todas las proyecciones de atencion y MLP. El entrenamiento se realizo en Adaption con AutoScientist (run 7e4b9d69), en modo instruction training, 3 iteraciones y objetivo de win rate 0,7. La configuracion elegida por AutoScientist fue: 6 epocas, learning rate 8e-5 con scheduler coseno (min ratio 0,1, warmup 0,05), weight decay 0,01 y perdida calculada solo sobre la completion.

El dataset es original y generado por codigo (code/make_dataset.py, solo biblioteca estandar): cada tarea se genera, se calcula el resultado correcto en codigo y se derivan resultados defectuosos mediante mutadores deterministas, de modo que la etiqueta es exacta por construccion. Contiene 10 familias de tareas (totales CSV, conversion de unidades, claves JSON, aritmetica de fechas, ordenacion de nombres, filtrado de filas, regex, codigo de una linea, resumenes numericos exactos y localizacion de anuncios a espanol, frances y aleman) y 29 tipos de defecto (arithmetic_error, missed_row, included_excluded_row, unit_not_converted, inverted_factor, off_by_one_day, missing_key, extra_key, dropped_negation, changed_price, invented_fact, unanchored regex, division_by_zero, wrong_rounding, entre otros). El conjunto esta balanceado (1.432 DONE / 1.441 NOT_DONE en train) y se divide por plantilla, no por fila: 32 plantillas repartidas en train 15 / val 7 / test 10 sin solapamiento, con tamanos de 2.873, 1.199 y 1.912 filas respectivamente. Una comprobacion independiente de etiquetas (code/check_labels.py) rederiva la respuesta correcta para las 6 familias mecanicas sobre 4.767 filas con 0 discrepancias, y un control positivo detecta 6 de 6 etiquetas invertidas plantadas.

## Capacidades

- Clasificacion binaria de verificacion: responde DONE o NOT_DONE con el defecto identificado tras los dos puntos.
- Deteccion de defectos sutiles en resultados de agentes: errores aritmeticos, filas omitidas o incluidas indebidamente, unidades sin convertir, factores invertidos, fechas desfasadas un dia, claves faltantes o sobrantes, negaciones perdidas, precios alterados, hechos inventados, regex sin anclar, division por cero y redondeos incorrectos.
- Generalizacion a formas de tarea no vistas: el test se compone de 10 plantillas nunca presentes en entrenamiento.
- Capacidades multilingues en ingles, espanol, frances y aleman, incluyendo tareas de localizacion de anuncios.
- Integracion en pipelines de agentes como paso de verificacion previo a la entrega.
- No requiere modo thinking: se usa la plantilla de chat con thinking desactivado para que la generacion corta alcance el veredicto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible (el adaptador se guarda para el AutoModelForCausalLM solo de texto).

## Casos de uso

- Verificacion de resultados de agentes antes de la entrega: el adaptador se coloca como paso final de cada tarea de agente y emite DONE o NOT_DONE con el defecto, evitando que un resultado con un error silencioso llegue a una persona. Es adecuado por su bajo coste (2B) y su tasa de falsas alarmas del 1,47%.
- Validacion de hojas de calculo y totales: en tareas de suma de CSV o agregaciones numericas, detecta totales desviados, filas omitidas o incluidas indebidamente y redondeos incorrectos antes de que el fichero se reenvie.
- Control de transformaciones de datos: en pipelines ETL donde un agente genera JSON o filtra filas, comprueba claves faltantes o sobrantes y filas que no deberian estar presentes.
- Revision de conversiones de unidades y aritmetica de fechas: detecta unidades sin convertir, factores invertidos y fechas desfasadas un dia en calculos de vencimientos o plazos.
- Control de calidad de traducciones y localizacion: en tareas de localizacion a espanol, frances y aleman, identifica negaciones perdidas o hechos inventados respecto al texto original.
- Verificacion de codigo de una linea y expresiones regulares: comprueba que el codigo entregado cumple la tarea y que las regex estan correctamente ancladas antes de integrarlas en un pipeline.
- Auditoria de resumenes numericos exactos: valida que los resumenes con cifras coinciden exactamente con los datos de origen, sin alteraciones de precios ni cifras inventadas.
- Puerta de calidad en sistemas multiagente: al ejecutarse en local y responder en pocos tokens, puede intercalarse en cada paso de un agente sin convertirse en cuello de botella.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 1.912 filas de test con 10 plantillas de tarea no vistas en entrenamiento:

| Metrica | Qwen3.5-2B base (zero-shot) | Adaptador | Variacion |
|---|---|---|---|
| Balanced accuracy | 0,6969 | 0,8726 | +0,176 |
| Defect recall (resultados erroneos detectados) | 0,5637 | 0,7599 | +0,196 |
| Resultados erroneos aceptados como DONE | 418 | 230 | -45% |
| Falsas alarmas (trabajo correcto rechazado) | 16,98% | 1,47% | -15,51 pp |
| Respuestas no parseadas | 0 | 0 | 0 |

El autor indica que un baseline trivial de "siempre DONE" obtiene 0,50 de balanced accuracy y deja pasar todos los defectos. Los resultados no estan verificados de forma independiente (verified: false en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo base de 2B, la huella es reducida y depende de la cuantizacion elegida para el modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; por el tamano del modelo base (2B) es previsible que quepa en GPU de consumo, pero no se confirma en la documentacion.
- Opciones de despliegue: transformers con peft (PeftModel.from_pretrained sobre Qwen/Qwen3.5-2B), tal como muestra el ejemplo de la model card. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card solo indica que responde en pocos tokens (max_new_tokens=12 en el ejemplo) y que puede ejecutarse en local.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia documentado es el modelo base Qwen3.5-2B en modo zero-shot, que obtiene 0,6969 de balanced accuracy y 0,5637 de defect recall frente a 0,8726 y 0,7599 del adaptador. No se dispone de datos de otros verificadores especializados para establecer una comparacion.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- El adaptador esta especializado en las 10 familias de tareas y los 29 tipos de defecto del dataset; su comportamiento fuera de ese dominio no esta documentado.
- El defect recall es de 0,7599, lo que implica que aproximadamente el 24% de los resultados erroneos del test pasan como DONE.
- Requiere usar la plantilla de chat con thinking desactivado; sin ello, Qwen3.5 abre un bloque de etiquetas think y una generacion corta no alcanza el veredicto.
- Las claves del adaptador estan guardadas para el AutoModelForCausalLM de solo texto (model.layers.N); el export original de Adaption usaba nombres multimodales (model.language_model.layers.N) con los mismos tensores renombrados.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el modelo puede emitir un veredicto erroneo sobre tareas fuera de su distribucion de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.5-2B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swiftbotlabs/done-check-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption: https://adaptionlabs.ai
