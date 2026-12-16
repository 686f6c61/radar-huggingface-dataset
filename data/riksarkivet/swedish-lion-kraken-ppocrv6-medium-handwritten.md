# Riksarkivet/swedish-lion-kraken-ppocrv6-medium-handwritten

## Resumen

Swedish Lion Medium Kraken es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) a nivel de linea, desarrollado por el Archivo Nacional de Suecia (Riksarkivet) dentro de la iniciativa de infraestructura de investigacion Swedish Lion, financiada por el Consejo Sueco de Investigacion (Vetenskapsradet). El objetivo es hacer legibles y buscables automaticamente los fondos documentales historicos suecos, principalmente manuscritos de los siglos XVI a XIX.

El modelo es un reconocedor CTC de linea basado en la arquitectura PP-OCRv6 de PaddlePaddle, afinado desde los modelos base de Kraken de Benjamin Kiessling (`small-models-for-glam/kraken-ppocrv6-medium`). Con 15,93 millones de parametros y un fichero de 63,8 MB, es lo bastante pequeno para ejecutarse en CPU de portatil, lo que lo hace accesible para proyectos de digitalizacion con recursos limitados.

Su relevancia actual radica en que forma parte de una familia de tres tamanos (Tiny, Small y Medium) que cubre el compromiso entre precision y coste computacional, y en que su salida esta normalizada en NFC, coherente con el resto de modelos Swedish Lion, evitando los problemas de busqueda que provoca la normalizacion NFD de los modelos PP-OCRv6 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC de linea; backbone convolucional con cuello de modelado de secuencia no recurrente (Small y Medium); decodificador de atencion usado solo durante el entrenamiento y descartado despues |
| Parametros totales | 15,93 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de linea, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sueco historico (sv), principalmente manuscritos de los siglos XVI a XIX |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (repositorio de 0,1 GB; fichero de modelo de 63,8 MB) |

## Arquitectura y entrenamiento

Se trata de un reconocedor CTC de linea. La variante Medium emplea un backbone convolucional seguido de un cuello de modelado de secuencia no recurrente. Durante el entrenamiento, un decodificador de atencion guia al backbone, pero dicho decodificador se descarta tras el entrenamiento, de modo que la inferencia se realiza unicamente con la cabeza CTC. La estrategia de texto es CTC a nivel de caracter.

El modelo parte de los modelos base Kraken PP-OCRv6 de Benjamin Kiessling (publicados canonicamente en Zenodo) y se ha afinado con datos de manuscritos historicos suecos del Archivo Nacional de Suecia. La salida se normaliza en Unicode NFC (å, ä y ö como caracteres precompuestos), a diferencia de los modelos PP-OCRv6 originales, que usan NFD. No se dispone en la informacion proporcionada del numero de tokens, la composicion exacta del dataset ni de si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a HTR).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de linea sobre manuscritos historicos en sueco.
- Transcripcion de documentos de los siglos XVI a XIX.
- Salida de texto en Unicode NFC, coherente con el resto de la familia Swedish Lion.
- Integracion con pipelines de analisis de maquetacion que segmenten las paginas en lineas antes de la transcripcion.
- Requiere segmentacion de lineas basada en linea base (baseline), por ejemplo el modelo de segmentacion por defecto de Kraken (blla) o lineas base de modelos de Transkribus.
- Capacidad de afinado adicional sobre estilos de escritura concretos, guiones modernos o corpus historicos especificos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de imagen a texto.

## Casos de uso

