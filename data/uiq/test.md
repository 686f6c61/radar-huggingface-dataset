# uiq/test

## Resumen

`uiq/test` es un repositorio de Hugging Face publicado por el usuario `uiq` que, segun su model card, contiene un proyecto de conversion de PDF a Markdown basado en DeepSeek-OCR, con backend FastAPI y scripts de procesamiento por lotes. El repositorio no es una model card convencional de un modelo de lenguaje, sino la documentacion de una aplicacion de OCR que utiliza el modelo `deepseek-ai/DeepSeek-OCR` como motor de reconocimiento. El autor no proporciona informacion sobre arquitectura, parametros, contexto ni licencia del propio repositorio.

El proyecto ofrece cinco scripts de procesamiento (conversion basica a Markdown, conversion mejorada con extraccion de imagenes, OCR plano, y dos variantes con prompt personalizado) y un backend Docker con API REST. Los requisitos de hardware indicados en la documentacion son una GPU NVIDIA con CUDA 11.8+, 12 GB minimos de VRAM (el modelo ocupa aproximadamente 9 GB), 32 GB de RAM del sistema y 50 GB de almacenamiento libre.

El repositorio tiene un tamano de 270,6 GB y la etiqueta `onnx`, lo que sugiere que incluye pesos o artefactos en formato ONNX, aunque la documentacion no detalla los formatos de pesos ni las caracteristicas tecnicas del modelo subyacente. Fue creado el 28 de noviembre de 2024 y actualizado el 25 de noviembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio incluye la etiqueta `onnx`; la model card menciona pesos de `deepseek-ai/DeepSeek-OCR` descargados aparte) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura del modelo subyacente ni del proyecto. La model card se limita a documentar el uso de DeepSeek-OCR como motor de conversion de PDF a Markdown mediante prompts como `'<image>\n<|grounding|>Convert the document to markdown.'` y `'<image>\nFree OCR.'`. No se indican datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

El proyecto en si es una capa de orquestacion: un backend FastAPI empaquetado en Docker que expone endpoints REST (incluido `/health`) y varios scripts de Python que escanean un directorio `data/` en busca de PDF y generan salidas con sufijos `-MD.md`, `-OCR.md` o `-CUSTOM.md` segun el metodo empleado. La version mejorada anade extraccion de imagenes a `data/images/`, limpieza de tokens especiales y procesamiento de referencias de layout.

## Capacidades

- Conversion de documentos PDF a Markdown estructurado mediante el prompt de grounding.
- Extraccion de texto plano (OCR) sin formato Markdown.
- Procesamiento por lotes de multiples PDF en un directorio.
- Extraccion y guardado de imagenes incrustadas en los documentos (en los scripts mejorados).
- Limpieza de tokens especiales y procesamiento de informacion de layout.
- API REST con backend Docker para integracion con otras aplicaciones.
- Prompts personalizables mediante un archivo `custom_prompt.yaml`.
- Comprobacion de estado del servicio mediante endpoint `/health`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Digitalizacion de archivos PDF corporativos: el proyecto permite convertir lotes de PDF a Markdown estructurado colocando los archivos en `data/` y ejecutando `pdf_to_markdown_processor.py`, lo que facilita la indexacion posterior en sistemas de busqueda o RAG.
- Extraccion de texto para pipelines de datos: el script `pdf_to_ocr_enhanced.py` genera texto plano sin formato, adecuado para alimentar bases de datos o motores de analisis que no requieren estructura Markdown.
- Integracion mediante API REST: el backend Docker expone endpoints HTTP que permiten a aplicaciones externas enviar documentos y recibir el Markdown resultante, util en flujos de automatizacion documental.
- Procesamiento de documentos con imagenes: la version mejorada extrae imagenes a `data/images/`, lo que resulta util para conservar figuras y diagramas de informes tecnicos junto al texto convertido.
- Pruebas y ajuste de prompts: los scripts `pdf_to_custom_prompt.py` y `pdf_to_custom_prompt_enhanced.py` permiten editar `custom_prompt.yaml` para experimentar con instrucciones alternativas sin modificar el codigo.
- Despliegue en infraestructura con GPU: el proyecto incluye `docker-compose` y scripts de compilacion (`build.bat` para Windows, `docker-compose build` para Linux/macOS), lo que facilita su puesta en marcha en servidores con GPU NVIDIA y CUDA 11.8+.
- Verificacion de salud del servicio: el endpoint `/health` devuelve el estado del modelo, la ruta de carga y la disponibilidad de CUDA, util para monitorizacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minimo 12 GB; el modelo ocupa aproximadamente 9 GB segun la model card.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU NVIDIA con soporte CUDA 11.8 o superior.
- RAM del sistema: minimo 32 GB, recomendado 64 GB o mas.
- Almacenamiento: 50 GB o mas de espacio libre para el modelo y los contenedores.
- Cabe en GPU de consumo: no disponible (no se indican modelos concretos de GPU de consumo).
- Opciones de despliegue: Docker 20.10+ con soporte GPU, Docker Compose 2.0+, NVIDIA Container Toolkit, backend FastAPI y scripts de Python 3.8+.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones tecnicas suficientes para comparar con alternativas.

## Limitaciones y advertencias

- El repositorio no incluye una licencia declarada, lo que impide determinar las condiciones de uso comercial.
- La model card no documenta la arquitectura, parametros, contexto ni idiomas del modelo subyacente.
- No se han publicado benchmarks ni metricas de calidad de conversion.
- El repositorio ocupa 270,6 GB, lo que implica un coste de almacenamiento y descarga considerable.
- La documentacion requiere descargar los pesos de `deepseek-ai/DeepSeek-OCR` por separado, por lo que el repositorio `uiq/test` no es autosuficiente.
- El proyecto depende de CUDA 11.8+ y de una GPU NVIDIA; no se documenta soporte para CPU ni para aceleradores alternativos.
- No se especifican sesgos conocidos ni riesgos de alucinacion del modelo OCR.
- La documentacion esta en ingles y no detalla el comportamiento con documentos en castellano u otros idiomas.
- El numero de descargas y likes es cero, lo que indica que el repositorio no tiene validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/uiq/test
- Modelo DeepSeek-OCR referenciado en la model card: https://huggingface.co/deepseek-ai/DeepSeek-OCR
