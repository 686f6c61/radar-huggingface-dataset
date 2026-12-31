# Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative

## Resumen

Naidan-Boomtown-Film-Late-80s-Color-Negative es un LoRA de estilo fotografico para modelos de difusion de texto a imagen, publicado por el usuario Rupert-Griffin12 dentro de la serie Naidan. Su objetivo es reproducir la estetica de la vida urbana de Asia Oriental a finales de los anos ochenta capturada en pelicula de negativo a color: paredes en tonos oliva y mostaza, toldos, iluminacion tungsteno ambar, dominante amarilla calida, grano denso y altas luces con halo suave.

El repositorio distribuye dos pesos independientes en formato safetensors de archivo unico (`diffusion-single-file`), uno para el checkpoint Krea 2 (234,7 MB) y otro para MOSS Image (148,7 MB), ambos activados con la palabra clave `boomtownfilm`. El model card documenta parametros de muestreo verificados para cada variante: 8 pasos con CFG 1 y sampler Euler/simple en Krea 2, y 35 pasos con CFG 3 y sampler er_sde/simple en MOSS Image.

Es relevante para desarrolladores y disenadores que construyen pipelines de generacion de imagen con control estilistico fino, especialmente porque el autor documenta de forma explicita la estructura de prompt recomendada (disparador, sujetos, accion, escena y frase final de luz y grano) y publica sumas SHA-256 para verificar la integridad de los pesos. El uso de la etiqueta `mitnc-1.0` como licencia exige revisar el texto legal antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto-a-imagen Krea 2 y MOSS Image |
| Parametros totales | No disponible (los pesos publicados ocupan 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el limite practico lo fija la ventana de tokens del checkpoint base) |
| Tipos de cuantizacion | No disponible; los archivos distribuidos son safetensors en precision no especificada en el model card |
| Idiomas soportados | Chino (zh) e ingles (en) para los prompts |
| Licencia | `mitnc-1.0` (etiqueta `other` en Hugging Face, con enlace al archivo LICENSE del repositorio) |
| Formato de pesos | safetensors de archivo unico (`diffusion-single-file`), compatible con ComfyUI |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo base. El repositorio contiene dos ficheros: `boomtownfilm_krea2--v3486670.safetensors` y `boomtownfilm_moss--v3486612.safetensors`, pensados para inyectarse sobre los checkpoints Krea 2 y MOSS Image respectivamente. El rango, el alpha y la lista exacta de modulos objetivo no se detallan en la informacion disponible.

El autor no publica datos sobre el conjunto de entrenamiento: ni numero de imagenes, ni composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO (que, por otra parte, no aplican a un adaptador de difusion). La unica informacion operativa son los parametros de muestreo de las imagenes de ejemplo y la receta de prompt documentada: comenzar con `boomtownfilm`, describir numero de personas y atributos individuales (etnia, edad exacta entre 21 y 24 anos, peinado, ropa, calzado), continuar con accion y escenario, y cerrar con una frase de luz y grano. El autor indica que la fuerza recomendada del LoRA es 1.0.

## Capacidades

- Generacion de imagenes de estilo fotografico con estetica de negativo a color de finales de los anos ochenta.
- Control de iluminacion calida tungsteno, dominantes amarillas y grano denso mediante instrucciones en el prompt.
- Escenas urbanas de Asia Oriental: restaurantes de barbacoa, puestos de fideos, puestos de castanas, barberias, banos publicos y posadas antiguas.
- Fotografia de grupos: el autor senala que las tomas de varias personas funcionan de forma estable.
- Descripcion controlada de sujetos con atributos finos (edad concreta, peinado, vestuario, calzado).
- Compatible con ComfyUI y con pipelines de difusion de archivo unico.
- Prompts en chino e ingles.
- No dispone de tool calling, razonamiento multimodal ni capacidades de agente: es un adaptador puramente visual y estilistico.

## Casos de uso

