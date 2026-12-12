# YakovenkoOlena/mamaylm-4b-uk-math5-qwen-distill-lora

## Resumen

MamayLM-4B uk math5 es un adaptador LoRA (QLoRA) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por YakovenkoOlena en el contexto del curso de IA de la UCU (Homework 4, competicion Kaggle *ukrainian-school-math-slm-hw4-ucu-ai-2026*). El adaptador especializa un modelo de 4.000 millones de parametros de la familia Gemma 3 en la resolucion de problemas de matematicas de quinto de primaria en ucraniano, con salida en formato canonico "Відповідь: <numero>".

El problema que aborda es la baja precision de los modelos generalistas en matematicas escolares en ucraniano: el modelo base acierta el 81,2% (4 bits) o el 83,5% (fp32) con el mismo prompt, y el adaptador sube esa cifra al 92,7% en el split de validacion de 382 problemas. Se entrena con destilacion del modelo Qwen3-4B como profesor, filtrando las soluciones por coincidencia exacta con la respuesta de referencia.

Es relevante como ejemplo de destilacion + QLoRA de bajo coste (33,1 minutos en una RTX 4060 Laptop) sobre un modelo base multilingue de 4B, y por su utilidad acotada como componente de un sistema educativo ucraniano de resolucion de problemas con verificacion de respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base Gemma 3; entrenamiento con max length 1024) |
| Tipos de cuantizacion | base en 4-bit NF4 con doble cuantizacion y computo bf16 (QLoRA); el adaptador se distribuye en safetensors |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q/k/v/o/gate/up/down de la parte de lenguaje del modelo base Gemma 3 de 4B. El entrenamiento es QLoRA: base cuantizada en 4-bit NF4 con doble cuantizacion y computo en bf16, LoRA con r=16, alpha=32 y dropout 0,05. Se entrenan 2 epocas con AdamW, learning rate 0,0002, schedule coseno con 5% de warm-up, batch efectivo de 8 (batch 1 x 8 de acumulacion de gradiente), longitud maxima 1024 y perdida calculada solo sobre los tokens de la solucion. En total, 280 pasos de optimizador y 33,1 minutos en una NVIDIA GeForce RTX 4060 Laptop GPU.

Los datos de entrenamiento son 1123 de los 1144 problemas de `train.csv` que no estan en el split de validacion de 382 problemas (estratificado por skill, 25%, semilla 42). Las soluciones las genero Qwen/Qwen3-4B con thinking deshabilitado, cuantizacion 4-bit NF4 y decodificacion greedy, con un prompt en ucraniano para resolver paso a paso y terminar en "Відповідь: <numero>". Se conservo una solucion solo si su respuesta final coincidia con la de referencia: 1068 vinieron del prompt simple y 55 de un segundo intento en el que se indicaba al profesor la respuesta correcta (de nuevo, solo se conservaron si la respuesta final coincidia). La ultima linea se reescribe en el formato canonico sin cambiar el valor. El fichero de datos es `teacher_sft.jsonl`. No se usaron problemas ni respuestas del conjunto de test.

## Capacidades

- Resolucion de problemas de matematicas de quinto de primaria en ucraniano, con razonamiento paso a paso (chain-of-thought) y respuesta final en formato "Відповідь: <numero>".
- Generacion de texto en ucraniano heredada del modelo base Gemma 3 4B IT.
- Razonamiento aritmetico multi-paso dentro de la ventana de 1024 tokens usada en entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning mas alla del CoT del prompt.
- Capacidades multilingues limitadas al ucraniano en la tarea objetivo (el modelo base es multilingue, pero el adaptador no se evaluo en otros idiomas).
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Correccion automatica de deberes de matematicas de quinto de primaria en ucraniano: el modelo recibe el enunciado y devuelve la solucion con respuesta final parseable mediante la etiqueta "Відповідь:", lo que permite comparar con la respuesta del alumno de forma automatica.
- Generacion de soluciones de referencia para bancos de ejercicios escolares: dado un enunciado nuevo del mismo tipo, el adaptador produce una solucion paso a paso que un docente puede revisar antes de publicar.
- Asistente de estudio para alumnos ucranianos: integrado en una aplicacion de chat, el modelo explica el procedimiento y cierra con el numero final, con la ventaja de que la respuesta es verificable por el formato de salida.
- Evaluacion comparativa de modelos educativos: sirve como linea base especializada para medir la mejora de tecnicas de destilacion y QLoRA frente al modelo base MamayLM-4B (92,7% frente a 81,2% en validacion).
- Prototipado rapido en hardware de consumo: al ser un adaptador de 0,1 GB sobre un base de 4B cuantizable en 4 bits, se puede desplegar en una RTX 4060 Laptop para pruebas de concepto educativas.
- Filtrado y aumento de datos: el pipeline de destilacion con verificacion por respuesta final (profesor Qwen3-4B, filtro de coincidencia exacta) es reutilizable para construir conjuntos de datos de matematicas en otros idiomas o niveles.

