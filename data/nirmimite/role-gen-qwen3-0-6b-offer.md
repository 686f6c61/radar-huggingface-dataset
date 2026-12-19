# nirmimite/role-gen-qwen3-0.6b-offer

## Resumen

`role-gen-qwen3-0.6b-offer` es un ajuste fino completo del modelo `Qwen/Qwen3-0.6B` (revision `c1899de`) desarrollado por el usuario nirmimite. Su tarea es extraer un campo descrito en lenguaje natural de una carta de oferta laboral o responder `null` si el campo no esta presente. Se trata de una linea base generativa de investigacion, disenada para compararse con un verificador cross-encoder de 142M parametros (`role-verifier-offer-small`) y medir si el ajuste fino por si solo confiere a un modelo pequeno la selectividad del verificador.

El modelo tiene 596.049.920 parametros y un repositorio de 2,4 GB. Se entreno sobre 12.480 ejemplos derivados de 960 cartas de oferta sinteticas (generador G1, 13 campos), con descripciones de campo disjuntas de las siete descripciones de evaluacion. La salida es una unica linea con formato `valor ||| cita` o `null`, y la puntuacion se obtiene como 1 − P(" null") en el primer token de respuesta.

Es relevante como referencia metodologica: sobre cartas del mismo estilo que el entrenamiento supera al verificador en todas las metricas (recall 0,963, F1 0,972), pero sobre cartas de estilo nuevo o cartas reales de expedientes SEC la transferencia se degrada gravemente (recall 0,179 en dev, F1 0,484 en SEC). El autor lo describe explicitamente como linea base in-distribution, no como extractor desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B` y se somete a ajuste fino completo (no LoRA ni adaptadores). El entrenamiento usa 12.480 ejemplos, uno por par (carta, campo), extraidos de 960 cartas de oferta sinteticas generadas con el generador G1 y 13 campos. Cada ejemplo emplea una descripcion de campo de entrenamiento elegida al azar, disjunta de las siete descripciones usadas en evaluacion.

La perdida se calcula unicamente sobre los tokens de respuesta. La configuracion fue: 1 epoca, learning rate 2e-5 con decaimiento lineal, 50 pasos de warm-up, batch 4 con acumulacion de gradiente 2, semilla 0, pesos en fp32 con autocast bf16, sobre Apple M5 Pro (MPS) durante 6.340 segundos. El codigo de entrenamiento esta en `next_v2/experiment/gen_baseline.py` del repositorio `nlu-regex`.

El prompt tiene la estructura `Document:\n<texto>\n\nField: <descripcion>\nAnswer:`. Solo cuenta la primera linea de la salida; la cita permite localizar el span del valor en la carta mediante `llm_baseline.locate()`. No se menciona uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Extraccion de un campo descrito en lenguaje natural a partir de una carta de oferta laboral.
- Abstencion explicita: devuelve `null` cuando el campo no esta presente, con puntuaciones de primer token en torno a 0,001 en los casos de abstenccion medidos.
- Localizacion del valor extraido mediante una cita corta incluida en la salida (`valor ||| cita`).
- Generacion de texto condicionada a prompt (pipeline `text-generation`).
- Puntuacion de confianza por ejemplo: 1 − P(" null") en el primer token de respuesta.
- No dispone de tool calling, function calling, modo thinking, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles (`language: en`).

## Casos de uso

- Linea base de investigacion en extraccion de informacion: sirve para medir cuanto de la selectividad de un verificador cross-encoder puede replicarse solo con ajuste fino generativo sobre un modelo de 0,6B, usando el mismo conjunto de cartas y descripciones.
- Evaluacion comparativa de pipelines de abstenccion: el modelo permite comparar tasas de falsos positivos en campos ausentes frente a un verificador de 142M y frente a LLMs de 4-9B sin ajustar, con la metrica 1 − P(" null") como senal de confianza.
- Pruebas de robustez a cambio de estilo: al evaluar sobre cartas de un estilo distinto (dev) o cartas reales de expedientes SEC, se observa la caida de recall (0,179 en dev, 0,440 en SEC) y se usa como referencia de cuanto falla la generalizacion out-of-distribution.
- Analisis de localizacion de spans: la cita devuelta en la salida permite probar el modulo `llm_baseline.locate()` del repositorio `nlu-regex` para encontrar la posicion exacta del valor en el documento.
- Estudio de calibracion de umbrales: las puntuaciones de primer token permiten analizar el efecto de umbrales de calibracion (el autor reporta que el umbral 0,999 empeora ambos splits, con recall 0,894 en sintetico y 0,079 en dev).
- Prototipado docente o de laboratorio: con 0,6B parametros y licencia Apache 2.0, es viable ejecutarlo en una GPU de consumo o incluso en hardware Apple con MPS para experimentos reproducibles de extraccion de campos.

## Benchmarks y rendimiento

Resultados medidos localmente por el autor. Los intervalos de confianza del 95 % provienen de bootstrap sobre familias de cartas o documentos.

Test sintetico (generador G2, distinto del de entrenamiento; recall sobre las siete descripciones de evaluacion):

| Sistema | Recall | Peor de 7 descripciones | Falsos positivos en campos ausentes | F1 | Pares de intercambio correctos |
|---|---|---|---|---|---|
| Este modelo, tal cual se devuelve | 0,963 [0,95; 0,97] | 0,948 | 0,013 [0,00; 0,03] | 0,972 [0,96; 0,98] | 751/896 |
| Este modelo, umbral calibrado 0,999 | 0,894 | 0,858 | 0,002 | 0,940 | 546/896 |
| Verificador de 142M (candidatos tipados, t=0,97) | 0,862 | 0,781 | 0,080 | 0,905 | 563/896 |
| qwen3.5:9b, extraccion de carta completa, sin ajustar | 0,960 | 0,937 | 0,185 | 0,953 | 817/896 |

Cartas dev (estilo de escritura distinto, descripcion d1):

| Sistema | Recall | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|
| Este modelo, tal cual se devuelve | 0,179 [0,11; 0,25] | 0,003 | 0,225 |
| Este modelo, umbral calibrado 0,999 | 0,079 | 0,000 | 0,147 |
| Verificador de 142M | 0,388 | 0,010 | 0,451 |
| qwen3.5:9b, extraccion de carta completa | 0,600 | 0,027 | 0,575 |

Cartas de oferta reales de expedientes SEC (20 cartas EX-10 de 8-K, una por empresa, 2017 o posterior, descripcion d1):

| Sistema | Recall | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|
| Verificador de 142M (candidatos tipados, t=0,97) | 0,314 | 0,060 | 0,375 |
| Qwen3-0.6B ajustado, tal cual se devuelve | 0,440 | 0,179 | 0,484 |
| GLiNER2.5-base | 0,497 | 0,762 | 0,424 |
| qwen3.5:9b, extraccion de carta completa | 0,766 | 0,071 | 0,759 |
| gemma4:e4b, extraccion de carta completa | 0,771 | 0,155 | 0,750 |
| qwen3.5:4b, extraccion de carta completa | 0,720 | 0,071 | 0,730 |
| ministral-3:8b, extraccion de carta completa | 0,691 | 0,095 | 0,680 |

El autor senala que la baja recall en dev es abstenccion real, no un fallo de parseo: el modelo responde `null` en 63 de 70 consultas de empleador y 37 de 80 de agencia, con puntuaciones de primer token en torno a 0,001. Tambien indica que aceptar el valor en cualquier ocurrencia en lugar del span etiquetado eleva la recall como maximo 0,14 y no cambia el ranking.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 596M parametros, en bfloat16 los pesos ocupan aproximadamente 1,2 GB, mas el coste de la cache KV y del contexto, que no se detalla.
- GPU recomendadas: no disponible. El autor entreno en Apple M5 Pro con backend MPS y ejecuta inferencia con `transformers` en bfloat16.
- Cabe en GPU de consumo: si, por el tamano del modelo (0,6B), aunque no se indican modelos concretos de GPU.
- Opciones de despliegue: inferencia con `transformers` (`AutoTokenizer`, `AutoModelForCausalLM`, `model.generate`, `do_sample=False`, `max_new_tokens=48`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El unico dato temporal es el entrenamiento completo en 6.340 segundos sobre Apple M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| role-gen-qwen3-0.6b-offer (este) | 596M | no disponible | F1 0,972 en sintetico; 0,225 en dev; 0,484 en SEC | apache-2.0 | Hugging Face |
| role-verifier-offer-small | 142M | no disponible | F1 0,905 en sintetico; 0,451 en dev; 0,375 en SEC | no disponible | Hugging Face |
| Qwen3-0.6B base | 596M | no disponible | no disponible (sin ajuste) | apache-2.0 (heredada) | Hugging Face |
| qwen3.5:9b sin ajustar | 9B (aproximado) | no disponible | F1 0,953 en sintetico; 0,575 en dev; 0,759 en SEC | no disponible | no disponible |

La comparativa se limita a los sistemas evaluados por el autor. Los datos de contexto de los modelos comparados no se proporcionan en la informacion disponible.

## Limitaciones y advertencias

- Un unico experimento: una semilla, un tamano de modelo (0,6B) y solo cartas de oferta (sinteticas, dev y SEC). No se probo en CUAD ni en FCC, documentos entre 10 y 30 veces mas largos que las cartas de entrenamiento.
- Entrenamiento exclusivamente con datos sinteticos: ante un estilo de escritura nuevo el modelo mayoritariamente responde `null`, por lo que debe tratarse como linea base in-distribution y no como extractor desplegable.
- Respuestas no localizables: en calibracion, 319 de 8.736 respuestas no pudieron localizarse en la carta y cuentan como erroneas cuando se aceptan.
- El umbral de calibracion 0,999, derivado de un conjunto de calibracion casi perfecto, degrada el rendimiento en ambos splits; el autor recomienda usar las respuestas tal cual se devuelven.
- Riesgo de falsos positivos en campos ausentes: 0,179 en cartas SEC, superior al del verificador (0,060) y al de qwen3.5:9b (0,071).
- Idioma: solo ingles; no se reporta soporte multilingue.
- Longitud de contexto no documentada; el autor advierte que documentos 10-30 veces mas largos no se evaluaron.
- Etiquetas de las cartas SEC redactadas por Claude y revisadas por el autor, sin segundo anotador.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor desaconseja su uso en produccion por la falta de generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirmimite/role-gen-qwen3-0.6b-offer
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Verificador de referencia: https://huggingface.co/nirmimite/role-verifier-offer-small
- Repositorio de codigo: https://github.com/asadani/nlu-regex
- Informe completo: https://github.com/asadani/nlu-regex/blob/master/next_v2/experi (enlace truncado en la informacion proporcionada)
