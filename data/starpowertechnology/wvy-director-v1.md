# StarpowerTechnology/WVY-Director-v1

## Resumen

WVY-Director-v1 es un modelo de difusion texto-a-video publicado por StarpowerTechnology el 27 de diciembre de 2026. Su rasgo distintivo es que **no ha sido entrenado**: sus 300.585.865 parametros se han calculado de forma determinista a partir de un modelo generativo con priors conocidos (aplicando la regla de Bayes en cada paso de denoising) en lugar de aprenderse a partir de datos de video.

El modelo genera clips de 2 segundos (32 fotogramas a 16 fps), producidos a 320x180 y reescalados a 1280x720, mediante 40 pasos de difusion. Esta especializado en un dominio muy acotado: coches (supercar, muscle car, luxury sedan, SUV, lowrider) en cinco escenarios (neon city, desert sunset, Hollywood hills, tunnel, coast), con tres angulos de camara, doce colores de pintura y siete tonos de luz/glow. Es decir, 75 combinaciones de coche, mundo y plano, con variacion libre de color.

Es relevante como experimento tecnico: demuestra que es posible construir un generador de video funcional sin datos de entrenamiento, con pesos inspeccionables y nombres semanticos (`cars.lowrider.rear`, `worlds.neon_city.side`), y que corre en CPU de dos nucleos sin GPU. Su utilidad practica, sin embargo, esta limitada a su dominio cerrado y a prompts que coincidan con su vocabulario conocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con denoiser bayesiano calculado sobre priors estructurados (sin entrenamiento) |
| Parametros totales | 300.585.865 (mayoritariamente almacenados en 8 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (prompt en lenguaje natural mapeado a vocabulario cerrado; no disponible como ventana de tokens) |
| Tipos de cuantizacion | 8 bits (formato nativo de almacenamiento); no se documentan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-to-video |
| Salida de video | 32 fotogramas a 16 fps (2 s), 320x180 escalado a 1280x720 |
| Pasos de difusion | 40 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

No hay entrenamiento. El proceso descrito por el autor es: (1) `sculpt.cpp` define las formas de coches, mundos y movimientos de camara a partir de geometria y luz explicitas; (2) cada pieza se almacena bajo un nombre jerarquico (`cars.lowrider.rear`, `worlds.neon_city.side`); (3) el denoiser se calcula analiticamente con la regla de Bayes, evaluando la verosimilitud del ruido bajo todas las combinaciones de coche, mundo, plano, pintura y glow simultaneamente; (4) la difusion parte de ruido puro y avanza 40 pasos hasta el video limpio, donde el ruido determina el resultado y el prompt sesga la seleccion.

Al conocer todas las piezas, el mejor estimador posible tiene formula exacta, por lo que no se requiere ajuste de pesos ni dataset. Es un enfoque opuesto al de los modelos de difusion convencionales, que parten de pesos aleatorios y aprenden de grandes volumenes de video. El autor remite a su modelo `Empty-56M-1B-Context` para mas detalles del metodo. No se aplicaron tecnicas de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generacion de video texto-a-video en un dominio cerrado de coches y escenarios.
- Seleccion de coche: supercar, muscle car, luxury sedan, SUV, lowrider.
- Seleccion de mundo: neon city, desert sunset, Hollywood hills, tunnel, coast.
- Seleccion de plano: side, front, from behind.
- Seleccion de color de pintura: red, orange, yellow, green, teal, blue, purple, pink, white, black, silver, gold.
- Seleccion de glow/iluminacion: magenta, cyan, violet, amber, rose, lime, warm white, invocable mediante expresiones como "cyan lights", "red sky" o "purple neon".
- Generacion sin prompt: si no se proporciona texto, el modelo elige todos los atributos por si mismo.
- Control por semilla (`--seed`) para reproducibilidad; la variacion entre semillas es minima cuando el prompt especifica todos los atributos.
- **No** soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Procesa prompts en ingles; no hay soporte multilingue declarado.

## Casos de uso

- **Prototipado de storyboards para cine o publicidad de automocion**: un estudio puede generar rapidamente planos de un coche en distintos escenarios (neon city, desert sunset, tunnel) para validar encuadres y paletas antes de rodar, sin coste de render 3D.
- **Generacion de clips de relleno en pipelines de edicion**: util para producir B-roll de coches en escenarios genericos (desierto, costa, ciudad) que se inserta en montajes, dado que el modelo entrega clips de 2 segundos listos para concatenar.
- **Creacion de contenido para redes sociales con tematica de coches**: permite iterar combinaciones de pintura y glow (por ejemplo, "purple lowrider in the Hollywood hills") para alimentar feeds o fondos animados, con generacion en CPU de 5 a 25 segundos por clip.
- **Generacion de fondos y loops para demos o presentaciones**: los 32 fotogramas a 16 fps forman un bucle de 2 segundos que sirve como fondo animado en paginas web o videos corporativos sin necesidad de GPU.
- **Investigacion sobre modelos generativos sin entrenamiento**: sirve como caso de estudio reproducible para analizar el enfoque bayesiano-calculado frente a la difusion aprendida, con pesos inspeccionables y benchmarks incluidos (`benchmark.py`, `benchmark.json`).
- **Extension del dominio por parte del desarrollador**: quien necesite un coche o mundo nuevo puede modificar `sculpt.cpp` y `build.py`, recompilar y reconstruir los pesos sin reentrenar nada, lo que permite adaptar el modelo a dominios especificos como vehiculos concretos o escenarios personalizados.
- **Pruebas de infraestructura de despliegue en entornos sin GPU**: al ejecutarse en CPU de dos nucleos, es util para validar pipelines de generacion de video en entornos restringidos o edge.

## Benchmarks y rendimiento

El autor publica un benchmark de 50 prompts con respuestas predefinidas antes de la primera ejecucion; solo se evalua lo que el prompt pide.

| Test | Aciertos completos |
|---|---|
| Prompts limpios con vocabulario conocido (p. ej. "teal suv in the tunnel, side view") | 20 / 20 |
| Lenguaje natural real (p. ej. "cherry red ferrari flying through downtown at night") | 11 / 20 |
| Prompts disenados para romperlo (negaciones, erratas, conceptos inexistentes) | 1 / 10 |

Tiempos: entre 5 y 22 segundos por clip en una CPU de dos nucleos sin GPU. Los archivos publicados provienen de una segunda ejecucion en una maquina en la nube mas cargada, con los mismos resultados pero aproximadamente el triple de tiempo, por lo que los tiempos en `benchmark.json` son mas lentos. Todos los 50 prompts devolvieron un video de coche limpio, incluso cuando el coche era el incorrecto.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo esta disenado para ejecutarse en CPU. Con 0,3 GB de pesos en 8 bits, cabria en cualquier GPU consumer, pero no se proporcionan requisitos de GPU ni instrucciones de ejecucion en GPU.
- **GPU recomendadas**: no disponible. El autor solo documenta ejecucion en CPU.
- **CPU**: funciona en una CPU de dos nucleos; tiempos de 5 a 25 segundos por clip (hasta 22 s en el peor caso del benchmark).
- **Opciones de despliegue**: el repositorio incluye `generate.py` para inferencia y `benchmark.py` para evaluacion; dependencias: Python, ffmpeg, torch, safetensors, numpy. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- **Reconstruccion desde cero**: `g++ -O3 -march=native -ffast-math -fopenmp sculpt.cpp -o sculpt`, `bash bake.sh`, `python build.py`.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Los modelos texto-a-video de proposito general (como los de la familia abierta de difusion de video) no son directamente comparables: WVY-Director-v1 opera sobre un dominio cerrado de 75 combinaciones de coche, mundo y plano, sin entrenamiento y con pesos calculados. No hay cifras de benchmarks cruzados con alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WVY-Director-v1 | 300.585.865 | No aplica | 20/20, 11/20 y 1/10 en su benchmark interno | No disponible | Hugging Face, 76 descargas, 2 likes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Dominio cerrado**: solo conoce las 75 combinaciones de coche, mundo y plano; los colores de pintura y glow son el unico atributo que varia libremente. Pedir una moto, una nave espacial, dos coches, nieve o humo devuelve igualmente un coche.
- **No entiende frases completas**: los prompts se emparejan con palabras conocidas. Erratas como "REDD SUPRCAR IN THE CTY" no coinciden con nada.
- **Nombres de marca no reconocidos**: los 9 fallos del test de lenguaje natural corresponden a marcas y modelos (Ferrari, Lambo, Escalade, G wagon, Mustang, Rolls, taxi, Cadillac, Charger); en esos casos adivina el coche.
- **Negaciones**: "a lowrider that isn't blue" devuelve un lowrider azul.
- **Ambiguedad de atributos**: "white suv with gold light" produce un SUV dorado, mezclando color de pintura con color de luz.
- **Variacion minima entre semillas**: cuando el prompt especifica todos los atributos, cambiar la semilla solo altera ligeramente el tono de pintura y luz.
- **Calidad visual**: resultado algo blando y con grano, consecuencia de generar a 320x180 y reescalar a 1280x720.
- **Sin audio**: todavia no genera sonido.
- **Licencia no disponible**: no se puede confirmar si se permite uso comercial; debe consultarse antes de cualquier despliegue en produccion.
- **Idioma**: solo ingles; no hay soporte multilingue.
- **Alucinacion**: no aplica en el sentido habitual (no produce texto), pero si genera contenido incorrecto cuando el prompt pide algo fuera de su vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarpowerTechnology/WVY-Director-v1
- Video de ejemplo: https://huggingface.co/StarpowerTechnology/WVY-Director-v1/resolve/main/reel.mp4
- Benchmark en video: https://huggingface.co/StarpowerTechnology/WVY-Director-v1/resolve/main/benchmark.mp4
- Imagen de ejemplos: https://huggingface.co/StarpowerTechnology/WVY-Director-v1/resolve/main/examples.jpg
- Imagen de benchmark: https://huggingface.co/StarpowerTechnology/WVY-Director-v1/resolve/main/benchmark.png
- Datos de benchmark: https://huggingface.co/StarpowerTechnology/WVY-Director-v1/blob/main/benchmark.json
- Metodo explicado: https://huggingface.co/StarpowerTechnology/Empty-56M-1B-Context
- ffmpeg (dependencia externa): https://ffmpeg.org/download.html
