# Prat-04/hate-speech-distilbert

## Resumen

El modelo `Prat-04/hate-speech-distilbert` es un clasificador de texto en ingles para la deteccion de discurso de odio y lenguaje ofensivo, construido mediante el ajuste fino de DistilBERT sobre el conjunto de datos de Davidson et al. (2017), compuesto por 24.783 tuits. El autor, Prat-04, lo publica como una demostracion de investigacion y cartera, no como un sistema listo para moderacion en produccion. La tarea es una clasificacion de tres clases: discurso de odio, lenguaje ofensivo y ninguno de los dos.

El aspecto mas interesante del modelo no es su rendimiento bruto, sino la documentacion del proceso de ajuste. El autor detecto dos fallos concretos en pruebas en vivo (inconsistencia en la severidad de los insultos y descalibracion ante terminos de identidad como "queer") y aplico una ampliacion de datos contrafactuales (CDA) con 114 ejemplos etiquetados a mano. El resultado es un modelo con un macro-F1 ligeramente inferior al de la version previa (0,7504 frente a 0,7663), pero con una calibracion notablemente mejor en los aspectos que el autor considero prioritarios.

Con 66.955.779 parametros y un repositorio de 0,7 GB, es un modelo pequeno y ligero, adecuado para inferencia en CPU y para experimentacion rapida. Su licencia MIT facilita la reutilizacion, aunque el propio autor restringe explicitamente el uso a asistencia a la moderacion e investigacion, advirtiendo que no debe ser la base automatica de decisiones reales contra personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.779 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible; el repositorio incluye pesos ONNX y safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, una version destilada de BERT con 6 capas y 66,9 millones de parametros, especializada en tareas de clasificacion de secuencias. Sobre esta base se anade una cabeza de clasificacion de tres clases. El entrenamiento parte del conjunto de datos de Davidson et al. (2017), con 24.783 tuits etiquetados como discurso de odio, lenguaje ofensivo o ninguno. No se especifica en la model card el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en un clasificador de este tipo.

La innovacion principal es la ampliacion de datos contrafactuales (CDA), inspirada en Dixon et al. (2018). Tras detectar en pruebas en vivo que los insultos personales mas severos a veces puntuaban mas bajo en la clase de odio que los mas leves, y que la mencion de terminos de identidad como "queer" desestabilizaba la confianza de la clase "ninguno" hasta 60 puntos porcentuales, el autor anadio 114 ejemplos etiquetados a mano: insultos personales graduados por severidad, odio dirigido a grupos y frases benignas con terminos de identidad. Los ejemplos de severidad se sobremuestrearon 3 veces. El reentrenamiento corrigio la severidad de 1/6 a 5/6 aciertos en frases no vistas y redujo la brecha de "queer" de -60,2 a -6,3 puntos porcentuales. Se probo tambien una variante con sobremuestreo 2x que obtenia un macro-F1 superior (0,7769) pero fue descartada por empeorar la calibracion y reintroducir un falso positivo en dialecto AAVE.

## Capacidades

