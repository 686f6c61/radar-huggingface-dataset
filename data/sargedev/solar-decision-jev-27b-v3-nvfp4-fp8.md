# SargeDev/Solar-Decision-JEV-27B-V3-NVFP4-FP8

## Resumen

Solar-Decision-JEV-27B-V3-NVFP4-FP8 es una cuantizacion NVFP4/FP8 del modelo Solar-Decision-JEV-27B-V3, un ajuste fino de tipo LoRA (r32, alpha 64) sobre el backbone abliterado huihui-ai/Huihui-Qwen3.8-27B-abliterated. Lo desarrolla SargeDev y su proposito no es la generacion de texto libre al uso, sino la emision de decisiones tipadas: el modelo realiza un unico prefill con `max_tokens=1` y la decision se lee como log-probabilidades sobre los tokens de las opciones disponibles. Esto lo convierte en un clasificador generativo autocontenido, sin cabeza separada que ejecutar en produccion.

La version V3 introduce dos cambios respecto a V2: entrena sobre la union de los corpus jev-distill-corpus-v3 y solar-decisions-corpus-v4 (764.626 filas, 90 dominios) y anade `lm_head` a los modulos objetivo del LoRA, de modo que la geometria del vocabulario de salida de la cabeza de decision se entrena junto con el resto. El merge se realizo en el paso 2184.

El modelo cuenta con 27.320.697.856 parametros (27,3 mil millones) y se distribuye bajo licencia Apache 2.0. Es relevante para quienes necesitan decisiones con estructura tipada (choice, score, noul) servidas desde un unico modelo, con la advertencia de que la calibracion de probabilidades se ha degradado en V3 respecto a V2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8), con LoRA r32/alpha 64 fusionado sobre atencion, MLP y `lm_head` |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4-FP8 (esta version); escalera GGUF de 11 cuantizaciones (f16, Q2_K a Q8_0) en el repo hermano; pesos bf16 fusionados en el repo original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4/FP8); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de un transformer decoder-only de la familia Qwen3.8 con 27,3 mil millones de parametros, sobre el que se aplica un LoRA de rango 32 y alpha 64. A diferencia de V2, que solo ajustaba atencion y MLP, V3 incluye `lm_head` entre los modulos objetivo, lo que permite entrenar la geometria del vocabulario de salida de la cabeza de decision. El adaptador se fusiono en el paso 2184 del entrenamiento.

Los datos de entrenamiento son la union de jev-distill-corpus-v3 y solar-decisions-corpus-v4: 764.626 filas repartidas en 90 dominios. La componente solar-decisions-v4 aporta las filas de forma de decision y verbalizador de estilo r32, mientras que jev-distill-corpus-v3 actua como corpus de destilacion. El backbone huihui-ai es una variante abliterada, es decir, con las direcciones de rechazo eliminadas. La model card menciona que se conservan los tensores del drafter MTP/nextn, lo que habilita decodificacion especulativa en llama.cpp. El mecanismo de decision tipada (cabeza de 24 slots, calibracion y `serve_decide.py`) procede de AutoTrust AI.

## Capacidades

- Decision tipada: emite decisiones `choice`, `score` y `noul` mediante un unico prefill con `max_tokens=1`, leidas como log-probabilidades sobre los tokens de las opciones.
- Clasificacion con ranking: la metrica de choice top-1 alcanza 0,833 y score top-1 0,794 en el banco de evaluacion del autor.
- Deteccion de opcion nula (`noul`): AUROC de 0,988 y top-1 de 0,939.
- Generacion de texto conversacional: los pesos fusionados en bf16 sirven tambien para chat de uso diario, segun la model card.
- Decodificacion especulativa: los tensores del drafter MTP/nextn se conservan y funcionan en llama.cpp.
- Sin censura (abliterated): el backbone ha eliminado los comportamientos de rechazo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de decisiones en pipelines: dado un conjunto de opciones discretas, el modelo devuelve la opcion mas probable y su log-probabilidad en un solo paso de inferencia, lo que permite clasificar peticiones o intenciones con latencia de un token.
- Puntuacion de candidatos: la salida `score` permite ordenar alternativas (respuestas, documentos, propuestas) asignando una puntuacion derivada de las log-probabilidades, util en sistemas de ranking ligeros.
- Filtrado con opcion nula: la salida `noul` con AUROC de 0,988 sirve para descartar entradas que no encajan en ninguna categoria conocida antes de pasarlas a un modelo mayor.
- Chat autocontenido en produccion: los pesos bf16 fusionados permiten servir conversacion general desde el mismo artefacto, sin depender de un segundo modelo para el dialogo.
- Despliegue en vLLM para decisiones: la ruta de decision requiere los logprobs por token que vLLM devuelve, por lo que encaja en servicios de clasificacion de alta concurrencia sobre GPU.
- Inferencia en hardware de consumo con GGUF: la escalera GGUF (Q4_K_M de 15,65 GiB) permite ejecutar el modelo en llama.cpp para chat en equipos con VRAM limitada, aunque no para la ruta de decisiones.
- Evaluacion de sesgos y robustez en entornos de investigacion: al ser abliterado y Apache 2.0, se puede auditar y modificar libremente para estudiar el efecto de la eliminacion de rechazos en tareas de decision.

