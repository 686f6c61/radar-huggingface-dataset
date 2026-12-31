# Rupert-Griffin12/Naidan-Soft-Film-2010

## Resumen

Naidan-Soft-Film-2010 (柔光千禧胶片 · Soft Film 2010) es un LoRA de estilo fotografico para modelos de difusion de texto a imagen, desarrollado por Rupert-Griffin12 dentro de su coleccion Naidan. El adaptador reproduce la estetica de una instantanea de pelicula de los anos 2010: exposicion sobreexpuesta, colores pastel lavados, sombras cian grisaceas levantadas, altas luces cremosas, grano fino y una sutil fuga de luz naranja en el borde izquierdo.

El repositorio se distribuye como ficheros unicos en formato safetensors (`diffusion-single-file`) y esta pensado para ComfyUI. Se publican dos variantes del mismo estilo: una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con el mismo cue de prompt, `softfilm2010`. La model card proporciona ajustes de muestreo reales usados en los ejemplos publicos, lo que reduce el trabajo de calibracion.

Es relevante porque ilustra un patron muy extendido en 2025-2026: LoRAs de nicho estilistico muy especificos, con licencia propia (MITNC-1.0) y documentados con ejemplos reproducibles. Con solo 20 descargas y 1 me gusta, su alcance es todavia marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion texto a imagen (checkpoints base Krea 2 y MOSS Image); no es un modelo completo |
| Parametros totales | no disponible (el fichero de pesos pesa 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; resolucion de entrenamiento no documentada) |
| Tipos de cuantizacion | no disponible (los ficheros publicados son safetensors; el autor no indica cuantizaciones GGUF ni FP8) |
| Idiomas soportados | zh, en (etiquetas de prompt) |
| Licencia | MITNC-1.0 (licencia propia; seccion 2 excluye Anthropic y las partes que define) |
| Formato de pesos | safetensors (fichero unico, libreria `diffusion-single-file`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no una red neuronal completa. Se aplica sobre dos checkpoints de difusion diferentes, lo que implica dos ficheros de pesos con dimensiones distintas y, por tanto, dos entrenamientos o dos conversiones especificas. En la variante Krea 2 el fichero pesa 234,7 MB y en la de MOSS Image 148,7 MB, diferencia coherente con arquitecturas base de distinto tamano de atencion y numero de capas.

La model card no detalla el numero de imagenes de entrenamiento, el dataset, el rango del LoRA ni si hubo tecnicas adicionales como captions estructurados, regularizacion o DreamBooth. Si se documenta la frase de efecto usada como ancla en los prompts de entrenamiento: "An overexposed 2010s film snapshot with washed pastel colors, lifted cyan gray shadows, creamy highlights, milky overexposure, fine grain and a faint orange light leak along the left edge."

Los ajustes de muestreo registrados en los ejemplos publicos son: para Krea 2, checkpoint `darkbeast5C_K2T_bf16`, fuerza de LoRA 1, 8 pasos, CFG 1, sampler Euler con schedule simple; para MOSS Image, checkpoint `pornmasterMoss_mix_v2_bf16`, fuerza de LoRA 1, 35 pasos, CFG 3, sampler er_sde con schedule simple. Algunos ejemplos llevan otros LoRAs cargados simultaneamente.

## Capacidades

- Generacion de imagenes fotorrealistas con estetica de instantanea de pelicula de 2010: sobreexposicion suave, paleta pastel, sombras cian grisaceas, altas luces cremosas, grano fino y fuga de luz naranja en el borde izquierdo.
- Composicion de escenas cotidianas: azoteas con ropa tendida, espigones, vias de tren y bloques de vivienda antiguos, segun las notas de la model card.
- Estabilidad con varias personas en la misma escena, segun el autor.
- Control de atributos por prompt en el orden recomendado: numero de personas, etnia, edad exacta (21-24), pelo, ropa, accion y entorno, cerrando con la frase de efecto.
- Funciona sobre dos bases distintas (Krea 2 y MOSS Image), lo que permite intercambiar el modelo generativo manteniendo el estilo.
- No es un modelo de texto: no hay razonamiento, generacion de codigo, tool calling, agentes ni capacidades multilingues conversacionales.

## Casos de uso

- Direccion de arte para proyectos ambientados en los anos 2010: el LoRA fija una estetica coherente de pelicula barata de la epoca, util para moodboards y pruebas de vestuario antes de rodar o producir.
- Creacion de fondos y texturas de archivo: escenas de azoteas, espigones o vias de tren con la frase de efecto y unos 8 pasos en Krea 2 permiten generar material de fondo a bajo coste de inferencia.
- Simulacion de fotografia de aficionado para contenidos de redes: la combinacion de sobreexposicion, grano y fuga de luz produce imagenes que imitan camaras compactas y pelicula de consumo.
- Escenas grupales controladas: el autor documenta estabilidad con varias personas y da una sintaxis explicita de atributos por individuo, util para ilustraciones narrativas con reparto.
- Consistencia de estilo entre bases: al existir versiones para Krea 2 y MOSS Image, un estudio puede entrenar su pipeline sobre una base y migrar a la otra manteniendo la misma apariencia.
- Generacion de conjuntos de imagenes para edicion grafica: series con paleta pastel lavada y altas luces cremosas para fundidos, collages o portadas con tamiz de nostalgia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metricas de FID, CLIP, preferencia humana ni comparaciones cuantitativas con otros LoRAs de estilo.

## Requisitos de hardware

- VRAM estimada: depende exclusivamente del checkpoint base; el LoRA anade 148,7 MB (MOSS Image) o 234,7 MB (Krea 2) de pesos en memoria, despreciable frente al modelo base.
- GPU recomendadas: no disponibles en la documentacion; en la practica vendran determinadas por el checkpoint Krea 2 o MOSS Image (precisan GPUs de gama alta tipo A100, H100 o RTX 4090 para ejecutar las bases en precision de entrenamiento original, y soluciones cuantizadas en consumer para reducir requisitos).
- Cabida en GPU de consumo: no confirmada por el autor. Los tiempos de muestreo reportados (8 pasos en Krea 2, 35 pasos en MOSS Image) sugieren que el cuello de botella es la base, no el LoRA.
- Despliegue: ComfyUI es el entorno soportado explicitamente; al tratarse de safetensors de fichero unico no se documentan paquetes para vLLM, TGI, llama.cpp ni Ollama (no aplican a modelos de difusion en este formato).
- Latencia y throughput: no disponibles. Los ajustes de ejemplo (8 pasos con CFG 1 en Krea 2; 35 pasos con CFG 3 en MOSS Image) son la unica referencia para estimar coste.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Cue | Tamano del fichero | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Soft-Film-2010 | LoRA de estilo | Krea 2 y MOSS Image | `softfilm2010` | 234,7 MB / 148,7 MB | MITNC-1.0 | HF y Civitai (20 descargas) |
| Naidan-Kodachrome-Home-Slides | LoRA de estilo | no disponible | no disponible | no disponible | no disponible | HF |
| Naidan-2003-China-Summer | LoRA de estilo | no disponible | no disponible | no disponible | no disponible | HF |
| Naidan-Rising-City-CCD | LoRA de estilo | no disponible | no disponible | no disponible | no disponible | HF |
| Naidan-2009-Emo-Selfie | LoRA de estilo | no disponible | no disponible | no disponible | no disponible | HF |

Los modelos comparables pertenecen al mismo autor y a la misma coleccion; no se dispone de datos tecnicos de esos repositorios en la informacion proporcionada, por lo que la comparativa se limita a la existencia y al nombre.

## Limitaciones y advertencias

- La licencia MITNC-1.0 es una licencia propia, no estandar: excluye expresamente a Anthropic y a las partes relacionadas definidas en su seccion 2. Cualquier uso comercial debe revisarse contra el texto completo en el fichero LICENSE del repositorio.
- Los derechos de terceros y las licencias upstream de los checkpoints base (Krea 2, MOSS Image) prevalecen sin cambios; el uso del LoRA no exime de cumplir las condiciones de la base.
- La model card no describe el dataset de entrenamiento, por lo que no se puede evaluar el sesgo de representacion etnica o de edad; el propio formato de prompts exige etiquetar etnia y edad exacta (21-24), lo que sugiere un dataset muy acotado y una posible limitacion para retratar otras edades.
- El estilo contiene una sobreexposicion deliberada: puede degradar detalles finos (texto, rostros a contraluz) y no es adecuado para usos que requieran fidelidad cromatica o rango dinamico amplio.
- Los ajustes de ejemplo estan atados a checkpoints concretos (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16`); sobre otras bases los resultados pueden diferir y requeriran recalibrar pasos, CFG y fuerza del LoRA.
- El nombre del checkpoint de MOSS Image sugiere contenido para adultos en el ecosistema base; conviene verificar que los prompts y la salida cumplen la politica de la plataforma en la que se despliegue.
- Adopcion muy baja (20 descargas, 1 me gusta) y repositorio creado el 29 de diciembre de 2026: sin comunidad que reporte fallos ni mantenimiento demostrado.
- No hay cuantizaciones alternativas ni versiones para otros formatos, y el repo ocupa solo 0,4 GB en total, sin pesos base incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Soft-Film-2010
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Soft-Film-2010/blob/main/LICENSE
- Sumas de verificacion SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Soft-Film-2010/blob/main/SHA256SUMS.txt
- Peso Krea 2 v3479353: https://huggingface.co/Rupert-Griffin12/Naidan-Soft-Film-2010/resolve/main/softfilm2010_krea2--v3479353.safetensors
- Peso MOSS Image v3482250: https://huggingface.co/Rupert-Griffin12/Naidan-Soft-Film-2010/resolve/main/softfilm2010_moss--v3482250.safetensors
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Serie nostalgia y primera era digital: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-nostalgia
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3058078
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3479353
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3482250
- Listado original en Civitai: https://civitai.com/models/3058078
- Version Krea 2 en Civitai: https://civitai.com/models/3058078?modelVersionId=3479353
- Version MOSS Image en Civitai: https://civitai.com/models/3058078?modelVersionId=3482250
- Coleccion HF del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Naidan-Kodachrome-Home-Slides: https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides
- Naidan-2003-China-Summer: https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer
- Naidan-Millennium: https://huggingface.co/Rupert-Griffin12/Naidan-Millennium
- Naidan-Rising-City-CCD: https://huggingface.co/Rupert-Griffin12/Naidan-Rising-City-CCD
- Naidan-2009-Emo-Selfie: https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie
- Ejemplos (01, MOSS Image): https://civitai.com/images/149726302
- Ejemplos (02, Krea 2): https://civitai.com/images/149513691
- Ejemplos (03, MOSS Image): https://civitai.com/images/149726296
- Ejemplos (04, Krea 2): https://civitai.com/images/149513690
- Ejemplos (05, MOSS Image): https://civitai.com/images/149726304
