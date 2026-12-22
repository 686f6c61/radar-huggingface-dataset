# Tugrases/trenet-plus-v4-mini

## Resumen

trenet+-v4-mini es un modelo de lenguaje conversacional en turco de 46,5 millones de parametros, entrenado desde cero por el autor Tugrases y publicado bajo licencia MIT. Se trata de un decoder-only Transformer de 14 capas con dimension 512 y FFN con activacion ReLU², disenado como experimento de investigacion para explorar el rendimiento de modelos de lenguaje muy pequenos en turco. Es el doble de grande que su predecesor trenet+-v4-nano (23M) y fue entrenado en un unico equipo domestico con una sola GPU.

El modelo resuelve tareas basicas de conversacion cotidiana en turco: mantener memoria a corto plazo dentro de la conversacion (nombres, ciudades, preferencias), realizar operaciones aritmeticas simples, calcular porcentajes, resolver problemas verbales de un paso y responder preguntas sencillas de calendario. Su relevancia radica en que demuestra que es posible entrenar un modelo conversacional funcional en turco con recursos muy limitados, aunque con un techo de capacidad muy bajo.

El autor advierte explicitamente de que se trata de un experimento y desaconseja su uso en tareas serias. Con un contexto de 2048 tokens, un tokenizador BPE de 8192 tokens y un entrenamiento de aproximadamente 9500 millones de tokens, el modelo se situa en el rango de los modelos ultrapequenos que sirven como banco de pruebas para tecnicas de entrenamiento y evaluacion en lenguas de recursos medios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (trenet4): 14 capas, dimension 512, FFN con ReLU² |
| Parametros totales | 46.473.576 (46,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica que funciona en CPU) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only denominada trenet4, con 14 capas, dimension de modelo de 512 y una red feed-forward con activacion ReLU². El tokenizador es un BPE byte-level especifico para turco con un vocabulario de 8192 tokens, lo que reduce el tamano del embedding y permite trabajar con un presupuesto de parametros muy ajustado.

El entrenamiento consta de una fase de preentrenamiento con aproximadamente 9500 millones de tokens y una fase posterior de ajuste fino supervisado orientada a conversacion multiturno y adquisicion de habilidades basicas (aritmetica, memoria conversacional). El autor no publica detalles sobre la composicion del dataset ni sobre el uso de tecnicas como RLHF o DPO. El modelo base sin ajuste conversacional esta disponible como trenet+-v4-mini-base. El entrenamiento se realizo en un entorno domestico con una unica GPU, lo que condiciona tanto el presupuesto de computo como el tamano final del modelo.

## Capacidades

- Generacion de texto conversacional en turco para charlas breves y cotidianas, con respuestas de tono empatico.
- Memoria conversacional a corto plazo: recuerda nombres, ciudades y preferencias mencionadas durante la conversacion.
- Aritmetica basica de cuatro operaciones, calculo de porcentajes y problemas verbales de un solo paso.
- Preguntas sencillas de ordenacion y calculo de dias de la semana.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al turco; no hay evidencia de soporte de otros idiomas.
- No dispone de modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Chatbot de proposito general en turco para prototipos educativos: el modelo mantiene el hilo de una conversacion breve y recuerda datos basicos como el nombre del usuario, gracias a su ventana de 2048 tokens y a su ajuste para memoria conversacional.
- Asistente de calculo aritmetico elemental en aplicaciones turcas: puede resolver operaciones de cuatro reglas, porcentajes y problemas verbales de un paso, lo que lo hace adecuado para demos de calculo simple en interfaces de voz o texto.
- Banco de pruebas para investigacion en modelos pequenos en turco: su tamano reducido (46,5 M) y su licencia MIT permiten usarlo como linea base para comparar tecnicas de tokenizacion, arquitectura o ajuste fino en lenguas de recursos medios.
- Entrenamiento y evaluacion de tecnicas de destilacion: al ser un modelo diminuto entrenado desde cero, sirve como alumno para experimentos de destilacion desde modelos mayores en turco.
- Aplicacion de escritorio o embebida sin GPU: el autor indica que el modelo funciona en CPU, lo que permite integrarlo en demos locales, notebooks o dispositivos con recursos muy limitados.
- Ejercicios docentes de evaluacion de modelos: los benchmarks publicados (XCOPA-TR, HellaSwag-TR, TurkishMMLU, etc.) permiten usarlo en asignaturas de PLN para ilustrar el comportamiento de modelos por debajo del umbral de paridad con el azar.

## Benchmarks y rendimiento

Resultados comparativos publicados por el autor (0-shot / 5-shot, exactitud en %, evaluacion por log-probabilidad):

