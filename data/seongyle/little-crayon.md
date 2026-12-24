# seongyle/little-crayon

## Resumen

Little Crayon (꼬마손) es un modelo de estilizacion de imagenes image-to-image desarrollado por el usuario seongyle que convierte fotografias en dibujos con aspecto de estar hechos por un nino con ceras. A diferencia de los modelos de difusion habituales, no genera la imagen completa: predice coordenadas de puntos y parametros de pincel que la aplicacion web dibuja sobre un canvas, lo que permite ejecutar la inferencia integramente en el navegador del usuario.

El nucleo del sistema es KCF2, un par de redes neuronales de flow matching condicional con solo 310.176 parametros entrenables (unos 0,31 M): 249.820 en la red de animales y 60.356 en la red de contornos. Las acompanan dos modelos de reconocimiento ya existentes (MediaPipe DeepLab v3 y U2-NetP) que segmentan los sujetos principales y las regiones salientes de la foto, con los que el sistema decide que red aplicar.

Su relevancia practica no esta en el rendimiento bruto, sino en el despliegue: pesos en binarios int8 especificos para navegador, inferencia en float32 mediante JavaScript, ejecucion con WebGPU y caida a CPU, sin servidor ni claves de API. Resulta util como referencia de modelos ultraligeros embebidos en cliente para tareas creativas de privacidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes de flow matching condicional (KCF2: red de animales + red de contornos), junto con MediaPipe DeepLab v3 y U2-NetP para segmentacion y saliency |
| Parametros totales | 310.176 parametros entrenados en KCF2 (249.820 red de animales, 60.356 red de contornos); DeepLab v3 (deeplab.bin, 753.596 B) y U2-NetP (saliency.bin, 1.156.064 B) se usan sin reentrenar |
| Parametros activos | No es un modelo MoE |
| Longitud de contexto | No aplica (modelo de imagen); entrada maxima 25 MB y 48 megapixeles, salida con lado largo de 1.600 pixeles |
| Tipos de cuantizacion | Pesos almacenados en binarios especificos de navegador en int8 (sketch.bin, 322.588 B); inferencia en float32 en JavaScript |
| Idiomas soportados | Coreano (ko) y ingles (en) en interfaz y documentacion; la tarea es visual y no depende del idioma |
| Licencia | No disponible para KCF2; los dos modelos de reconocimiento (DeepLab v3 y U2-NetP) se distribuyen bajo Apache 2.0 segun la model card |
| Formato de pesos | Binarios propios de navegador (.bin): sketch.bin, deeplab.bin, saliency.bin; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

KCF2 se compone de dos redes de flow matching condicional que reciben caracteristicas de la foto y el valor de "ha찮음" (silliness) como condicionamiento. En 12 pasos de integracion, la red de animales produce desplazamientos para 108 puntos y la red de contornos produce desplazamientos para 32 puntos de un contorno cerrado. El navegador une esos puntos en curvas y superpone trazos texturizados de cera sobre un canvas, de modo que el modelo no sintetiza pixeles directamente. Ambas redes se entrenaron durante 10.000 pasos con 98.304 pares de bocetos sinteticos que difieren unicamente en el valor de simpatia; no se emplearon fotos de usuarios ni del demo en el entrenamiento. Los dos modelos de percepcion (MediaPipe DeepLab v3 para sujetos comunes y U2-NetP para regiones salientes) son convertidos de sus versiones originales sin entrenamiento adicional.

La verificacion publicada por el autor no mide calidad estetica ni precision de reconocimiento sobre fotos reales: con semilla fija 27001, sobre 72 condiciones de animales y 72 condiciones de contornos y valores de simpatia de 0, 25, 50, 75 y 100, se comprobo que la anchura de la cabeza respecto al cuerpo (animales) y la raiz del error cuadratico medio del desplazamiento de puntos (contornos) crecen de forma monotona con cada paso. Es decir, se valida la respuesta geometrica al slider, no el resultado final percibido.

