# nohamouazine/iridel

## Resumen

Iridel es un modelo de visión-lenguaje de pequeño tamaño (90 millones de parámetros) desarrollado por Noham Ouazine, orientado a tareas de image-to-text: descripción de imágenes, listado de objetos, localización aproximada de objetos sobre una rejilla de 10×10 y respuesta a preguntas de tipo sí/no sobre la presencia de un objeto. Su rasgo diferencial es que no utiliza un codificador de imagen preentrenado: tanto la torre de visión como los bloques multimodales se entrenan desde cero.

La versión actual, Iridel 5, amplía el entrenamiento respecto a Iridel 4 incorporando 504.000 fotografías de Open Images V7, lo que le permite reconocer 174 tipos de objetos frente a los 82 de la versión anterior. El modelo emplea una arquitectura de transformer con 8 bloques solo de imagen seguidos de 8 bloques compartidos de imagen y texto que generan la respuesta token a token, con una entrada de imagen de 160×160 píxeles dividida en parches de 16×16.

Es relevante para desarrolladores e investigadores interesados en modelos multimodales extremadamente pequeños que puedan ejecutarse en el navegador o en hardware muy limitado: el repositorio ocupa 0,6 GB, los pesos en fp16 pesan 181 MB y existe una versión cuantizada en int8 de 91 MB para inferencia local en el navegador sin enviar la imagen a ningún servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con 8 bloques solo de imagen y 8 bloques compartidos de imagen y texto; entrada de 160×160 píxeles en parches de 16×16 con posiciones aprendidas |
| Parametros totales | 90 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generación token a token sobre tareas específicas) |
| Tipos de cuantizacion | fp16 (181 MB) e int8 (91 MB, versión web `iridel-5-web.bin`) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y binario int8 para navegador (`.bin`) |

## Arquitectura y entrenamiento

Iridel procesa la imagen dividiéndola en parches de 16×16 píxeles sobre una entrada de 160×160, con embeddings posicionales aprendidos. La primera mitad de la red son 8 bloques que operan solo sobre la imagen; la segunda mitad son 8 bloques compartidos de imagen y texto que generan la respuesta token a token. El modelo se entrena en cuatro tareas diferenciadas por un token de inicio específico: describir la imagen, listar objetos, listar objetos con su posición en una rejilla de 10×10 y responder preguntas del tipo "¿hay un...?".

Los datos de entrenamiento provienen de COCO 2017 (descripciones y objetos), Flickr30k (descripciones), Visual Genome (objetos, excluyendo las imágenes ya presentes en COCO) y Open Images V7 (descripciones de Localized Narratives, etiquetas verificadas por humanos y cajas). Iridel 4 incorpora mejoras de entrenamiento como un bloque de imagen del doble de tamaño que en Iridel 3, dropout de bloques completos, enmascaramiento del 15 % de las palabras de entrada para forzar el uso de la imagen y recortes más agresivos. El coste de entrenamiento de Iridel 5 fue de aproximadamente 3 horas en una sola H100.

## Capacidades

- Descripción de imágenes en inglés (image captioning).
- Listado de objetos presentes en la imagen.
- Localización aproximada de objetos sobre una rejilla de 10×10 celdas.
- Respuesta a preguntas binarias de presencia de objeto ("¿hay un...?").
- Reconocimiento de 174 tipos de objetos distintos según la evaluación del autor en Open Images.
- No dispone de soporte documentado de tool calling, function calling ni modo agente.
- No dispone de capacidades de audio ni de vídeo.

## Casos de uso

- Descripción automática de imágenes para accesibilidad: el modelo genera una frase en inglés describiendo el contenido principal de una foto, útil para alt-text ligero en aplicaciones web donde no se requiere alta precisión.
- Etiquetado rápido de conjuntos de imágenes: la tarea de listado de objetos permite obtener etiquetas aproximadas de forma local y sin GPU dedicada, aprovechando los 91 MB de la versión int8.
- Filtrado de contenido por presencia de objetos: la tarea de pregunta sí/no permite comprobar si aparece un objeto concreto antes de pasar a un pipeline más costoso.
- Aplicaciones de privacidad en el dispositivo: la demo web ejecuta el modelo en el navegador sin enviar la imagen a ningún servidor, adecuado para escenarios con datos sensibles.
- Prototipado educativo o de investigación: al ser un modelo de 90M parámetros entrenado desde cero sin codificador preentrenado y con código abierto, sirve para estudiar el comportamiento de redes multimodales pequeñas.
- Clasificación por localización aproximada: la salida sobre rejilla de 10×10 permite un recorte o recorte preliminar de la zona de interés en flujos sencillos de preprocesado.

