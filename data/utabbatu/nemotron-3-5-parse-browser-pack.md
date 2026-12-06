# utabbatu/nemotron-3.5-parse-browser-pack

## Resumen

Nemotron 3.5 Parse es un modelo de NVIDIA especializado en el parseo de documentos: recibe una imagen (pagina escaneada, captura, PDF rasterizado) y devuelve bloques estructurados con clase, bounding box y texto en orden de lectura, en formato Markdown. El modelo base cuenta con 631 millones de parametros, lo que lo situa en la categoria de modelos pequenos orientados a tareas concretas de vision-lenguaje y no a generacion abierta de proposito general.

Este repositorio concreto, `utabbatu/nemotron-3.5-parse-browser-pack`, no es un modelo nuevo ni un reentrenamiento: es un rehost del pack de pesos cuantizados a 8 bits que el proyecto oaustegard/experiments preparo para inferencia en navegador mediante WebGPU. El pack original se servia desde un bucket de Cloudflare R2 con restricciones CORS, de modo que este mirror permite que cualquier pagina web cargue los mismos ficheros (identicos byte a byte) sin depender del origen de austegard.com.

La relevancia actual del artefacto es practica: demuestra que un parser de documentos de 631M se puede ejecutar integramente en el cliente, dentro de una pestana del navegador, sin backend. El repo ocupa 0,6 GB, se distribuye en 13 shards gzip y esta pensado para consumirse con el motor JavaScript del proyecto de referencia, no con runtimes de servidor convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de vision-lenguaje para parseo de documentos; detalles no publicados en la informacion disponible) |
| Parametros totales | 631 millones (modelo base Nemotron 3.5 Parse) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en matrices de pesos con escalas de 16 bits; normas y sesgos a 16 bits; shards gzip |
| Idiomas soportados | no disponible |
| Licencia | pesos: OpenMDW License 1.1 (NVIDIA); tokenizer: CC-BY-4.0 |
| Formato de pesos | `.bin.gz` propietario del pack (13 shards, 561 MB comprimidos, 630 MB descomprimidos) + `manifest.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atencion, composicion del dataset o proceso de alineacion). Lo que si se documenta es el proceso de empaquetado: las matrices de pesos se redondean a enteros de 8 bits con escalas de 16 bits, mientras que las normas y los sesgos se conservan a 16 bits. Los tensores resultantes se dividen en 13 shards comprimidos con gzip. El codigo de empaquetado esta en `run/export.py` del repositorio oaustegard/experiments.

El modelo no ha sido reentrenado ni modificado en este repositorio: se trata de un mirror byte a byte del pack que carga la demo publica. La innovacion tecnica relevante no esta en el modelo sino en el runtime: un motor de inferencia WebGPU en JavaScript (`web/engine/nemotron.js`) que ejecuta el parser en el navegador. El prompt de uso incluye etiquetas especiales de control (`predict_bbox`, `predict_classes`, `output_markdown`, `predict_text_in_pic`) que activan las distintas cabeceras de salida del parser.

## Capacidades

- Parseo de documentos a partir de imagenes: devuelve bloques con clase, bounding box `[x0, y0, x1, y1]` y texto.
- Salida en Markdown en orden de lectura, adecuada para reconstruir la estructura logica del documento.
- Deteccion de bounding boxes y clasificacion de bloques mediante etiquetas de control en el prompt.
- Extraccion de texto incrustado en imagenes (etiqueta `predict_text_in_pic`).
- Ejecucion en navegador via WebGPU, sin backend ni llamadas a API.
- Soporte de tool calling, agentes, modo thinking, audio o vision general: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Digitalizacion de documentos en el cliente: una aplicacion web puede procesar facturas, recibos o formularios escaneados directamente en la pestana del usuario, sin enviar la imagen a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- OCR estructurado con layout: el modelo no solo transcribe texto, sino que devuelve bounding boxes y clases por bloque, lo que permite reconstruir tablas, titulos y parrafos en orden de lectura para alimentar pipelines de extraccion.
- Conversion de PDFs escaneados a Markdown: integrado en un visor o editor web, permite generar representaciones Markdown navegables de documentos sin subir ficheros a terceros.
- Procesamiento offline o en redes restringidas: al cargarse como assets estaticos (13 shards gzip de 561 MB), puede servirse desde una CDN propia y funcionar en entornos con conectividad limitada una vez cacheado.
- Demos y prototipos de accesibilidad: convertir imagenes de documentos en texto estructurado dentro del navegador para lectores de pantalla o herramientas de reflow.
- Validacion de pipelines OCR: al ser un mirror byte-identico del pack de referencia, sirve para reproducir resultados de la demo original en tests de regresion del motor WebGPU.
- Aplicaciones de escritorio Electron o PWA: el motor JavaScript puede reutilizarse fuera del navegador en entornos basados en Chromium con WebGPU habilitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack descomprimido ocupa 630 MB, por lo que se necesita al menos ese espacio en memoria de GPU mas el overhead del runtime WebGPU y de las activaciones; una estimacion conservadora es 1-1,5 GB de memoria grafica.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable (Chrome/Edge en Windows, macOS con Metal, Linux con Vulkan). No se documentan modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, el tamano de 631M en 8 bits es compatible con GPUs integradas y dedicadas de gama media con WebGPU; no se especifican modelos exactos.
- Opciones de despliegue: motor WebGPU en JavaScript de oaustegard/experiments (`web/engine/nemotron.js`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato `.bin.gz` es propio del pack.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Nemotron 3.5 Parse (pack 8-bit WebGPU) | 631M | no disponible | OpenMDW 1.1 | Navegador (WebGPU) | Parser de documentos con salida estructurada |
| Alternativas de parseo de documentos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene el modelo original ni su model card completa: la informacion sobre arquitectura, entrenamiento, sesgos e idiomas es limitada.
- El formato de pesos es propietario del pack (`.bin.gz` + `manifest.json`); no es directamente compatible con runtimes estandar como transformers, llama.cpp o vLLM.
- Requiere un navegador con WebGPU operativo; la compatibilidad varia segun plataforma y version.
- El pack pesa 561 MB comprimidos (630 MB descomprimidos), lo que supone una descarga considerable para el usuario final y requiere cacheo adecuado.
- Riesgo de alucinacion en la transcripcion de texto: al ser un modelo generativo, puede producir texto inexistente en la imagen, especialmente en documentos degradados o con tipografias poco comunes.
- La licencia OpenMDW 1.1 impone condiciones que deben revisarse antes de uso comercial; el tokenizer es CC-BY-4.0 y exige atribucion.
- No hay garantias de mantenimiento: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y es un mirror de terceros, no un canal oficial de NVIDIA.
- No se documentan limitaciones de contexto, idioma ni sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/utabbatu/nemotron-3.5-parse-browser-pack
- Modelo original: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Repositorio del pack y motor: https://github.com/oaustegard/experiments/tree/main/nemotron-parse-pack
- Blog del autor del pack: https://muninn.austegard.com/blog/nemotron-parse-in-a-browser-tab.html
- Demo en produccion: https://ocr.prasnetwork.my.id
