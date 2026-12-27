# StarpowerTechnology/WVY-Director-v1

## Resumen

WVY-Director-v1 es un modelo de difusion texto-a-video publicado por StarpowerTechnology con 300.585.865 parametros (casi todos almacenados en 8 bits) que, segun su model card, no ha sido entrenado con datos: sus pesos se calculan de forma determinista mediante reglas de Bayes sobre componentes definidos explicitamente. El modelo genera clips de 32 fotogramas a 16 fps (un bucle de 2 segundos) a partir de ruido puro en 40 pasos de difusion, partiendo de una resolucion de 320 x 180 que se reescala a 1280 x 720.

El modelo esta restringido a un dominio cerrado de contenido automovilistico: cinco categorias de vehiculo, cinco escenarios, tres encuadres, doce colores de pintura y siete tonos de luz, lo que da 75 combinaciones base de coche, mundo y plano sobre las que el prompt puede variar colores y brillos. No comprende frases completas: empareja el prompt con palabras conocidas de un vocabulario cerrado.

Su relevancia no reside en la calidad visual, sino en la metodologia: demuestra que es posible construir un modelo de difusion funcional sin entrenamiento, con pesos inspeccionables y estructura legible, y que se ejecuta en CPU de dos nucleos en 5-25 segundos por clip. El repositorio ocupa 0,3 GB y se publico el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-video con desruido calculado por inferencia bayesiana sobre componentes explicitos (no entrenado) |
| Parametros totales | 300.585.865 (casi todos en 8 bits) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el prompt se empareja por palabras clave) |
| Tipos de cuantizacion | Almacenamiento en 8 bits de los pesos; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Salida de video | 32 fotogramas a 16 fps (bucles de 2 s), 320 x 180 reescalado a 1280 x 720 |
| Pasos de difusion | 40 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo no sigue el paradigma habitual de un transformer de difusion entrenado con millones de videos. Segun la model card, cada componente (cada coche, cada escenario y cada movimiento de camara) se dibuja proceduralmente con formas y luz descritas en codigo (`sculpt.cpp`) y se almacena bajo un nombre explicito, como `cars.lowrider.rear` o `worlds.neon_city.side`. En cada paso de difusion, el desruidor calcula la verosimilitud del ruido bajo cada combinacion de coche, mundo, plano, pintura y brillo mediante la regla de Bayes; al conocer todos los componentes, la estimacion optima tiene una formula exacta y no requiere entrenamiento.

El proceso de generacion parte de ruido puro y aplica 40 pasos para obtener el video limpio; el ruido determina el resultado concreto y el prompt actua como sesgo sobre el conjunto de componentes conocidos. No hay datos de entrenamiento, ni RLHF, ni DPO, ni ajuste fino: la model card indica explicitamente "Training: none". La innovacion destacable es la trazabilidad total: los pesos son inspectables, se puede abrir el fichero y ver donde esta cada pieza, y anadir un coche o un escenario nuevo no exige reentrenar nada. El metodo se documenta en el modelo complementario Empty-56M-1B-Context.

## Capacidades

