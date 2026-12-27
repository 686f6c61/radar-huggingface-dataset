# vsundstrom/swedish-eagle-v1-storm

## Resumen

Swedish Eagle V1 Storm es un modelo de reconocimiento de texto manuscrito (HTR) especializado en documentos historicos en sueco, desarrollado por el usuario vsundstrom dentro de la familia Swedish Eagle V1. El modelo resuelve el problema de transcribir grandes colecciones de documentos manuscritos digitalizados, combinando deteccion de lineas, estimacion del orden de lectura y transcripcion con un unico decodificador sobre un alfabeto compartido.

La arquitectura parte de dos modelos PP-OCRv6 Medium: Swedish Lion (Riksarkivet) y Multicentury (Kansallisarkisto), cuyas caracteristicas visuales se combinan antes de pasar por el decodificador. Storm cuenta con 34,27 millones de parametros incluyendo el analisis de pagina, y en pruebas del autor procesa 60,1 lineas recortadas por segundo en una RTX 2080 Ti, con un CER de 7,19% en paginas completas del test de 200 paginas.

Su relevancia practica radica en el equilibrio entre velocidad y precision: segun la model card lee 3,2 veces mas lineas por segundo que la variante Hurricane con menos errores que Breeze, lo que lo orienta a colecciones masivas de archivos historicos suecos. La licencia CC BY 4.0 sobre los pesos y Apache 2.0 sobre el codigo de inferencia facilitan su uso en proyectos de digitalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de lineas con PP-OCRv6 Medium dual (Swedish Lion y Multicentury) y decodificador conjunto |
| Parametros totales | 34,27 M (incluyendo analisis de pagina) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision a texto, procesa lineas y paginas completas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco (sv) |
| Licencia | CC BY 4.0 (pesos); Apache 2.0 (codigo de inferencia); pesos modificados de Multicentury bajo Apache 2.0 |
| Formato de pesos | PyTorch y ONNX |

## Arquitectura y entrenamiento

Storm es un pipeline de reconocimiento de texto manuscrito de dos etapas: primero localiza las lineas en la pagina, estima su orden de lectura y comprueba si puede haber texto omitido; despues endereza cada linea siguiendo su curvatura y extrae caracteristicas visuales con dos modelos PP-OCRv6 Medium (Swedish Lion y Multicentury). Un unico decodificador convierte esas caracteristicas combinadas en texto usando un alfabeto compartido.

El modelo base sobre el que se afina es una combinacion de Riksarkivet/swedish-lion-kraken-ppocrv6-medium-handwritten y Kansallisarkisto/multicentury-ppocrv6-medium. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; si indica que se usaron resultados previos del test de lineas en sueco para mejorar la lectura de lineas largas y que se desconoce que documentos aparecieron en los datos de entrenamiento de los modelos originales.

## Capacidades

- Transcripcion de texto manuscrito en sueco en paginas completas y en lineas recortadas.
- Deteccion automatica de lineas y estimacion del orden de lectura, incluyendo dobles paginas.
- Enderezado de lineas manuscritas curvadas antes del reconocimiento.
- Comprobacion de texto potencialmente omitido en la pagina.
- Generacion de informes de revision en HTML que muestran el texto junto al escaneo para verificar nombres, fechas, notas marginales y orden de columnas.
- Ejecucion en CPU o GPU NVIDIA mediante codigo Python incluido en el ZIP distribucional.
- Exportacion a formatos adicionales y soporte de PDF segun la documentacion del repositorio.

## Casos de uso

- Digitalizacion de archivos suecos historicos a gran escala: el modelo procesa 60,1 lineas recortadas por segundo en una RTX 2080 Ti, lo que permite transcribir colecciones de miles de paginas en tiempos reducidos.
- Procesamiento de libros parroquiales y registros civiles: el detector de lineas y el orden de lectura permiten transcribir paginas con disposicion irregular, algo habitual en registros historicos.
- Reconstruccion de expedientes judiciales en sueco: el CER de 4,35% en registros finlandeses sugiere robustez ante manuscritos caligraficos densos.
- Revision humana asistida: el modo `--format review` genera un HTML con el escaneo y la transcripcion alineados, orientado a verificadores que deben confirmar nombres y fechas.
- Procesamiento por lotes en entornos sin GPU: el modelo se ejecuta en CPU gracias a los pesos PyTorch/ONNX incluidos en el ZIP de 61,8 MB.
- Integracion en plataformas de publicacion de archivos digitales: al soportar exportacion a distintos formatos y PDF, encaja en pipelines existentes de digitalizacion institucional.
- Extraccion de lineas individuales para dataset: el modo `--line` facilita la generacion de corpus anotados a partir de recortes anotados manualmente.

## Benchmarks y rendimiento

