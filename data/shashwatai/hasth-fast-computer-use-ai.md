# shashwatai/Hasth-Fast-Computer-Use-AI

## Resumen

Hasth Fast Computer Use AI (v1) es un modelo de vision-lenguaje (VLM) especializado en computer use, es decir, en localizar y apuntar elementos de interfaz grafica (GUI grounding) para automatizar interacciones con el escritorio. Lo desarrolla el usuario de Hugging Face shashwatai como un fine-tune de Qwen/Qwen3.5-4B, un modelo base multimodal de 4.000 millones de parametros, y esta orientado explicitamente a Windows mediante una estrategia de dos pasos conocida como Grid-Zoom.

Su interes practico radica en que ofrece un rendimiento de click-accuracy muy cercano al de su propio modelo base y competitivo con otros modelos de computer use de tamano similar (GUI-Owl-1.5-4B y Holo2-4B) usando solo un 0,71% de parametros entrenables (32,46 millones) sobre una base cuantizada en 4 bits NF4, fusionada despues en FP16. La licencia MIT y el peso relativamente ligero lo hacen atractivo para prototipos de automatizacion de escritorio y pipelines de agentes.

El modelo se publica en formato safetensors con el pipeline image-text-to-text, pero el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no incluye informacion sobre longitud de contexto, idiomas soportados ni datos de entrenamiento mas alla de las cifras del propio ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (vision-lenguaje) derivada de Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (modelo base citado como Qwen3.5-4B; 32,46M entrenables en el LoRA) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | base entrenada en 4-bit NF4; fusion final en FP16; adapter LoRA en FP32 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (incluye copia en adapter/) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de 4.000 millones de parametros, y se especializa en grounding de interfaces mediante un esquema de dos pasos con Grid-Zoom: una primera pasada directa de prediccion y una pasada opcional de rejilla y ampliacion (grid-zoom) con fallback de miniatura cuando la prediccion directa falla. No se documenta la arquitectura interna del modelo base ni sus detalles de atencion.

El entrenamiento consistio en un ajuste LoRA sobre la base cuantizada en 4-bit NF4, con 32,46 millones de parametros entrenables (0,71% del total), 49 pasos de optimizador sobre 779 muestras y una perdida que descendio de 1,1135 a 0,7014 sin valores NaN ni lotes defectuosos. El adaptador se fusiono en FP16 sin cuantizar y se conserva copia del LoRA en la carpeta adapter/. Se senala un estado de causal_conv1d como timeout_fallback_sdpa, lo que sugiere el uso de SDPA como respaldo si la convolucion causal no esta disponible.

## Capacidades

- Grounding de elementos de GUI a partir de capturas de pantalla y una instruccion textual, devolviendo una caja delimitadora o un clic.
- Modo de dos pasos (directo y Grid-Zoom con rejilla y ampliacion) pensado para mejorar la precision en interfaces densas.
- Generacion de texto conversacional asociada a la interaccion (pipeline image-text-to-text, tarea conversational).
- Especializacion declarada en escritorio Windows, especialmente en conjuntos de evaluacion filtrados por plataforma.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision de video, audio ni modo de razonamiento; el protocolo de evaluacion usa enable_thinking=False.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio en Windows: el modelo recibe una captura y una etiqueta de control (por ejemplo, "boton Guardar") y devuelve coordenadas, lo que permite a un agente ejecutar clics sobre aplicaciones nativas sin localizadores.
- RPA asistida por vision para aplicaciones de escritorio: al ser un fine-tune de un modelo de 4B en FP16, cabe en GPUs de consumo para tareas de automatizacion local donde no hay API DOM disponible.
- Testing de regresion de interfaces de escritorio: un pipeline puede pedir al modelo que localice elementos de UI tras un cambio de version y detectar si el click-accuracy cae, usando las metricas de ScreenSpot para comparar.
- Asistente de accesibilidad: dado un texto descriptivo, el modelo puede apuntar al control correspondiente en pantalla para usuarios con dificultades motoras, con un numero bajo de pasos (dos pasadas) y latencia medida de en torno a 2-3 segundos por muestra.
- Evaluacion y comparacion de modelos de computer use: el repositorio incluye informes CSV (benchmark_summary.csv, benchmark_by_ui_type.csv, benchmark_by_app.csv) y un protocolo identico entre modelos, lo que facilita usarlo como referencia reproducible en investigacion.
- Agente local de bajo coste en entornos aislados: la licencia MIT permite integracion comercial y distribucion dentro de herramientas propias, siempre que se asuma que el modelo solo localiza elementos y no planifica la tarea, que debe gestionar el sistema externo.
- Prototipos de automatizacion en aplicaciones con interfaz densa: el modo gridzoom_thumb_fallback degrada solo unos puntos respecto a la pasada directa y sirve como reintento cuando la primera prediccion falla.

