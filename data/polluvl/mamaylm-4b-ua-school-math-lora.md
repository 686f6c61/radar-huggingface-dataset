# polluvl/MamayLM-4B-ua-school-math-lora

## Resumen

MamayLM-4B-ua-school-math-lora es un adaptador LoRA publicado por el usuario polluvl sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante ajustada para ucraniano de Gemma 3 de 4.000 millones de parametros. El adaptador especializa el modelo en la resolucion paso a paso de problemas matematicos de enunciado verbal correspondientes a quinto curso de primaria en ucraniano, con un formato de respuesta que termina en la linea "Відповідь: <numero>". Fue desarrollado como entrega para la competicion Kaggle UCU AI 2026 HW4.

El interes tecnico del artefacto no reside en la arquitectura, que hereda integramente del modelo base, sino en la metodologia de generacion de datos: 2.727 ejemplos de entrenamiento construidos a partir de 1.220 problemas reales del conjunto de entrenamiento de la competicion y 1.740 problemas sinteticos generados por codigo con respuestas calculadas de forma exacta. Las soluciones fueron destiladas del modelo abierto Qwen/Qwen3-4B en modo sin razonamiento, con filtrado estricto por coincidencia exacta de la respuesta final y por idioma ucraniano.

El resultado reportado por el autor es un salto en exact match del 81,0 % al 96,7 % sobre una particion de validacion fija de 306 problemas, lo que ilustra el rendimiento que puede alcanzar un ajuste QLoRA de bajo rango (r=16) entrenado en una unica GPU NVIDIA T4 cuando el dominio esta bien acotado y los datos estan cuidadosamente filtrados. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 de 4B |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 16; el modelo base es de 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3-4B); el entrenamiento uso max length 1024 |
| Tipos de cuantizacion | Entrenado en 4 bits (QLoRA); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un Gemma 3 de 4B ajustado para ucraniano. El entrenamiento emplea QLoRA con Unsloth: el modelo base se carga en 4 bits, se insertan adaptadores LoRA de rango 16 y alpha 16 con dropout 0 sobre las capas de atencion y MLP del modelo de lenguaje, dejando congelado el torre de vision. La perdida se calcula exclusivamente sobre la respuesta del asistente. La configuracion es de 2 epocas, learning rate 0,0002 con schedule lineal y warmup del 5 %, batch efectivo de 16, AdamW de 8 bits, longitud maxima de 1024 tokens y semilla 42, todo sobre una unica NVIDIA T4. La perdida final de entrenamiento fue de 0,0736.

El conjunto de datos consta de 2.727 ejemplos. Los problemas provienen en un 80 % (1.220 filas) de la particion fit del train.csv de la competicion, con split estratificado por habilidad y semilla 42; el 20 % restante (306 filas) se reservo como validacion y nunca se uso en entrenamiento. A ello se anaden 1.740 problemas sinteticos, 60 por cada una de las 29 habilidades, generados por codigo Python con numeros aleatorios nuevos y respuestas calculadas exactamente por el propio codigo, eliminando cualquier enunciado identico a los de train o test. Las soluciones fueron redactadas en ucraniano por Qwen/Qwen3-4B en modo sin razonamiento como modelo profesor, y solo se conservaron aquellas cuya respuesta final coincidia exactamente con la conocida y superaban un filtro de idioma ucraniano, con hasta cuatro reintentos adicionales a temperatura 0,7. No se emplearon modelos propietarios. El prompt de usuario es fijo: "Ти уважний учитель математики для 5 класу." seguido de la instruccion cot y "Задача: <enunciado>".

## Capacidades

- Resolucion paso a paso de problemas matematicos de enunciado verbal de nivel de quinto curso de primaria en ucraniano.
- Generacion de cadenas de razonamiento (CoT) explicitas antes de la respuesta final.
- Formato de salida controlado: la ultima linea sigue el patron "Відповідь: <numero>", lo que facilita el parseo automatico.
- Cobertura de 29 habilidades matematicas distintas, segun la estratificacion del conjunto de datos de la competicion.
- Capacidad multilingue limitada: el adaptador esta especializado en ucraniano; no se documenta comportamiento en otros idiomas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el razonamiento multi-paso se limita al dominio aritmetico entrenado.
- Modo thinking explicito: no disponible (el profesor generador uso modo sin razonamiento de Qwen3-4B).
- Vision: el modelo base Gemma 3-4B incluye torre de vision, pero quedo congelada durante el entrenamiento y no se documenta su uso en este adaptador.

## Casos de uso

