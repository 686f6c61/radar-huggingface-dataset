# rheemai24/MRASAM_APP

## Resumen

`rheemai24/MRASAM_APP` no es un modelo de lenguaje, sino el repositorio de Hugging Face que aloja la ficha y los artefactos de presentación de Marsam (مرسم), una aplicación de escritorio para macOS que funciona como estudio de IA local. La aplicación integra generación de imágenes, chat con modelos locales, asistencia de código sobre carpetas del equipo, síntesis de voz, música, efectos de sonido, transcripción y generación de vídeo corto, todo ejecutado en local mediante MLX sobre Apple silicon.

El autor del repositorio es `rheemai24` y la aplicación se publica desde el repositorio de GitHub `abdulraheem81/marsam-app`. La propuesta es totalmente offline tras la descarga inicial de cada modelo: no requiere cuenta, suscripción ni conexión a servicios en la nube. El repositorio de Hugging Face tiene un tamaño de 0.0 GB, cero descargas y cero likes, y la model card no describe pesos ni arquitectura propia: enumera los modelos de terceros que la aplicación puede orquestar.

Es relevante ahora porque muestra un patrón creciente de aplicaciones lanzadera que agrupan modelos abiertos (FLUX.2 klein, Qwen3.5, Whisper, Wan 2.2, entre otros) bajo una interfaz común local. Conviene subrayar que el código de la aplicación no es abierto: solo la web y los binarios se distribuyen en GitHub, mientras que los modelos subyacentes conservan sus licencias individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. El repositorio no contiene un modelo propio; es una aplicación que orquesta modelos de terceros ejecutados con MLX |
| Parametros totales | No disponible (depende del modelo de terceros seleccionado en la aplicación) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles como conjunto; la model card menciona soporte destacado de arabe en chat y voz, y transcripcion en 99 idiomas con Whisper large v3 turbo |
| Licencia | No disponible para el repositorio y la aplicación (la app es gratuita pero su codigo no es publico); cada modelo de terceros mantiene su propia licencia |
| Formato de pesos | No disponible en el repositorio (los modelos se descargan desde Hugging Face en formato MLX) |

## Arquitectura y entrenamiento

No existe un modelo entrenado por el autor en este repositorio. Marsam es una aplicación nativa de macOS 14 o superior para Apple silicon (M1 o posterior) que utiliza MLX como runtime de inferencia. La model card indica que la aplicación puede ejecutar modelos preentrenados de terceros descargados desde Hugging Face, entre ellos FLUX.2 klein 4B (4,6 GB), Z-Image Turbo (5,9 GB), MOSS Image SFT (7,5 GB), Qwen3.5 4B (3,1 GB), VoxCPM2 (2,3 GB), Stable Audio 3 small (3,5 GB), Whisper large v3 turbo (1,6 GB) y Wan 2.2 5B (18 GB). Tambien menciona compatibilidad con FLUX.1, FLUX 3 Image klein, Krea 2 y Qwen Image.

No se proporcionan datos de entrenamiento, composicion de dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de inferencia propias. El unico detalle operativo relevante es que la generacion de imagenes con FLUX.2 klein 4B en cuatro pasos tardo aproximadamente un minuto por imagen en un Mac de pruebas con 7 GB de memoria, segun la model card.

## Capacidades

- Generacion de imagenes a partir de texto, edicion por descripcion, inpainting y uso de imagenes de referencia.
- Combinacion de varias LoRA simultaneamente, previsualizacion en vivo, zoom, comparacion antes y despues, y ampliacion 2x y 4x.
- Control de parametros de difusion: pasos, guidance, semilla y shift.
- Chat con modelos de lenguaje locales, incluidos modelos con capacidad de vision, con posibilidad de generar imagenes dentro de la conversacion.
- Asistencia de codigo sobre una carpeta local: muestra cada cambio antes de aplicarlo, pide confirmacion para cada comando y permite deshacer modificaciones.
- Sintesis de voz (texto a voz) en 30 idiomas, arabe incluido, segun la model card.
- Generacion de musica y efectos de sonido.
- Transcripcion de audio a texto y generacion de subtitulos, con Whisper large v3 turbo en 99 idiomas.
- Generacion de videos cortos a partir de texto o de una imagen; la propia model card la describe como experimental, lenta y con resultados todavia toscos.
- Conversacional en arabe e ingles, con asistencia para convertir una idea en arabe en un prompt completo en ingles.

## Casos de uso

