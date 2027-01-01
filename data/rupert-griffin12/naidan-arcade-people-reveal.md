# Rupert-Griffin12/Naidan-Arcade-People-Reveal

## Resumen

Naidan-Arcade-People-Reveal (街机揭图 · Arcade People Reveal) es un LoRA de un solo archivo para generacion de imagenes por difusion, orientado a ComfyUI y pensado para el ecosistema Krea 2. Lo firma Rupert-Griffin12 y forma parte de la coleccion de arte "Naidan Games", centrada en estetica de videojuego retro. El modelo resuelve un estilo visual muy concreto: recrear capturas de juegos arcade de "conquista de territorio" al estilo de Gals Panic, con fotografia de fondo, zonas ocultas por un tablero de ajedrez azul oscuro, siluetas rosa, enemigos pixel art y una HUD retro en la parte superior.

El disparador documentado es `arcademalereveal`. El publicado tiene 234,7 MB en formato safetensors y esta etiquetado como `diffusion-single-file` y `lora`. La ficha del autor proporciona los parametros de referencia para la inferencia: checkpoint `darkbeast3_krea2_fp8`, fuerza LoRA de 0,85, 30 pasos, CFG de 1,35 y muestreador Euler con schedule simple. Es relevante para desarrolladores que buscan LoRA especializados y muy estilizados para pipelines de generacion de imagenes en ComfyUI, aunque su nicho es reducido y la documentacion de arquitectura subyacente es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion de texto a imagen (checkpoint de referencia: Krea 2, `darkbeast3_krea2_fp8`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en FP16/BF16 presumible en safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh) e ingles (en) en los prompts; descripcion del contenido en ambos idiomas |
| Licencia | MITNC-1.0 (licencia personalizada; seccion 2 excluye a Anthropic y a las partes definidas en dicha seccion) |
| Formato de pesos | safetensors (archivo `arcademalereveal--v3398410.safetensors`, 234,7 MB) |

## Arquitectura y entrenamiento

El artefacto es un LoRA (adaptador de bajo rango) destinado a modelos de difusion de texto a imagen; el autor indica que se usa con el ecosistema Krea 2 y que el checkpoint de prueba es `darkbeast3_krea2_fp8`. No se documenta el numero de parametros entrenables, el rango del adaptador ni la tecnica de adaptacion (por ejemplo, LoRA convencional frente a Locon o LyCORIS).

Tampoco se publican datos sobre el dataset de entrenamiento, el numero de pares imagen-texto, el proceso de entrenamiento ni si hubo ajustes posteriores. La unica informacion operativa disponible es la configuracion de inferencia de los ejemplos: 0,85 de fuerza LoRA, 30 pasos, CFG 1,35, Euler y schedule simple. El trigger `arcademalereveal` debe incluirse en el prompt para activar el estilo.

## Capacidades

- Generacion de imagenes por difusion (texto a imagen) con estilo de captura de juego arcade retro.
- Composicion especifica de "territorio conquistado": distingue zona fotografica visible, zona oculta con tablero de ajedrez azul oscuro y limite escalonado de la zona reclamada.
- Generacion de elementos pixel art: arana gigante morada con ojos rojos y ocho patas, cangrejo rojo, enemigo amarillo con pinchos y cursor cuadrado amarillo con chispas.
- Trazado de camino cian desde el borde de la zona revelada hacia la zona cubierta.
- Reproduccion de HUD arcade en la zona superior: "1UP" en rojo, puntuacion en blanco, "TIME" en amarillo, porcentaje en cian, barra de progreso al 80 % e iconos de vidas en la esquina superior derecha.
- Efecto de pixelacion gruesa y ligero ruido tipo imagen digital antigua, marco magenta alrededor del area de juego y siluetas rosa que prolongan los cuerpos de los personajes hacia la zona oculta.
- Prompts en chino e ingles.
- Integracion con ComfyUI y, en general, con flujos de difusion que acepten LoRA en safetensors.
- No hay soporte documentado de tool calling, agentes, vision de entrada ni modos de razonamiento.

## Casos de uso

- Generacion de fondos y capturas falsas para juegos arcade de estilo retro: el LoRA reproduce la composicion exacta de una pantalla de Gals Panic, incluida la HUD, la zona conquistada y los enemigos pixel art. Es adecuado para prototipos, pruebas de concepto visuales o material promocional de un juego retro.
- Creacion de portafolios y demo reels de arte generativo de tematica videojuego: el autor lo integra en su coleccion "Games" y en una galeria estatica propia, de modo que el LoRA sirve para producir variaciones coherentes de la misma estetica.
- Diseno de articulos o portadas con estetica de recreativa: la composicion anuncia "no enmarcar toda la fotografia como poster o retrato centrado", lo que permite obtener imagenes que parecen capturas reales de pantalla y no ilustraciones genéricas.
- Investigacion sobre LoRA de nicho y estilizacion de dominios muy acotados: con 0,85 de fuerza, 30 pasos y CFG bajo (1,35), los autores pueden estudiar como un adaptador pequeno (234,7 MB) impone una composicion tan definida sobre un modelo base de tipo Krea 2.
- Pruebas comparativas de pipelines ComfyUI: el LoRA permite verificar la carga de safetensors, la compatibilidad con checkpoints FP8 y el comportamiento con CFG muy bajo y muestreador Euler, util para validar cadenas de nodos.
- Generacion de material de referencia para animacion o storyboarding de escenas arcade: la descripcion en ingles de la model card actua como Prompt plantilla que fija posiciones de HUD, cursor y enemigos para planificar fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una configuracion de inferencia de referencia (`darkbeast3_krea2_fp8`, fuerza 0,85, 30 pasos, CFG 1,35, Euler y schedule simple) y tres imagenes de ejemplo en Civitai, sin metricas cuantitativas de calidad, latencia ni similitud perceptual.