- Generacion de video texto-a-video: clips de 32 fotogramas a 16 fps (bucle de 2 s) a partir de ruido, con 40 pasos de difusion.
- Direccion por atributos de un dominio cerrado: cinco vehiculos (supercar, muscle car, luxury sedan, SUV, lowrider), cinco escenarios (ciudad neon, desierto al atardecer, colinas de Hollywood, tunel, costa), tres encuadres (lateral, frontal, trasero), doce colores de pintura y siete tonos de luz (magenta, cian, violeta, ambar, rosa, lima, blanco calido).
- Generacion sin prompt: el modelo elige todos los atributos por si mismo.
- Control de semilla para reproducibilidad (`--seed`).
- Emparejamiento de prompts por palabras clave; no hay comprension de frases completas.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision de entrada, audio ni salida de audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion rapida de fondos animados para prototipos de interfaces o webs de automocion: el modelo produce bucles de 2 segundos de coches en escenarios concretos en 5-25 segundos de CPU, suficiente para maquetas sin GPU.
- Creacion de material visual para videojuegos o demos en fase conceptual: las 75 combinaciones de coche, mundo y plano permiten generar variaciones de cartelera o pantallas de carga sin recurso artistico.
- Pruebas de color y ambiente de iluminacion: variando el tono de brillo (cian, magenta, ambar, etc.) se pueden evaluar paletas antes de producir arte final.
- Ilustracion de contenido editorial sobre automocion: clips de baja resolucion reescalados a 1280 x 720 para cabeceras o fondos en articulos y redes.
- Experimentacion docente e investigacion sobre modelos de difusion sin entrenamiento: el repositorio incluye el codigo de construccion (`sculpt.cpp`, `build.py`, `bake.sh`) y permite modificar formas y colores para estudiar el metodo bayesiano de desruido.
- Prototipado de pipelines de texto-a-video en entornos sin GPU: el requisito minimo es Python, ffmpeg y un procesador de dos nucleos, lo que permite validar integraciones de descarga, generacion y codificacion en infraestructura muy limitada.
- Generacion de reels o fondos de bucle para presentaciones: la salida es un bucle de 2 segundos directamente reproducible en video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se ejecuta en CPU segun la model card; con 300 millones de parametros en 8 bits el peso en memoria es de aproximadamente 300 MB, aunque no se publican cifras de VRAM para ejecucion en GPU.
- GPU recomendadas: no disponibles; el autor valida la ejecucion en CPU de dos nucleos sin GPU.
- Cabida en GPU de consumo: previsiblemente si en cualquier GPU de consumo por el tamano reducido del repositorio (0,3 GB), aunque no se documenta soporte de aceleracion GPU.
- Opciones de despliegue: script propio `generate.py` con `torch`, `safetensors` y `numpy`, y `ffmpeg` para la codificacion de video; descarga mediante `hf download`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5-25 segundos por clip en CPU de dos nucleos, segun la model card.
- Almacenamiento: 0,3 GB de repositorio.

## Comparativa con modelos similares

No hay datos publicados de benchmarks ni modelos comparables documentados en la informacion disponible. La unica referencia al metodo es el modelo complementario Empty-56M-1B-Context del mismo autor.

| Modelo | Parametros | Contexto/duracion | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WVY-Director-v1 | 300.585.865 (8 bits) | 32 fotogramas a 16 fps (2 s), 40 pasos | Ninguno (pesos calculados) | No disponible | Hugging Face |
| Empty-56M-1B-Context | 56 M (segun nombre) | 1B de contexto (segun nombre) | No disponible | No disponible | Hugging Face |
| Alternativas de texto-a-video de dominio general | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio cerrado: solo conoce los cinco vehiculos, cinco escenarios, tres encuadres, doce colores y siete brillos listados. Si se pide una motocicleta, el modelo ignora la palabra y devuelve un coche.
- No inventa formas nuevas: las combinaciones de coche, mundo y plano son 75; la variacion libre se limita a pintura y brillo.
- Prompts por palabras clave: no comprende frases completas, lo que limita el control fino mediante lenguaje natural.
- Calidad visual baja: la model card advierte de que la imagen resulta algo blanda y granulada porque se genera a 320 x 180 y se reescala a 1280 x 720.
- Sin audio: los clips no incluyen pista sonora.
- Idioma: solo ingles.
- Licencia no disponible: no se especifican terminos de uso comercial, por lo que no se puede asumir su reutilizacion en produccion sin consultar al autor.
- Ausencia de benchmarks y de usuarios: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evaluaciones independientes publicadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion de formas: al no generar geometrias fuera de su catalogo, el fallo tipico es la sustitucion por el objeto conocido mas cercano en lugar de una invencion, lo que puede inducir a error si se interpreta como respuesta valida a un prompt fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/StarpowerTechnology/WVY-Director-v1
- Modelo complementario Empty-56M-1B-Context: https://huggingface.co/StarpowerTechnology/Empty-56M-1B-Context
- Video de ejemplo (reel.mp4): https://huggingface.co/StarpowerTechnology/WVY-Director-v1/resolve/main/reel.mp4
- ffmpeg (dependencia para codificar video): https://ffmpeg.org/download.html
