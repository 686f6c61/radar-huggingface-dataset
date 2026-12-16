# yagodanr/ai-hw4-yahoda

## Resumen

`ai-hw4-yahoda` es un adaptador LoRA publicado por el usuario yagodanr sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de ~4.000 millones de parametros derivado de la familia Gemma 3 y adaptado al ucraniano. El adaptador esta especializado en resolver problemas de matematicas de quinto de primaria del sistema educativo ucraniano, generando soluciones paso a paso que terminan con la linea `Відповідь: <numero>`.

El proyecto nace como trabajo de la asignatura de IA de la UCU (homework 4, competicion Kaggle `ukrainian-school-math-slm-hw4-ucu-ai-2026`) y su interes practico es doble: por un lado, demuestra que un ajuste LoRA de rango 16 sobre un modelo de 4B puede superar en precision a su modelo base en una tarea matematica acotada (97,8 % frente a 90,2 % en validacion); por otro, ilustra una metodologia de destilacion y generacion sintetica de datos con un modelo abierto (Qwen3-4B) sin recurrir a modelos cerrados.

El adaptador ocupa 0,1 GB en el repositorio y se distribuye bajo los terminos de uso de Gemma, heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 4B) con adaptador LoRA sobre las proyecciones de atencion y MLP del modelo de lenguaje |
| Parametros totales | ~4.000 millones (modelo base); adaptador LoRA de rango 16, alpha 32, dropout 0,05 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las filas de entrenamiento de mas de 1024 tokens se descartaron) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado sobre las proyecciones de atencion y MLP del modelo de lenguaje de MamayLM-Gemma-3-4B-IT-v1.0; el codificador de vision del modelo base no se modifica. El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje 1e-4, programacion coseno, 3 % de warmup, tamano de lote 2 con acumulacion de gradiente 4, precision bf16 y calculo de la perdida unicamente sobre la solucion.

Los datos de entrenamiento se construyeron en tres fases. D1 (destilacion) emplea Qwen3-4B con el modo de razonamiento desactivado para resolver dos veces a temperatura 0,7 los 1.026 problemas restantes del conjunto de entrenamiento, conservando solo las soluciones con respuesta final correcta, sin truncamiento y sin caracteres chinos (1.600 filas). D2 (sintetico) genera aproximadamente 2.000 problemas nuevos para las habilidades mas debiles del modelo base (D-ADD, F-REDUCE, N-ADD-MULTI, N-DIV-MULTI, N-MUL-MULTI, N-ROUND y N-SUB-MULTI) con respuestas calculadas de forma exacta, resueltos por Qwen3-4B en modo greedy y filtrados por correccion (1.867 filas). D3 (multiplicacion paso a paso) regenera las soluciones de multiplicacion pidiendo el producto por valor posicional y cada producto parcial, eliminando las lineas de autoverificacion con la palabra "Перевіряємо" (3.464 filas, que constituyen el conjunto de entrenamiento final). Ningun modelo cerrado genero soluciones ni etiquetas.

## Capacidades

- Resolucion de problemas de matematicas de quinto de primaria en ucraniano, con solucion razonada paso a paso.
- Formato de salida controlado: la ultima linea es siempre `Відповідь: <numero>`, sin unidades de medida.
- Aritmetica basica y multi-paso: sumas, restas, multiplicaciones, divisiones, redondeo, simplificacion de fracciones y conversiones de unidades.
- Multiplicacion descompuesta por valor posicional con productos parciales, inducida durante el entrenamiento.
- Razonamiento de cadena corta con verificacion explicita de calculos en algunos pasos.
- Seguimiento de un prompt few-shot fijo (P3: instrucciones mas tres ejemplos resueltos).
- No dispone de soporte documentado de tool calling, function calling, uso de agentes, vision operativa ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion academica de modelos pequenos en ucraniano: el adaptador sirve como referencia para medir cuanto mejora un LoRA de rango 16 sobre un modelo base de 4B en una tarea de dominio acotado, con una ganancia observada de 7,6 puntos porcentuales en validacion.
- Generacion de ejercicios resueltos para docentes: el modelo produce soluciones paso a paso con formato uniforme, utilizables como material de apoyo en aulas de primaria.
- Correccion automatica de respuestas: al terminar siempre con `Відповідь: <numero>`, la salida se puede parsear con una expresion regular para comparar contra la respuesta de referencia en un sistema de evaluacion.
- Tutoria matematica en linea: el modelo explica el procedimiento intermedio, no solo el resultado, lo que permite mostrar al alumno el desarrollo de cada operacion.
- Generacion de datos sinteticos para otros modelos: el formato de solucion paso a paso sirve como plantilla para construir conjuntos de entrenamiento en ucraniano.
- Prototipado de asistentes educativos en ucraniano: el adaptador se puede integrar en un pipeline de Transformers con PEFT y desplegar en una GPU de consumo para demos interactivas.
- Investigacion sobre destilacion con modelos abiertos: la metodologia de tres fases (D1, D2, D3) es replicable para otras lenguas y dominios con modelos como Qwen3-4B.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base |
|---|---|---|
| Precision en validacion (n = 500, greedy, intervalo 95 % ~ ±1,3 %) | 97,8 % | 90,2 % |

El conjunto de validacion son 500 problemas del conjunto de entrenamiento del curso, estratificados por habilidad con semilla 42 y nunca usados durante el entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para inferencia local en bf16.
- Compatibilidad con GPU de consumo: si, el modelo base de 4B cabe en tarjetas de 8-12 GB en cuantizacion de 4 bits.
- Opciones de despliegue: Transformers con PEFT (`merge_and_unload()`), vLLM, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-hw4-yahoda (este adaptador) | ~4B + LoRA r16 | no disponible | 97,8 % en validacion | Gemma Terms of Use | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4B | no disponible | 90,2 % en validacion | Gemma Terms of Use | Hugging Face |
| Qwen3-4B | 4B | no disponible | no disponible en esta tarea | Apache 2.0 (segun informacion publica del modelo) | Hugging Face |

La comparativa con otros modelos especificos de matematicas en ucraniano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para matematicas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio o idioma no esta documentado.
- El formato de salida es rigido: se espera la linea `Відповідь: <numero>` como ultima linea, sin unidades; desviaciones del prompt P3 pueden degradar la precision.
- La precision del 97,8 % se midio sobre problemas del mismo conjunto de entrenamiento del curso, estratificados, no sobre un conjunto externo independiente; la generalizacion a problemas nuevos no esta verificada.
- Riesgo de alucinacion en problemas con enunciados atipicos o fuera de la distribucion de entrenamiento, especialmente en las habilidades no cubiertas por D2.
- Las filas de entrenamiento de mas de 1024 tokens se descartaron, por lo que problemas largos pueden quedar fuera de la distribucion aprendida.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribucion que deben revisarse antes de desplegar el modelo en produccion.
- El adaptador se publica como material de un trabajo academico (homework 4), con 13 descargas y sin validacion externa por parte de la comunidad.
- El codificador de vision del modelo base no se entreno; no se debe asumir capacidad multimodal operativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yagodanr/ai-hw4-yahoda
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Competicion Kaggle asociada: `ukrainian-school-math-slm-hw4-ucu-ai-2026` (referencia textual en la model card; no se proporciona URL directa)
