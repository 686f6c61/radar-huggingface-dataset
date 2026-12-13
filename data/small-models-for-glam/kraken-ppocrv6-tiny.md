# small-models-for-glam/kraken-ppocrv6-tiny

## Resumen

kraken-ppocrv6-tiny es la variante más pequena de una familia de modelos de reconocimiento de lineas de texto (HTR/OCR) denominada PP-OCRv6, desarrollada por Benjamin Kiessling (ALMAnaCH, Inria Paris) y publicada originalmente en Zenodo. Este repositorio de Hugging Face es un espejo de los pesos canonicos, sin modificaciones. El modelo resuelve el problema de transcribir imagenes de lineas de texto manuscrito e impreso en 44 idiomas y 10 sistemas de escritura, con especial enfasis en documentos historicos.

La relevancia actual radica en su enfoque: frente a los reconocedores basados en modelos de lenguaje visual (VLM), que pueden alucinar texto inexistente y tienen un throughput bajo, este modelo emplea una arquitectura CTC puramente convolucional y no recurrente, con solo ~0,69 M de parametros. Esto le permite ofrecer una velocidad de inferencia muy superior y un consumo de memoria minimo, a costa de una precision inferior a las variantes small y medium de la misma familia.

Se distribuye como un modelo base pensado tanto para uso directo como para fine-tuning sobre colecciones documentales especificas. Su integracion es nativa con la libreria kraken (>= 7.1.0), herramienta de referencia en el ambito de las humanidades digitales y los archivos (GLAM: galerias, bibliotecas, archivos y museos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC line recognizer: backbone convolucional ligero + neck de modelado de secuencia no recurrente |
| Parametros totales | ~0,69 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (altura de linea fijada a 128 px; anchura y presupuesto de etiquetas CTC sin limite) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 44 idiomas (ara, cat, ces, chu, cos, dan, deu, dum, eng, fas, fin, fra, frm, gez, gle, grc, heb, hun, ita, kat, lat, lav, lit, mal, mul, nld, nor, oci, ota, pcd, pol, por, ron, rus, slk, slv, spa, srp, swe, syr, ukr, urd, xcl, yid) |
| Sistemas de escritura | Arab, Armn, Cyrl, Ethi, Geor, Grek, Hebr, Latn, Mlym, Syrc |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiny.safetensors) |
| Libreria | kraken >= 7.1.0 |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

PP-OCRv6 es un reconocedor de lineas basado en CTC compuesto por un backbone convolucional ligero y un neck no recurrente para el modelado de secuencia. La arquitectura original de PaddlePaddle fue adaptada para reconocimiento de texto historico (ATR) mediante tres cambios: aumento de la altura de linea a 128 px, eliminacion del limite de anchura de linea y del presupuesto de etiquetas CTC, y sustitucion del optimizador por Adam+Muon.

El entrenamiento se realizo desde cero con datos de linea que incluyen baseline y poligono delimitador, sobre un corpus muy diverso de documentos historicos, contemporaneos y nativos digitales, tanto manuscritos como impresos. Entre las fuentes figuran once colecciones del Riksarkivet sueco (tribunales, policia, colegios reales, documentos parlamentarios). Parte del corpus son datasets privados no redistribuibles, y varios idiomas se aumentaron con datos sinteticos generados con la herramienta pangoline. El texto se normalizo a Unicode NFD y se normalizaron los espacios en blanco durante entrenamiento y evaluacion. No se menciona RLHF ni DPO, algo esperable en un modelo de reconocimiento y no generativo.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) e impreso (OCR) sobre imagenes de lineas.
- Salida de transcripcion con coordenadas de baseline y poligono delimitador.
- Cobertura de 44 idiomas y 10 sistemas de escritura, incluyendo alfabetos no latinos (arabe, armenio, cirilico, etiope, georgiano, griego, hebreo, malayalam, sirio).
- Manejo de documentos historicos con grafias y convenciones de transcripcion diversas.
- Segmentacion de lineas integrada mediante el comando `segment -bl` de kraken.
- Base apta para fine-tuning sobre colecciones documentales especificas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de image-to-text.
- Sin modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Digitalizacion masiva de archivos historicos: procesar lotes de imagenes de paginas completas con `segment -bl` + `ocr`, generando transcripciones alineadas con baselines para su publicacion en catalogos digitales. El bajo coste computacional permite ejecutarlo sobre CPU en servidores modestos.
- Reconocimiento de prensa y documentacion administrativa impresa: al no alucinar, es adecuado para pipelines donde la fidelidad literal es critica (expedientes, registros, actas), a diferencia de los VLM.
- Procesamiento multilingue en bibliotecas: un unico checkpoint cubre colecciones en arabe, hebreo, griego, cirilico y latin, lo que simplifica el enrutamiento frente a soluciones por idioma.
- Generacion de datos de entrenamiento: usar las transcripciones del modelo como pre-etiquetado para revisar manualmente y construir datasets de fine-tuning de mayor calidad.
- Extraccion de texto en pipelines de investigacion en humanidades digitales: transcripcion de corpus comparables (por ejemplo, documentos judiciales suecos) para analisis linguistico y busqueda full-text.
- Fine-tuning sobre fondos especificos: partir de este modelo base y ajustarlo con las lineas anotadas de una coleccion concreta para reducir el CER en dominios con grafias particulares.
- Digitalizacion en el borde o en entornos con pocos recursos: el tamano de ~0,69 M de parametros permite ejecucion en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Metricas publicadas en la model card (conjunto de test no detallado en la informacion disponible):