## Benchmarks y rendimiento

Resultados declarados por el autor bajo un protocolo comun (max_pixels=1250000, enable_thinking=False, max_new_tokens_1pass=64, do_sample=False, prompt de sistema unificado, metrica exacta de clic dentro de la caja):

| Modelo | Modo | Conjunto | Click Acc | Aciertos/Total | Text Acc | Icon Acc | Fallo formato | Lat. mediana |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-4B-Base | direct_1pass | ScreenSpot-v2-Desktop | 92,22% | 308/334 | 94,33 | 89,29 | 0,0% | 2,022 s |
| Hasth-4B | direct_1pass | ScreenSpot-v2-Desktop | 91,92% | 307/334 | 94,85 | 87,86 | 0,0% | 2,101 s |
| GUI-Owl-1.5-4B | direct_1pass | ScreenSpot-v2-Desktop | 90,72% | 303/334 | 96,39 | 82,86 | 0,0% | 2,19 s |
| Holo2-4B | direct_1pass | ScreenSpot-v2-Desktop | 82,63% | 276/334 | 86,08 | 77,86 | 11,38% | 2,389 s |
| Hasth-4B | gridzoom_thumb_fallback | ScreenSpot-v2-Desktop | 86,83% | 290/334 | 91,24 | 80,71 | 0,0% | 2,827 s |
| Qwen3.5-4B-Base | direct_1pass | ScreenSpot-v2-Web | 88,1% | 385/437 | 89,32 | 86,7 | 0,0% | 2,17 s |
| Hasth-4B | direct_1pass | ScreenSpot-v2-Web | 87,19% | 381/437 | 89,32 | 84,73 | 0,0% | 3,258 s |
| Holo2-4B | direct_1pass | ScreenSpot-v2-Web | 83,07% | 363/437 | 86,75 | 78,82 | 8,24% | 2,64 s |
| Hasth-4B | direct_1pass | OSWorld-G | 59,02% | 301/510 | 52,17 | 56,09 | 0,0% | 2,61 s |
| Qwen3.5-4B-Base | direct_1pass | OSWorld-G | 55,29% | 282/510 | 30,43 | 53,04 | 0,0% | 2,132 s |
| Holo2-4B | direct_1pass | OSWorld-G | 50,98% | 260/510 | 43,48 | 44,78 | 15,88% | 2,616 s |
| Hasth-4B | direct_1pass | ScreenSpot-Pro-Windows | 33,87% | 314/927 | 47,08 | 14,78 | 0,0% | 2,315 s |
| Qwen3.5-4B-Base | direct_1pass | ScreenSpot-Pro-Windows | 31,93% | 296/927 | 43,98 | 14,51 | 0,0% | 2,244 s |
| Holo2-4B | direct_1pass | ScreenSpot-Pro-Windows | 23,84% | 221/927 | 31,93 | 12,14 | 23,41% | 2,709 s |
| Hasth-4B | gridzoom_thumb_fallback | ScreenSpot-Pro-Windows | 26,0% | 241/927 | 35,22 | 12,66 | 0,0% | 3,071 s |

