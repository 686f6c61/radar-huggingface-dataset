# yixuanzheng/Thinking-Jev-RMT

## Resumen

Thinking-Jev RMT v0.2.0 es un checkpoint de investigacion experimental publicado por el usuario yixuanzheng. No es un modelo completo, sino un adaptador LoRA (r = 16) entrenado sobre Qwen/Qwen3.5-2B, acompanado de 16 vectores de memoria aprendidos y una cabeza escalar de decision. Su objetivo es estudiar razonamiento latente con memoria recurrente: el modelo relee un texto fijo en sucesivas pasadas ("thinking steps") y actualiza su memoria interna sin recibir informacion nueva, hasta que una cabeza de decision puntua las respuestas candidatas.

El modelo esta entrenado exclusivamente con historias sinteticas de intercambio de cajas ("box-swap stories") de hasta 8 intercambios y unos 200 tokens. La version v0.2.0 mejora a v0.1.0 en precision pico sobre historias nunca vistas de 12 y 16 intercambios (0.91 y 0.68 frente a 0.76 y 0.56) y evita el colapso que sufria v0.1.0 a partir del paso 16. El propio autor declara que el checkpoint no supero todos los criterios de preparacion pre-registrados y que no debe usarse como razonador latente de proposito general.

Su relevancia es acotada pero real: sirve como banco de pruebas reproducible para investigacion sobre parada adaptativa (adaptive stopping), memoria recurrente y estados latentes serializables, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r = 16) sobre Qwen/Qwen3.5-2B, con 16 vectores de memoria aprendidos y cabeza escalar de decision |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-2B no se detalla en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el entrenamiento usa historias de unos 200 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft); estados serializables en safetensors |

## Arquitectura y entrenamiento

El sistema combina un adaptador LoRA de rango 16 sobre Qwen/Qwen3.5-2B con un mecanismo de memoria recurrente compuesto por 16 vectores aprendidos. En cada pasada ("pass" o paso de pensamiento latente), el modelo procesa la secuencia `[memory, text, memory]` y produce una nueva memoria de 16 vectores; el texto es identico en todas las pasadas, de modo que no se introduce informacion nueva. La lectura final ("read-out") se realiza con una pasada nueva sobre `[memory, question prompt]`, sin el texto, y cada respuesta candidata se puntua con una cabeza escalar seguida de softmax. Los estados de memoria en profundidades 0...t pueden guardarse, recargarse, continuarse y ramificarse para comparar "parar ahora" frente a "un paso mas".

El entrenamiento se realizo unicamente con historias sinteticas de intercambio de cajas (cinco cajas y cinco objetos, hasta 8 intercambios, unos 200 tokens) y una sola semilla. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica principal es la memoria recurrente con convergencia estable: en v0.2.0 la memoria converge a un estado determinado por el texto y se recupera a 0.975 de precision en 8 pasos tras una perturbacion del 30 % o tras sustituirla por la memoria de otra historia en el paso 24, algo que v0.1.0 no lograba.

## Capacidades

- Razonamiento latente iterativo sobre un texto fijo mediante pasadas sucesivas con memoria recurrente.
- Puntuacion de respuestas candidatas con probabilidades mediante una cabeza escalar y softmax.
- Serializacion, recarga, continuacion y ramificacion de estados de memoria ("stop now" o "think one more pass").
- Parada adaptativa experimental: regla de "dos respuestas consecutivas iguales" y regla basada en confianza (esta ultima sin calibrar).
- Replay exacto prometido para batch size 1 en el mismo tipo de dispositivo y dtype (probado en NVIDIA L40S, bf16).
- No dispone de soporte documentado de tool calling, function calling, uso de agentes, vision, audio ni capacidades multilingues.
- No es un modelo de chat ni de generacion de texto libre: su interfaz es de peticiones Jev con respuestas tipadas y probabilidades.

## Casos de uso

- Investigacion sobre parada adaptativa: el modelo permite comparar reglas de parada (dos respuestas consecutivas iguales frente a confianza >= 0.95 frente a numero fijo de pasos) con estados de memoria guardados y ramificados, gracias a su interfaz de `decide` con profundidades 1..6.
- Reproduccion de experimentos de razonamiento latente: al estar fijada la revision (`revision="v0.2.0"`) y verificarse SHA256SUMS, sirve como punto de partida reproducible para replicar los resultados de las historias box-swap.
- Estudio de estabilidad de memoria recurrente: las pruebas de perturbacion del 30 % y de sustitucion de memoria en el paso 24 permiten medir convergencia y durabilidad de estados latentes en un entorno controlado.
- Analisis de calibracion de confianza: el modelo permite medir el sesgo de la cabeza de decision (temperatura 1.0) y comparar la parada por confianza con la parada por acuerdo, un caso de estudio util para disenar cabezas de decision mejor calibradas.
- Evaluacion de generalizacion fuera de distribucion: las historias de 12 y 16 intercambios, mas largas que cualquier ejemplo de entrenamiento (maximo 8), permiten medir la degradacion de precision con la longitud de la tarea.
- Docencia y formacion en tecnicas PEFT: al ser un adaptador LoRA de 0.1 GB sobre un modelo base de 2B, es un ejemplo manejable para explicar adaptadores, estados serializables y cabezas de decision en un curso o taller.
- No se recomienda su uso en atencion al cliente, generacion de codigo, agentes ni ninguna aplicacion de produccion: el autor declara explicitamente que no se espera transferencia a razonamiento general ni a benchmarks de texto natural.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a historias sinteticas box-swap con cinco cajas y cinco objetos (azar aproximado 0.2), 80 historias por fila. Las historias de 12 y 16 intercambios son mas largas que cualquier ejemplo de entrenamiento (maximo 8).

| Intercambios | Modelo | Paso 1 | Paso 2 | Paso 3 | Paso 6 | Paso 12 | Paso 24 | Paso 48 |
|---|---|---|---|---|---|---|---|---|
| 8 | v0.2.0 | 0.93 | 0.99 | 0.99 | 0.99 | 0.99 | 0.99 | 0.99 |
| 8 | v0.1.0 | 0.96 | 0.94 | 0.95 | 0.96 | 0.88 | 0.23 | 0.20 |
| 12 | v0.2.0 | 0.83 | 0.90 | 0.91 | 0.88 | 0.84 | 0.83 | 0.81 |
| 12 | v0.1.0 | 0.65 | 0.73 | 0.73 | 0.75 | 0.64 | 0.19 | 0.24 |
| 16 | v0.2.0 | 0.49 | 0.64 | 0.68 | 0.63 | 0.65 | 0.64 | 0.65 |
| 16 | v0.1.0 | 0.43 | 0.50 | 0.53 | 0.54 | 0.50 | 0.26 | 0.23 |

Reglas de parada evaluadas en v0.2.0:

| Regla | 8 intercambios (precision, pasos medios) | 12 intercambios | 16 intercambios |
|---|---|---|---|
| Parar cuando dos respuestas consecutivas coinciden | 0.99, 2.1 | 0.90, 2.1 | 0.64, 2.4 |
| Parar con confianza >= 0.95 (sin calibrar) | 0.99, 1.2 | 0.86, 2.0 | 0.63, 3.1 |
| Mejor numero fijo de pasos | 0.99 (2 pasos) | 0.91 (3 pasos) | 0.68 (3 pasos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.1 GB en el repositorio; el modelo base Qwen/Qwen3.5-2B debe cargarse aparte y su huella de VRAM no se detalla en la informacion disponible.
- VRAM estimada para inferencia: no disponible. Cabe esperar que el modelo base de 2B en bf16 requiera del orden de 4-5 GB, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: el autor solo documenta pruebas en NVIDIA L40S en bf16 para el replay exacto, con batch size 1.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. La carga se realiza mediante la libreria `peft` y el modulo `jev_latent.py` incluido en el repositorio, con dependencias fijadas en `requirements.txt`.
- Latencia y throughput: no disponibles. El replay exacto solo se garantiza con batch size 1 en el mismo tipo de dispositivo y dtype.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (investigacion sobre razonamiento latente con memoria recurrente). La unica comparacion documentada es interna, frente a la version anterior del mismo modelo:

| Caracteristica | v0.1.0 | v0.2.0 |
|---|---|---|
| Precision pico, 12 intercambios (nunca entrenados) | 0.76 | 0.91 (+0.15, intervalo 95 % [0.06, 0.25]) |
| Precision pico, 16 intercambios (nunca entrenados) | 0.56 | 0.68 (+0.11, [0.00, 0.23]) |
| Precision tras 48 pasos (8 / 12 / 16 intercambios) | 0.20 / 0.24 / 0.23 (colapso en el paso 16) | 0.99 / 0.81 / 0.65 |
| Ganancia por pensamiento extra (mejor paso menos paso 1) | 0.00 / +0.11 / +0.14, seguida de colapso | +0.06 / +0.09 / +0.19, y se mantiene |
| Interfaz, ficheros y formato de estado | `jev_latent` | Identica (el codigo de v0.1.0 funciona sin cambios) |

## Limitaciones y advertencias

- Ventana util de pensamiento corta: el beneficio de pensar mas llega en los primeros 2-3 pasos; despues la precision se estanca (8 y 16 intercambios) o cae hasta 0.10 en el paso 48 (12 intercambios). Pensar de mas cuesta y no ayuda.
- No hay evidencia de que mas pasos resuelvan problemas mas largos: el analisis del autor indica que una sola pasada ya resuelve la mayor parte de cada problema y los pasos extra solo refinan la respuesta.
- Las historias mas dificiles siguen siendo dificiles: 16 intercambios alcanza un pico de 0.68 y la respuesta cambia entre pasos (0.25 de las historias pasan de correcta a incorrecta y 0.41 de incorrecta a correcta en 48 pasos), por lo que las decisiones de parada son mas ruidosas.
- Confianza sin calibrar (temperatura 1.0): la parada basada en confianza se detiene demasiado pronto en historias de 12 intercambios; la regla de acuerdo en dos respuestas consecutivas rindio mejor en las pruebas del autor. El parametro `calibrated=True` no tiene efecto en esta version.
- Ambito muy estrecho: entrenado solo con historias sinteticas box-swap (maximo 8 intercambios, unos 200 tokens). No se espera transferencia a razonamiento general ni a benchmarks de texto natural.
- Una unica semilla de entrenamiento, lo que limita la robustez estadistica de las conclusiones.
- Estado de publicacion: el autor declara explicitamente que el checkpoint no supero un criterio estricto de "profundidad fiable" ni todos los criterios de preparacion pre-registrados; el veredicto fue "no listo" para uso general.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor desaconseja su uso fuera de investigacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo no genera texto libre, sino que puntua respuestas candidatas, por lo que el riesgo se traslada a la seleccion de candidatos.
- Los estados guardados se niegan a cargar bajo otro modelo (incluido v0.1.0) o con el texto alterado, lo que impide mezclar estados entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/yixuanzheng/Thinking-Jev-RMT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