- Digitalizacion masiva de fondos del Archivo Nacional de Suecia: el modelo transcribe lineas de manuscritos de los siglos XVI-XIX para hacerlos buscables, ejecutandose en CPU de portatil gracias a sus 15,93 M de parametros.
- Proyectos de investigacion historica con presupuesto limitado: al caber en CPU convencional, permite procesar corpus completos sin GPU dedicada, con la variante Medium como opcion de mayor precision.
- Integracion en eScriptorium: el modelo es compatible con eScriptorium (>= 26.07) y Kraken (>= 7.1), lo que facilita flujos de trabajo colaborativos de transcripcion asistida.
- Afinado para colecciones especificas: para un fondo concreto, como una coleccion de cartas del siglo XVII, se puede afinar el modelo con una pequena muestra transcrita manualmente para mejorar la precision en esa escritura.
- Busqueda y recuperacion de informacion en archivos: al producir texto NFC, los resultados se indexan y buscan de forma consistente (por ejemplo, buscar "år" encuentra correctamente las coincidencias, algo que falla si se mezcla con salida NFD).
- Pipeline de humanidades digitales: combinado con un segmentador de lineas (blla de Kraken), permite construir un flujo completo de pagina a texto para corpus historicos suecos.
- Prototipado en dispositivos de campo: la variante Tiny de la misma familia podria, hipoteticamente, ejecutarse en dispositivos moviles, aunque este uso no esta probado segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un articulo de evaluacion en preparacion que analizara los compromisos y patrones de error entre los distintos tamanos. Como dato cualitativo aportado por el autor: en material no visto, la variante Small es aproximadamente tan precisa como el modelo Kraken PP-OCRv6 Medium original (sin afinado) con una quinta parte de su tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU, por lo que no requiere GPU.
- GPU recomendadas: no aplica; segun la model card, puede ejecutarse en CPU de portatil y en CPU de gama consumidor.
- Cabe en GPU consumidor: si, aunque no es necesario; el fichero de 63,8 MB es trivial para cualquier GPU.
- Opciones de despliegue: Kraken (>= 7.1 para afinado), eScriptorium (>= 26.07 para afinado), pipelines propios basados en Kraken con segmentacion blla o lineas base de Transkribus.
- Latencia y throughput estimados: no disponibles; la model card indica que Medium es la variante mas lenta de las tres, pero sigue siendo ejecutable en CPU de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de fichero | Enfoque | Licencia |
|---|---|---|---|---|
| Swedish Lion Kraken Medium (este) | 15,93 M | 63,8 MB | HTR CTC de linea, sueco historico | CC-BY-4.0 |
| Swedish Lion Kraken Small | 3,25 M | 13,1 MB | HTR CTC de linea, sueco historico | CC-BY-4.0 |
| Swedish Lion Kraken Tiny | 0,70 M | 2,9 MB | HTR CTC de linea, sueco historico | CC-BY-4.0 |
| Kraken PP-OCRv6 Medium (base, sin afinado) | No disponible | No disponible | HTR generico PP-OCRv6, salida NFD | No disponible en la informacion |
| Swedish Lion TrOCR (familia del mismo autor) | No disponible | No disponible | HTR basado en TrOCR, mayor tamano | No disponible en la informacion |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en sueco historico: no funciona bien en otros idiomas.
- No realiza segmentacion de paginas: requiere un pipeline previo de analisis de maquetacion que extraiga lineas basadas en linea base.
- Normalizacion NFC: no mezclar con modelos PP-OCRv6 originales (NFD) en el mismo flujo sin normalizar la salida, o las busquedas fallaran (por ejemplo, "år" no encontrara texto en NFD).
- La model card esta truncada en la seccion de limitaciones; no se dispone del resto de advertencias del autor.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; en HTR, los errores tipicos son confusiones de caracteres y omisiones en escrituras degradadas.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones con atribucion al Archivo Nacional de Suecia (Riksarkivet), y credito a Kraken y Benjamin Kiessling cuando corresponda.
- El uso en dispositivos moviles de la variante Tiny no esta probado segun el autor.
- Para afinado se requiere Kraken >= 7.1 (y eScriptorium >= 26.07 si se usa esa herramienta); se recomienda mantener la normalizacion NFC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-medium-handwritten
- Modelo base: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-medium
- Variante Tiny: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-tiny-handwritten
- Variante Small: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-small-handwritten
- Modelos base Kraken PP-OCRv6: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-tiny, https://huggingface.co/small-models-for-glam/kraken-ppocrv6-small, https://huggingface.co/small-models-for-glam/kraken-ppocrv6-medium
- Releases canonicas en Zenodo: https://doi.org/10.5281/zenodo.21788403 (Tiny), https://doi.org/10.5281/zenodo.21788405 (Small), https://doi.org/10.5281/zenodo.21788410 (Medium)
- Coleccion PP-OCRv6 de PaddlePaddle: https://huggingface.co/collections/PaddlePaddle/pp-ocrv6
