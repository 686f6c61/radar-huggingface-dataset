# Rupert-Griffin12/Naidan-American-Dorm

## Resumen

Naidan American Dorm es un LoRA de difusión para generación de imágenes de texto (text-to-image) que reproduce dormitorios dobles de universidad estadounidense. Lo publica el usuario Rupert-Griffin12 dentro de la serie de escenas «Naidan» de su portafolio artístico, y se distribuye en dos variantes compatibles con dos checkpoints distintos: Krea 2 y MOSS Image. El modelo no es un LLM ni un modelo multimodal de texto: es un adaptador de bajo rango pensado para inyectarse sobre un checkpoint de difusión ya existente y forzar la composición de una escena concreta (dos camas individuales, dos escritorios bajo la ventana, armario y estantería).

El problema que resuelve es de consistencia de escena: los checkpoints generales rara vez generan de forma fiable una habitación universitaria compartida con la disposición exacta descrita, y menos aún con una vista concreta de cámara. El LoRA fija esa topología mediante la etiqueta de activación `americandormconcept` y soporta dos encuadres documentados: una vista gran angular desde la esquina del techo con overlays de cámara de vigilancia (número de cámara y marca temporal) y una toma interior a la altura de los ojos.

Es relevante ahora por su formato de publicación: pesos en safetensors de archivo único (single-file) listos para ComfyUI, con pesos de 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), parámetros de muestreo publicados y licencia MITNC-1.0, una variante de MIT que excluye a Anthropic y a las partes relacionadas que define. El repositorio completo ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoint de difusion text-to-image; no disponible el backbone concreto de cada checkpoint |
| Parametros totales | No disponible (LoRA; el repo declara pesos de 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el limite lo fija el prompt de texto del checkpoint base) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors sin cuantizar. Las variantes bf16/FP16 dependen del checkpoint base (`darkbeast5C_K2T_bf16` aparece como checkpoint de prueba) |
| Idiomas soportados | Chino (zh) e ingles (en) en el prompt |
| Licencia | MITNC-1.0 (variante de MIT; la seccion 2 excluye a Anthropic y a las partes relacionadas que define) |
| Formato de pesos | Safetensors de archivo unico (`americandormconcept_krea2--v3457579.safetensors`, `americandormconcept--v3432222.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de difusion, es decir, de un conjunto de matrices de bajo rango que se cargan sobre un checkpoint de generacion de imagen congelado. El autor publica dos versiones del adaptador, una para el checkpoint base Krea 2 y otra para MOSS Image, lo que indica que el LoRA se entreno o ajusto por separado para cada backbone. No se detalla en la informacion disponible ni el rango del LoRA, ni el numero de pasos de entrenamiento, ni el tamano o composicion del dataset, ni si se uso regularizacion o tecnicas como DreamBooth.

La innovacion practica esta en el diseno del prompt y en la cobertura de dos encuadres: la etiqueta de activacion `americandormconcept` (seguida de coma) y, a continuacion, una frase descriptiva de camara. Para la vista tipo CCTV se usa una frase como «A high corner wide angle surveillance view shows a shared American college bedroom at night, with small white camera and timestamp overlays along the upper edge.» y se escriben los textos del overlay entre comillas (por ejemplo «CAM 02 DORM 314» y una hora). Para la vista a nivel de ojos se usa «An eye level interior photograph looks into a compact shared American college bedroom.». Se desaconseja subir el peso por encima de 0,6 porque el modelo revierte hacia las poses sentadas y vestidas del conjunto de entrenamiento y las poses complejas se rompen.

## Capacidades

- Generacion de imagenes text-to-image de dormitorios dobles universitarios estadounidenses con la disposicion descrita: dos camas individuales con estructura de madera contra las paredes laterales, alfombra grande entre ellas, dos escritorios con lampara bajo la ventana, armario de madera y estanteria baja en la esquina, collage de fotos y guirnaldas de luces en las paredes.
- Control de encuadre: vista gran angular elevada desde una esquina del techo con overlays de camara de vigilancia (identificador y marca temporal) y toma interior a la altura de los ojos.
- Renderizado de superposiciones de texto dentro de la imagen (identificador de camara y hora) mediante cadenas entre comillas en el prompt.
- Control de la escena mediante descripcion en lenguaje natural del color de las camas, la alfombra, los escritorios y la ventana.
- Descripcion explicita del numero de personas, su posicion y su accion en frases sencillas.
- Compatibilidad de despliegue con ComfyUI (etiqueta `comfyui`) y con checkpoints Krea 2 y MOSS Image.
- Prompts en chino y en ingles.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni modalidades de audio o video: es exclusivamente un generador de imagen.

## Casos de uso

- Previsualizacion de escenarios para guion o storyboard: el LoRA fija de forma consistente la misma habitacion universitaria en multiples planos (CCTV y nivel de ojos), lo que permite mantener continuidad de espacio entre tomas sin reintentar cada imagen desde cero.
- Diseno de interiores y ambientacion virtual: se describen colores de camas, alfombra, escritorios y ventana en lenguaje natural y se obtienen variaciones controladas del mismo espacio para presentar alternativas a un cliente.
- Recreacion de estetica de camara de vigilancia: los overlays de identificador y marca temporal permitidas permiten generar fotogramas de CCTV ficticios con la misma puesta en escena, util en proyectos de ficcion, juegos o maquetas narrativas.
- Ilustracion de ficcion y narrativa universitaria: alumnos, habitaciones compartidas y escenas nocturnas de campus con una topologia de habitacion coherente entre ilustraciones de un mismo capitulo.
- Escenas con personajes: el modelo acepta indicaciones sobre cuantas personas hay, donde estan y que hacen, lo que sirve para generar ilustraciones de conversacion o descanso en el dormitorio.
- Prototipado de entornos para videojuegos o experiencias interactivas: generacion rapida de conceptos de habitacion compartida a partir de los cuales modelar en 3D.
- Pruebas de pipelines de difusion: al publicar parametros concretos de muestreo (steps, CFG, sampler y schedule) por version, sirve como caso de referencia reproducible para validar flujos de ComfyUI y el comportamiento de LoRAs encadenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye parametros de muestreo de los ejemplos publicados:

| Version | Checkpoint de prueba | Peso LoRA | Steps | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 (con otros LoRA) | `darkbeast5C_K2T_bf16` | 0.8 | 8 | 1 | Euler · simple |
| MOSS Image (con otros LoRA) | `pornmasterMoss_v1` | 0.6 | 50 | 3 | Euler · sgm_uniform |

Ambas filas corresponden a ejemplos con otros LoRA cargados ademas de este; la intensidad indicada es solo la de este archivo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El consumo lo determina casi por completo el checkpoint base (Krea 2 o MOSS Image), no el LoRA; los pesos del adaptador son de 148,7 MB y 234,7 MB, cantidades marginales frente al checkpoint.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un LoRA para un modelo de difusion de imagen, el requisito real es el del checkpoint base; los repositorios de Krea 2 y MOSS Image no detallan aqui sus requisitos.
- Cabe en GPU de consumo: no se puede confirmar con los datos disponibles, ya que depende del checkpoint base y no del adaptador.
- Opciones de despliegue: ComfyUI (etiqueta explicita en el repo), mediante carga del safetensors de archivo unico; no se documentan otros backends como diffusers, Automatic1111 u otros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El autor publica una familia de LoRA de escenas del mismo portafolio, que son las alternativas mas directas. No hay datos de parametros ni de rendimiento para ellas en la informacion disponible.

| Modelo | Categoria | Contexto / escena | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan American Dorm | LoRA de escena, dormitorio universitario estadounidense | Dos camas, dos escritorios, CCTV y nivel de ojos | MITNC-1.0 | Hugging Face y Civitai |
| Naidan Chinese Dorm | LoRA de escena, dormitorio universitario chino | No disponible | No disponible | Hugging Face |
| Naidan University Classroom | LoRA de escena, aula universitaria | No disponible | No disponible | Hugging Face |
| Naidan Male Everyday Spaces | LoRA de escena, espacios cotidianos masculinos | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Este repositorio no es un modelo base: requiere un checkpoint compatible (Krea 2 o MOSS Image) y está pensado para ComfyUI. No funciona de forma autonoma.
- Riesgo de deriva con pesos altos: el autor advierte que por encima de 0,6 el modelo devuelve a las personas a las poses sentadas y vestidas del conjunto de entrenamiento y las poses complejas se rompen.
- El LoRA puede combinarse con otros LoRA (los ejemplos publicados lo hacen con `darkbeast5C_K2T_bf16` y `pornmasterMoss_v1`), pero no se documenta la estabilidad de esas combinaciones ni los conflictos posibles.
- Las capturas de ejemplo se publican en Civitai y en el espacio del autor; no hay evaluacion cuantitativa de calidad ni de fidelidad a la escena.
- Sesgos: no se documentan sesgos explicitos, pero el conjunto de entrenamiento parece dominado por poses sentadas y vestidas, lo que sesga la variedad postural generada.
- Riesgo de alucinacion visual y de incoherencias estructurales en la habitacion (numero de camas, disposicion de escritorios) cuando el prompt contradice la distribucion esperada por el LoRA.
- Limitaciones de idioma: el prompt esta documentado en chino e ingles; no se garantiza el comportamiento con otros idiomas.
- Restricciones de licencia: MITNC-1.0 aplica al material original del autor y su seccion 2 excluye a Anthropic y a las partes relacionadas que define. Los derechos de terceros y las licencias upstream (checkpoints base y otros LoRA) siguen aplicando y deben verificarse antes de uso comercial.
- Contenido: los ejemplos publicados emplean checkpoints de la comunidad no oficiales; conviene revisar las condiciones de cada checkpoint antes de distribuirlo en produccion.
- El modelo esta orientado a un caso de uso muy acotado (dormitorio doble universitario estadounidense); fuera de ese dominio su aportacion frente al checkpoint base es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-American-Dorm
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-American-Dorm/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-American-Dorm/blob/main/SHA256SUMS.txt
- Version Krea 2 (pesos): https://huggingface.co/Rupert-Griffin12/Naidan-American-Dorm/resolve/main/americandormconcept_krea2--v3457579.safetensors?download=true
- Version MOSS Image (pesos): https://huggingface.co/Rupert-Griffin12/Naidan-American-Dorm/resolve/main/americandormconcept--v3432222.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Campus y espacios de vida: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-campus
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3022560
- Ficha original en Civitai: https://civitai.com/models/3022560
- Version Krea 2 en Civitai: https://civitai.com/models/3022560?modelVersionId=3457579
- Version MOSS Image en Civitai: https://civitai.com/models/3022560?modelVersionId=3432222
- Coleccion de la serie en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom , https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm , https://huggingface.co/Rupert-Griffin12/Naidan-Male-Everyday-Spaces , https://huggingface.co/Rupert-Griffin12/Naidan-Bed-Rot-Daily , https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space , https://huggingface.co/Rupert-Griffin12/Naidan-College-Partys