## Benchmarks y rendimiento

Resultados del banco del autor (27.695 filas, mismo harness, cabeza y calibracion en todas las columnas):

| Metrica | V2 (r32+1894) | V3 (paso 2184) | Referencia r32-alone | Umbral AutoTrust |
|---|---|---|---|---|
| choice top-1 | 0,571 | 0,833 | 0,869 | 0,904 |
| score top-1 | 0,567 | 0,794 | no disponible | 0,891 |
| noul AUROC | 0,962 | 0,988 | 0,992 | 0,996 |
| noul top-1 | 0,879 | 0,939 | no disponible | no disponible |
| choice ECE | 0,021 | 0,167 | no disponible | no disponible |

Rendimiento de inferencia en llama-bench (GB10, build CUDA, `-ngl 99`, pp512 / tg128):

| Cuantizacion | Tamano | pp512 | tg128 |
|---|---|---|---|
| Q4_K_M | 15,65 GiB | 865,94 | 12,80 |
| Q8_0 | 27,04 GiB | 818,03 | 8,38 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para esta cuantizacion NVFP4-FP8: aproximadamente 29 GB segun el tamano del repo (30,1 GB), por lo que requiere GPU de 32 GB o mas (A100 40 GB, H100, L40S) para inferencia comoda.
- Pesos bf16 fusionados: 52 GB en 19 shards, lo que exige 80 GB de VRAM (A100 80 GB, H100 80 GB) o reparto en multiples GPU.
- Cuantizaciones GGUF: Q4_K_M ocupa 15,65 GiB y Q8_0 27,04 GiB; la primera cabe en GPU de consumo de 16-24 GB (RTX 4090, RTX 4080) y la segunda en RTX 4090 de 24 GB con holgura limitada.
- Opciones de despliegue: vLLM para la ruta de decisiones (necesita logprobs por token), llama.cpp y Ollama para chat con GGUF. La model card advierte explicitamente que llama.cpp no sirve para decisiones.
- Throughput medido en llama-bench: 865,94 tokens/s de prefill y 12,80 tokens/s de generacion con Q4_K_M; 818,03 y 8,38 respectivamente con Q8_0.
- Latencia de decision: al ser un unico prefill con `max_tokens=1`, la latencia depende de la longitud del prompt y del coste del prefill, no de la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solar-Decision-JEV-27B-V3 (esta cuantizacion) | 27,3 mil millones | no disponible | choice top-1 0,833; noul AUROC 0,988 | Apache 2.0 | Hugging Face (NVFP4-FP8, bf16, GGUF) |
| Solar-Decision-JEV-27B (V2) | 27,3 mil millones | no disponible | choice top-1 0,571; noul AUROC 0,962 | Apache 2.0 | Hugging Face |
| JEV-27B-Uncensored (r32-alone) | 27,3 mil millones | no disponible | choice top-1 0,869; noul AUROC 0,992 | no disponible | Hugging Face |
| Arete-27B-Uncensored-V2 | 27,3 mil millones | no disponible | sesgo afirmativo 36,7 % a 3,3 % de falsos positivos; recall 100 % | no disponible | Hugging Face |

La comparativa se limita a la propia familia del autor; no se dispone de datos de modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Calibracion degradada: el ECE de choice sube de 0,021 en V2 a 0,167 en V3, lo que indica exceso de confianza en filas dificiles. Para probabilidades calibradas, el autor recomienda r32-alone (SargeDev/JEV-27B-Uncensored).
- Por debajo del umbral en precision top-1: choice top-1 (0,833) y score top-1 (0,794) no alcanzan el umbral AutoTrust (0,904 y 0,891 respectivamente).
- Esta cuantizacion no fue reevaluada en el banco de la correccion de juicio de noviembre de 2026; el resultado de esa prueba corresponde a Arete-27B-Uncensored-V2, un artefacto distinto.
- Restriccion de despliegue: la ruta de decisiones solo funciona en vLLM; llama.cpp no devuelve los logprobs por token necesarios. Los GGUF sirven para chat, no para decisiones.
- Modelo abliterado: la eliminacion de las direcciones de rechazo incrementa el riesgo de generar contenido inapropiado o danino sin filtros, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles; no se puede garantizar cobertura multilingue ni ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en dominios fuera de los 90 del corpus de entrenamiento.
- Sin datos de benchmarks generalistas (MMLU, HumanEval, GSM8K) que permitan situar el modelo frente a alternativas externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/Solar-Decision-JEV-27B-V3-NVFP4-FP8
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Cuantizaciones GGUF: https://huggingface.co/SargeDev/Solar-Decision-JEV-27B-V3-GGUF
- Referencia r32-alone: https://huggingface.co/SargeDev/JEV-27B-Uncensored
- Correccion de juicio (Arete-27B-Uncensored-V2): https://huggingface.co/SargeDev/Arete-27B-Uncensored-V2
- Corpus de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Corpus de decisiones: https://huggingface.co/datasets/SargeDev/solar-decisions-corpus-v4
- Video de referencia "Morgan's Code": https://youtu.be/zOd9I4APpfE