- Clasificacion de texto en tres clases: discurso de odio, lenguaje ofensivo y ninguno.
- Deteccion de insultos personales con cierta sensibilidad a la severidad, mejorada mediante CDA.
- Manejo de menciones benignas de terminos de identidad con menor descalibracion que la version previa.
- Inferencia en ingles unicamente.
- Exportacion a ONNX para despliegue optimizado.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Filtrado previo en plataformas de comentarios: el modelo puede clasificar cada mensaje entrante en las tres categorias y derivar los casos dudosos a revision humana, gracias a su bajo coste computacional y a su tamano reducido.
- Investigacion academica sobre sesgos en deteccion de odio: el repositorio documenta metodologia de auditoria de sesgo dialectal (AAVE) y explicaciones LIME, lo que lo convierte en un punto de partida reproducible para estudiar calibracion.
- Demostracion de cartera y evaluacion de tecnicas de CDA: util para quien quiera replicar el proceso de deteccion de fallos en vivo, ampliacion dirigida y reevaluacion con trade-offs documentados.
- Moderacion asistida en comunidades pequenas: como segunda opinion o senal de alerta en herramientas internas, nunca como decision automatica contra personas reales.
- Clasificacion por lotes de datasets de tuits: para etiquetar corpus historicos o construir conjuntos de entrenamiento preliminares en ingles.
- Prototipado rapido en CPU: al ser un modelo de 67 millones de parametros, se puede ejecutar en portatiles y contenedores sin GPU para pruebas de concepto.
- Analisis de toxicidad en canales de soporte o foros: como capa de triaje que marque conversaciones para revision por moderadores humanos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 | 0,7504 | Test reservado (n=3718) |
| Accuracy | 0,8784 | Test reservado (n=3718) |
| Macro-F1 (version previa a CDA) | 0,7663 | Test reservado |
| Macro-F1 (variante 2x sobremuestreo, descartada) | 0,7769 | Test reservado |
| Severidad de insultos (aciertos) | 5/6 | Frases no vistas |
| Brecha de confianza en "queer" | -6,3 pp | Respecto a linea base sin termino de identidad |
| Dispersion entre terminos de identidad | 18,6 pp | Mejor a peor termino |
| Brecha de falsos positivos AAVE vs ingles estandar | 0 % | 20 pares de frases |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32; aproximadamente 300-500 MB en cuantizacion de 8 bits (estimacion a partir del tamano de parametros, no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU sin problemas. No requiere A100 ni H100.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU reciente, y en Raspberry Pi para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime (pesos ONNX incluidos en el repositorio), y potencialmente llama.cpp u Ollama no aplican por ser un modelo discriminativo, no generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en CPU y muy alto en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prat-04/hate-speech-distilbert | 66,9 M | no disponible | 0,7504 | MIT | Hugging Face |
| DistilBERT base (sin ajuste) | 66,9 M | 512 tokens | no aplica | Apache 2.0 | Hugging Face |
| TF-IDF + Regresion logistica (linea base del autor) | no aplica | no aplica | no disponible | no aplica | no aplica |
| Modelos BERT-base ajustados para odio | ~110 M | 512 tokens | no disponible | variable | Hugging Face |

La comparativa se limita a lo documentado en la model card: el autor contrasta su modelo con una linea base TF-IDF + regresion logistica en la auditoria de sesgo AAVE, donde el modelo muestra un 0 % de brecha de falsos positivos frente al 20 % de la linea base. No se proporcionan comparaciones con otros modelos transformer ajustados para la misma tarea.

## Limitaciones y advertencias

- Las decisiones del modelo estan dominadas por la presencia de tokens concretos (insultos) como disparadores lexicos casi decisivos, segun el analisis cualitativo con LIME del autor; la CDA mejoro patrones especificos pero no elimina este comportamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea: las predicciones son probabilisticas y pueden fallar.
- Solo soporta ingles; no se ha evaluado su comportamiento en otros idiomas.
- El propio autor declara que no debe usarse como base unica o automatica para decisiones de moderacion contra personas reales.
- El rendimiento se midio sobre un test de 3718 ejemplos de la misma distribucion que el entrenamiento; el comportamiento en dominios distintos (foros, correo, redes sociales no-Twitter) no esta documentado.
- La licencia MIT permite uso comercial, pero las restricciones de uso indicadas en la model card (asistencia a moderacion e investigacion) deberian respetarse como expectativa del autor.
- La fecha de creacion indicada (2026) y el reducido numero de descargas (53) y likes (1) sugieren un modelo reciente y poco validado por la comunidad; conviene tratarlo con cautela en produccion.
- No se documenta la longitud de contexto efectiva ni el comportamiento con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prat-04/hate-speech-distilbert
- Dataset de referencia (Davidson et al., 2017): https://huggingface.co/datasets/tdavidson/hate_speech_offensive
- Paper de CDA (Dixon et al., 2018): no disponible en la informacion proporcionada
- Paper sobre sesgo AAVE (Sap et al., 2019): no disponible en la informacion proporcionada
- Repositorio con metodologia completa y auditoria de sesgo: no disponible en la informacion proporcionada (la model card lo menciona sin enlace)