- Direccion de arte para ficcion ambientada en los anos ochenta: el modelo genera imagenes de referencia con iluminacion tungsteno y grano de pelicula para equipos de vestuario, atrezzo y fotografia.
- Produccion de storyboards con estetica coherente: aplicar el LoRA sobre Krea 2 o MOSS Image permite mantener una paleta y textura uniformes a lo largo de todas las viñetas, con 8 pasos y CFG 1 en Krea 2 para iterar rapido.
- Diseno de portadas y material editorial: la combinacion de grano denso, dominante amarilla y altas luces suaves es adecuada para portadas de discos, revistas o carteles con tematica retro.
- Creacion de bancos de imagenes para prototipos de producto: equipos que necesitan fondos y escenas ambientadas en comercios de la epoca pueden generar variaciones sin depender de sesiones fotograficas.
- Ilustracion de articulos y reportajes sobre cultura urbana de Asia Oriental: el autor documenta escenarios concretos (barberias, banos publicos, puestos callejeros) que resultan directamente utilizables.
- Composicion de escenas corales: la estabilidad en tomas de grupo citada por el autor lo hace util para ilustrar escenas con varios personajes y atributos diferenciados por prompt.
- Integracion en herramientas de diseno asistido por IA: al ser un archivo safetensors unico con SHA-256 publicado, puede distribuirse en pipelines internos con verificacion de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los LoRA son aditivos al checkpoint base: el requisito dominante de VRAM lo marca el modelo sobre el que se aplican (Krea 2 o MOSS Image), cuyo consumo concreto no esta disponible en la informacion proporcionada.
- El espacio en disco adicional es reducido: 234,7 MB para la variante Krea 2 y 148,7 MB para la variante MOSS Image, segun los tamanos publicados en el model card; el repositorio completo ocupa 0,4 GB.
- No cabe plantear una GPU recomendada concreta para el adaptador de forma aislada; habria que consultar los requisitos del checkpoint base. Los datos de VRAM para A100, H100 o RTX 4090 no estan disponibles.
- Opciones de despliegue: ComfyUI es el entorno explicitamente soportado (etiqueta `comfyui`). El resto de opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusion de este tipo y no hay informacion sobre soporte en otras herramientas.
- Latencia y throughput: no disponibles, aunque el autor documenta 8 pasos con CFG 1 en Krea 2 y 35 pasos con CFG 3 en MOSS Image, lo que sugiere una generacion sensiblemente mas rapida en la primera variante.

## Comparativa con modelos similares

| Modelo | Tipo | Checkpoint base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Boomtown-Film-Late-80s-Color-Negative | LoRA de estilo, 234,7 MB / 148,7 MB | Krea 2 y MOSS Image | `mitnc-1.0` | Hugging Face y Civitai |
| Naidan-Golden-Fujifilm | LoRA de estilo de la misma serie | No disponible en la informacion | No disponible | Hugging Face |
| Naidan-Faded-Cool-Film | LoRA de estilo de la misma serie | No disponible en la informacion | No disponible | Hugging Face |
| Naidan-Cross-Process-Film | LoRA de estilo de la misma serie | No disponible en la informacion | No disponible | Hugging Face |

Los modelos comparables mas proximos son los otros adaptadores de la misma serie Naidan, que comparten autor y filosofia de publicacion (palabras clave de activacion y guia de prompt), aunque cada uno cubre una estetica de pelicula distinta. No se dispone de datos de rendimiento objetivo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El autor no documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos de representacion ni posibles memorizaciones de las imagenes fuente.
- No hay benchmarks publicados: la calidad debe validarse mediante pruebas propias con los checkpoints base indicados.
- El idioma de los prompts esta limitado a chino e ingles; el comportamiento con prompts en castellano no esta documentado.
- La estetica esta fuertemente sesgada hacia Asia Oriental y hacia la iluminacion tungsteno calida: fuera de ese dominio el efecto puede ser artificial o inconsistente.
- El nombre del checkpoint de prueba en MOSS aparece como `pornmasterMoss_mix_v2_bf16`, lo que sugiere que el autor valido sobre variantes derivadas del modelo base; conviene verificar que el LoRA funciona igual sobre el checkpoint MOSS Image canonico.
- La licencia se declara como `other` con identificador `mitnc-1.0`: es obligatorio leer el archivo LICENSE antes de cualquier uso comercial o redistribucion.
- El archival de los pesos es un archivo safetensors sin cuantizacion documentada, por lo que el requisito real de VRAM depende integramente del checkpoint base.
- El modelo tiene un volumen de adopcion muy bajo (18 descargas y 1 me gusta en el momento de la consulta), lo que limita la evidencia externa sobre su fiabilidad.
- El uso de la variante MOSS exige 35 pasos y CFG 3, con coste computacional notablemente mayor que la variante Krea 2 (8 pasos, CFG 1).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative/blob/main/SHA256SUMS.txt
- Pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative/resolve/main/boomtownfilm_krea2--v3486670.safetensors?download=true
- Pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative/resolve/main/boomtownfilm_moss--v3486612.safetensors?download=true
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Peliculas y revelado: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-emulsion
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063001
- Version Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486670
- Version MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486612
- Modelo en Civitai: https://civitai.com/models/3063001
- Version Krea 2 en Civitai: https://civitai.com/models/3063001?modelVersionId=3486670
- Version MOSS Image en Civitai: https://civitai.com/models/3063001?modelVersionId=3486612
- Muestra 01 (Krea 2): https://civitai.com/images/150034514
- Muestra 02 (MOSS Image): https://civitai.com/images/150030332
- Muestra 03 (Krea 2): https://civitai.com/images/150034515
- Muestra 04 (MOSS Image): https://civitai.com/images/150030358
- Muestra 05 (Krea 2): https://civitai.com/images/150034520
- Trabajo relacionado, Golden Fujifilm: https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm
- Trabajo relacionado, Faded Cool Film: https://huggingface.co/Rupert-Griffin12/Naidan-Faded-Cool-Film
- Trabajo relacionado, Cross Process Film: https://huggingface.co/Rupert-Griffin12/Naidan-Cross-Process-Film