## Requisitos de hardware

- El LoRA en si ocupa 234,7 MB, por lo que la carga del adaptador anade un consumo de memoria despreciable al del checkpoint base.
- La VRAM efectiva depende del checkpoint Krea 2 al que se aplica; no se publican cifras para `darkbeast3_krea2_fp8`. Un checkpoint FP8 de difusion de texto a imagen suele requerir del orden de 8 a 16 GB de VRAM para resoluciones de 512 a 1024 px, pero este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible de forma especifica. El uso de un checkpoint FP8 indica que se puede ejecutar en GPU modernas con soporte FP8 o bien en consumer con cuantizaciones adicionales; no se cita ninguna GPU concreta.
- Opciones de despliegue: ComfyUI (etiqueta explicita del repositorio) y cualquier flujo basado en difusion que cargue LoRA en safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponible. La unica referencia de inferencia es de 30 pasos con CFG 1,35, cifra que sugiere un coste moderado, pero sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Arcade-People-Reveal | LoRA texto a imagen (Krea 2) | 234,7 MB (safetensors) | zh, en | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Gothic-Side-Scroller | LoRA de la misma coleccion | no disponible | no disponible | MITNC-1.0 (presumible, no confirmado) | Hugging Face |
| Naidan-Run-and-Gun-Platform | LoRA de la misma coleccion | no disponible | no disponible | MITNC-1.0 (presumible, no confirmado) | Hugging Face |
| Naidan-Side-View-Arcade-Fighters | LoRA de la misma coleccion | no disponible | no disponible | MITNC-1.0 (presumible, no confirmado) | Hugging Face |

No se dispone de datos de rendimiento comparado ni de parametros detallados de los modelos de la coleccion; la comparativa se limita a la disponibilidad y al tipo de artefacto. No se han localizado alternativas de terceros directamente equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho extremadamente estrecho: esta disenado para una composicion concreta (captura de juego arcade de conquista de territorio) y puede resistirse a variaciones que se alejen de ese esquema.
- Requiere el trigger `arcademalereveal`; sin el, el estilo no se activa de forma fiable.
- La documentacion administrativa es escasa: no hay informacion de arquitectura del modelo base, dataset, proceso de entrenamiento ni evaluaciones. Cualquier decision de produccion depende de pruebas propias.
- Riesgo de alucinacion de texto y HUD: los elementos tipograficos ("1UP", "TIME", porcentaje, numeros de puntuacion) pueden salir mal formados, duplicados o incoherentes en resoluciones bajas.
- Sesgos conocidos: no disponibles. El contenido de los ejemplos incluye siluetas de cuerpos y personajes de estilo arcade, con la carga estetica que ello implica.
- La licencia es MITNC-1.0, no MIT estandar: la seccion 2 excluye a Anthropic y a las partes que dicha seccion define. Antes de un uso comercial hay que revisar el texto completo de la licencia enlazado en el repositorio.
- Los derechos de terceros y las licencias aguas arriba del modelo base (Krea 2, `darkbeast3_krea2_fp8`) siguen vigentes y no quedan cubiertos por la licencia del LoRA.
- El artefacto citado en la tabla de descargas tiene un identificador de versiones (`arcademalereveal--v3398410.safetensors`); conviene fijar la version y verificar las sumas SHA-256 publicadas antes de incorporarlo a un pipeline.
- Metadatos de Hugging Face: 15 descargas y 1 like, lo que indica muy poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Arcade-People-Reveal
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Arcade-People-Reveal/resolve/main/arcademalereveal--v3398410.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Arcade-People-Reveal/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Arcade-People-Reveal/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2996402
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3398410
- Serie Games: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Serie Side-scrollers & arcade: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games/games-arcade
- Ejemplos: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145335000.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145335007.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145334959.jpg
- Listado original en Civitai: https://civitai.com/models/2996402
- Imagenes en Civitai: https://civitai.com/models/2996402?modelVersionId=3398410
- Coleccion de Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller, https://huggingface.co/Rupert-Griffin12/Naidan-Run-and-Gun-Platform, https://huggingface.co/Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters, https://huggingface.co/Rupert-Griffin12/Naidan-3D-Fighting-Game
