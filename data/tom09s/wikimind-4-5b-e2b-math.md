# Tom09S/WikiMind-4-5B-E2B-Math

## Resumen

WikiMind-4-5B-E2B-Math es un ajuste fino especializado en matematicas del modelo WikiMind-4-5B-E2B-small, desarrollado por Tom09S, un estudiante frances. Se trata de un modelo compacto de aproximadamente 5.123 millones de parametros totales, con una arquitectura de tipo Mixture of Experts (MoE) que activa alrededor de 2.000 millones de parametros durante la inferencia, segun declara el autor. El modelo parte de la familia Gemma 4 (etiqueta gemma4) y esta disenado para resolver problemas matematicos razonando paso a paso y entregando la respuesta final dentro de la etiqueta de formato boxed.

El problema que aborda es el razonamiento matematico fiable en un tamano reducido: el ajuste supervisado con LoRA busca mejorar el rendimiento en MATH-500 y forzar un formato de respuesta consistente, a la vez que mantiene la identidad conversacional del modelo base y su funcionamiento en frances. Segun la model card, la version v2 incrementa la precision en MATH-500 del 38,8 % del modelo de partida al 49,4 % (correccion tolerante) y eleva la proporcion de respuestas que se cierran por si solas del 59 % al 87 %.

Es relevante ahora porque demuestra que un modelo de ~5B totales y ~2B activos puede alcanzar resultados competitivos en tareas de matematica con un coste de entrenamiento modesto (dos GPU T4), lo que lo hace atractivo para despliegues con recursos limitados. La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no verificados independientemente se senalan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (etiqueta gemma4), segun model card |
| Parametros totales | 5.123.178.051 (dato real de safetensors) |
| Parametros activos | ~2.000 millones (aprox., segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (version cuantizada publicada en repo aparte); pesos principales en 16 bits |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo se construye sobre WikiMind-4-5B-E2B-small, que a su vez se etiqueta como gemma4 y se presenta como un modelo MoE de aproximadamente 5B parametros totales y ~2B activos en inferencia. La model card no detalla la composicion exacta de expertos ni la longitud de contexto nativa; estos datos no estan disponibles. El pipeline declarado es text-generation, aunque las etiquetas incluyen image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, no confirmadas en la documentacion.

El entrenamiento consistio en un ajuste fino supervisado (SFT) con LoRA de rango 64 y alpha 64 sobre una base cargada en 4 bits, con el adaptador posteriormente fusionado en 16 bits. Se uso un batch efectivo de 16, learning rate de 7e-5 en la v2 y dos GPU T4. El proceso tuvo dos etapas: la v1 se detuvo en el paso 907 y la v2 reanudo desde esos pesos hasta completar 1995 pasos adicionales (unos 2900 pasos totales). Antes de la reanudacion se aplico una "caza de errores": el modelo v1 resolvio 320 problemas de GSM8K (train) y 477 de MATH (train), y las 99 respuestas erroneas de GSM8K y 267 de MATH (incluidas 73 respuestas nunca terminadas) se reentrenaron con su solucion de referencia. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en frances e ingles, con identidad propia declarada (se presenta como WikiMind, creado por Tom).
- Razonamiento matematico paso a paso, con respuesta final en formato boxed.
- Mayor tasa de respuestas que se cierran por si solas (87 % en MATH-500 segun la model card).
- Soporte de plantilla de chat (apply_chat_template) con opcion enable_thinking=False.
- Capacidad multimodal potencial (etiqueta image-text-to-text), no documentada en detalle.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta modo thinking explicito mas alla del parametro de plantilla.

## Casos de uso

- Resolucion de problemas matematicos de nivel escolar y preuniversitario: el modelo razona paso a paso y entrega la respuesta en boxed, adecuado para tutoria automatica con temperatura baja (0 a 0,3).
- Asistente educativo en frances: su identidad estable y su funcionamiento en frances lo hacen util para plataformas de aprendizaje dirigidas a estudiantes francoparlantes.
- Generacion de soluciones paso a paso para bancos de ejercicios: puede producir cadenas de razonamiento completas que se revisan y se publican como material didactico.
- Despliegue en entornos con recursos limitados: con ~2B parametros activos y version GGUF, puede ejecutarse en CPU o en GPU de consumo para prototipos y demos.
- Evaluacion comparativa de tecnicas de ajuste: sirve como referencia para estudiar el efecto de SFT con LoRA y de la "caza de errores" sobre un modelo base pequeno.
- Investigacion sobre formato de respuesta: util para analizar como el entrenamiento con formato boxed afecta a la precision estricta frente a la tolerante en benchmarks de matematica.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados independientemente). Subconjuntos fijos de 250 problemas de GSM8K (test) y 160 de MATH-500, con intervalo de confianza del 95 %.

