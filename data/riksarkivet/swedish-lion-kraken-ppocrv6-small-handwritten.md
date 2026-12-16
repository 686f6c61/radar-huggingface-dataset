# Riksarkivet/swedish-lion-kraken-ppocrv6-small-handwritten

## Resumen

Swedish Lion Small Kraken es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) a nivel de linea desarrollado por Riksarkivet (los Archivos Nacionales de Suecia) dentro de la iniciativa de infraestructura de investigacion financiada por el Consejo Sueco de Investigacion (Vetenskapsradet). Su objetivo es hacer legibles y plenamente buscables los fondos documentales historicos suecos, en particular manuscritos de los siglos XVI a XIX.

El modelo es un reconocedor CTC de linea basado en la arquitectura PP-OCRv6 de PaddlePaddle, en concreto un ajuste fino de los modelos base de Kraken publicados por Benjamin Kiessling. La variante Small cuenta con 3,25 millones de parametros y un fichero de 13,1 MB, lo que la situa en la gama de modelos ligeros capaces de ejecutarse en CPU de consumo, algo relevante para archivos y proyectos de humanidades digitales con recursos computacionales limitados.

Su publicacion forma parte de una familia de tres tamanos (Tiny, Small y Medium) que permite elegir el equilibrio entre precision y velocidad. La relevancia actual radica en que ofrece HTR de alta calidad sobre escritura historica sueca sin necesidad de GPU, con licencia CC-BY-4.0 que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC de linea: backbone convolucional con cuello de modelado secuencial no recurrente (Small y Medium) |
| Parametros totales | 3,25 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (reconocimiento linea a linea, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco historico (principalmente escritura manuscrita de los siglos XVI-XIX) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (tamano de fichero 13,1 MB; formato compatible con Kraken) |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC de linea. La variante Small emplea un backbone convolucional seguido de un cuello de modelado secuencial no recurrente. Durante el entrenamiento, un decodificador basado en atencion guia el backbone, pero dicho decodificador se descarta tras el entrenamiento, de modo que la inferencia se realiza unicamente con el backbone y el clasificador CTC. La estrategia de texto es CTC basada en caracteres.

El modelo es un ajuste fino de los modelos base Kraken PP-OCRv6 Small de Benjamin Kiessling, que a su vez se basan en la arquitectura PP-OCRv6 introducida por PaddlePaddle. La salida se normaliza en Unicode NFC: caracteres como a, a y o con diacriticos se emiten como caracteres precompuestos unicos. Los modelos base Kraken PP-OCRv6 usan NFD (por ejemplo, la a con anillo se representa como `a` seguida de un anillo combinante), por lo que no deben mezclarse ambos tipos de modelos en un mismo flujo de trabajo sin normalizar la salida. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que no son aplicables a un modelo de vision para HTR.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre escritura historica sueca de los siglos XVI a XIX.
- Salida de texto con normalizacion Unicode NFC.
- Integracion con pipelines de analisis de maquetacion previos que segmenten las paginas en lineas de texto.
- Requiere segmentacion de lineas basada en linea base (baseline), como el modelo de segmentacion por defecto de Kraken (blla) o las lineas base de modelos de Transkribus.
- Ajuste fino posterior sobre estilos de escritura, alfabetos modernos o corpus historicos especificos.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente, por su naturaleza de modelo de vision especializado en OCR/HTR.
- Capacidad multilingue limitada: especializado en sueco historico, no rinde bien en otros idiomas.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Digitalizacion de fondos de archivo historico: el modelo transcribe lineas manuscritas de documentos suecos de los siglos XVI-XIX, permitiendo convertir colecciones archivisticas en texto buscable para investigacion y acceso publico.
- Busqueda full-text en archivos nacionales: al generar transcripciones en NFC, los textos pueden indexarse y buscarse de forma consistente; es imprescindible normalizar si se combina con modelos PP-OCRv6 estandar para evitar perdidas en la busqueda (por ejemplo, que `år` no encuentre texto en NFD).
- Proyectos de humanidades digitales con recursos limitados: al ejecutarse en CPU de consumo, permite a grupos de investigacion sin GPU procesar corpus historicos en equipos convencionales.
- Flujos de trabajo en eScriptorium: el modelo puede integrarse en plataformas de transcripcion colaborativa (eScriptorium >= 26.07 para ajuste fino) para asistir a transcriptores humanos en la revision de documentos.
- Ajuste fino para colecciones especificas: partiendo de este modelo como linea base, se puede afinar sobre una pequena muestra transcrita manualmente de, por ejemplo, una coleccion de cartas del siglo XVII, mejorando la precision en ese dominio.
- Procesamiento por lotes de grandes volumenes documentales: su reducido tamano (13,1 MB) y su capacidad de ejecucion en CPU lo hacen adecuado para procesar lotes masivos de imagenes de lineas en servidores sin aceleracion grafica.
- Prototipado de pipelines HTR: sirve como componente de referencia para construir y evaluar cadenas de segmentacion de linea base mas reconocimiento CTC antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que existe un articulo de evaluacion en preparacion con un analisis detallado de los compromisos y patrones de error entre los distintos tamanos, pero no se proporcionan cifras concretas. Como referencia cualitativa, la model card senala que, sobre material no visto, la variante Small es aproximadamente tan precisa como el modelo Kraken PP-OCRv6 Medium original (sin ajuste fino) con una quinta parte de su tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la practica; el modelo (13,1 MB, 3,25 M de parametros) puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU moderna puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU de portatil; la model card indica que la variante Medium corre en CPU de portatil y que Tiny podria ejecutarse hipoteticamente en dispositivos moviles (uso movil no probado).
- Opciones de despliegue: Kraken (>= 7.1 para ajuste fino), eScriptorium (>= 26.07 para ajuste fino) y flujos compatibles con modelos Kraken; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la model card solo indica cualitativamente que Medium es el mas lento de los tres y que Small ofrece buena precision a una fraccion del tamano de Medium.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de fichero | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swedish Lion Small Kraken (este modelo) | 3,25 M | 13,1 MB | HTR CTC de linea, PP-OCRv6/Kraken | CC-BY-4.0 | Hugging Face (Riksarkivet) |
| Swedish Lion Tiny Kraken | 0,70 M | 2,9 MB | HTR CTC de linea, PP-OCRv6/Kraken | CC-BY-4.0 | Hugging Face (Riksarkivet) |
| Swedish Lion Medium Kraken | 15,93 M | 63,8 MB | HTR CTC de linea, PP-OCRv6/Kraken | CC-BY-4.0 | Hugging Face (Riksarkivet) |
| Kraken PP-OCRv6 Small (base) | No disponible | No disponible | HTR CTC de linea, PP-OCRv6 | No disponible | Hugging Face (small-models-for-glam) y Zenodo |
| Modelos Swedish Lion basados en TrOCR | No disponible | No disponible | HTR basado en TrOCR | No disponible | No disponible |

La model card tambien menciona modelos Swedish Lion basados en TrOCR de mayor tamano, pero no se proporcionan sus parametros ni su licencia en la informacion disponible. La ventaja diferencial de la variante Small Kraken es su reducido tamano con precision comparable al Kraken PP-OCRv6 Medium original sobre material no visto.

## Limitaciones y advertencias

- Especializacion idiomatica: el modelo esta especializado en sueco historico y no rinde bien en otros idiomas.
- Escritura impresa: la model card esta truncada en la seccion de limitaciones; no se dispone de informacion completa sobre su comportamiento con texto impreso, pero el modelo esta disenado para manuscrito.
- Normalizacion Unicode: la salida es NFC, mientras que los modelos PP-OCRv6 estandar usan NFD; mezclarlos sin normalizar provoca inconsistencias de codificacion y fallos en busquedas (por ejemplo, `år` no encontraria texto en NFD).
- Dependencia de segmentacion previa: requiere un pipeline de analisis de maquetacion que segmente las paginas en lineas de texto basadas en linea base; no realiza deteccion de lineas por si mismo.
- Riesgo de error de transcripcion: al ser un modelo de 3,25 M de parametros, presenta una tasa de error mayor que la variante Medium; la model card recomienda Tiny solo cuando se acepta una tasa de error claramente superior.
- Licencia: CC-BY-4.0 permite uso comercial y modificaciones, pero exige atribucion a Riksarkivet y, cuando corresponda, a Kraken y Benjamin Kiessling, e indicar si se realizaron cambios.
- Uso movil de la variante Tiny: no probado, por lo que no debe asumirse funcionamiento en dispositivos moviles sin validacion.
- Ajuste fino: requiere Kraken >= 7.1 (o eScriptorium >= 26.07) y se recomienda mantener la normalizacion NFC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-small-handwritten
- Variante Tiny: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-tiny-handwritten
- Variante Medium: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-medium-handwritten
- Modelo base Kraken PP-OCRv6 Tiny: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-tiny
- Modelo base Kraken PP-OCRv6 Small: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-small
- Modelo base Kraken PP-OCRv6 Medium: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-medium
- Zenodo Tiny: https://doi.org/10.5281/zenodo.21788403
- Zenodo Small: https://doi.org/10.5281/zenodo.21788405
- Zenodo Medium: https://doi.org/10.5281/zenodo.21788410
- Coleccion PP-OCRv6 de PaddlePaddle: https://huggingface.co/collections/PaddlePaddle/pp-ocrv6