| Metrica | Valor |
|---|---|
| CER | 8,71 |
| WER | 30,00 |
| CER macro | 10,99 |
| WER macro | 36,16 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. La model card indica que la variante medium obtiene las mejores puntuaciones en el test, mientras que tiny y small intercambian precision por velocidad de inferencia y menor huella de memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: minima (modelo de ~0,69 M de parametros); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU moderna (RTX 4090, A100, H100) acelera el procesamiento por lotes, pero no es necesaria.
- Cabe en GPU consumer: si, en todas las gamas, y en CPU.
- Opciones de despliegue: kraken >= 7.1.0 (CLI y API Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; la model card afirma un throughput muy superior al de reconocedores basados en VLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kraken-ppocrv6-tiny | ~0,69 M | no disponible | 8,71 | Apache 2.0 | Hugging Face / Zenodo |
| kraken-ppocrv6-small | no disponible | no disponible | no disponible (mejor que tiny segun model card) | Apache 2.0 | Hugging Face / Zenodo |
| kraken-ppocrv6-medium | no disponible | no disponible | no disponible (mejor de la familia) | Apache 2.0 | Hugging Face / Zenodo |
| Reconocedores basados en VLM | orden de miles de millones | variable | no disponible | variable | variable |

No se dispone de datos numericos de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus esta fuertemente sesgado hacia idiomas de altos recursos (ingles, frances, aleman, latin, neerlandes, frances medio); los idiomas con poco material real presentan tasas de error notablemente mayores y requieren fine-tuning.
- Las convenciones de transcripcion son inconsistentes entre fuentes (por ejemplo, CATMuS y TRIDIS en latin), por lo que la salida puede resolver abreviaturas o expandir glifos de forma impredecible.
- Los datos sinteticos de pangoline solo aproximan texto impreso moderno; para idiomas presentes solo como sinteticos (armenio clasico, geez) y en menor medida para idiomas latinos con poco material real (irlandes, leton, lituano, rumano, serbio, esloveno), la precision en el mundo real es probablemente limitada.
- Riesgo de alucinacion bajo en comparacion con VLM, pero persisten errores de sustitucion e insercion propios de CTC.
- No es un modelo generativo ni conversacional: no admite instrucciones en lenguaje natural, tool calling ni razonamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos de los datasets de origen, algunos privados y no redistribuibles.
- Requiere kraken >= 7.1.0; la API y el formato de pesos no son compatibles con otros frameworks sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-tiny
- Zenodo (release canonico): https://doi.org/10.5281/zenodo.21788403
- Variante de referencia: https://doi.org/10.5281/zenodo.21788405
- Variante de referencia: https://doi.org/10.5281/zenodo.21788410
- Documentacion de kraken: https://kraken.re
- ORCID del autor: https://orcid.org/0000-0001-9543-7827
- Dataset EPARCHOS: https://zenodo.org/records/4095301