## Benchmarks y rendimiento

Resultados de validacion sobre 382 problemas, decodificacion greedy y el mismo prompt en ucraniano:

| Modelo | Precision |
|---|---|
| Este adaptador (base en 4 bits) | 92,7% |
| MamayLM-4B, mismo prompt, 4 bits | 81,2% |
| MamayLM-4B, mismo prompt, fp32 | 83,5% |
| Mejor resultado de prompting (MamayLM-Gemma-3-4B-IT-v1.0, cot_sc) | 89,0% |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4-bit NF4 ocupa aproximadamente 2,5-3 GB de pesos; con overhead de activaciones y cache KV, entre 4 y 6 GB para contextos de 1024 tokens.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para 4 bits; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, por ejemplo RTX 4060 Laptop (usada en el entrenamiento), RTX 3060, RTX 4070, RTX 4090.
- Opciones de despliegue: transformers + peft (ruta documentada en la model card), y en principio vLLM o TGI con soporte de adaptadores LoRA; llama.cpp u Ollama requeririan fusionar el adaptador en el base y convertir a GGUF, lo que no esta documentado.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo (280 pasos) tardo 33,1 minutos en una RTX 4060 Laptop, lo que da una idea del orden de magnitud del coste de computo, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre MamayLM-Gemma-3-4B-IT-v1.0) | 4B + LoRA r=16 | no disponible (entrenado a 1024) | 92,7% | gemma | Hugging Face, 0 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base, 4 bits) | 4B | no disponible | 81,2% | gemma | Hugging Face (INSAIT-Institute) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base, fp32) | 4B | no disponible | 83,5% | gemma | Hugging Face (INSAIT-Institute) |
| Qwen3-4B (profesor de destilacion) | 4B | no disponible | no evaluado en esta tarea | no disponible en la informacion | Hugging Face (Qwen) |

La comparacion se limita al split de validacion de 382 problemas del curso; no hay datos de benchmarks estandar ni de otros adaptadores equivalentes.

## Limitaciones y advertencias

- Entrenado solo con tipos de problemas de quinto de primaria del dataset del curso; el rendimiento fuera de esa distribucion no esta medido.
- Las soluciones del profesor pueden contener errores de razonamiento aunque la respuesta final sea correcta, y el adaptador puede reproducir esos patrones.
- El filtro de datos exige coincidencia exacta con la respuesta de referencia, lo que puede sesgar el estilo de solucion hacia el formato canonico y descartar soluciones validas con otra forma.
- Solo se evalua en ucraniano; no hay evidencia de transferencia a otros idiomas.
- Licencia "gemma": el uso comercial esta sujeto a los terminos de la licencia Gemma del modelo base, que deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion en enunciados ambiguos o con datos numericos fuera de la ventana de entrenamiento; conviene verificar la respuesta final de forma automatica.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni de mantenimiento.
- La longitud de contexto efectiva para la tarea esta limitada por el max length de 1024 tokens usado en entrenamiento, aunque el modelo base soporte ventanas mayores.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/YakovenkoOlena/mamaylm-4b-uk-math5-qwen-distill-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Competicion Kaggle: ukrainian-school-math-slm-hw4-ucu-ai-2026 (referenciada en la model card; no se proporciona URL directa)
- Repositorio del curso con `hw4lib.py` (referenciado en la model card; no se proporciona URL directa)