| Test | Unidad | Errores de caracter | CER de Storm |
|---|---:|---:|---:|
| Paginas completas (200 paginas) | 25.330 caracteres | — | 7,19% |
| Paginas completas (96 paginas) | 12.073 caracteres | — | 7,06% |
| Lineas suecas (archivos suecos) | 6.358 lineas | — | 6,03% (Swedish Lion Medium: 7,36%) |
| Lineas finlandesas (registros judiciales) | 13.344 lineas | 31 errores menos que Swedish Lion Medium | 4,35% (redondeado junto a Swedish Lion Medium) |

Metricas adicionales: 34,27 M parametros; 60,1 lineas recortadas por segundo en una RTX 2080 Ti con lotes de 16 tras calentamiento, excluyendo carga de imagenes y deteccion de lineas. La model card indica que Storm lee 3,2 veces mas lineas por segundo que Hurricane y comete menos errores que Breeze.

## Requisitos de hardware

- Inferencia en CPU funcional, segun la model card; pesos PyTorch y ONNX en un ZIP de 61,8 MB.
- Inferencia en GPU NVIDIA compatible con CUDA (requiere instalacion previa de PyTorch con soporte CUDA).
- Probado en una RTX 2080 Ti con throughput de 60,1 lineas por segundo (lotes de 16, sin carga de imagen ni deteccion de lineas).
- No se especifica VRAM estimada; dado el tamano (34,27 M de parametros), deberia caber en GPUs de consumo ampliamente.
- Despliegue mediante el paquete Python incluido (`swedish_eagle`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Entorno recomendado: Python 3.12 limpio con `requirements.txt` del paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | CER (lineas suecas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Swedish Eagle V1 Storm | 34,27 M | HTR sueco con analisis de pagina | 6,03% | CC BY 4.0 + Apache 2.0 | Hugging Face, ZIP |
| Swedish Eagle V1 Hurricane | No disponible | HTR sueco | No disponible (Storm 3,2x mas rapido) | CC BY 4.0 | Hugging Face |
| Swedish Eagle V1 Breeze | No disponible | HTR sueco | No disponible (mas errores que Storm) | CC BY 4.0 | Hugging Face |
| Swedish Lion Medium | No disponible | HTR sueco y finlandes | 7,36% | No disponible en la informacion | Hugging Face (Riksarkivet) |
| Swedish Lion Large | No disponible | HTR sueco y finlandes | Incluido en test de 96 paginas, no desglosado | No disponible en la informacion | Hugging Face (Riksarkivet) |
| Multicentury PP-OCRv6 Medium | No disponible | HTR multiseculo | No medido en la model card | Apache 2.0 | Hugging Face (Kansallisarkisto) |

## Limitaciones y advertencias

- Especializado exclusivamente en sueco; no se documenta soporte multilingue.
- La model card advierte que no se conoce que documentos aparecieron en el entrenamiento de los modelos base, por lo que pueden existir solapamientos con los conjuntos de evaluacion.
- En el test finlandes, Storm y Swedish Lion Medium redondean al mismo CER (4,35%), aunque Storm cometio 31 errores menos; la ventaja real en ese dominio es marginal.
- El CER del 7,19% en paginas completas implica aproximadamente siete ediciones por cada cien caracteres, lo que requiere revision humana en aplicaciones con exigencia de exactitud documental.
- Riesgo de alucinacion y errores en nombres propios, fechas y notas marginales; por eso el autor ofrece el modo de revision HTML.
- La licencia CC BY 4.0 exige atribucion; los pesos derivados de Multicentury estan sujetos adicionalmente a Apache 2.0, con terminos de atribucion y terceros detallados en NOTICE.md.
- No se han publicado cotas de contexto en sentido linguistico: el modelo opera sobre recortes de lineas y paginas, no sobre texto libre largo.
- La interfaz de linea de comandos y el modo de revision estan en sueco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vsundstrom/swedish-eagle-v1-storm
- Descarga directa (ZIP, 61,8 MB): https://huggingface.co/vsundstrom/swedish-eagle-v1-storm/resolve/main/Swedish-Eagle-V1-Storm.zip?download=true
- Coleccion Swedish Eagle V1: https://huggingface.co/collections/vsundstrom/swedish-eagle-v1-6b3117cf4fdd601f517ac540
- Variante Hurricane: https://huggingface.co/vsundstrom/swedish-eagle-v1-hurricane
- Variante Breeze: https://huggingface.co/vsundstrom/swedish-eagle-v1-breeze
- Repositorio GitHub: https://github.com/vsundstrom/swedish-eagle
- Guia de ejecucion y exportacion: https://github.com/vsundstrom/swedish-eagle/blob/main/RUNNING.md
- Benchmarks: https://github.com/vsundstrom/swedish-eagle/tree/main/benchmarks
- Modelo base Swedish Lion: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-medium-handwritten
- Modelo base Multicentury: https://huggingface.co/Kansallisarkisto/multicentury-ppocrv6-medium
