# Rupert-Griffin12/Naidan-Rising-City-CCD

## Resumen

Naidan-Rising-City-CCD es un LoRA de estilo de imagen fija (text-to-image) creado por el autor Rupert-Griffin12, publicado en Hugging Face con la librería `diffusion-single-file`. Su proposito es replicar la estetica de las fotografias tomadas con camaras compactas de finales de la decada de 2000 en ciudades chinas: flash directo de camara en primer plano, caras sobreexpuestas frente a fondos oscuros, sombras cian frias, dominantes de fluorescente verde, ventanas quemadas con aberracion cromatica purpura y un sello de fecha naranja en la esquina inferior derecha.

El adaptador se distribuye como un unico archivo de pesos en formato safetensors (234,7 MB), orientado al uso con ComfyUI y checkpoints de la familia Krea 2. Se activa mediante la palabra clave `risingcityccd` y esta pensado para escenas cotidianas de tipo urbano: mercados de electronica, puestos de barbacoa, cibercafes, residencias, trenes antiguos y pisos compartidos.

Su relevancia es acotada: no es un modelo de proposito general sino un recurso de direccion artistica para una estetica muy concreta. Sirve a equipos de diseno, produccion audiovisual y creadores que necesitan coherencia visual de "instantanea analoga/digital temprana" sin montar un pipeline de entrenamiento propio. La licencia MITNC-1.0, con exclusion explicita de Anthropic y partes relacionadas en su seccion 2, introduce una condicion atipica que conviene revisar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image; libreria `diffusion-single-file` |
| Parametros totales | No disponible (el adaptador pesa 234,7 MB en safetensors; no se declara el desglose de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusion) |
| Tipos de cuantizacion | No disponible; el archivo distribuido es safetensors a precision completa del adaptador |
| Idiomas soportados | Chino (zh) e ingles (en) en los prompts |
| Licencia | MITNC-1.0 (`license: other`, `license_name: mitnc-1.0`) |
| Formato de pesos | safetensors (`risingcityccd_krea2--v3510357.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se aplica sobre un checkpoint base de generacion de imagen por difusion. El autor indica como checkpoint de prueba `darkbeast5C_K2T_bf16`, de la familia Krea 2, y en la version para MOSS menciona `MOSS MIX_V2 (bf16)`. El archivo se carga junto al modelo base, no lo sustituye, y el peso del adaptador es el que controla el estilo (fuerza recomendada 1.0).

No se publican detalles de entrenamiento: no hay informacion sobre numero de imagenes, dataset, resolucion de entrenamiento, metodo de captura de datos, epochs ni si hubo tecnicas como DreamBooth, LoRA de texto o entrenamiento con datos sinteticos. El uso descrito se limita a parametros de inferencia registrados: 8 pasos, CFG 1, sampler Euler con scheduler simple para Krea 2; y 35 pasos, CFG 3, sampler `er_sde` con scheduler simple para MOSS. Los prompts siguen una plantilla concreta: empezar por `risingcityccd`, especificar numero de personas y atributos de cada una (etnia, edad exacta 21-24, pelo, ropa, calzado), describir accion y escenario, y cerrar con una frase de flash y sello de fecha, por ejemplo "Hard flash leaves cool cyan shadows and purple fringing, with an orange 08 15 stamp at lower right."

## Capacidades

- Generacion de imagenes fotograficas con estetica de camara compacta de hacia 2009 (flash duro directo, alto contraste, sombras cian).
- Aplicacion de un motivo de estilo concreto: sello de fecha naranja, aberracion cromatica purpura en ventanas quemadas, dominantes verdes de fluorescente.
- Composicion de escenas con varias personas controlada mediante descripcion detallada de cada sujeto (edad, pelo, ropa, calzado).
- Direccion de escena por prompt en chino e ingles.
- Integracion en ComfyUI y en flujos de trabajo basados en LoRA sobre checkpoints Krea 2.
- No dispone de capacidades de razonamiento, tool calling, agentes, vision de entrada, audio ni modo thinking: es un adaptador de generacion de imagen.

## Casos de uso

- Produccion de series fotograficas tematicas "2009 China": el LoRA reproduce de forma consistente la firma de las compactas con flash, lo que permite generar cientos de imagenes coherentes para un libro, exposicion o proyecto editorial sin depender de fuentes de archivo.
- Direccion de arte para cine o publicidad ambientada en los 2000: se usa para crear moodboards y frames de referencia rapidamente coherentes con la epoca, con la ciudad y la iluminacion como variables controladas.
- Diseno de packaging y material musical nostálgico: discos, carteles y merchandising con estetica de fotografia amateur de camara compacta, donde el sello de fecha y el flash son parte del motivo visual.
- Contenido de nostalgia digital para redes: piezas que imitan "fotos rescatadas de una tarjeta SD antigua" de mercados de electronica, cibercafes o trenes nocturnos, un formato con demanda recurrente en plataformas sociales.
- Previsualizacion de localizaciones para produccion: generar variaciones de una escena (puesto de barbacoa, residencia compartida) antes de rodar, para discutir encuadre y luz sin desplazamiento de equipo.
- Prototipado de estilo para agencias: comparar rapidamente el LoRA con otros de la misma serie del autor (Kodachrome Home Slides, 2003 China Summer, Millennium, Soft Film 2010) para elegir el tono de una campana.
- Ilustracion de articulos y reportajes sobre la decada de 2000: imagenes de apoyo que encajan estilisticamente con fotografia documental de la epoca, siempre que se respeten las condiciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un adaptador de estilo para difusion, no existen metricas de evaluacion estandar (MMLU, HumanEval, GSM8K) aplicables. El autor solo documenta ajustes de inferencia: 8 pasos, CFG 1, Euler/simple sobre Dark Beast 5C K2T para Krea 2; 35 pasos, CFG 3, `er_sde`/simple sobre MOSS MIX_V2 para la version MOSS.

## Requisitos de hardware

- VRAM: no disponible de forma especifica. El adaptador suma 234,7 MB al checkpoint base; el consumo dominante depende del modelo de difusion sobre el que se cargue (Krea 2 o MOSS MIX_V2), cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponible. La carga del LoRA en bf16 y la ejecucion en 8 pasos sugiere que el cuello de botella es el checkpoint base, no el adaptador.
- GPU de consumo: no se puede confirmar si cabe en una GPU consumer concreta (RTX 4090, 3090, etc.) porque no se especifican los requisitos del modelo base.
- Despliegue: ComfyUI, indicado explicitamente por las etiquetas y por el formato `diffusion-single-file`; otros entornos compatibles con LoRA safetensors no se documentan.
- Latencia y throughput: no disponible. El ajuste de 8 pasos con CFG 1 apunta a un esquema de inferencia acelerada de pocos pasos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del archivo | Palabra clave | Licencia | Contexto / base |
|---|---|---|---|---|---|
| Naidan-Rising-City-CCD (Krea 2) | LoRA de estilo | 234,7 MB | `risingcityccd` | MITNC-1.0 | Requiere Krea 2 |
| Naidan-Kodachrome-Home-Slides | LoRA de estilo | No disponible | No disponible | No disponible | No disponible |
| Naidan-2003-China-Summer | LoRA de estilo | No disponible | No disponible | No disponible | No disponible |
| Naidan-Millennium | LoRA de estilo | No disponible | No disponible | No disponible | No disponible |
| Naidan-Soft-Film-2010 | LoRA de estilo | No disponible | No disponible | No disponible | No disponible |
| Naidan-2009-Emo-Selfie | LoRA de estilo | No disponible | No disponible | No disponible | No disponible |

Los cinco modelos de la misma serie pertenecen al mismo autor y coleccion ("Naidan · Style"), por lo que son las alternativas naturales de comparacion; no se dispone de sus especificaciones ni de datos de rendimiento en la informacion proporcionada. No hay benchmarks cuantitativos que permitan comparar calidad de generacion entre ellos.

## Limitaciones y advertencias

- Alcance muy estrecho: el LoRA esta entrenado para un estilo y una epoca concretos; fuera de esa estetica (retrato de estudio, paisaje, ilustracion) su comportamiento no esta documentado.
- Sesgo tematico: las instrucciones de prompt piden edades concretas (21-24) y atributos fisicos detallados; no hay guia sobre diversidad, lo que puede producir repeticion de arquetipos visuales.
- Riesgo de contenido no deseado: al generar personas realistas con flash duro y estetica de "foto amateur", conviene revisar los resultados antes de publicarlos, por la posible aparicion de artefactos faciales o composiciones inapropiadas.
- Sin informacion de entrenamiento: al no publicarse dataset ni metodo, no es posible evaluar sesgos presentes en los datos usados.
- Licencia restrictiva: MITNC-1.0 incluye en su seccion 2 una exclusion explicita de Anthropic y de las partes relacionadas que esa clausula define; los derechos de terceros y las licencias upstream aplicables siguen vigentes. Es necesario leer el LICENSE completo antes de cualquier uso comercial o de redistribucion.
- Dependencia del modelo base: requiere un checkpoint compatible (Krea 2 / Dark Beast 5C K2T, o MOSS MIX_V2), cuyas propias condiciones de licencia se aplican de forma independiente y no se detallan.
- Volumen de uso muy bajo en Hugging Face (11 descargas, 1 like) y fecha de actualizacion muy reciente: no hay evidencia de validacion por la comunidad.
- Sin garantias de calidad en prompts en castellano: los idiomas declarados son chino e ingles.
- No se ha verificado la integridad de los pesos; el autor publica un `SHA256SUMS.txt` que conviene comprobar tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Rising-City-CCD
- Descarga del peso: https://huggingface.co/Rupert-Griffin12/Naidan-Rising-City-CCD/resolve/main/risingcityccd_krea2--v3510357.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Rising-City-CCD/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Rising-City-CCD/blob/main/SHA256SUMS.txt
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Nostalgia y primera era digital: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-nostalgia
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079272
- Version 3510357: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510357
- Listado original en Civitai: https://civitai.com/models/3079272
- Listado en Civitai (version 3510357): https://civitai.com/models/3079272?modelVersionId=3510357
- Coleccion HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Ejemplos: https://civitai.com/images/151712621 · https://civitai.com/images/151712653 · https://civitai.com/images/151712782 · https://civitai.com/images/151712812 · https://civitai.com/images/151712839
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Millennium
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Soft-Film-2010
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie
