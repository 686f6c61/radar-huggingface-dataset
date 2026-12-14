# princeton-halo/gem4-vla-libero-flow-expert

## Resumen

GEM-4-VLA LIBERO flow expert es un adaptador de accion para robotica manipulada, publicado por el equipo de Princeton Halo como parte de su participacion en la White Circle Halo Competition. No es un modelo de lenguaje autonomo: es un experto de flow matching de 26,78 millones de parametros entrenado para conducir el brazo Franka simulado de LIBERO, montado sobre el release LIBERO-Object de GEM-4-VLA (`takaki99/GEM-4-FT-libero-object`), cuyo backbone Gemma 4 E2B permanece congelado.

El modelo resuelve el problema de generar trayectorias de accion continuas de 7 dimensiones (movimiento del efector final y pinza) en tareas de manipulacion de objetos y de razonamiento espacial. El backbone procesa las imagenes de escena y de muneca, un vector de estado de 8 dimensiones y la instruccion de tarea; el experto lee los estados ocultos tras la capa 15 de 35 y la salida de la cabeza de accion original, y a partir de ahi desruiza los siguientes 8 pasos de accion mediante flow matching.

Su relevancia es doble: por un lado, demuestra que un adaptador pequeno y entrenado en una sola H200 en poco mas de una hora puede competir con releases completos como SmolVLA en los benchmarks LIBERO; por otro, su rendimiento es desigual (39/50 en LIBERO-Object y 35/50 en LIBERO-Spatial), lo que lo convierte en un caso de estudio util sobre el equilibrio entre coste de entrenamiento y robustez en tareas espaciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Experto de flow matching sobre backbone vision-language-action Gemma 4 E2B congelado; 6 capas, anchura 512, 8 cabezas, MLP de 2048, sobre 13 tokens (1 de estado, 4 queries aprendidas, 8 de chunk de accion) |
| Parametros totales | 26.783.751 (solo el experto, en fp32); el backbone Gemma 4 E2B se carga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el experto opera sobre 13 tokens; el backbone no expone contexto de texto en esta configuracion) |
| Tipos de cuantizacion | no disponible (pesos en fp32 para el experto, bf16 para el backbone) |
| Idiomas soportados | no disponible (las instrucciones de tarea proceden de LIBERO, en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`flow_heads.safetensors`) mas `config.json`, `conditioning.json`, `gem4-object-libero-flow.yaml` y `results.json` |

## Arquitectura y entrenamiento

El componente entrenado es un experto de flow matching de 6 capas y anchura 512 con 8 cabezas de atencion y MLP de 2048, que opera sobre una secuencia de 13 tokens: uno de estado, cuatro queries aprendidas y ocho tokens de chunk de accion. El backbone GEM-4-VLA (Gemma 4 E2B, revision `433813a669639fd7eaa83155828e9000ed357d53`) permanece congelado en bf16 y no ejecuta retropropagacion. El experto lee los estados ocultos tras la capa 15 de 35 del backbone (la ultima que calcula sus propias claves y valores) junto con la salida de la cabeza de accion original del release base, y desde ahi desruiza los siguientes 8 pasos de accion del espacio de 7 dimensiones de LIBERO. La revision del modelo base es `2514a287c0d46bef65b86c6b3559294b7bdde310`.

El entrenamiento consistio en un SFT de 3 epocas sobre 108.137 ventanas de accion, 10.140 pasos con batch 32, en una unica GPU H200 durante 1 h 09 min. Se uso AdamW en fp32 con learning rate 3e-4, 100 pasos de warmup y decaimiento coseno hasta 3e-5. Los datos proceden de las demostraciones de LeRobot `lerobot/libero_object_image` (revision `e1e080d7`) y `lerobot/libero_spatial_image` (revision `d86c0b94`); cada episodio coincide accion por accion con una demostracion oficial de LIBERO tras aplicar el filtro no-op de OpenVLA. El split fue 90/10 por tarea con semilla 0: 801 trayectorias de entrenamiento (411 Object, 390 Spatial) y 85 reservadas, de las que se extrajeron 1.514 ventanas de validacion. La perdida de flow matching en validacion bajo de 0,2591 en el paso 500 a 0,1252 en el 10.000 y 0,1262 al final.

## Capacidades

- Generacion de acciones de manipulacion robotica en el espacio de 7 dimensiones de LIBERO (movimiento del efector final y apertura/cierre de pinza).
- Prediccion de chunks de 8 acciones consecutivas por decision mediante flow matching.
- Percepcion multimodal de escena: procesa imagen de escena e imagen de muneca junto con un vector de estado de 8 dimensiones.
- Condicionamiento por instruccion de tarea en lenguaje natural (las instrucciones de LIBERO, en ingles).
- Ejecucion de tareas de manipulacion de objetos (LIBERO-Object): recoger y colocar objetos como salsas, quesos o pudines.
- Ejecucion de tareas de razonamiento espacial (LIBERO-Spatial): relaciones como "entre", "al lado de", "en el cajon superior".
- No soporta tool calling ni function calling: es un adaptador de accion, no un modelo de lenguaje conversacional.
- No soporta agentes multi-paso en el sentido de planificacion simbolica; la unica "planificacion" es la desruizacion iterativa de acciones dentro de un episodio.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues declaradas.

## Casos de uso

- Investigacion en aprendizaje por imitacion: el modelo sirve como referencia reproducible de flow matching sobre un backbone VLA congelado, con receta, datos y curvas de perdida publicados, para comparar variantes de cabeza de accion.
- Benchmarking de VLA en LIBERO: permite evaluar de forma controlada el efecto de sustituir una cabeza de regresion por un experto de flow matching manteniendo el mismo backbone y los mismos datos.
- Prototipado de politicas de manipulacion en simulacion: util para validar pipelines de evaluacion cerrada (robosuite 1.4.0, MuJoCo 3.3.1) antes de invertir en entrenamiento a mayor escala.
- Estudio de tareas espaciales: su comportamiento por tarea en LIBERO-Spatial (por ejemplo, 1/5 en "bowl between the plate and the ramekin") lo hace util para analizar donde falla el razonamiento relacional en politicas de flow matching.
- Base para fine-tuning en dominios cercanos: al ser un adaptador pequeno (26,78 M de parametros) con licencia Apache 2.0, se puede reentrenar sobre nuevos conjuntos de demostraciones con un coste de computo bajo (una GPU H200, algo mas de una hora en el setup original).
- Educacion y divulgacion: como ejemplo didactico de arquitectura VLA con backbone congelado, lectura de estados ocultos intermedios y desruizacion por flow matching.
- Analisis de eficiencia: caso practico para medir cuanto rendimiento se obtiene con un adaptador de 26,78 M de parametros frente a releases completos como SmolVLA, con datos de exito por tarea e intervalos de confianza publicados.

## Benchmarks y rendimiento

Evaluacion cerrada en LIBERO nativo (LIBERO 0.1.0, robosuite 1.4.0, MuJoCo 3.3.1), 10 tareas por suite, estados de inicializacion 0 a 4, 50 episodios por suite, horizontes de 280 pasos (Object) y 220 (Spatial). Muestreo determinista: ruido cero, 10 pasos de Euler, una accion ejecutada por decision, semilla 0.

| Politica | LIBERO-Object | LIBERO-Spatial |
|---|---|---|
| Ministral 3 3B flow expert | 44/50 | 33/50 |
| Neso-4B flow expert | 46/50 | 45/50 |
| GEM-4-VLA flow expert (este modelo) | 39/50 | 35/50 |
| SmolVLA release (`HuggingFaceVLA/smolvla_libero`) | 45/50 | 39/50 |
| GEM-4-VLA LIBERO-Object release con cabeza de regresion (`takaki99/GEM-4-FT-libero-object`) | 47/50 | 0/50 |

Intervalos de confianza Wilson al 95% con 50 episodios: 65-87% en LIBERO-Object y 56-81% en LIBERO-Spatial.

Perdida de flow matching en validacion:

| Paso | 500 | 5.000 | 10.000 | 10.140 (final) |
|---|---|---|---|---|
| Perdida | 0,2591 | 0,1513 | 0,1252 | 0,1262 |

Exitos por tarea en LIBERO-Object (de 5):

| Tarea | Este experto | Estados de init fallidos | SmolVLA | GEM-4 regresion |
|---|---|---|---|---|
| alphabet soup | 3/5 | 2, 3 | 5/5 | 4/5 |
| cream cheese | 5/5 | ninguno | 4/5 | 5/5 |
| salad dressing | 5/5 | ninguno | 5/5 | 5/5 |
| bbq sauce | 5/5 | ninguno | 4/5 | 5/5 |
| ketchup | 2/5 | 0, 1, 3 | 5/5 | 5/5 |
| tomato sauce | 3/5 | 0, 3 | 4/5 | 5/5 |
| butter | 4/5 | 4 | 4/5 | 5/5 |
| milk | 4/5 | 0 | 4/5 | 4/5 |
| chocolate pudding | 3/5 | 3, 4 | 5/5 | 4/5 |
| orange juice | 5/5 | ninguno | 5/5 | 5/5 |

Exitos por tarea en LIBERO-Spatial (de 5):