## Capacidades

- Estilizacion image-to-image de fotografias a dibujos de cera infantil, con control de exageracion de proporciones (slider de simpatia, por defecto 50%) y de color (slider de color, 0-100%).
- Generacion de bocetos de animales de cuerpo entero con rasgos estilizados (cabezas grandes, patas cortas) y de contornos cerrados para sujetos genericos.
- Deteccion de sujetos comunes mediante MediaPipe DeepLab v3 (personas, animales, etc.) y de regiones salientes mediante U2-NetP para sujetos no clasificados.
- Modo "photo follow" para preservar composicion y postura originales, y modo de anadir rasgos faciales (por ejemplo, sonrisa en un pastel).
- Comparacion interactiva con la imagen original mediante divisor deslizante y comparacion de dos intensidades distintas.
- Exportacion a PNG; procesamiento local completo desde la seleccion de foto hasta la descarga.
- Ejecucion en navegador con WebGPU y caida automatica a CPU; version HTML autonomo para uso sin conexion.
- Render por lotes en local mediante Node.js, Playwright y Chromium (script render.cjs).
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso, vision generativa ni generacion de texto.

## Casos de uso

- Aplicacion web de edicion creativa para consumo: Little Crayon puede incrustarse en una pagina estatica y generar dibujos sin backend, ya que el modelo y los pesos int8 se descargan al cliente y la inferencia se ejecuta con WebGPU o CPU.
- Privacidad en el tratamiento de fotos personales: al no enviar imagenes a ningun servidor, encaja en escenarios en los que la matriz regulatoria o la politica de privacidad impiden subir fotos de menores o de usuarios a una API externa.
- Generacion de avatares y regalos infantiles: a partir de una foto de mascota o de cumpleaneros, el slider de simpatia permite obtener versiones mas o menos caricaturizadas y exportarlas como PNG para impresion o tarjetas.
- Educacion y talleres de dibujo: la comparacion con la imagen original y los controles de simpatia y color sirven para explicar a estudiantes como un contorno se simplifica o se exagera manteniendo la composicion.
- Demo offline en ferias, aulas o entornos sin red: la version HTML unica incluye modelos, ejemplos y guias para ejecutarse sin conexion ni claves de API.
- Batch creativo en pipelines locales: el script Node.js con Playwright automatiza la conversion de un directorio de fotos con parametros repetibles (por ejemplo `imagine 45 on 739 smile 70 --color 75`), integrable en flujos de generacion de thumbnails o catalogos.
- Prototipado de interfaces y pruebas de concepto de inferencia en cliente: por su tamano (0,31 M de parametros entrenados en KCF2), sirve como ejemplo reproducible de modelos ultraligeros empaquetados en sitios web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una comprobacion interna con semilla fija 27001 sobre 72 condiciones de animales y 72 de contornos en la que la metrica geometrica de exageracion crece de forma monotona con el valor de simpatia (0, 25, 50, 75, 100); no se miden reconocimiento sobre fotos reales ni preferencia subjetiva.

## Requisitos de hardware