| Metrica | Gemma 4 E2B (ref.) | WikiMind 4 (partida) | Math v1 (paso 907) | Math v2 (paso 1995), este modelo |
|---|---|---|---|---|
| GSM8K | 82,4 % ± 4,7 | 78,4 % ± 5,1 | 70,8 % ± 5,6 | 72,4 % ± 5,5 |
| MATH-500, correccion tolerante | 32,5 % ± 7,3 | 38,8 % ± 7,6 | n/d | 49,4 % ± 7,7 |
| MATH-500, estricto (boxed) | 15,0 % ± 5,5 | 17,5 % ± 5,9 | 50,6 % ± 7,7 | 48,8 % ± 7,7 |
| Respuestas en boxed (MATH-500) | 15 % | 15 % | 84 % | 87 % |
| Respuestas terminadas por si solas (MATH-500) | 64 % | 59 % | 84 % | 87 % |
| Longitud media de respuesta (MATH-500) | 2370 car. | 2467 car. | 1252 car. | 1049 car. |

Por nivel de dificultad (MATH-500, estricto):

| Modelo | Niv. 1 | Niv. 2 | Niv. 3 | Niv. 4 | Niv. 5 | Niv. 4 + 5 |
|---|---|---|---|---|---|---|
| Gemma 4 E2B (ref.) | 5/11 | 7/34 | 7/31 | 2/43 | 3/41 | 5/84 |
| WikiMind 4 (partida) | 3/11 | 9/34 | 8/31 | 5/43 | 3/41 | 8/84 |
| Math v1 (paso 907) | 11/11 | 24/34 | 21/31 | 15/43 | 10/41 | 25/84 |
| Math v2 (paso 1995) | 11/11 | 19/34 | 19/31 | 16/43 | 13/41 | 29/84 |

El autor senala que v1 y v2 son estadisticamente indistinguibles en estricto (50,6 % frente a 48,8 %, con ±7,7 puntos), que v2 es algo mas fiable en niveles 4 y 5 y que v1 es algo mejor en niveles 2 y 3. El modelo retrocede en GSM8K respecto al punto de partida (78,4 % a 72,4 %).

## Requisitos de hardware

- VRAM estimada para inferencia: en 16 bits, alrededor de 10-11 GB solo para pesos (5.123 millones de parametros); en 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: el autor entreno con dos T4; para inferencia en 16 bits se recomienda una GPU con 12-16 GB o mas (RTX 4080/4090, A10, L4). Para versiones GGUF cuantizadas, GPU de consumo con 6-8 GB o incluso CPU.
- Cabe en GPU de consumo: si, con cuantizacion GGUF o 4 bits; en 16 bits completo requiere al menos 12 GB.
- Opciones de despliegue: transformers (dtype auto, device_map auto), llama.cpp mediante los ficheros GGUF del repo Tom09S/WikiMind-4-5B-E2B-Math-GGUF. No se documenta soporte especifico de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K / MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WikiMind-4-5B-E2B-Math | 5,12B totales / ~2B activos | no disponible | 72,4 % / 49,4 % (tol.) | Apache 2.0 | Hugging Face |
| WikiMind-4-5B-E2B-small (base) | 5,12B totales / ~2B activos | no disponible | 78,4 % / 38,8 % (tol.) | Apache 2.0 | Hugging Face |
| Gemma 4 E2B (referencia del autor) | no disponible | no disponible | 82,4 % / 32,5 % (tol.) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Retroceso en aritmetica basica: GSM8K baja de 78,4 % a 72,4 % respecto al modelo de partida, segun el propio autor.
- Resultados no verificados: todas las metricas son declaradas por el autor y no han sido validadas de forma independiente.
- Diferencias entre v1 y v2 dentro del ruido de medida: la mejora de la v2 no es estadisticamente significativa en MATH-500 estricto.
- Dependencia del formato: la precision estricta depende de que la respuesta se emita en boxed; sin la instruccion explicita el rendimiento puede variar.
- Idiomas limitados: solo frances e ingles documentados; el castellano no esta soportado oficialmente.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad fuera de matematicas; el modelo puede generar razonamientos plausibles pero incorrectos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- Longitud de contexto no documentada, lo que limita la planificacion de despliegues con entradas largas.
- Capacidades multimodales sugeridas por etiquetas pero no documentadas; no asumir su funcionamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-Math
- Version GGUF: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-Math-GGUF
- Modelo base: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-small