- Evaluacion automatica de tareas escolares: el adaptador produce una linea final parseable con la respuesta numerica, lo que permite corregir ejercicios de forma automatica comparando contra la solucion esperada en una plataforma educativa.
- Tutoria de matematicas para primaria en ucraniano: el modelo genera explicaciones paso a paso adecuadas a un alumno de quinto curso, utiles en un asistente conversacional educativo.
- Generacion de material didactico: dado un generador de enunciados, el adaptador puede producir soluciones detalladas para poblar bancos de ejercicios con explicaciones en ucraniano.
- Investigacion sobre destilacion de datos: sirve como caso de estudio reproducible de como un modelo profesor abierto (Qwen3-4B) mas filtrado exacto de respuestas permite especializar un modelo de 4B con una sola T4.
- Prototipado de pipelines de evaluacion matematica: el formato de salida fijo simplifica la integracion en scripts de benchmark y en comparaciones de modelos sobre el mismo conjunto de validacion.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 4B cuantizable, puede servirse en GPUs de consumo para aplicaciones de nicho en ucraniano sin infraestructura dedicada.
- Base para futuros ajustes de dominio: el adaptador puede combinarse con otros LoRA o servir de punto de partida para ampliar a otros niveles educativos o idiomas.

## Benchmarks y rendimiento

| Modelo | Exact match en validacion (306 problemas) |
|---|---|
| MamayLM-4B base | 0,810 |
| MamayLM-4B + este LoRA | 0,967 |

La evaluacion se realizo con prompt CoT zero-shot, decodificacion greedy y el mismo codigo de inferencia (Unsloth en 4 bits) para ambas filas, sobre la particion de validacion fija de 306 problemas extraidos del train.csv. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,2 GB; el modelo base de 4B en 4 bits requiere aproximadamente 3-4 GB de VRAM, y en FP16 en torno a 8-9 GB (estimacion a partir del tamano del modelo base, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA T4 (16 GB). Para inferencia son suficientes GPUs de consumo como RTX 3060 de 12 GB, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 8 GB de VRAM usando cuantizacion de 4 bits.
- Opciones de despliegue: el adaptador es PEFT y se carga con la libreria peft sobre el modelo base; el autor uso Unsloth para inferencia. No se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI, aunque al tratarse de un adaptador estandar podria fusionarse con el modelo base para su conversion a GGUF (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B + este LoRA | 4B (adaptador r=16) | No disponible | 0,967 exact match en validacion propia | No disponible | Hugging Face (polluvl) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | 0,810 exact match en la misma validacion | No disponible | Hugging Face (INSAIT-Institute) |
| Qwen/Qwen3-4B (profesor) | 4B | No disponible | No evaluado en esta validacion | No disponible | Hugging Face (Qwen) |

La comparacion se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de otros adaptadores especializados en matematicas escolares en ucraniano para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- Dominio muy acotado: el adaptador esta entrenado exclusivamente para problemas de matematicas de quinto curso en ucraniano; su rendimiento fuera de ese ambito no esta documentado y probablemente degrade el comportamiento general del modelo base.
- Riesgo de sobreajuste al formato: el prompt de usuario es fijo y el modelo espera la estructura exacta documentada; variaciones en el prompt pueden reducir la precision.
- Evaluacion limitada: el 0,967 de exact match se mide sobre una particion de validacion de 306 problemas extraidos del mismo train.csv de la competicion, no sobre un conjunto externo independiente.
- Riesgo de alucinacion aritmetica: aunque el formato final es parseable, no se garantiza la correccion del razonamiento intermedio; el filtrado de datos se baso en la respuesta final, no en la validez de cada paso.
- Sesgos: no documentados por el autor; al entrenarse con datos sinteticos y un profesor abierto, puede heredar sesgos de Qwen3-4B en la redaccion de las soluciones.
- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido; ademas, los terminos del modelo base Gemma 3 imponen sus propias restricciones que deben verificarse por separado.
- Idiomas: solo ucraniano; no se documenta soporte de otros idiomas ni comportamiento multilingue.
- Madurez: repositorio con cero descargas y creado en diciembre de 2026, sin mantenimiento ni documentacion adicional mas alla de la model card.
- Uso en produccion: al ser un artefacto de competicion, no se han publicado pruebas de robustez, latencia ni estabilidad a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polluvl/MamayLM-4B-ua-school-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del proyecto (referenciado en la model card como origen de src/hw4_utils.py): no disponible como URL en la informacion proporcionada
- Competicion Kaggle UCU AI 2026 HW4: no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