## Benchmarks y rendimiento

Evaluación en 1.000 imágenes de validación de COCO 2017 no vistas durante el entrenamiento:

| Metrica | Iridel 2 | Iridel 3 | Iridel 4 | Iridel 5 | Humano |
|---|---|---|---|---|---|
| Objeto principal nombrado en la descripción | 56,7 % | 53,4 % | 62,4 % | 58,4 % | 78,8 % |
| Objeto principal en la lista de objetos | 58,9 % | 56,9 % | 64,6 % | 65,4 % | — |
| Preguntas sí/no respondidas correctamente (mitad sobre objeto ausente) | — | 79,4 % | 81,6 % | 78,9 % | — |
| Objetos descritos que no están en la imagen | — | 43,4 % | 37,8 % | 40,0 % | 13,0 % |
| Objeto principal colocado en la celda correcta o adyacente en rejilla 10×10 | — | 67,7 % | 70,7 % | 75,5 % | — |

Evaluación en 1.000 imágenes de validación de Open Images no vistas, con etiquetas verificadas por humanos:

| Metrica | Iridel 4 | Iridel 5 |
|---|---|---|
| Tipos de objetos nombrados correctamente | 82 | 174 |
| Preguntas sí/no correctas (mitad sobre objeto ausente) | 53,0 % | 62,4 % |
| Objetos listados que sí están en la foto | 10,8 % | 32,6 % |

Nota del autor: responder siempre "person" obtiene un 32,9 % en la línea de objeto principal nombrado en la descripción sobre COCO.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB tanto en fp16 (181 MB de pesos) como en int8 (91 MB), dado el tamaño de 90M parámetros; las activaciones para una imagen de 160×160 son reducidas.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; el autor entrenó Iridel 5 en aproximadamente 3 horas sobre una H100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, GTX 1650, etc.) y también en CPU; incluso corre en el navegador con la versión int8.
- Opciones de despliegue: PyTorch mediante el script `iridel/telephone.py` incluido en el repositorio, y demo web ejecutada en el dispositivo; no hay documentación de integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Iridel 5 | 90M | No disponible | Apache 2.0 | Pesos `.pt` en HF, demo web, repo en GitHub | Entrenado desde cero sin codificador preentrenado; inglés; cuatro tareas fijas |
| Modelos comparables de image-to-text de escala reducida | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables de alternativas similares en la información proporcionada |

No se dispone de datos de modelos comparables verificables dentro de la información proporcionada, por lo que no se incluye una comparación cuantitativa con alternativas del mismo tamaño o tarea.

## Limitaciones y advertencias

- Sesgos y errores de calibración: el autor documenta que Iridel 5 aprende parcialmente a distinguir el formato JPEG (asociado a Open Images) del resto de fuentes, lo que incrementa el número de tipos listados cuando la foto está en JPEG; se recomienda usar copia JPEG para la tarea de listado de objetos.
- Alucinación de objetos: el 40,0 % de los objetos descritos en COCO no están en la imagen, frente al 13,0 % de un anotador humano; el modelo tiende a listar cosas que no aparecen.
- Idiomas: solo inglés, sin soporte multilingüe.
- Rendimiento inferior en COCO para Iridel 5 respecto a Iridel 4 en algunas métricas, por dedicar el mismo cómputo a un abanico mayor de tipo de objetos.
- Aplicaciones restringidas: las cuatro tareas están fijadas (describir, listar, listar con posición, pregunta sí/no); no se documenta uso general conversacional.
- Licencia: Apache 2.0 permite uso comercial, pero los datos de Flickr30k tienen licencia de uso solo para investigación, lo que conviene revisar antes de un despliegue comercial.
- Repositorio muy pequeño en número de descargas (0) y recién creado (diciembre de 2026), sin ecosistema de terceros ni validación independiente de las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/nohamouazine/iridel
- Repositorio de código: https://github.com/nohamouazine/iridel
- Demo web: https://noham.is-a.dev/iridel/
- Sitio del autor: https://noham.is-a.dev
