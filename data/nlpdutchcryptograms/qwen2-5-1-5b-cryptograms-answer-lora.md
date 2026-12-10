# NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora

## Resumen

`qwen2.5-1.5b-cryptograms-answer-lora` es un adaptador LoRA para el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el grupo NLPDutchCryptograms en el marco de un proyecto de curso de NLP en la KU Leuven (2026-2027). Su proposito es resolver pistas de criptogramas neerlandeses (cryptogrammen): dado un enunciado con su enumeracion de letras, el adaptador debe devolver una unica linea con el formato `Antwoord: ...`.

El adaptador forma parte de un estudio que investiga si incluir pasos de razonamiento en los datos de entrenamiento mejora la capacidad de un modelo para resolver pistas cripticas. Para ello, cada modelo base se afino dos veces con los mismos datos, prompt, hiperparametros y semilla: una vez con el par pista → respuesta y otra con pista → razonamiento → respuesta. Este repositorio concreto corresponde a la variante pista → respuesta sobre Qwen2.5-1.5B-Instruct.

La relevancia del adaptador es fundamentalmente metodologica y negativa: los resultados muestran que el modelo no aprende a resolver criptogramas, sino solo el formato de salida y, en cierta medida, la longitud correcta de la respuesta. Aun asi, es un artefacto util para reproducir el experimento y para estudiar los limites del ajuste fino en tareas de razonamiento linguistico con modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5 mil millones (modelo base); adaptador LoRA de rango bajo, numero de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Neerlandes (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct (revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306) |
| Dataset de entrenamiento | NLPDutchCryptograms/DutchCryptograms-Reasoning |
| Version | v1.0 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con la libreria PEFT, lo que implica que solo se entrenan matrices de bajo rango insertadas en las capas del modelo base, mientras que los pesos originales permanecen congelados. El repositorio no detalla el rango, el alpha ni las capas objetivo del adaptador.

El entrenamiento utiliza el dataset DutchCryptograms-Reasoning, compuesto por pistas de criptogramas neerlandeses con su enumeracion y respuesta. En esta variante concreta, el objetivo de entrenamiento es directamente la respuesta final con el formato `Antwoord: <oplossing>`, sin pasos intermedios de razonamiento. El estudio compara esta variante con otra que incluye razonamiento explicito en el target, manteniendo identicos datos, prompt, hiperparametros y semilla. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El prompt de sistema en neerlandes es obligatorio y debe reproducirse tal cual para obtener el comportamiento esperado.

## Capacidades

- Generacion de texto en neerlandes condicionada a un prompt de sistema especifico para criptogramas.
- Aprendizaje del formato de salida: produce una linea final que empieza por `Antwoord:`, tal como se entreno.
- Generacion de respuestas con la longitud correcta segun la enumeracion en un 13,0 % de los casos (frente al 7,0 % del modelo base).
- Resolucion efectiva de pistas cripticas: practicamente nula (1 de 100 en exact match con decodificacion greedy).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al neerlandes para esta tarea; el modelo base soporta mas idiomas, pero el adaptador no fue entrenado para ellos.

## Casos de uso

- Reproduccion de experimentos de investigacion: el adaptador permite replicar el estudio sobre si el razonamiento en los datos de entrenamiento mejora la resolucion de criptogramas, comparando esta variante pista → respuesta con la variante pista → razonamiento → respuesta.
- Analisis de formatos de salida en ajuste fino: util para estudiar como un modelo pequeno aprende a estructurar respuestas (`Antwoord: ...`) y a respetar restricciones de longitud sin aprender la tarea subyacente.
- Evaluacion de limites del ajuste fino con LoRA: sirve como caso de estudio de una tarea de razonamiento linguistico donde el ajuste fino no produce mejora sustancial, util para disenar experimentos de mayor escala.
- Docencia en NLP: ejemplo practico para cursos sobre PEFT, evaluacion con exact match y pass@k, e intervalos de confianza bootstrap.
- Generacion de candidatos para herramientas de ayuda a crucigramistas: aunque la tasa de acierto es muy baja, el modelo puede usarse para producir respuestas con la longitud correcta que un humano revise manualmente.
- Investigacion sobre alucinacion y calibracion: permite analizar como un modelo de 1,5B genera respuestas plausibles en formato pero incorrectas en contenido, y comparar con modelos base de mayor tamano del mismo estudio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de DutchCryptograms-Reasoning (100 pistas, no usadas para entrenamiento ni para seleccionar el checkpoint). Los intervalos son bootstrap del 95 %.

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-1.5B-Instruct sin ajuste | 0,0 [0,0; 0,0] | 7,0 | 2,0 [0,0; 5,0] |
| LoRA pista → respuesta (este adaptador) | 1,0 [0,0; 3,0] | 13,0 | 1,0 [0,0; 3,0] |
| LoRA pista → razonamiento → respuesta | 0,0 [0,0; 0,0] | 5,0 | 3,0 [0,0; 7,0] |

Diferencias pareadas (puntos porcentuales):

| Comparacion | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | +1,0 [+0,0; +3,0] | −1,0 [−3,0; +0,0] |
| Adaptador con razonamiento − adaptador pista → respuesta | −1,0 [−3,0; +0,0] | +2,0 [−2,0; +6,0] |

En validacion (50 pistas, usadas para elegir el checkpoint), el modelo base, el adaptador pista → respuesta y el adaptador con razonamiento obtuvieron 0/50 aciertos con decodificacion greedy. Los autores senalan que un intervalo [0,0; 0,0] no implica una tasa real de cero: con 100 pistas, 0 aciertos es compatible con una tasa de hasta el 3,6 % (cota superior binomial exacta del 95 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantizacion de 8 bits, unos 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo base en fp16; una RTX 3060, RTX 4060, RTX 4090 o similar es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM, e incluso en CPU con llama.cpp u Ollama para el modelo base.
- Opciones de despliegue: transformers + peft (probado con transformers 5.20.2 y peft 0.21.3), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

Comparacion con las otras variantes del mismo estudio sobre distintos modelos base, todas con la misma tarea y dataset:

| Modelo | Parametros | Variante | Exact match (%) | Licencia |
|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B, pista → respuesta) | 1,5B | Respuesta directa | 1,0 | CC BY-SA 4.0 |
| Qwen2.5-1.5B, pista → razonamiento → respuesta | 1,5B | Con razonamiento | 0,0 | CC BY-SA 4.0 |
| Qwen2.5-3B, pista → respuesta | 3B | Respuesta directa | No disponible en la informacion proporcionada | CC BY-SA 4.0 |
| Qwen2.5-14B, pista → respuesta | 14B | Respuesta directa | No disponible en la informacion proporcionada | CC BY-SA 4.0 |

No se dispone de resultados numericos de los adaptadores de 3B y 14B en la informacion proporcionada, solo de su existencia en la tabla de adaptadores del estudio. Como referencia de categoria, Qwen2.5-1.5B-Instruct es un modelo generalista de 1,5B con contexto largo (segun la documentacion oficial de Qwen, 32K tokens), pero el adaptador esta especializado en una unica tarea y no es comparable en capacidades generales.

## Limitaciones y advertencias

- El modelo no resuelve criptogramas: con decodificacion greedy acierta 1 de 100 pistas en test y 0 de 50 en validacion. Aprende el formato y, en parte, la longitud, pero no la tarea.
- Riesgo elevado de alucinacion: genera respuestas con el formato correcto y longitud plausible que pueden ser incorrectas, lo que puede inducir a error si se usa sin verificacion humana.
- El prompt de sistema en neerlandes es obligatorio y debe reproducirse exactamente como en el entrenamiento; variaciones en el prompt pueden degradar aun mas el comportamiento.
- Idiomas: el adaptador esta entrenado solo para neerlandes; no se garantiza ningun rendimiento en otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir bajo la misma licencia, pero impone obligaciones de copyleft sobre obras derivadas. Conviene revisar las condiciones antes de integrarlo en productos propietarios.
- El modelo base Qwen2.5-1.5B-Instruct tiene sus propias condiciones de licencia, que deben respetarse adicionalmente.
- Los resultados se basan en un unico conjunto de test de 100 pistas y en un unico proyecto de curso; la generalizacion a otros conjuntos de criptogramas neerlandeses no esta validada.
- No apto para produccion en tareas de resolucion de criptogramas sin supervision humana; su valor es principalmente experimental y docente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Codigo del estudio: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Variante con razonamiento (mismo modelo base): https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora
- Adaptador 3B pista → respuesta: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora
- Adaptador 3B con razonamiento: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora
- Adaptador 14B pista → respuesta: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora
- Adaptador 14B con razonamiento: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Adaptador 14B pista → respuesta (lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4
- Adaptador 14B con razonamiento (lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4