- Generacion de imagenes privada para diseno grafico: el usuario describe una escena y obtiene imagenes con FLUX.2 klein 4B o Z-Image Turbo sin enviar prompts a servicios externos, lo que resulta adecuado para material confidencial o trabajo editorial.
- Edicion e inpainting de fotografias de producto: la aplicacion permite modificar zonas concretas con instrucciones en lenguaje natural y ampliar el resultado hasta 4x, sin subir los originales a la nube.
- Asistente de programacion local: el modelo de chat trabaja sobre una carpeta del equipo mostrando cada cambio antes de aplicarlo y solicitando confirmacion para ejecutar comandos, lo que encaja en tareas de refactorizacion acotadas y revision de codigo con datos sensibles.
- Transcripcion de reuniones y generacion de subtitulos: Whisper large v3 turbo transcribe grabaciones en 99 idiomas offline, util para periodismo, docencia o investigacion con material no publicable.
- Locucion y doblaje en arabe: VoxCPM2 permite generar voz sintetica en 30 idiomas, incluido el arabe, para prototipos de audiolibros, avisos o contenido educativo grabado sin estudios externos.
- Composicion de musica y efectos para videojuegos o piezas cortas: Stable Audio 3 small genera pistas y efectos onomatopeyicos en local para iterar rapidamente sin coste por peticion.
- Prototipado de video corto: Wan 2.2 5B permite generar clips de pocos segundos a partir de una imagen o un texto; sus limitaciones lo hacen adecuado para bocetos y pruebas conceptuales, no para produccion final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento mencionado en la model card es que una imagen generada con FLUX.2 klein 4B en cuatro pasos tardo alrededor de un minuto en un Mac de pruebas con 7 GB de memoria.

## Requisitos de hardware

- Requisito de plataforma: macOS 14 o superior y Apple silicon (M1 o posterior). No funciona en Mac con procesador Intel ni en Windows, segun la model card.
- Memoria unificada: las imagenes de ejemplo se generaron con 7 GB; la model card recomienda 16 GB o mas para modelos grandes y senala que Wan 2.2 5B necesita 16 GB o mas.
- Tamano minimo por modelo: FLUX.2 klein 4B ocupa 4,6 GB, Qwen3.5 4B 3,1 GB, Whisper large v3 turbo 1,6 GB, VoxCPM2 2,3 GB, Stable Audio 3 small 3,5 GB, Z-Image Turbo 5,9 GB, MOSS Image SFT 7,5 GB y Wan 2.2 5B 18 GB.
- Opcion de despliegue: aplicacion nativa empaquetada como `Marsam.dmg`; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se conoce el dato aproximado de un minuto por imagen con FLUX.2 klein 4B en un M1 con 7 GB de memoria; no hay cifras para chat, voz ni video.

## Comparativa con modelos similares

La model card no ofrece una comparativa formal. La siguiente tabla contrasta Marsam con alternativas conocidas del mismo tipo, es decir, entornos de IA local, usando unicamente los datos presentes en la informacion disponible:

| Herramienta | Modelos incluidos | Plataforma | Codigo abierto | Licencia | Estado en el repositorio |
|---|---|---|---|---|---|
| Marsam | Imagen, chat, codigo, voz, musica, transcripcion, video | macOS 14+ con Apple silicon | No: la app es gratuita pero su codigo no es publico | No disponible; licencias por modelo de terceros | Repositorio `rheemai24/MRASAM_APP` con 0 GB, 0 descargas y 0 likes |
| Alternativas con despliegue local tipo llama.cpp u Ollama | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos verificables de otras aplicaciones comparables dentro de la informacion proporcionada, por lo que no se incluyen cifras de parametros, contexto ni rendimiento frente a terceros.

## Limitaciones y advertencias

- `rheemai24/MRASAM_APP` no contiene pesos ni un modelo entrenado; es una ficha de aplicacion con licencia, idiomas, pipeline y tipo de parametros sin declarar. No debe tratarse como un LLM ni como un modelo de difusion.
- El codigo de la aplicacion no es de codigo abierto: solo la pagina web y los binarios estan publicados en GitHub.
- La aplicacion no esta registrada en el programa de desarrolladores de Apple, por lo que macOS bloquea la primera ejecucion y requiere un paso manual en Ajustes del sistema; el usuario puede verificar la integridad descargando el SHA-256 publicado en las releases de GitHub.
- Licencias heterogeneas: cada modelo de terceros tiene su propia licencia y la model card advierte de que algunos no permiten uso comercial. Debe revisarse individualmente antes de cualquier uso profesional.
- El repositorio en Hugging Face no registra descargas ni likes y ocupa 0.0 GB, lo que indica que no distribuye contenido sustancial; no hay evidencia de mantenimiento ni de soporte.
- Idiomas: la model card no declara un conjunto de idiomas para el chat; solo destaca arabe e ingles y menciona 99 idiomas para la transcripcion y 30 para la sintesis de voz.
- Riesgos habituales de los modelos subyacentes: sesgos, alucinacion y errores en tareas abiertas no se cuantifican en la model card, por lo que hay que evaluarlos por separado en cada modelo descargado.
- La generacion de video se describe como experimental, lenta y de calidad preliminar.
- La sintesis con clonacion de voz esta admitida en algunos modelos de voz; la model card exige limitarse a la propia voz o a voces con consentimiento explicito.
- No hay soporte para Intel Mac ni Windows.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rheemai24/MRASAM_APP
- Repositorio GitHub de la aplicacion: https://github.com/abdulraheem81/marsam-app
- Releases y SHA-256: https://github.com/abdulraheem81/marsam-app/releases
- Descarga directa de Marsam.dmg: https://github.com/abdulraheem81/marsam-app/releases/latest/download/Marsam.dmg
- Pagina web del proyecto: https://abdulraheem81.github.io/marsam-app/
