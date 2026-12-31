# Rupert-Griffin12/Naidan-Cinema-Wide-Lens

## Resumen
Naidan-Cinema-Wide-Lens es un LoRA de un solo archivo (single-file) orientado a text-to-image que aplica un estilo de «lente anamórfica de cine» sobre checkpoints compatibles, en concreto Krea 2 y MOSS Image. Lo publica el autor Rupert-Griffin12 dentro de su serie Naidan de estética fotográfica y de cámara, y se distribuye en formato safetensors listo para cargar en ComfyUI con la etiqueta de disparo `cinemawidelens`.

El efecto que persigue es acotado y descriptivo: escenas nocturnas rodadas con lente anamórfica, con barras negras de letterbox arriba y abajo y un destello horizontal azul fino que atraviesa todo el encuadre a partir de cada fuente de luz presente en la escena. La model card indica que el efecto solo aparece de noche y con luces en el plano, y que las figuras pequeñas en planos generales son las que resultan más cinematográficas, recomendando formato 16:9 (1536×864) y escribir explícitamente las barras negras sólidas.

Es relevante para desarrolladores y artistas que construyen pipelines de generación de imagen con LoRA apilados en ComfyUI, porque documenta configuraciones reales de los ejemplos publicados (steps, CFG, sampler y schedule) y ofrece dos variantes separadas por checkpoint base, cada una con su propio archivo de pesos descargable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA para modelos de difusion text-to-image (checkpoints base Krea 2 y MOSS Image); arquitectura del modelo subyacente no disponible |
| Parametros totales | No disponible (pesos del LoRA: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors en precision del archivo publicado |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | mitnc-1.0 (clasificada como «other» en Hugging Face) |
| Formato de pesos | safetensors (diffusion-single-file) |

Otros datos del repositorio: tamano total de 0,4 GB, 20 descargas, 1 like, creado el 2026-12-29 y actualizado el 2026-12-31. Tag de pipeline: text-to-image. Etiquetas: lora, comfyui, naidan, naidan-camera, krea2, moss-image.

## Arquitectura y entrenamiento
Es un LoRA (Low-Rank Adaptation) empaquetado como archivo unico de difusion, pensado para inyectarse sobre checkpoints base concretos: Krea 2 y MOSS Image. No se publica informacion sobre la arquitectura del checkpoint subyacente, el rango del LoRA, el numero de pasos de entrenamiento, el dataset utilizado ni la composicion de las imagenes de entrenamiento.

Tampoco hay datos sobre tecnicas de entrenamiento (RLHF, DPO, regularizacion por captions, etc.). La unica informacion operativa publicada es la derivada de los ejemplos oficiales: en la variante Krea 2 se registro un setup con checkpoint `darkbeast5C_K2T_bf16`, fuerza de LoRA 1, 8 steps, CFG 1 y sampler Euler con schedule simple; en la variante MOSS Image se registro `fineviewMOSS_moss3DEEPSICK_bf16`, fuerza 0,8 y 25 steps con sampler res_multistep y schedule simple. Ambos ejemplos del primer caso llevan ademas otros LoRA apilados, segun la propia model card.

## Capacidades
- Generacion de imagenes text-to-image con estetica de lente anamorfica de cine, mediante LoRA sobre checkpoints Krea 2 y MOSS Image.
- Aplicacion de letterbox (barras negras solidas arriba y abajo) cuando se solicita explicitamente en el prompt.
- Generacion de destellos de lente azules horizontales que cruzan el encuadre completo a partir de fuentes de luz nocturnas.
- Composicion de escenas con figuras humanas pequenas en planos generales, orientada a resultados cinematograficos.
- Soporte de prompts en chino e ingles; la model card muestra indicaciones equivalentes en ambos idiomas.
- Compatibilidad con flujos de trabajo ComfyUI y con apilamiento de varios LoRA sobre el mismo checkpoint.
- No dispone de capacidades de texto, razonamiento, codigo, vision por comprension, tool calling ni agentes: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso
- Previsualizacion de planos nocturnos de cine o videoclip: aplicar el LoRA con la etiqueta `cinemawidelens` sobre un checkpoint Krea 2 o MOSS Image para obtener storyboards con letterbox y destello anamorfico coherente antes de producir con camara real o render 3D.
- Direccion de arte para portadas y posters: generar key art en 16:9 (1536×864) con barras negras integradas, listo para recorte a formatos editoriales, aprovechando que el estilo reproduce la estetica de proyeccion anamorfica.
- Generacion de fondos ambientales para interfaces: escenas nocturnas con luces y destello azul para cabeceras de web o apps, donde el letterbox refuerza el marco visual de la interfaz.
- Creacion de material para redes sociales de tematica cinematografica: composiciones con figuras pequenas y luces de calle, manteniendo la paleta y el efecto de lente consistente en una serie de publicaciones.
- Prototipado de look-dev en ComfyUI: el autor documenta valores concretos de steps, CFG, sampler y schedule para cada checkpoint base, lo que permite reproducir el aspecto de los ejemplos oficiales y comparar variantes con otros LoRA apilados.
- Produccion de ilustraciones de escenas urbanas nocturnas en pipelines de generacion por lotes: el LoRA es ligero (entre 148,7 y 234,7 MB) y puede cargarse y descargarse junto al checkpoint sin reentrenar el modelo base.
- Composicion de imagenes de referencia para fotografia: usar el LoRA para estudiar encuadres anamorficos y posiciones horizontales de personajes antes de una sesion, tal como sugiere la indicacion de la model card de «colocar a la gente en horizontal».

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Un LoRA de 148,7–234,7 MB anade una sobrecarga minima de memoria sobre el checkpoint base; el requisito dominante es el del checkpoint (Krea 2 o MOSS Image), del que no se han publicado requisitos en esta ficha.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card menciona checkpoints en bf16 (`darkbeast5C_K2T_bf16`, `fineviewMOSS_moss3DEEPSICK_bf16`), lo que implica ejecucion en GPU con soporte de bfloat16.
- Cabe en GPU consumer: no disponible; no se especifica el modelo de GPU minimo para los checkpoints base.
- Opciones de despliegue: ComfyUI (mencionado en las etiquetas y en la seccion de descargas del autor, mediante archivos safetensors single-file). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador de difusion.
- Latencia y throughput: no disponibles. Los ejemplos publicados usan 8 steps con CFG 1 en Krea 2 y 25 steps en MOSS Image, lo que sugiere tiempos de muestreo bajos en el primer caso, pero no se reportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Checkpoints compatibles | Idiomas de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Cinema-Wide-Lens | LoRA text-to-image | 234,7 MB (Krea 2) / 148,7 MB (MOSS Image) | Krea 2, MOSS Image | zh, en | mitnc-1.0 | Hugging Face y Civitai |
| Naidan-Telephoto-Candid | LoRA text-to-image | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Drone-House-Cam | LoRA text-to-image | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Bodycam-View | LoRA text-to-image | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos comparables pertenecen a la misma serie del autor (Naidan, «Camera & Realism») y reproducen esteticas de camara distintas: teleobjetivo, dron y bodycam. No se dispone de parametros, contexto, benchmarks ni licencia detallados para ellos en la informacion proporcionada, por lo que la comparativa se limita a tipo, disponibilidad y proposito.

## Limitaciones y advertencias
- Efecto muy condicionado al contenido: la model card advierte de que las barras negras y el destello azul anamorfico solo aparecen en escenas nocturnas con luces presentes en el plano; en escenas diurnas o sin fuentes de luz el efecto puede no manifestarse.
- Dependencia del checkpoint base: existen dos variantes de pesos separadas y no intercambiables (Krea 2 y MOSS Image); cargar el archivo equivocado sobre un checkpoint que no es el suyo reducira la calidad del resultado.
- Recomendacion de formato y prompts explicitos: el autor indica usar 16:9 a 1536×864 y escribir las barras negras solidas en el prompt; no respetar estas condiciones puede degradar el efecto.
- Los ejemplos publicados en su mayoria combinan el LoRA con otros adaptadores apilados, por lo que el aspecto final depende tambien de esos otros LoRA y no es atribuible unicamente a este archivo.
- Licencia MITNC-1.0: la model card indica que la seccion 2 excluye a Anthropic y a las partes relacionadas definidas en esa seccion; los derechos de terceros y los terminos de las licencias upstream (checkpoints base) se mantienen. Hay que revisar el archivo LICENSE antes de un uso comercial.
- Sesgos, riesgo de alucinacion y limitaciones de idioma de los checkpoints subyacentes: no disponibles en la informacion proporcionada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad objetiva ni de tasa de exito del efecto.
- Datos de adopcion muy bajos (20 descargas, 1 like) y publicacion reciente (2026-12-29), por lo que el soporte y la estabilidad de la comunidad no estan contrastados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Cinema-Wide-Lens
- Licencia (LICENSE): https://huggingface.co/Rupert-Griffin12/Naidan-Cinema-Wide-Lens/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Cinema-Wide-Lens/blob/main/SHA256SUMS.txt
- Pesos variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Cinema-Wide-Lens/resolve/main/cinemawidelens_krea2--v3479157.safetensors?download=true
- Pesos variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Cinema-Wide-Lens/resolve/main/cinemawidelens--v3455091.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie Camera & Realism: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Subserie Viewpoint & focal length: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-distance
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3039943
- Version Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3479157
- Version MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3455091
- Publicacion original en Civitai: https://civitai.com/models/3039943
- Version Krea 2 en Civitai: https://civitai.com/models/3039943?modelVersionId=3479157
- Version MOSS Image en Civitai: https://civitai.com/models/3039943?modelVersionId=3455091
- Ejemplos en Civitai (Krea 2): https://civitai.com/images/149498703, https://civitai.com/images/149498697, https://civitai.com/images/149498696
- Ejemplos en Civitai (MOSS Image): https://civitai.com/images/148194085, https://civitai.com/images/148194086
- Ejemplos en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149498703.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148194085.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149498697.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148194086.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/149498696.jpg
- Coleccion Naidan 02 Camera and Realism: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Telephoto-Candid, https://huggingface.co/Rupert-Griffin12/Naidan-Drone-House-Cam, https://huggingface.co/Rupert-Griffin12/Naidan-Bodycam-View
