# Rupert-Griffin12/Naidan-Run-and-Gun-Platform

## Resumen

Naidan-Run-and-Gun-Platform es un conjunto de LoRA de estilo (dos variantes empaquetadas en un repositorio de 0,4 GB) para generacion de imagenes mediante difusion, orientado a recrear la estetica de videojuegos arcade de desplazamiento lateral tipo run-and-gun: plataformas a distintas alturas, calles de piedra, puentes de acero, escaleras naranjas y banderas de salida verdes, con sprite pixel art de contorno oscuro. Lo publica el usuario Rupert-Griffin12 dentro de su serie de recursos "Naidan" para distintas categorias de videojuego.

El modelo no es un modelo de lenguaje ni un modelo base: se distribuye como ficheros `safetensors` de tipo LoRA (single-file) pensados para cargarse sobre checkpoints de terceros, en concreto las familias Krea 2 y MOSS Image, con flujos de trabajo ComfyUI. Cada variante tiene un peso muy reducido (234,7 MB y 148,7 MB) y se activa con el disparador `runandgunplatformmale`.

Su relevancia es acotada pero practica: permite generar capturas de pantalla ficticias, arte conceptual y mockups de HUD para proyectos de videojuego con una direccion visual coherente, sin entrenar un modelo desde cero. La informacion disponible es escasa en cuanto a datos de entrenamiento, parametros y evaluacion; los apartados correspondientes lo indican de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (pesos del adaptador: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen; no disponible la resolucion nativa) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors de precision nativa del adaptador |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (single-file, library_name: diffusion-single-file) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA, no de un modelo completo. El repositorio contiene dos ficheros: `runandgunplatformmale--v3393908.safetensors` para Krea 2 y `runandgunplatformmale_moss--v3421824.safetensors` para MOSS Image. Ambos se aplican sobre el checkpoint base correspondiente y modifican el comportamiento del modelo de difusion para producir imagenes con la estetica descrita en la model card.

No se han publicado en la informacion disponible datos sobre el conjunto de entrenamiento (numero de imagenes, resolucion, composicion del dataset), la tecnica de ajuste (rank del LoRA, alpha, learning rate, pasos) ni si hubo tecnicas de regularizacion o curado adicional. La model card unicamente documenta los ajustes de inferencia observados en las imagenes de ejemplo: para Krea 2, checkpoint `darkbeast3_krea2_fp8`, fuerza de LoRA 0,85, 30 pasos, CFG 1,35 y sampler Euler con schedule simple; para MOSS Image, checkpoint `pornmasterMoss_v1`, fuerza de LoRA 0,8, 50 pasos, CFG 3 y sampler Euler con schedule sgm_uniform. En ambos casos, algunas imagenes de ejemplo cargan otros LoRA adicionales.

## Capacidades

- Generacion text-to-image de escenas de plataformas 2D con perspectiva lateral fija, en estilo pixel art de contorno oscuro y brillos cuadrados.
- Composicion de niveles: plataformas a varias alturas, escaleras, puentes, banderas de salida y rutas verticales.
- Representacion de personajes en poses de salto, agachado, disparo y escalada, incluyendo escenas cooperativas de dos personajes a distinta altura.
- Generacion de elementos de interfaz (HUD): paneles 1P/2P con retrato, barra de vida e iconos de municion, y minimapa con rutas, marcadores de jugador, enemigos y salida.
- Cobertura de escenarios variados: calles urbanas, comercios, tejados de tren, plantas industriales, ruinas de selva, bases nevadas, hangares, contenedores portuarios, instalaciones hidraulicas subterraneas y fortalezas insulares.
- Instrucciones en chino e ingles para describir apariencia del personaje, accion, ubicacion, encuadre de camara y presencia o ausencia de HUD.
- No dispone de tool calling, razonamiento multi-paso, agentes, modo thinking, vision ni audio: es un adaptador de generacion de imagen.

## Casos de uso

- Mockups de capturas de videojuego: generar pantallas ficticias de un run-and-gun indie para presentaciones, paginas de tienda o campanas de financiacion, con HUD y minimapa coherentes.
- Arte conceptual de niveles: iterar rapidamente sobre disposicion de plataformas, escaleras y puntos de salida antes de modelar el nivel real.
- Direccion de arte consistente: usar el LoRA como referencia visual de paleta, contorno y escala de pixel para guiar a ilustradores o para mantener cohesion en una serie de assets.
- Prototipado de interfaz: obtener paneles 1P/2P, barras de vida y minimapas como base para disenar el HUD definitivo en motor.
- Material promocional y redes sociales: crear imagenes ambientales de escenas cooperativas para anuncios, devlogs o portadas de parches.
- Referencia para generacion de sprites por lotes: producir poses de personaje (salto, agachado, disparo, escalada) que sirvan como guia o punto de partida para animacion.
- Exploracion de escenarios tematicos: generar variantes de una misma plantilla de nivel en entornos distintos (jungla, nieve, puerto, fabrica) para evaluar cual encaja mejor con el proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas numericas); solo presenta ajustes de inferencia y galerias de imagenes de ejemplo.

