# NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora

## Resumen

El modelo `qwen2.5-3b-cryptograms-answer-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el grupo NLPDutchCryptograms para el modelo base Qwen2.5-3B-Instruct. Su proposito es resolver pistas de criptogramas neerlandeses (cryptogrammen), un tipo de pasatiempo linguistico en el que cada pista contiene un juego de palabras y la respuesta debe encajar con una enumeracion de letras indicada entre parentesis. El adaptador se entrena especificamente para la tarea "pista → respuesta", devolviendo una unica linea con el formato `Antwoord: <solucion>`.

Este adaptador forma parte de un estudio academico (proyecto de curso de NLP, KU Leuven, 2026-2027) que investiga si incluir pasos de razonamiento en los datos de entrenamiento mejora la capacidad del modelo para resolver criptogramas. El estudio entrena cada modelo base dos veces con los mismos datos, prompt, hiperparametros y semilla: una variante "pista → respuesta" (este adaptador) y otra "pista → razonamiento → respuesta". Los resultados muestran que el razonamiento no mejora el exact match en el conjunto de test para ninguno de los modelos base evaluados.

El adaptador es relevante como caso de estudio metodologico: demuestra que una mejora observada en validacion (4/50 aciertos frente a 0/50 del modelo base) no se transfiere al conjunto de test (1/100 aciertos, identico al modelo base). El tamano del repositorio es de 0,1 GB, coherente con un adaptador LoRA sobre un modelo de 3 mil millones de parametros. La licencia es `qwen-research`, lo que restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Neerlandes (nl) para la tarea; el modelo base soporta multiples idiomas |
| Licencia | qwen-research (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3 mil millones de parametros. La tecnica LoRA congela los pesos del modelo base e inserta matrices de bajo rango entrenables en las capas de atencion y feed-forward, lo que reduce drasticamente el numero de parametros a entrenar y el tamano del artefacto resultante (0,1 GB en el repositorio). El adaptador se carga con las librerias `peft` y `transformers` (probado con transformers 5.20.2 y peft 0.21.3).

El entrenamiento utiliza el dataset `NLPDutchCryptograms/DutchCryptograms-Reasoning`, que contiene pistas de criptogramas neerlandeses con su enumeracion de letras. En esta variante, el objetivo de entrenamiento es directamente la respuesta (sin pasos de razonamiento intermedios). El estudio compara esta variante con una version que incluye razonamiento explicito en el target, manteniendo identicos datos, prompt, hiperparametros y semilla. El prompt de entrenamiento incluye un mensaje de sistema en neerlandes que describe la tarea y la instruccion de terminar con una linea `Antwoord: <oplucion>`. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto en neerlandes orientada a la resolucion de pistas de criptogramas.
- Produccion de respuestas con formato controlado: linea final `Antwoord: <solucion>`.
- Resolucion de pistas con enumeracion de letras (incluyendo enumeraciones compuestas como `(4+4)`).
- Capacidad de generar multiples muestras por pista (evaluado con pass@20 a temperatura 0.7 y top_p 0.95).
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso en esta variante (la variante con razonamiento es un adaptador separado).
- Capacidades multilingues: limitadas al neerlandes para esta tarea especifica; el modelo base Qwen2.5-3B-Instruct soporta otros idiomas, pero el adaptador esta entrenado solo para neerlandes.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion academica sobre razonamiento en modelos de lenguaje: el adaptador sirve como linea base controlada para comparar si los pasos de razonamiento en los datos de entrenamiento mejoran el rendimiento en tareas de resolucion de pistas linguisticas, manteniendo constantes todos los demas factores.
- Evaluacion de tecnicas LoRA en tareas de nicho: permite estudiar como un adaptador de bajo rango se comporta en una tarea con vocabulario y estructura muy especificos (criptogramas neerlandeses) sobre un modelo base de 3B.
- Generacion de candidatos de respuesta para pasatiempos: con decodificacion por muestreo (temperatura 0.7, top_p 0.95) se pueden generar 20 candidatos por pista y filtrar por longitud correcta, lo que eleva la tasa de acierto al 3 % en el conjunto de test.
- Analisis de calibracion y intervalos de confianza: el estudio publica intervalos bootstrap al 95 %, lo que permite usar el adaptador como ejemplo de evaluacion estadisticamente rigurosa en conjuntos de test pequenos (100 pistas).
- Reproducibilidad de experimentos: el codigo, dataset y adaptadores estan publicados, lo que permite replicar el estudio completo y verificar las diferencias pareadas entre variantes.
- Docencia en NLP: el adaptador y su estudio asociado sirven como material didactico para ilustrar el flujo completo de fine-tuning con LoRA, evaluacion con exact match y pass@k, y analisis de transferencia validacion-test.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index y en la model card son los siguientes. Conjunto de test: 100 pistas no usadas para entrenamiento ni para seleccion de checkpoint. Los intervalos son bootstrap percentil al 95 % sobre las pistas.

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-3B-Instruct sin fine-tuning | 1,0 [0,0; 3,0] | 14,0 | 2,0 [0,0; 5,0] |
| LoRA pista → respuesta (este adaptador) | 1,0 [0,0; 3,0] | 27,0 | 3,0 [0,0; 7,0] |
| LoRA pista → razonamiento → respuesta | 1,0 [0,0; 3,0] | 10,0 | 3,0 [0,0; 7,0] |

Diferencias pareadas (puntos porcentuales):

| Diferencia pareada | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | +0,0 [−3,0; +3,0] | +1,0 [−2,0; +4,0] |
| Adaptador con razonamiento − adaptador sin razonamiento | +0,0 [−3,0; +3,0] | +0,0 [−4,0; +4,0] |

En validacion (50 pistas, usadas para elegir el checkpoint), aciertos con decodificacion greedy: modelo base 0/50; pista → respuesta 4/50; pista → razonamiento → respuesta 0/50. La mejora en validacion no se transfiere al test.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un overhead minimo sobre el modelo base Qwen2.5-3B-Instruct. En precision FP16, el modelo base requiere aproximadamente 6-7 GB de VRAM; con cuantizacion de 8 bits, alrededor de 3-4 GB; con cuantizacion de 4 bits, alrededor de 2-3 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados en la informacion proporcionada.
- GPU recomendadas: el modelo base de 3B cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB), RTX 4080 (16 GB) y RTX 4090 (24 GB). Para despliegue en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor), y potencialmente vLLM, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, aunque esto no esta documentado en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la informacion proporcionada, ya que se trata de un adaptador LoRA para una tarea muy especifica (criptogramas neerlandeses) sobre un modelo base concreto. Como referencia, se comparan las variantes del mismo estudio:

| Modelo | Parametros base | Tarea | Exact match test (%) | Licencia |
|---|---|---|---|---|
| qwen2.5-3b-cryptograms-answer-lora (este) | 3B | Pista → respuesta | 1,0 | qwen-research |
| qwen2.5-3b-cryptograms-reasoning-lora | 3B | Pista → razonamiento → respuesta | 1,0 | qwen-research |
| qwen2.5-1.5b-cryptograms-answer-lora | 1,5B | Pista → respuesta | No disponible | qwen-research |
| qwen2.5-14b-cryptograms-answer-lora | 14B | Pista → respuesta | No disponible | qwen-research |

Otros adaptadores del estudio (1.5B y 14B) estan publicados, pero sus resultados no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: el exact match en test es del 1 % (1 de 100 pistas), identico al modelo base sin fine-tuning. La mejora observada en validacion no se generaliza.
- El adaptador no supera al modelo base en el conjunto de test; la diferencia pareada es de 0,0 puntos porcentuales con intervalos que incluyen el cero.
- La tasa de respuestas con longitud correcta mejora del 14 % al 27 %, pero esto no se traduce en respuestas correctas.
- Entrenado exclusivamente para neerlandes y para la tarea de criptogramas; no es adecuado para uso general.
- Licencia `qwen-research`: restringida a investigacion y evaluacion no comercial. No apto para uso comercial sin autorizacion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar respuestas plausibles pero incorrectas; en esta tarea el 99 % de las respuestas greedy son incorrectas.
- Conjunto de test pequeno (100 pistas), lo que produce intervalos de confianza amplios y limita la significancia estadistica de las conclusiones.
- No se documentan sesgos especificos, pero el modelo base Qwen2.5 puede presentar sesgos heredados de sus datos de entrenamiento.
- El prompt debe ser exactamente el usado en entrenamiento (mensaje de sistema en neerlandes y formato `Antwoord:`); desviarse de el puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Codigo: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code
- Adaptador con razonamiento (misma base): https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora
- Adaptador 1.5B pista → respuesta: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora
- Adaptador 1.5B pista → razonamiento → respuesta: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora
- Adaptador 14B pista → respuesta: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora
- Adaptador 14B pista → razonamiento → respuesta: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Adaptador 14B pista → respuesta (lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4
- Adaptador 14B pista → razonamiento → respuesta (lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4