Notas: ScreenSpot-Pro-Windows filtra estrictamente platform == "windows"; OSWorld-G es un benchmark de generalizacion de escritorio entre sistemas, mayoritariamente Ubuntu/Linux. No hay datos publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 4B en FP16 requiere en torno a 8 GB solo para pesos, mas memoria para imagenes y cache; el repositorio pesa 10,4 GB, compatible con pesos FP16 y artefactos de entrenamiento.
- GPU recomendadas: no se especifican. Por tamano, encaja en GPU de consumo de 12-24 GB (RTX 3060 12 GB, RTX 4080, RTX 4090) en FP16, o menor con cuantizacion adicional.
- Cabe en GPU de consumo: previsiblemente si, aunque el autor no lo confirma ni proporciona requisitos de sistema.
- Opciones de despliegue: no documentadas; al estar en safetensors con arquitectura Qwen3.5, seria desplegable con frameworks compatibles (vLLM, TGI, Transformers), sin confirmacion por parte del autor.
- Latencia observada en evaluacion: mediana por muestra de aproximadamente 2,0-3,3 s en el entorno del autor, con GPU no especificada. Throughput agregado: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | ScreenSpot-v2-Desktop (click) | ScreenSpot-v2-Web (click) | OSWorld-G (click) | ScreenSpot-Pro-Windows (click) | Fallo formato | Licencia |
|---|---|---|---|---|---|---|---|
| Hasth-4B (direct_1pass) | 4B | 91,92% | 87,19% | 59,02% | 33,87% | 0,0% | MIT |
| Qwen3.5-4B-Base (direct_1pass) | 4B | 92,22% | 88,1% | 55,29% | 31,93% | 0,0% | no disponible |
| GUI-Owl-1.5-4B (direct_1pass) | 4B | 90,72% | no evaluado | no evaluado | no evaluado | 0,0% | no disponible |
| Holo2-4B (direct_1pass) | 4B | 82,63% | 83,07% | 50,98% | 23,84% | 8,24%-23,41% | no disponible |

Contexto adicional: la longitud de contexto y los idiomas de los modelos comparados no estan disponibles en la informacion de la ficha.

## Limitaciones y advertencias

- El modelo es un fine-tune de Qwen3.5-4B; no existen datos publicados sobre sesgos y no se han medido efectos de alineacion o seguridad.
- Riesgo de alucinacion de coordenadas o de controles inexistentes: el autor reporta 0% de fallos de formato en el protocolo evaluado, pero esto solo cubre la salida sintactica, no la veracidad del objetivo localizado.
- La precision en pantallas de alta densidad (ScreenSpot-Pro-Windows) es baja: 33,87% con pasada directa y 26,0% con grid-zoom, frente a 91,92% en escritorio estandar. No es adecuado para interfaces pequenas o texto diminuto sin estrategias adicionales.
- El modo grid-zoom no mejora de forma consistente: en ScreenSpot-v2-Desktop baja a 86,83% y en ScreenSpot-Pro-Windows a 26,0%, ademas de anadir latencia (2,827 s y 3,071 s medianas).
- Plataforma: la especializacion declarada es Windows; el rendimiento en macOS o Linux solo se refleja en el benchmark OSWorld-G, mayoritariamente Linux, donde el resultado es 59,02%.
- No hay informacion sobre longitud de contexto, idiomas soportados, incorporacion de datos de entrenamiento mas alla de 779 muestras, ni sobre el impacto de usar miniatura de respaldo; no recomendable para instrucciones largas sin validacion previa.
- El modelo solo cubre grounding de un clic; la planificacion, ejecucion de acciones y verificacion deben implementarse en el sistema externo.
- El repositorio presenta metricas solo a nivel de ground truth del propio autor, sin evaluacion independiente, con cero descargas y cero likes, lo que limita la confianza en su reproducibilidad.
- Licencia MIT: permite uso comercial y redistribucion, pero conviene verificar la licencia del modelo base Qwen3.5-4B; el autor la cita como Apache-2.0 en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/shashwatai/Hasth-Fast-Computer-Use-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Informes CSV: https://huggingface.co/shashwatai/Hasth-Fast-Computer-Use-AI/tree/main/reports
- Adapter LoRA: https://huggingface.co/shashwatai/Hasth-Fast-Computer-Use-AI/tree/main/adapter
- Benchmark ScreenSpot-v2: no disponible en los datos (referencia en la model card, sin URL)
- Benchmark ScreenSpot-Pro: no disponible en los datos (referencia en la model card, sin URL)
- Benchmark OSWorld-G: no disponible en los datos (referencia en la model card, sin URL)
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible
