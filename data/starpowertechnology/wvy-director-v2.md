# StarpowerTechnology/WVY-Director-v2

## Resumen

WVY-Director-v2 es un modelo de difusion texto-a-video publicado por StarpowerTechnology, disenado para generar cortometrajes de estilo low-poly con estetica de la era PS2. Segun la model card del autor, el modelo cuenta con 615.031.740 pesos, todos ellos "calculados" mediante reglas bayesianas y construcciones geometricas escritas, sin que haya sido entrenado con datos. El repositorio ocupa 0,6 GB y se distribuye en formato safetensors.

El flujo de trabajo es peculiar: el usuario escribe un guion en texto plano (una linea por plano, con accion, duracion, movimiento de camara, iluminacion y dialogo), y un script de Python (`director.py`) lee el guion, mantiene el reparto coherente entre planos, invoca al denoiser calculado del modelo y ensambla el montaje final con ffmpeg. Un film de 50 segundos (19 planos) tardaria unos 3 minutos en una CPU de dos nucleos, sin GPU.

Su relevancia ahora es mas conceptual que practica: demuestra una via alternativa al entrenamiento masivo, donde el "modelo" se construye por calculo en lugar de por optimizacion de descenso de gradiente. Es, por tanto, un caso de estudio interesante sobre generacion de video sin datos de entrenamiento, aunque con capacidades muy acotadas y un vocabulario visual cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser de difusion con regiones no solapadas y calculo bayesiano de pesos (no entrenado) |
| Parametros totales | 615.031.740 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por guion, plano a plano) |
| Tipos de cuantizacion | 8-bit (segun tags del Hub) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Segun la model card, el sistema se compone de cinco etapas: `sculpt.cpp` construye geometricamente personajes, coches, lugares y movimientos de camara a partir de formas escritas; cada pieza se almacena con un nombre propio (por ejemplo, `people.talk_b` o `places.rooftop.deal`); el denoiser se calcula aplicando la regla de Bayes sobre escenas y colores, de modo que cada region de persona o vehiculo ocupa un area propia y no solapada, lo que permite una mejor estimacion exacta de color; se aplica un proceso de difusion de 30 pasos para limpiar ruido puro hasta cada plano; y `director.py` lee el guion, mantiene el reparto coherente entre planos y realiza el montaje.

No hay datos de entrenamiento: no se emplearon fotos, archivos de juego ni datasets. No se menciona RLHF, DPO ni ninguna etapa de ajuste fino. El repositorio incluye instrucciones para "construir" el modelo desde cero con `g++ -O3 -march=native -ffast-math -fopenmp sculpt.cpp -o sculpt`, seguido de `bash bake.sh` y `python build.py`. Cada plano se genera a 400 x 224, 48 fotogramas a 16 fps, es decir, hasta 3 segundos de duracion.

## Capacidades

- Generacion de video corto (hasta 3 segundos, 48 fotogramas, 16 fps, 400 x 224) a partir de descripciones de plano en texto.
- Direccion de fotografia por plano: 13 tipos de plano (crane, follow, walk, close on ACE, close on VEE, standoff, close up of his face, drive, chase, run, lean, performs, watch the sunset), 5 lugares (beach strip, neon city, studio, rooftop, club) y 7 movimientos de camara (push in, pull out, crash zoom, shake, tilt, slow).
- Control de iluminacion con 7 tonos de glow (orange, pink, cyan, red, purple, green, gold).
- Reparto personalizable en color de piel, pelo, chaqueta, camisa, pantalon, zapatos y pintura del coche; los cuerpos y peinados son fijos.
- Generacion de peliculas secuenciales por guion, con coherencia de reparto entre planos.
- Montaje encadenado: cortes, zooms digitales, shake, subtitulos, aspecto de television y musica (estos efectos los aplica `director.py` y `score.py`, no el modelo).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingues (solo ingles).
- No tiene audio ni voces; solo subtitulos.

## Casos de uso

- Cortometrajes experimentales de estetica retro PS2: un creador escribe un guion de 15-20 planos con los movimientos y lugares disponibles y obtiene un video de ~50 segundos con subtitulos y musica de forma automatizada.
- Generacion de videos de fondo para musica o podcast con estetica low-poly: los planos de neon city, club o beach strip se encadenan con glows de color para construir un ambiente visual coherente sin coste de GPU.
- Prototipado rapido de storyboards: al escribirse por completo en un archivo de texto, permite iterar el ritmo y la composicion de un guion de forma muy rapida antes de producirlo con otro motor.
- Demos educativas sobre difusion y modelos bayesianos: al ser construible desde cero y no entrenado, sirve para ensenar como funciona un proceso de denoising y como se calculan pesos por region.
- Pruebas de integracion de pipelines de generacion de video en CPU: un film de 50 segundos tarda ~3 minutos en un procesador de dos nucleos, lo que lo hace viable en entornos sin GPU.
- Investigacion sobre generacion sin datos: punto de partida para comparar enfoques "calculados" frente a modelos entrenados con datasets masivos en tareas visuales.
- Produccion de piezas artisticas con restricciones estrictas de recursos: el repo ocupa 0,6 GB y se ejecuta en CPU, por lo que puede integrarse en equipos modestos o entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente porque el sistema esta disenado para ejecutarse en CPU; con 615 millones de parametros en 8 bits, una GPU de 8 GB seria mas que suficiente en caso de portarlo.
- GPU recomendadas: no disponibles. El autor senala explicitamente que el film de 50 segundos se genero "on a two-core CPU, with no GPU".
- Cabe en GPU de consumo: si, en cualquiera con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090), aunque el flujo oficial es por CPU.
- Opciones de despliegue: script propio (`director.py` con Python y ffmpeg) y Space publico en Hugging Face para generar cortos desde el navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entorno a 3 minutos para un corto de 50 segundos en CPU de dos nucleos; no se han publicado cifras de latencia por plano ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WVY-Director-v2 | 615 M | hasta 3 s por plano, 400 x 224, 16 fps | no entrenado (pesos calculados) | no disponible | repo en HF con 0 descargas |
| WVY-Director-v1 | no disponible | "cars only" | no disponible | no disponible | enlace en la model card |
| Otros modelos de texto-a-video | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con la version v1 del mismo autor, descrita como "cars only"; no se dispone de datos de benchmarks ni de especificaciones detalladas del resto.

## Limitaciones y advertencias

- No es un modelo entrenado: el propio autor advierte que "nobody trained it"; todo el realismo y variabilidad provienen de reglas geometricas y calculo bayesiano.
- Vocabulario visual cerrado: solo puede elegir entre 13 tipos de plano, 5 lugares y 7 movimientos de camara especificos. Una pelea o una llamada telefonica tendria que esculpirse manualmente primero.
- Cuerpos y peinados fijos: solo se pueden cambiar los colores; no hay variabilidad en la morfologia de los personajes.
- No comprende frases completas: el autor indica que el modelo "matches known words", es decir, empareja palabras clave, no interpreta lenguaje natural sofisticado.
- Sin audio: no genera voces, solo subtitulos; la musica y los efectos los aplica `score.py`.
- Salida de muy baja resolucion (400 x 224) y muy poca duracion por plano (48 fotogramas).
- Solo ingles: el guion y las etiquetas deben estar en ingles.
- Licencia no disponible: no se puede asumir uso comercial libre; hay que consultar al autor.
- Riesgo de alucinacion bajo en el sentido clasico, pero si hay alta probabilidad de que la peticion no se ajuste a los patrones disponibles y el resultado sea irrelevante o de baja calidad.
- Solo 0 descargas y 0 likes en el Hub: no existe comunidad ni soporte publicado, por lo que la fiabilidad en produccion es nula y cualquier uso requiere validacion propia.
- Estetica deliberadamente PS2/low-poly: no es apta si se busca realismo fotografico.
- Cada plano requiere que el guion se ajuste a los pares disponibles en `scenes` de `config.json`; fuera de esa lista, el plano no se generara correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarpowerTechnology/WVY-Director-v2
- Space para generar una pelicula en el navegador: https://huggingface.co/spaces/StarpowerTechnology/WVY-Director-v2
- Video de muestra "the-master-tape.mp4": https://huggingface.co/StarpowerTechnology/WVY-Director-v2/resolve/main/the-master-tape.mp4
- Version anterior WVY-Director-v1: https://huggingface.co/StarpowerTechnology/WVY-Director-v1
- Descarga de ffmpeg (dependencia): https://ffmpeg.org/download.html