- VRAM/espacio de trabajo: no aplica a GPU de servidor; los binarios suman aproximadamente 2,23 MB (sketch.bin 322.588 B, deeplab.bin 753.596 B, saliency.bin 1.156.064 B) y se cargan en memoria del cliente.
- GPU recomendadas: cualquier navegador con soporte de WebGPU (Chromium/Chrome actuales sobre GPU integrada o dedicada); la ejecucion cae a CPU cuando WebGPU no esta disponible.
- Cabe en GPU de consumo sin problema por tamano; la limitacion real es el soporte de WebGPU en el navegador, no la capacidad de computo.
- Opciones de despliegue: HTML autonomo en navegador, Space de Hugging Face, integracion en aplicaciones web via JavaScript (sketch.js + sketch.bin) y render por lotes en local con Node.js + Playwright + Chromium.
- No se soporta despliegue en vLLM, TGI, llama.cpp ni Ollama, al no ser un modelo de texto ni distribuir pesos en GGUF/safetensors.
- Latencia y throughput: no disponibles; dependen del dispositivo y de si se usa WebGPU o CPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Ejecucion | Licencia |
|---|---|---|---|---|
| Little Crayon (KCF2) | Flow matching sobre coordenadas + trazos de canvas | 0,31 M entrenados en KCF2 (mas DeepLab v3 y U2-NetP) | Navegador (WebGPU/CPU) y Node.js local | No disponible para KCF2; Apache 2.0 en los modelos de reconocimiento |
| Stable Diffusion + LoRA de estilo cartoon | Difusion latente pixel a pixel | Cientos de millones a miles de millones | GPU de servidor o cliente de gama alta | Variable segun modelo base |
| AnimeGANv2 y redes de estilizacion neural clasicas | Redes generativas de imagen a imagen | Orden de 1-10 M | GPU o CPU en cliente, Python | Variable segun implementacion |

No se dispone de datos comparativos de rendimiento cuantitativo entre estos modelos en la informacion proporcionada. La diferencias clave observables son el orden de magnitud menor de parametros en KCF2 y la naturaleza basada en coordenadas y trazos, que evita la sintesis de pixeles y permite ejecucion en navegador.

## Limitaciones y advertencias

- Varios animales en la misma foto pueden fusionarse en uno solo; el modelo puede inventar patas o partes del cuerpo fuera del encuadre original. Para conservar postura y fondo hay que activar "photo follow" (사진대로).
- Objetos finos, dedos, caras pequenas y texto pueden deformarse; en fotos en blanco y negro el modelo anade colores inventados segun el contraste.
- La entrada esta limitada a 25 MB y 48 megapixeles; la salida mantiene la relacion de aspecto con lado largo de 1.600 pixeles y las zonas transparentes se rellenan con color papel.
- La validacion publicada solo mide geometria frente al slider de simpatia; no hay datos de precision de reconocimiento sobre fotos reales ni de preferencia estetica.
- La licencia de KCF2 no esta declarada; antes de uso comercial o redistribucion hay que verificar los terminos con el autor. Los modelos de reconocimiento (DeepLab v3, U2-NetP) son Apache 2.0.
- La dependencia de WebGPU limita la experiencia en navegadores sin soporte o en dispositivos antiguos, donde la inferencia en CPU puede ser lenta.
- El pipeline de rotular como image-to-image puede inducir a asumir que devuelve una imagen; en realidad devuelve geometria y parametros que la aplicacion cliente debe dibujar con sketch.js y la version correspondiente de sketch.bin.
- Las fotos de ejemplo proceden de Pexels (autores Karen F, Rene Roa y Trygve Finkelsen) y estan sujetas a sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seongyle/little-crayon
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/seongyle/little-crayon
- HTML autonomo para uso offline: https://huggingface.co/spaces/seongyle/little-crayon/resolve/main/index.html?download=true
- Pesos KCF2 (sketch.bin): https://huggingface.co/seongyle/little-crayon/resolve/main/assets/sketch.bin?download=true
- Notas del modelo KCF2: ./assets/SKETCH.txt
- Origen y cambios de DeepLab v3: ./assets/MODEL.txt
- Origen y cambios de U2-NetP: ./assets/SALIENCY.txt
- Licencia Apache 2.0 de los modelos de reconocimiento: ./assets/Apache-2.0.txt
- Guia de integracion (skill): ./SKILL.md
- Codigo cliente: ./assets/sketch.js
- Fotos de ejemplo (Pexels): https://www.pexels.com/photo/close-up-of-a-dog-12778035/, https://www.pexels.com/photo/strawberry-on-pink-cake-on-plate-18160775/, https://www.pexels.com/photo/red-barn-house-2893177/