| Benchmark | Azar | v4-nano-base | v4-nano | v4-mini-base | v4-mini |
|---|---:|---:|---:|---:|---:|
| XCOPA-TR | 50,0 | 54,6/54,6 | 55,0/54,6 | 56,0/55,8 | 58,4/57,2 |
| HellaSwag-TR | 25,0 | 26,6/26,0 | 25,4/25,5 | 28,2/28,0 | 28,2/27,3 |
| WinoGrande-TR | 50,0 | 49,6/48,5 | 47,1/47,7 | 47,0/49,4 | 46,9/47,7 |
| ARC-Challenge-TR | 25,0 | 26,5/25,0 | 24,9/24,3 | 25,8/24,4 | 26,3/26,5 |
| ARC-Easy-TR | 25,0 | 36,1/37,7 | 33,4/35,9 | 36,6/39,4 | 35,8/36,8 |
| PIQA-TR | 50,0 | 58,0/57,8 | 56,9/55,8 | 59,4/58,8 | 57,3/58,1 |
| Belebele-TR | 25,0 | 31,7/31,7 | 29,9/29,9 | 31,0/31,0 | 30,2/30,2 |
| TurkishMMLU | 20,0 | 19,8/20,4 | 20,6/20,3 | 20,7/21,7 | 20,1/21,6 |
| Media (8) | 33,8 | 37,9/37,7 | 36,7/36,8 | 38,1/38,6 | 37,9/38,2 |

Comparativa con versiones anteriores (0-shot):

| Benchmark | v1.5 (25M) | v2.5 (55M) | v4-nano (23M) | v4-mini (46M) |
|---|---:|---:|---:|---:|
| XCOPA-TR | 54,4 | 57,2 | 55,0 | 58,4 |
| HellaSwag-TR | 25,4 | 29,1 | 25,4 | 28,2 |
| WinoGrande-TR | 49,5 | 48,7 | 47,1 | 46,9 |
| ARC-Challenge-TR | 24,3 | 26,2 | 24,9 | 26,3 |
| Belebele-TR | 30,3 | 30,3 | 29,9 | 30,2 |
| TurkishMMLU | 18,3 | 19,3 | 20,6 | 20,1 |
| Media (6) | 33,7 | 35,1 | 33,8 | 35,0 |

Pruebas internas del autor:

| Test | v4-nano (23M) | v4-mini (46M) |
|---|---:|---:|
| Test de chat de un turno (/190) | 105 | 114 |
| Test de chat multiturno (/44) | 23 | 25 |
| Test mixto de 1098 preguntas | 44,3 % | 48,0 % |
| Seguimiento de instrucciones (IFEval-TR, estricto) | 23,4 % | 22,6 % |
| GSM8K-TR (200 preguntas) | 2,5 % | 3,0 % |

El propio autor senala que la diferencia en el test de 1098 preguntas es pequena y se basa en una unica medicion. En los benchmarks abiertos, todos los modelos de este tamano se situan cerca del nivel de azar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (46,5 M de parametros ocupan unos 186 MB en fp32; el repo pesa 0,2 GB). En fp16 o int8 el consumo es aun menor.
- GPU recomendadas: cualquier GPU consumer, incluso las mas antiguas, es suficiente; el modelo no requiere GPU dedicada.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) y en iGPU.
- El autor indica que funciona en CPU sin GPU.
- Opciones de despliegue: el autor proporciona un script chat.py basado en torch, tokenizers y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al estar en safetensors con tokenizador propio, la integracion en esos motores requeriria conversion y configuracion adicional.
- Latencia y throughput: no disponibles. Dado el tamano, se espera una generacion muy rapida incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| trenet+-v4-mini | 46,5 M | 2048 | MIT | Hugging Face |
| trenet+-v4-nano | 23 M | no disponible | MIT | Hugging Face |
| trenet+-v2.5 | 55 M | no disponible | MIT | Hugging Face (segun el autor) |
| trenet+-v4-mini-base | 46,5 M | no disponible | MIT | Hugging Face |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada. La comparativa se limita a las versiones del mismo autor, donde v4-mini supera a v4-nano en la mayoria de tests de chat y en la media de benchmarks abiertos, aunque con diferencias pequenas y algunas regresiones (WinoGrande-TR, IFEval-TR).

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un experimento de investigacion y desaconseja su uso en tareas serias.
- Riesgo alto de alucinacion: el modelo no es una fuente fiable de conocimiento y tiende a inventar respuestas con tono seguro en preguntas de cultura general.
- Debilidad para decir "no lo se": no corrige premisas erroneas en las preguntas.
- Rendimiento muy bajo en matematicas multi-paso (GSM8K-TR: 3,0 %), deteccion de patrones, conteo de silabas y lectura de codigo.
- Pueden aparecer caracteres corruptos o palabras pegadas en algunas respuestas.
- Seguimiento de instrucciones debil (IFEval-TR estricto: 22,6 %).
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta turco; no hay evidencia de capacidades en otros idiomas.
- En benchmarks abiertos de este tamano los resultados estan cerca del nivel de azar, por lo que no deben interpretarse como capacidades solidas.
- Licencia MIT: permite uso comercial, pero el autor desaconseja su uso en produccion por la baja fiabilidad.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-mini
- Modelo base: https://huggingface.co/Tugrases/trenet-plus-v4-mini-base
