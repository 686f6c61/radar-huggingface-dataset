# snowfluke/ppu-ocria-nano-models

## Resumen

`snowfluke/ppu-ocria-nano-models` es un espejo no modificado de los ficheros del modelo OCRia-nano v1.5.0, desarrollado originalmente por LlamaIndex, Inc. y publicado en el repositorio `llamaindex/OCRia-nano`. No es un modelo de lenguaje generativo, sino un conjunto de modelos ONNX especializados en OCR y analisis de documentos: un detector de lineas de texto, un enrutador de sistemas de escritura, cuatro reconocedores (Latin, CJK, RTL y world-script) y un modulo de layout de tablas denominado LayoutNet.

El paquete ocupa aproximadamente 0,1 GB e incluye tambien los ficheros de la version v1.0.0 (OCRia-nano-1) que consume la libreria `ppu-ocria-nano` 0.1.x. Su proposito es servir como copia de respaldo cuando falla la descarga desde el repositorio de LlamaIndex; la libreria verifica el tamano y el SHA-256 de cada fichero contra los valores fijados por LiteParse crates-v2.23.3.

Su relevancia radica en que ofrece un pipeline de OCR multiescritura y extraccion de tablas ejecutable en CPU mediante ONNX Runtime, con pesos en int8 y una variante uint8 para el reconocedor latino destinada a procesadores x86-64 sin VNNI. La licencia, sin embargo, es restrictiva (AI Pubs Open RAIL-M modificada) y limita el uso comercial en determinados supuestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos ONNX: detector de lineas de texto, enrutador de escritura, reconocedores por sistema de escritura y LayoutNet para tablas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo autoregresivo de lenguaje) |
| Tipos de cuantizacion | Pesos int8 en los ficheros `.onnx`; variante uint8 para el reconocedor latino (`rec_latin.u8.onnx`) |
| Idiomas soportados | no disponible como lista cerrada; cubre escritura latina, CJK (chino, japones, coreano), RTL (arabe y hebreo) y world-script |
| Licencia | OCRia-nano-1 license (AI Pubs Open RAIL-M modificada) |
| Formato de pesos | ONNX (`.onnx`), mas cabeceras binarias (`tablenet_axial.bin`) y ficheros auxiliares JSON (charsets y metadatos) |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo neuronal, sino una coleccion de componentes ONNX que LiteParse orquesta en un pipeline de OCR. El detector (`det.onnx`, con umbral en `det.meta.json`) localiza lineas de texto. El enrutador (`router.onnx`) clasifica cada region segun su sistema de escritura. A continuacion se invoca el reconocedor correspondiente: `rec_latin.onnx`, `rec_cjk.onnx`, `rec_rtl.onnx` o `rec_world.onnx`, cada uno acompanado de su fichero de caracteres (`*.charset.json`) y de metadatos (`*.meta.json`). El modulo `tablenet.onnx` junto con `tablenet_axial.bin` se encarga de la deteccion de estructuras de layout y rejillas de tablas.

No se proporciona informacion sobre el numero de parametros, la arquitectura interna de cada red (tipos de capas, atencion o CNN), el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion o ajuste fino. Tampoco se documenta el proceso de cuantizacion mas alla de indicar que los ficheros `.onnx` usan pesos int8 y que `rec_latin.u8.onnx` almacena los pesos del reconocedor latino en uint8 porque la copia int8 produce salidas distintas en procesadores x86-64 sin VNNI.

## Capacidades

- Deteccion de lineas de texto en imagenes de documentos mediante `det.onnx`.
- Enrutamiento automatico por sistema de escritura mediante `router.onnx`.
- Reconocimiento de texto en escritura latina, CJK, arabe y hebreo, y cobertura world-script.
- Extraccion de estructura de documentos y rejillas de tablas con LayoutNet (`tablenet.onnx` y `tablenet_axial.bin`).
- Ejecucion en CPU con ONNX Runtime, con verificacion de integridad por SHA-256 y tamano.
- Variante uint8 del reconocedor latino para CPU x86-64 sin VNNI.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso

- Digitalizacion de archivador administrativo: el pipeline detecta lineas, enruta por escritura y reconoce texto en documentos escaneados, lo que permite indexar expedientes sin depender de servicios en la nube.
- Extraccion de tablas de facturas y albaranes: `tablenet.onnx` con `tablenet_axial.bin` reconstruye la rejilla de la tabla y los reconocedores recuperan el contenido de cada celda.
- Procesamiento de documentos multilingues: el enrutador `router.onnx` selecciona entre reconocedores Latin, CJK, RTL y world-script, lo que resulta adecuado para fondos documentales con mezcla de idiomas.
- Digitalizacion de documentos en arabe y hebreo: `rec_rtl.onnx` cubre textos en escritura de derecha a izquierda con su conjunto de caracteres propio.
- Integracion en pipelines locales de OCR en CPU: el formato ONNX y los pesos int8 permiten desplegar en servidores sin GPU, y la variante uint8 evita discrepancias en CPU x86-64 sin VNNI.
- Verificacion de integridad en entornos aislados: el repositorio replica los SHA-256 fijados por LiteParse crates-v2.23.3, de modo que puede usarse como fuente de respaldo en despliegues con control estricto de dependencias.
- Procesamiento de documentos con mezcla de texto y tablas: la combinacion del detector, los reconocedores y LayoutNet permite separar regiones de texto de regiones tabulares en una misma pagina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; el repositorio completo ocupa aproximadamente 0,1 GB, por lo que la huella de memoria es reducida en comparacion con modelos de lenguaje.
- No se especifican requisitos de VRAM ni se documenta soporte GPU; el diseno apunta a ejecucion en CPU.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras).
- No consta que requiera GPU de consumo; el paquete esta pensado para ejecutarse en CPU, incluida la variante uint8 para procesadores x86-64 sin VNNI.
- Opciones de despliegue: ONNX Runtime a traves de LiteParse crates-v2.23.3 y de la libreria `ppu-ocria-nano` 0.1.x. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de parametros de OCRia-nano que permitan una comparativa cuantitativa con alternativas. A continuacion se recogen solo los aspectos verificables de disponibilidad y licencia.

| Aspecto | OCRia-nano (espejo `snowfluke`) | Modelo comparable |
|---|---|---|
| Tipo | Pipeline OCR ONNX multiescritura con LayoutNet | no disponible |
| Parametros | no disponible | no disponible |
| Contexto | no aplica | no disponible |
| Licencia | OCRia-nano-1 (AI Pubs Open RAIL-M modificada) | no disponible |
| Disponibilidad | Espejo en Hugging Face; original en `llamaindex/OCRia-nano` | no disponible |

## Limitaciones y advertencias

- Este repositorio es un espejo no modificado y no esta afiliado ni respaldado por LlamaIndex; los ficheros originales residen en `llamaindex/OCRia-nano`.
- La licencia OCRia-nano-1 restringe el uso: prohibe el uso por entidades con mas de 2.000.000 USD de ingresos brutos en el ano anterior o mas de 2.000.000 USD de financiacion total, salvo uso personal o con fines de investigacion.
- La licencia prohibe usar los ficheros para ofrecer, o como parte de, un producto o servicio de parseo de documentos, OCR o extraccion que compita con productos de LlamaIndex o sus afiliados (como LlamaParse y LlamaCloud), salvo con fines de investigacion.
- Las restricciones de la Attachment A de la licencia aplican al descargar o usar los ficheros; el resumen de la model card no sustituye al texto legal.
- Para otros usos hay que contactar con LlamaIndex a traves de su formulario de contacto.
- No se documentan sesgos conocidos, tasas de alucinacion ni cobertura exacta de idiomas o caracteres.
- La variante int8 del reconocedor latino produce salidas distintas en CPU x86-64 sin VNNI; en esos procesadores debe usarse `rec_latin.u8.onnx`.
- La libreria `ppu-ocria-nano` 0.1.x lee los ficheros de la carpeta `v1.0.0`, no los de `v1.5.0`; hay que seleccionar la version adecuada segun el consumidor.
- No hay informacion sobre latencia, throughput ni calidad de reconocimiento en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snowfluke/ppu-ocria-nano-models
- Repositorio original: https://huggingface.co/llamaindex/OCRia-nano
- Licencia: https://huggingface.co/snowfluke/ppu-ocria-nano-models/blob/main/v1.5.0/LICENSE
- Libreria consumidora: https://github.com/PT-Perkasa-Pilar-Utama/ppu-ocria-nano
- Contacto de LlamaIndex para licencias: https://www.llamaindex.ai/contact
