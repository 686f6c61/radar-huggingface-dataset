# Rupert-Griffin12/Naidan-Ancient-Cinema

## Resumen

Naidan-Ancient-Cinema es un LoRA de estilo para modelos de difusion de texto a imagen que reproduce la estetica de las peliculas de epoca chinas clasicas: riberas y embarcaderos, calles de mercado, senderos de montana, patios de templo, murallas y noches iluminadas por farolillos, con ramas de sauce, juncos o pilares desenfocados en primer plano y montanas y salones disueltos en la niebla. Lo publica el autor Rupert-Griffin12 (bajo la marca Naidan) en Hugging Face, con distribucion paralela en Civitai.

Se sirve en dos ficheros independientes en formato safetensors, uno para el checkpoint Krea 2 (234,7 MB) y otro para MOSS Image (148,7 MB), ambos con el disparador `ancientcinemaconcept`. El repositorio ocupa 0,4 GB y esta etiquetado como `diffusion-single-file`, lo que permite cargarlo directamente en ComfyUI sin depender de una libreria de difusion completa. La relevancia practica es concreta: es un adaptador listo para produccion visual que fija un look cinematografico restringido en color y con poca profundidad de campo, documentado con parametros de muestreo reales para dos checkpoints distintos.

No es un modelo de lenguaje: no hay parametros base propios, ni contexto de tokens, ni razonamiento, ni tool calling. Toda la informacion se refiere al adaptador y a su integracion con los modelos base de difusion, un detalle importante para no confundir la ficha con la de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto-a-imagen; ficheros unicos en safetensors |
| Parametros totales | no disponible (no se declara el numero de parametros del adaptador; los ficheros pesan 234,7 MB y 148,7 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; depende del modelo de difusion base) |
| Tipos de cuantizacion | no disponible (pesos entregados en safetensors; la cuantizacion depende del runtime de ComfyUI) |
| Idiomas soportados | zh, en (etiquetas de prompt) |
| Licencia | MITNC-1.0 (campo "other" en Hugging Face) |
| Formato de pesos | safetensors (diffusion-single-file) |
| Modelos base compatibles | Krea 2 (`ancientcinemaconcept_krea2--v3467565.safetensors`) y MOSS Image (`ancientcinemaconcept_moss--v3463548.safetensors`) |
| Tamano del repositorio | 0,4 GB |
| Disparador | `ancientcinemaconcept` |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no una red completa. El autor no publica detalles de entrenamiento: no se indica el numero de imagenes, el dataset, la resolucion de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni si hubo tecnicas de regularizacion como captions por lotes o dropout. Tampoco se documentan pasos de preentrenamiento o ajuste adicional; la unica evidencia empirica son las muestras publicadas y los ajustes de inferencia registrados.

La innovacion tecnica practica no esta en la arquitectura sino en el empaquetado y la documentacion de uso: un solo fichero por checkpoint, con nombre de version en el fichero, sumas SHA-256 publicadas en `SHA256SUMS.txt` y una receta de prompt en tres capas (periodo y arquitectura primero, luego vestuario y accion, y finalmente una linea de iluminacion) que termina con una frase fija de profundidad fotografica. Los ajustes de muestreo registrados para los ejemplos son: Krea 2 con `darkbeast5C_K2T_bf16`, LoRA a 1,0, 8 pasos, CFG 1 y sampler Euler con schedule simple; MOSS Image con `pornmasterMoss_mix_v2`, LoRA a 0,8, 35 pasos, CFG 3 y sampler er_sde con schedule simple. Ambas muestras llevan marcas de otros LoRA apilados ademas de este.

## Capacidades