## Requisitos de hardware

- El adaptador en si ocupa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); el requisito real de VRAM lo determina el checkpoint base sobre el que se aplica, no el LoRA.
- VRAM estimada para inferencia: no disponible de forma explicita; depende por completo del modelo base elegido y de la resolucion de salida. Los ejemplos de la model card usan checkpoints en fp8 (`darkbeast3_krea2_fp8`) y `pornmasterMoss_v1`.
- GPU recomendadas: no disponibles en la informacion proporcionada. La variante Krea 2 se documenta sobre un checkpoint fp8, lo que sugiere despliegue en GPU con soporte de punto flotante de 8 bits.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende del modelo base y de la cuantizacion aplicada a este.
- Opciones de despliegue: ComfyUI (etiqueta explicita `comfyui`), y en general cualquier runtime que cargue LoRA en formato safetensors sobre el checkpoint base (por ejemplo, Automatic1111/Forge o diffusers).
- Latencia y throughput: no disponibles. Los ajustes documentados son de 30 pasos (Krea 2) y 50 pasos (MOSS Image) con sampler Euler.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del adaptador | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Run-and-Gun-Platform | LoRA de estilo pixel art arcade run-and-gun | 234,7 MB / 148,7 MB | zh, en | mitnc-1.0 | Hugging Face y Civitai (modelo 2992824) |
| Naidan-Gothic-Side-Scroller | LoRA de estilo pixel art gotico lateral | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| Naidan-Side-View-Arcade-Fighters | LoRA de estilo arcade de lucha lateral | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| Naidan-3D-Fighting-Game | LoRA de estilo de lucha 3D | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |

Las alternativas mas directas son los otros recursos de la misma serie Naidan, que cubren generos de videojuego distintos; no se dispone de datos de parametros, entrenamiento ni rendimiento de esos repositorios en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion publicada es minima: no hay datos de entrenamiento, parametros, evaluacion cuantitativa ni resolucion recomendada, lo que dificulta juzgar sesgos o cobertura del estilo.
- El LoRA esta entrenado sobre checkpoints concretos y documentado con ajustes especificos de fuerza (0,85 y 0,8) y sampler; fuera de esos rangos el resultado puede degradarse o mezclarse indebidamente con el estilo del checkpoint base.
- Las imagenes de ejemplo cargan en algunos casos otros LoRA adicionales, por lo que reproducir exactamente esos resultados exige replicar toda la pila de adaptadores.
- El disparador `runandgunplatformmale` esta orientado a personajes masculinos; la model card no documenta el comportamiento con otros tipos de personaje.
- Sesgos conocidos: no disponibles. Al ser un LoRA de estilo entrenado sobre una coleccion de imagenes concreta, heredara los sesgos visuales de esa coleccion y del checkpoint base.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si existe riesgo de artefactos propios de la difusion (manos, texto de HUD ilegible, incoherencias de perspectiva).
- Idioma: las instrucciones estan documentadas en chino e ingles; no hay evidencia de soporte para indicaciones en castellano.
- Licencia: mitnc-1.0, etiquetada como "other"; conviene revisar el fichero LICENSE del repositorio antes de uso comercial, ya que las condiciones no estan resumidas en la model card y pueden heredar restricciones del modelo base.
- Para produccion: el repositorio tiene 38 descargas y 1 "like", y fue actualizado el 31 de diciembre de 2026; es un recurso de autor individual sin soporte ni garantias documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Run-and-Gun-Platform
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Run-and-Gun-Platform/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Run-and-Gun-Platform/blob/main/SHA256SUMS.txt
- Descarga variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Run-and-Gun-Platform/resolve/main/runandgunplatformmale--v3393908.safetensors?download=true
- Descarga variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Run-and-Gun-Platform/resolve/main/runandgunplatformmale_moss--v3421824.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games
- Serie de arcade: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/games/games-arcade
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2992824
- Civitai (modelo): https://civitai.com/models/2992824
- Civitai (Krea 2, version 3393908): https://civitai.com/models/2992824?modelVersionId=3393908
- Civitai (MOSS Image, version 3421824): https://civitai.com/models/2992824?modelVersionId=3421824
- Repositorio relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Gothic-Side-Scroller
- Repositorio relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Side-View-Arcade-Fighters
- Repositorio relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-3D-Fighting-Game
