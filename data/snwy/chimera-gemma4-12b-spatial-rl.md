# snwy/chimera-gemma4-12b-spatial-rl

## Resumen

chimera-gemma4-12b-spatial-rl es un ajuste fino del modelo multimodal google/gemma-4-12B-it, desarrollado por el usuario snwy, orientado a razonamiento espacial 3D y a la generacion de respuestas de tipo dibujo (rutas, cajas, puntos, contornos) sobre imagenes. El modelo parte de la arquitectura Gemma 4 unified de Google (11.959.730.176 parametros, aproximadamente 12B) y anade capacidades de localizacion y comprension geometrica de escenas que el modelo base no cubre con precision.

El entrenamiento combina una fase de supervisión (SFT) sobre SenseNova-SI-8M, MindCube, OmniSpatial y rompecabezas Jigsaw generados, seguida de una fase de aprendizaje por refuerzo con GRPO. Esta segunda fase incorpora razonamiento nativo con etiquetas think, sin ancla KL y con enmascaramiento de respuestas demasiado largas. El checkpoint publicado corresponde a la fase F31, paso 25, e incluye preguntas graduadas de orientacion, cambios de punto de vista y geometria entre dos vistas.

Es relevante para desarrolladores e investigadores que necesiten un modelo abierto capaz de responder "donde esta X" con coordenadas, trazar rutas o razonar sobre la disposicion de objetos en escenas reales, tareas tipicas de robótica, conduccion asistida o analisis de imagenes de interior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 unified (Gemma4UnifiedForConditionalGeneration), transformer multimodal |
| Parametros totales | 11.959.730.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors; tamano del repo 77,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-12B-it, que emplea la arquitectura Gemma 4 unified para generacion condicional multimodal. El autor indica que los pesos son un `Gemma4UnifiedForConditionalGeneration` estandar y que el fichero `chimera_new.pt` esta vacio en esta configuracion, por lo que no hay modulos adicionales fuera del grafo original. La entrada visual se procesa con `max_soft_tokens=560` tokens por imagen, valor usado tanto en entrenamiento como en todas las evaluaciones publicadas; con 280 tokens los objetos pequenos se detectan con menor frecuencia.

El entrenamiento consta de una fase SFT sobre SenseNova-SI-8M, MindCube, OmniSpatial y rompecabezas Jigsaw generados, seguida de GRPO con razonamiento nativo (etiquetas think), sin ancla KL, con enmascaramiento de respuestas excesivamente largas y una regla de longitud minima de pensamiento. En las fases F21-F31 se incorporaron preguntas graduadas de direcciones de reloj, angulos y orientacion sobre escenas SUN RGB-D y fotos Pascal3D+, preguntas de dos vistas calculadas geometricamente sobre Hypersim, y preguntas de orientacion desde el marco propio del objeto en KITTI, Pascal3D+ y personas en COCO. El reward de las preguntas de opcion multiple en modo thinking se desdobla: se acredita el pensamiento por la opcion que concluye y la respuesta por la respuesta final, y en las preguntas de orientacion y multivista una cuarta parte de las muestras recibe una letra de opcion aleatoria para desaprender respuestas erroneas por habito.

## Capacidades

- Razonamiento espacial 3D sobre imagenes: direcciones de reloj, angulos, flechas de orientacion y posiciones en el suelo.
- Respuestas de tipo dibujo en JSON con formato nativo de Gemma: puntos, rutas y contornos como `[{"point": [y, x], "label": "..."}]`, cajas como `[{"box_2d": [y0, x0, y1, x1], "label": "..."}]`, con coordenadas normalizadas a 0-1000 en orden `[y, x]`.
- Localizacion y grounding de objetos: cajas y puntos sobre referencias del tipo RefCOCO.
- Preguntas de dos vistas: el mismo punto en otra imagen, donde se movio la camara, donde esta un objeto fuera de vista.
- Razonamiento de orientacion y punto de vista: izquierda/derecha, delante/detras, que lado mira hacia que, desde el marco propio del objeto.
- Respuestas en lenguaje natural a preguntas "donde esta X" sin necesidad de dibujo.
- Modo de razonamiento con etiquetas think activable mediante `enable_thinking=True` en la plantilla de chat, y modo de respuesta directa con la plantilla habitual; ambos modos estan entrenados.
- Capacidades multimodales heredadas del modelo base Gemma 4 12B-it (vision y texto).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Localizacion de objetos en imagenes de interior: el modelo devuelve cajas `box_2d` con coordenadas normalizadas, util para anotacion automatica de datasets o para sistemas de busqueda visual que necesitan la posicion exacta de un objeto referido en lenguaje natural.
- Navegacion y robótica de interior: las respuestas de rutas y contornos permiten generar trayectorias sobre el plano de una escena, aprovechando el entrenamiento sobre SUN RGB-D y Hypersim para indicar como llegar a un punto o rodear una superficie.
- Analisis de escenas de trafico: con el ajuste sobre KITTI, el modelo responde preguntas de orientacion de vehiculos (que lado mira hacia que, delante/detras) utiles en pipelines de percepcion o en la generacion de etiquetas para conduccion asistida.
- Revision de imagenes de vigilancia o fotografia de personas: el modelo infiere la orientacion de personas a partir de puntos clave del cuerpo en fotos COCO, aplicable a analisis de flujos de peatones o a la verificacion de cobertura de camaras.
- Asistencia a personas con discapacidad visual: respuestas en lenguaje natural a "donde esta X" con descripcion de posicion relativa, gracias al modo de respuesta directa y a la capacidad de describir relaciones espaciales sin dibujo.
- Generacion de datos sinteticos de razonamiento espacial: el modo thinking con muestreo a temperatura 0,8 permite producir cadenas de razonamiento geometrico que pueden reutilizarse para entrenar otros modelos o para validar anotaciones humanas.
- Evaluacion de modelos de vision-lenguaje: el checkpoint y sus benchmarks publicados (MMSI-Bench, MindCube, ViewSpatial, 3DSRBench, OmniSpatial, CV-Bench) sirven como referencia para comparar nuevos modelos en tareas espaciales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre subconjuntos estratificados de 300 elementos (CV-Bench completo). "Direct" es decodificacion greedy sin thinking; "thinking" es la media de 3 ejecuciones muestreadas con T 0,8 y modo de razonamiento activo.