- Generacion de imagenes de texto a imagen con estetica de drama historico chino: paisajes lacustres, embarcaderos, mercados, caminos de montana, patios de templo, murallas y escenas nocturnas con farolillos.
- Control de composicion por capas: plano medio desenfocado (ramas, juncos, pilares) y fondo con niebla y detalles suprimidos.
- Direccion de color restringida y suavidad de pelicula, con lineas de iluminacion sugeridas como `Blue hour slate blue ambient light` o `Restrained amber late afternoon side light`.
- Apilado con otros LoRA: el autor documenta la combinacion con `lightshadowart` a 0,6 para obtener un haz de luz de ventana o de luna.
- Compatibilidad con dos checkpoints distintos de difusion mediante ficheros separados.
- Acepta indicaciones en chino e ingles en el prompt.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision ni audio: no es un modelo de lenguaje.

## Casos de uso

- Direccion de arte para cine y television: generar frames de referencia con un look de epoca coherente (luz restringida, poca profundidad de campo) antes de rodar o como base visual para moodboards de produccion.
- Storyboard de proyectos historicos: iterar rapidamente sobre embarcaderos, plazas de mercado y patios de templo con el disparador `ancientcinemaconcept` y una linea de iluminacion, reduciendo el tiempo de previsualizacion.
- Ilustracion de portadas y material editorial de narrativa historica: el estilo fija una paleta apagada y una atmosfera humeda que combina bien con textos ambientados en epoca imperial.
- Fondos para videojuegos y mods de contexto historico: generar fondos de niebla, murallas y montanas para menus, cartas o pantallas de carga.
- Assets de escenografia para teatro o exhibiciones: visualizar montajes de farolillos, pabellones y patios antes de construirlos, con muestras reproducibles y checksums verificables.
- Produccion de contenido visual en ComfyUI: encadenar el LoRA en un grafo con `lightshadowart` a 0,6 para conseguir haces de luz direccionales en series de imagenes, manteniendo el peso del LoRA entre 0,8 y 1,0 segun el checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metricas como FID, CLIP score, comparativas automaticas ni evaluaciones humanas cuantificadas. Los unicos datos de rendimiento cualitativos son las muestras publicadas y los ajustes de inferencia del cuadro anterior.

## Requisitos de hardware

- Los ficheros del adaptador pesan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); la VRAM real la determina el checkpoint base, no el LoRA.
- No se publican requisitos de VRAM ni GPUs recomendadas para este adaptador. Como referencia general, un LoRA de este tamano se apila sobre el modelo base ya cargado y anade muy poca memoria adicional; para ejecutar los checkpoints base de difusion mencionados en tarjetas consumer de gama alta se necesitan, como minimo, 12-24 GB de VRAM segun resolucion y modelo, dato que no se especifica aqui.
- Despliegue: ComfyUI es el objetivo declarado (etiqueta `comfyui`); al ser ficheros `diffusion-single-file`, se cargan con nodos Load LoRA en safetensors. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, que no aplican a un modelo de difusion LoRA.
- Latencia y throughput: no disponibles. Los ajustes de ejemplo sugieren que con Krea 2 se usan 8 pasos a CFG 1 (muy pocos pasos), mientras que con MOSS Image se requieren 35 pasos a CFG 3, lo que implica un coste de inferencia notablemente mayor en el segundo caso.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Ancient-Cinema | LoRA de estilo (drama historico chino) | Krea 2, MOSS Image | no aplica | no disponible | MITNC-1.0 | HF y Civitai (24 descargas, 1 like) |
| Naidan-90s-Hong-Kong-Film-Still | LoRA de estilo (cine hongkones de los 90) | no disponible en la informacion | no aplica | no disponible | no disponible | HF |
| Naidan-Chinese-Cinema-1960s70s | LoRA de estilo (cine chino 60-70) | no disponible en la informacion | no aplica | no disponible | no disponible | HF |
| Naidan-Olive-Cinema-Grade | LoRA de color (grado oliva) | no disponible en la informacion | no aplica | no disponible | no disponible | HF |

La comparativa con modelos de otra naturaleza (LLM o modelos de difusion completos) no es pertinente: este artefacto es un adaptador de estilo. No se dispone de datos de parametros ni de rendimiento de los trabajos hermanos del autor mas alla de su existencia y tematica.

## Limitaciones y advertencias

- No hay datos de entrenamiento publicados: no se puede evaluar el riesgo de sobreajuste a los ejemplos mostrados ni la generalizacion fuera de interiores y paisajes de inspiracion china clasica.
- Los ejemplos documentados incluyen apilado con otros LoRA, de modo que los resultados del fichero por si solo no estan caracterizados de forma aislada.
- El checkpoint usado en las muestras de MOSS Image (`pornmasterMoss_mix_v2`) sugiere que los ejemplos pueden contener material no apto para entornos infantiles o corporativos segun la configuracion del usuario.
- Licencia MITNC-1.0: es una licencia personalizada, no una licencia abierta estandar. El autor indica que se aplica a su contenido original y que la clausula 2 excluye a Anthropic y a las partes relacionadas definidas en esa clausula; los derechos de terceros y las licencias upstream se mantienen. Antes de uso comercial hay que revisar el texto completo en el enlace a LICENSE, y no existe una declaracion explicita de permisos comerciales en la informacion disponible.
- El idioma de referencia es chino e ingles; la documentacion y las sugerencias de prompt estan mayoritariamente en chino, con traduccion parcial al ingles.
- No se publican requisitos de hardware, latencia ni compatibilidad con versiones concretas de ComfyUI; la reproducibilidad depende de los checksums SHA-256 y de los checkpoints exactos usados en los ejemplos.
- Un adaptador LoRA hereda los sesgos y artefactos del modelo base; el estilo limitado en color puede suprimir detalles clinicos o precisos en escenas no historicas.
- Recomendacion de prompt del propio autor: fijar primero el periodo y la arquitectura, despues el vestuario, la accion y la luz, y cerrar con la frase de profundidad fotografica; saltarse ese orden altera el resultado.

## Enlaces

- [Hugging Face: Rupert-Griffin12/Naidan-Ancient-Cinema](https://huggingface.co/Rupert-Griffin12/Naidan-Ancient-Cinema)
- [Fichero Krea 2 (234,7 MB, v3467565)](https://huggingface.co/Rupert-Griffin12/Naidan-Ancient-Cinema/resolve/main/ancientcinemaconcept_krea2--v3467565.safetensors?download=true)
- [Fichero MOSS Image (148,7 MB, v3463548)](https://huggingface.co/Rupert-Griffin12/Naidan-Ancient-Cinema/resolve/main/ancientcinemaconcept_moss--v3463548.safetensors?download=true)
- [Licencia MITNC-1.0](https://huggingface.co/Rupert-Griffin12/Naidan-Ancient-Cinema/blob/main/LICENSE)
- [SHA256SUMS.txt](https://huggingface.co/Rupert-Griffin12/Naidan-Ancient-Cinema/blob/main/SHA256SUMS.txt)
- [Guia de uso](https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide)
- [Estadisticas de descargas](https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3046509)
- [Serie de estilo](https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style)
- [Cine y correccion de color](https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-cinema)
- [Pagina original en Civitai (modelo 3046509)](https://civitai.com/models/3046509)
- [Version Krea 2 en Civitai](https://civitai.com/models/3046509?modelVersionId=3467565)
- [Version MOSS Image en Civitai](https://civitai.com/models/3046509?modelVersionId=3463548)
- [Imagenes de ejemplo en Civitai (01, 03, 05)](https://civitai.com/images/148838591)
- [Imagenes de ejemplo en Civitai (02, 04)](https://civitai.com/images/148635633)
- [Portfolio de Naidan](https://rupert-griffin12-naidan-portfolio.static.hf.space/)
- [Coleccion Naidan en Hugging Face](https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473)
- [Trabajo relacionado: 90s Hong Kong Film Still](https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still)
- [Trabajo relacionado: Hollywood Technicolor Glamour](https://huggingface.co/Rupert-Griffin12/Naidan-Hollywood-Technicolor-Glamour-Three-Strip-Color)
- [Trabajo relacionado: Olive Cinema Grade](https://huggingface.co/Rupert-Griffin12/Naidan-Olive-Cinema-Grade)
- [Trabajo relacionado: Chinese Cinema 1960s-70s](https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Cinema-1960s70s)
