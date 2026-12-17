# prithivMLmods/chandra-ocr-2-IQ-GGUF

## Resumen

chandra-ocr-2-IQ-GGUF es un repack cuantizado en formato GGUF del modelo Chandra-OCR-2, desarrollado originalmente por Datalab y redistribuido por el usuario prithivMLmods. Se trata de un modelo multimodal de tipo image-text-to-text especializado en OCR de alta precision: convierte imagenes y PDFs en Markdown, HTML o JSON estructurado, preservando la disposicion exacta del documento original (tablas, ecuaciones, formularios, diagramas y texto manuscrito).

El modelo base declara resultados SOTA en la tarea, con un 85,9 % en el benchmark olmocr y un 77,8 % en la puntuacion multilingue (una mejora del 12 % respecto a Chandra 1), segun la model card. Esta variante GGUF incorpora pesos calibrados con importance matrix (imatrix) y soporte de Multi-Token Prediction (MTP) para decodificacion especulativa, lo que acelera la inferencia local sin necesidad de un modelo draft separado.

Su relevancia actual radica en que permite desplegar un OCR de nivel produccion en hardware local mediante llama.cpp, sin depender de APIs de pago, y con salida directamente consumible por pipelines de automatizacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con calibracion imatrix (importance matrix); niveles concretos no disponibles |
| Idiomas soportados | Ingles declarado en metadatos; la model card del modelo base menciona 90+ idiomas para OCR |
| Licencia | openrail (enlazada a la licencia del modelo base) |
| Formato de pesos | GGUF (repack para llama.cpp); el modelo base se distribuye en formato compatible con Transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones o datos de entrenamiento). Lo que si se documenta es que Chandra-OCR-2 es un modelo multimodal de imagen a texto disenado especificamente para comprension de documentos, con mejoras destacadas en parseo de ecuaciones matematicas, reconstruccion de tablas complejas (incluidas celdas combinadas), reconocimiento de escritura manuscrita, elementos de formulario como casillas de verificacion, layouts de documentos anchos, captioning de imagenes y extraccion de diagramas.

La variante GGUF anade dos innovaciones tecnicas relevantes para inferencia local: por un lado, la calibracion con importance matrix (imatrix), que ajusta la cuantizacion ponderando los pesos segun su importancia para la tarea; por otro, la integracion de Multi-Token Prediction (MTP), que incorpora cabezas de prediccion adicionales en la propia arquitectura del modelo para realizar decodificacion especulativa en una sola pasada hacia adelante, acelerando la generacion sin requerir un modelo draft externo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- OCR de imagenes y PDFs con salida en Markdown, HTML o JSON estructurado.
- Preservacion de layout: tablas complejas con celdas combinadas, ecuaciones matematicas, formularios con casillas, diagramas y documentos de formato ancho.
- Reconocimiento de escritura manuscrita.
- Captioning de imagenes y extraccion de diagramas.
- Procesamiento multilingue segun la model card del modelo base (90+ idiomas), aunque los metadatos de esta variante solo declaran ingles.
- Decodificacion especulativa mediante MTP integrada en los pesos.
- Compatibilidad con llama.cpp (llama-cli) y con transformers / text-generation-inference segun los tags.
- No se documenta soporte explicito de tool calling, function calling ni modo agente multi-paso.

## Casos de uso

- Digitalizacion de archivos financieros: el modelo convierte estados de cuenta, informes trimestrales y filings en Markdown o JSON estructurado, preservando tablas con celdas combinadas, lo que facilita su ingestion en bases de datos o pipelines de analisis.
- Extraccion de datos de articulos cientificos: al soportar parseo de ecuaciones matematicas y tablas complejas, permite transformar PDFs de research papers en HTML o Markdown con formulas intactas para su indexacion en sistemas RAG.
- Procesamiento de formularios administrativos: la deteccion de elementos como casillas de verificacion y campos de formulario lo hace adecuado para automatizar la lectura de solicitudes, encuestas y documentos oficiales escaneados.
- Digitalizacion de escaneos historicos: el reconocimiento de escritura manuscrita y su capacidad multilingue permiten recuperar texto de archivos antiguos y convertirlo en datos semanticamente ricos.
- Automatizacion de facturas y recibos: la salida JSON estructurada se integra directamente en flujos de contabilidad, extrayendo lineas de detalle, totales e impuestos sin post-procesado manual extenso.
- Despliegue local en entornos con requisitos de privacidad: al estar en formato GGUF y ser ejecutable con llama.cpp, permite procesar documentos sensibles sin enviar datos a APIs externas.
- Generacion de captions y extraccion de diagramas: util para enriquecer catalogos de imagenes tecnicas o documentacion con descripciones textuales de figuras.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al modelo base Chandra-OCR-2, no a esta variante cuantizada:

| Benchmark | Resultado | Notas |
|---|---|---|
| olmocr | 85,9 % | SOTA declarado en la model card |
| Puntuacion multilingue | 77,8 % | +12 % respecto a Chandra 1 |

No se han publicado resultados de benchmarks especificos para la variante GGUF cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el numero de parametros del modelo no se indica en la informacion proporcionada, por lo que no puede calcularse la huella de memoria por nivel de cuantizacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un GGUF ejecutable con llama.cpp, es probable que pueda correr en GPU de consumo con cuantizaciones bajas, pero no hay datos confirmados.
- Opciones de despliegue: llama.cpp (llama-cli), transformers y text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponible; la model card indica que MTP acelera significativamente la inferencia local mediante decodificacion especulativa, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. La model card menciona Chandra 1 como referencia previa (con una mejora del 12 % en puntuacion multilingue), pero no se detallan sus especificaciones ni las de otros modelos OCR comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chandra-ocr-2-IQ-GGUF | No disponible | No disponible | Basado en Chandra-OCR-2 (85,9 % olmocr) | openrail | Hugging Face (GGUF) |
| Chandra 1 | No disponible | No disponible | -12 % en multilingue respecto a Chandra-OCR-2 | No disponible | No disponible |
| Otras alternativas OCR | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los metadatos de esta variante solo declaran ingles como idioma, aunque la model card del modelo base afirma soporte para 90+ idiomas; conviene verificar el comportamiento multilingue en la practica.
- Al ser una cuantizacion GGUF, es esperable cierta perdida de precision respecto al modelo base en tareas sensibles como ecuaciones o tablas densas, aunque no se documenta la magnitud.
- No se dispone de informacion sobre sesgos del modelo, tasas de alucinacion ni limitaciones de contexto.
- La licencia es openrail, con enlace a la licencia del modelo base; es necesario revisar sus terminos antes de uso comercial, ya que openrail puede imponer restricciones de uso.
- El modelo esta especializado en OCR y comprension de documentos; no debe asumirse un rendimiento generalista en otras tareas de generacion de texto.
- La informacion sobre arquitectura, parametros y requisitos de hardware es incompleta, lo que dificulta la planificacion de despliegue en produccion sin pruebas empiricas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/chandra-ocr-2-IQ-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Licencia del modelo base: https://huggingface.co/datalab-to/chandra-ocr-2/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
