# vivtrea/gemma-3-4b-it-uk-math-pot

## Resumen

`gemma-3-4b-it-uk-math-pot` es un adaptador LoRA desarrollado por el usuario vivtrea sobre el modelo base `google/gemma-3-4b-it` de Google. Su proposito es resolver problemas de matematicas de quinto de primaria en ucraniano mediante la estrategia de *program of thought* (PoT): el modelo no devuelve directamente la respuesta numerica, sino que genera un pequeno programa en Python que, al ejecutarse, produce el resultado en la variable `answer`. Este enfoque traslada parte de la carga aritmetica al interprete de Python, lo que reduce errores de calculo del modelo.

El adaptador se ha entrenado con datos reales del curso UCU AI 2026 (conjunto Kmit Math 5, licencia CC BY 4.0) y soluciones sinteticas generadas por el modelo profesor `Qwen/Qwen3-8B`, filtradas por ejecucion correcta. El resultado es un adaptador pequeno (repo de 0,2 GB) que alcanza una precision de validacion del 99,48 % en la configuracion estandar y del 99,74 % con *self-consistency* de 5 muestras sobre 382 filas retenidas.

Es relevante por su especializacion estrecha: demuestra como un modelo de 4 mil millones de parametros, con un adaptador ligero y una estrategia de razonamiento programatico, puede superar el 99 % en una tarea matematica concreta en un idioma de recursos medios como el ucraniano, con un coste de entrenamiento de una sola GPU T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre capas de atencion y MLP |
| Parametros totales | 4 mil millones (modelo base); el adaptador LoRA es una fraccion (r=16, alpha=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B IT) |
| Tipos de cuantizacion | base cargado en 4 bits durante el entrenamiento; el adaptador se distribuye en safetensors (precision completa del adaptador) |
| Idiomas soportados | ucraniano (uk) para la tarea; el modelo base soporta multiples idiomas |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de 4 mil millones de parametros. El entrenamiento se realizo con Unsloth sobre el modelo base cuantizado a 4 bits, con LoRA de rango 16 y alpha 16 en las capas de atencion y MLP del modelo de lenguaje. Se entrenaron 2 epocas con tasa de aprendizaje 0,0002, tamano de batch efectivo 8 y calculo de perdida unicamente sobre el turno del modelo (la respuesta), en una sola GPU T4 en Kaggle.

Los datos de entrenamiento son 1.144 filas del split de entrenamiento del conjunto Kmit Math 5 (CC BY 4.0), de las cuales se usaron 1.116 problemas reales. Las soluciones se generaron con el modelo profesor `Qwen/Qwen3-8B` usando el mismo prompt que ve el alumno, con 4 muestras por problema, y se conservaron solo aquellas cuya ejecucion devolvia la respuesta de referencia (maximo 2 soluciones distintas por problema). No se emplearon problemas sinteticos en este adaptador. La innovacion tecnica principal es el uso de *program of thought*: el modelo aprende a emitir codigo Python ejecutable en lugar de la respuesta directa, y la prediccion final es el valor de la variable `answer` tras ejecutar el codigo.

## Capacidades

- Generacion de programas Python para resolver problemas matematicos de enunciado en ucraniano (estrategia program of thought).
- Razonamiento matematico de nivel de quinto de primaria: operaciones aritmeticas, problemas de varios pasos y traduccion de enunciados a codigo.
- Salida en formato de bloque de codigo ejecutable con variable `answer` como resultado.
- Soporte de *self-consistency*: el autor reporta mejora de precision muestreando 5 respuestas (sc5).
- Capacidades multilingues heredadas del modelo base, aunque el adaptador esta especializado en ucraniano.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Correccion automatica de deberes de matematicas en ucraniano: el modelo genera un programa cuya ejecucion produce la respuesta, lo que permite verificar el resultado de forma determinista y auditable en lugar de confiar en la salida textual.
- Tutoria educativa paso a paso: al devolver codigo ejecutable, el sistema puede mostrar al alumno el procedimiento y ejecutarlo para comprobar el resultado, util en plataformas de aprendizaje de primaria.
- Evaluacion de modelos matematicos en idiomas de recursos medios: sirve como referencia de hasta donde llega un modelo de 4B con un adaptador ligero en ucraniano, para comparar estrategias de prompting y fine-tuning.
- Generacion de datasets de problemas matematicos resueltos: el pipeline PoT con verificacion por ejecucion puede usarse para etiquetar nuevos problemas con respuestas comprobadas.
- Despliegue en entornos con hardware limitado: al ser un adaptador sobre un modelo de 4B, puede servirse en una sola GPU consumer, adecuado para prototipos y demos educativas.
- Integracion en pipelines de evaluacion automatica: la salida estructurada (codigo + variable `answer`) facilita el parseo y la comprobacion automatica en CI o en sistemas de benchmarking.

## Benchmarks y rendimiento

Precision de validacion reportada por el autor sobre 382 filas retenidas del split de entrenamiento:

| Estrategia | Precision de validacion |
|---|---|
| pot + self-consistency (sc5) | 0,9974 |
| pot (muestreo unico) | 0,9948 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se entrena y ejecuta con el base en 4 bits; un modelo de 4B en 4 bits ocupa aproximadamente 2,5-3 GB de pesos, mas overhead de activaciones y contexto. Cabe holgadamente en GPUs consumer de 8-12 GB.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060/4060 (12/8 GB), RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM usando cuantizacion de 4 bits.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador), Unsloth para entrenamiento e inferencia rapida, vLLM o TGI para servir el modelo base fusionado, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-uk-math-pot | 4B (base) + LoRA | no disponible | PoT en ucraniano, tarea especifica | gemma | Hugging Face (adaptador) |
| google/gemma-3-4b-it | 4B | no disponible | Modelo generalista instruido | gemma | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | Modelo generalista, usado como profesor | no disponible | Hugging Face |

La comparativa con alternativas especificas de matematicas en ucraniano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: solo resuelve problemas matematicos de quinto de primaria en ucraniano; su rendimiento en otras tareas o idiomas no esta documentado y probablemente degrade el modelo base.
- Dependencia del interprete de Python: la respuesta final requiere ejecutar el codigo generado, lo que introduce un riesgo de seguridad si se ejecuta codigo no confiable en produccion (sandboxing obligatorio).
- Riesgo de alucinacion en el codigo: aunque el filtrado por ejecucion reduce errores, el modelo puede generar programas que fallen o devuelvan resultados incorrectos en problemas fuera de la distribucion de entrenamiento.
- Datos de entrenamiento limitados (1.116 problemas reales): posible sobreajuste al estilo y vocabulario del conjunto Kmit Math 5.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma, que imponen restricciones y obligaciones de atribucion.
- No se documentan sesgos especificos, pero el modelo hereda los del base Gemma 3 y los del conjunto de datos de origen.
- El adaptador no incluye problemas sinteticos, lo que limita la diversidad de enunciados vistos durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivtrea/gemma-3-4b-it-uk-math-pot
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo: https://github.com/vivtrea/ucu-ai-hw4-llm