| Benchmark | Direct | Thinking |
|---|---|---|
| MMSI-Bench | 41,8 | 41,4 |
| MindCube (tiny) | 94,0 | 93,9 |
| ViewSpatial | 78,9 | 77,5 |
| Jigsaw | 85,3 | 84,1 |
| 3DSRBench | 66,3 | 67,2 |
| OmniSpatial | 54,5 | no disponible |
| CV-Bench | 84,8 | no disponible |
| Media de los cinco benchmarks en ambos modos | 73,3 | 72,8 |

Benchmarks no entrenados: VSI-Bench 40,2 directo y 40,2 thinking; MathVista testmini 61,6 directo y 75,4 thinking.

Pruebas de dibujo sobre escenas no usadas en entrenamiento (puntuacion media 0-1):

| Test | Direct | Thinking |
|---|---|---|
| RefCOCO cajas | 0,725 | no disponible |
| RefCOCO puntos | 0,919 | no disponible |
| Test mixto de dibujo, 1.135 preguntas | 0,682 | 0,709 |
| Rutas a instancia, rutas evitando superficie, estructuras trazadas, 267 preguntas | 0,667 | 0,720 |
| Respuestas "donde" en lenguaje natural, 248 preguntas | 0,656 | 0,683 |

Pruebas de orientacion y multivista sobre imagenes no usadas en entrenamiento (precision, o puntuacion media 0-1 en la prueba graduada):

| Test | Direct | Thinking |
|---|---|---|
| Marcador: izquierda/derecha, delante/detras, lados, desde el punto de vista del objeto (423) | 76,6 | 80,1 |
| Escenas de calle KITTI, mismas formas con dos objetos reales (567) | 59,6 | 64,6 |
| Personas en fotos cotidianas COCO (630) | 66 | 73 |
| Geometria de dos vistas Hypersim, graduada (744) | 0,519 | 0,531 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de aproximadamente 12B parametros en precision completa requiere del orden de 24 GB solo para pesos, mas el coste de la torre visual y la cache KV; no se han publicado mediciones del autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: no disponible en la informacion proporcionada. El modelo se distribuye como safetensors para `Gemma4UnifiedForConditionalGeneration`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chimera-gemma4-12b-spatial-rl | 11,96B | no disponible | Razonamiento espacial 3D y dibujo sobre imagenes | gemma | Hugging Face |
| google/gemma-4-12B-it (modelo base) | 12B | no disponible | Multimodal generalista | gemma | Hugging Face |
| Alternativas especificas de razonamiento espacial | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; las cifras del modelo base Gemma 4 12B-it en estas mismas pruebas no se han publicado en la model card.

## Limitaciones y advertencias

- ViewSpatial baja respecto a la revision anterior `f20-s150` (80,3 a 78,9 en modo directo): las fases de orientacion ensenaron al modelo a responder desde el marco propio en vehiculos y muebles, pero en personas se sobrecorrigio y la fase correspondiente a personas en fotos cotidianas apenas habia comenzado en este checkpoint.
- En modo thinking, las respuestas contradicen la conclusion del propio pensamiento en aproximadamente uno de cada siete casos en las comprobaciones del autor (antes era uno de cada cinco).
- El modelo se entreno con fuentes de licencia de investigacion no comercial (KITTI, SUN RGB-D, Pascal3D+); el autor afirma que ninguna imagen de benchmark esta entre las imagenes de entrenamiento, pero conviene revisar las condiciones de uso comercial de la licencia gemma y de los datasets de origen.
- La licencia es `gemma`, sujeta a los terminos de uso de Google para la familia Gemma; no se detallan restricciones adicionales en la model card.
- El procesamiento visual debe usar 560 tokens por imagen (`max_soft_tokens=560`); con 280 se pierden objetos pequenos con mayor frecuencia.
- Las coordenadas de dibujo se normalizan a 0-1000 en orden `[y, x]`, no `[x, y]`; un consumidor que espere el orden habitual de pixeles debe invertir los ejes.
- No se han publicado datos sobre sesgos, idiomas soportados ni rendimiento fuera del dominio de escenas de interior, calle y fotos de personas.
- Riesgo de alucinacion en preguntas espaciales fuera de los dominios de entrenamiento (por ejemplo, VSI-Bench obtiene 40,2, muy por debajo de las pruebas de interior).
- No se han publicado resultados de benchmarks en la informacion disponible sobre tool calling, agentes o tareas de codigo y matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snwy/chimera-gemma4-12b-spatial-rl
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