| Tarea | Este experto | Estados de init fallidos | SmolVLA | GEM-4 regresion |
|---|---|---|---|---|
| bowl between the plate and the ramekin | 1/5 | 0, 1, 2, 3 | 3/5 | 0/5 |
| bowl next to the ramekin | 4/5 | 0 | 5/5 | 0/5 |
| bowl from table center | 3/5 | 2, 3 | 4/5 | 0/5 |
| bowl on the cookie box | 4/5 | 1 | 5/5 | 0/5 |
| bowl in the top drawer of the wooden... | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el experto ocupa unos 107 MB en fp32 (26,78 M de parametros); el backbone Gemma 4 E2B en bf16 anade varios GB. El conjunto cabe holgadamente en GPUs de consumo con 16 GB o mas, aunque no se publican cifras oficiales de VRAM total.
- GPU recomendadas: el entrenamiento se realizo en una H200. Para inferencia, cualquier GPU con suficiente memoria para el backbone en bf16 (RTX 4090, A100, H100) es adecuada; no se especifican requisitos minimos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y tarjetas con 16-24 GB, siempre que el backbone se cargue en bf16; no confirmado por el autor.
- Opciones de despliegue: libreria LeRobot (el repo declara `lerobot` como libreria); el entorno de evaluacion es LIBERO 0.1.0 con robosuite 1.4.0 y MuJoCo 3.3.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de accion.
- Latencia y throughput: no disponibles. El muestreo usa 10 pasos de Euler por decision y ejecuta una accion por decision; no se publican tiempos por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tokens de entrada | LIBERO-Object | LIBERO-Spatial | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GEM-4-VLA flow expert (este modelo) | 26,78 M (experto) + backbone Gemma 4 E2B | 13 tokens en el experto | 39/50 | 35/50 | Apache 2.0 | Hugging Face |
| GEM-4-VLA LIBERO-Object con cabeza de regresion | no disponible | no disponible | 47/50 | 0/50 | no disponible | Hugging Face |
| SmolVLA release (`HuggingFaceVLA/smolvla_libero`) | no disponible | no disponible | 45/50 | 39/50 | no disponible | Hugging Face |
| Neso-4B flow expert | no disponible (4B en el nombre) | no disponible | 46/50 | 45/50 | no disponible | no disponible |
| Ministral 3 3B flow expert | no disponible (3B en el nombre) | no disponible | 44/50 | 33/50 | no disponible | no disponible |

Los tres expertos de flow matching comparten receta, datos y ajustes de muestreo, por lo que la comparativa es directamente atribuible a la eleccion de backbone y a la implementacion del experto. El release de regresion GEM-4 solo fue entrenado en LIBERO-Object, lo que explica su 0/50 en Spatial.

## Limitaciones y advertencias

- Rendimiento desigual: 39/50 en LIBERO-Object y 35/50 en LIBERO-Spatial, por debajo de SmolVLA (45/50 y 39/50) y de Neso-4B (46/50 y 45/50). Con 50 episodios por suite, los intervalos de confianza son amplios (65-87% y 56-81%).
- Tareas espaciales fragiles: falla especialmente en "bowl between the plate and the ramekin" (1/5) y muestra dificultades en tareas con relaciones posicionales complejas.
- Dependencia del backbone: el experto solo funciona junto con la revision exacta de GEM-4-VLA (`2514a287c0d46bef65b86c6b3559294b7bdde310`) y Gemma 4 E2B (`433813a669639fd7eaa83155828e9000ed357d53`); cambiar cualquiera de las dos invalida el condicionamiento registrado en `conditioning.json`.
- Entrenado exclusivamente en simulacion LIBERO: no hay evidencia de transferencia a un robot real ni a otros entornos; el espacio de accion y las observaciones estan fijados a LIBERO.
- Idiomas: las instrucciones de tarea son las de LIBERO, en ingles; no se declaran capacidades multilingues.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre un conjunto reducido de demostraciones (801 trayectorias) puede sobreajustar a las distribuciones de objetos y posiciones de LIBERO.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero si en el de acciones fisicamente invalidas o no dirigidas a la tarea cuando el estado se sale de la distribucion de entrenamiento.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el backbone Gemma 4 E2B y el modelo base tienen sus propias condiciones que deben respetarse.
- Cifras de hardware y latencia no publicadas: no hay datos oficiales de VRAM total ni de throughput, lo que complica el dimensionamiento en produccion.
- Fecha de creacion inusual (2026-12-09) y solo 2 descargas y 0 likes en el momento de la consulta: modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/princeton-halo/gem4-vla-libero-flow-expert
- Modelo base: https://huggingface.co/takaki99/GEM-4-FT-libero-object
- Backbone Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B
- Dataset LIBERO-Object: https://huggingface.co/datasets/lerobot/libero_object_image
- Dataset LIBERO-Spatial: https://huggingface.co/datasets/lerobot/libero_spatial_image
- Release SmolVLA LIBERO: https://huggingface.co/HuggingFaceVLA/smolvla_libero
- Paper de referencia (arXiv 2306.03310): https://arxiv.org/abs/2306.03310
- Repositorio LeRobot: https://github.com/huggingface/lerobot
