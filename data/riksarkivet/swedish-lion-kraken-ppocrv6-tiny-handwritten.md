# Riksarkivet/swedish-lion-kraken-ppocrv6-tiny-handwritten

## Resumen

Swedish Lion Tiny Kraken es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) a nivel de línea, desarrollado por el Archivo Nacional de Suecia (Riksarkivet) dentro de la iniciativa de infraestructura de investigación Swedish Lion, financiada por el Consejo Sueco de Investigación (Vetenskapsrådet). El objetivo es hacer que los fondos documentales históricos suecos sean legibles por máquina y totalmente buscables, tanto para investigación como para uso público.

El modelo es un reconocedor CTC de línea con un backbone convolucional que se afina a partir de los modelos base Kraken PP-OCRv6 de Benjamin Kiessling. Con solo 0,70 millones de parámetros y un fichero de 2,9 MB, es la variante más pequeña de la familia Kraken de Riksarkivet (Tiny, Small y Medium) y está pensada para entornos con recursos computacionales muy limitados, incluidos CPU de consumo.

Su relevancia actual radica en que demuestra que es posible obtener HTR funcional sobre escritura manuscrita histórica sueca (principalmente de los siglos XVI a XIX) con modelos de tamaño mínimo, lo que facilita su despliegue en infraestructuras modestas y abre la puerta a escenarios de digitalización masiva de archivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone convolucional con clasificador CTC (reconocedor de línea) |
| Parámetros totales | 0,70 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Sueco histórico (sv), principalmente manuscrito de los siglos XVI-XIX |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible (tamaño del repo: 0,0 GB; fichero del modelo: 2,9 MB) |

## Arquitectura y entrenamiento

El modelo es un reconocedor CTC de línea. La variante Tiny utiliza directamente un backbone convolucional conectado al clasificador CTC, sin cuello de modelado secuencial no recurrente (a diferencia de las variantes Small y Medium, que sí incorporan un neck no recurrente). Durante el entrenamiento, un decodificador de atención guía al backbone y se descarta después del entrenamiento, de modo que la inferencia se realiza únicamente con el backbone convolucional y la cabeza CTC.

El modelo parte de los modelos base Kraken PP-OCRv6 de Benjamin Kiessling (publicados en Zenodo y replicados en Hugging Face) y se afina con datos de escritura manuscrita histórica sueca. La estrategia de texto es CTC basada en caracteres. Un detalle técnico relevante es la normalización Unicode: la salida es NFC (å, ä y ö como caracteres precompuestos), mientras que los modelos base PP-OCRv6 usan NFD; mezclar ambos modelos sin normalizar la salida provoca discrepancias en la codificación de las letras. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplicable en un modelo HTR).

## Capacidades

- Reconocimiento de texto manuscrito histórico sueco a nivel de línea (siglos XVI-XIX).
- Funciona como reconocedor CTC de línea: requiere un pipeline previo de análisis de layout que segmente las páginas en líneas de texto.
- Requiere segmentación de líneas basada en líneas base (por ejemplo, el modelo de segmentación por defecto de Kraken, blla, o líneas base de modelos de Transkribus).
- Salida en Unicode NFC, coherente con el resto de modelos Swedish Lion.
- Capacidad de ajuste fino (fine-tuning) sobre estilos de escritura específicos, escritura moderna o corpus históricos concretos; requiere Kraken >= 7.1 (y eScriptorium >= 26.07 si se usa eScriptorium).
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de modo de visión general ni de audio; su única modalidad es imagen a texto.

## Casos de uso

- Digitalización masiva de fondos del Archivo Nacional de Suecia: el modelo puede transcribir líneas manuscritas de los siglos XVI-XIX en pipelines de procesamiento por lotes, y su tamaño de 2,9 MB permite ejecutarlo en CPU de consumo para grandes volúmenes documentales.
- Búsqueda full-text en archivos históricos: al generar transcripciones NFC coherentes con el resto de modelos Swedish Lion, las salidas se pueden indexar y buscar (por ejemplo, términos con å, ä, ö) sin problemas de codificación.
- Procesamiento en entornos con recursos muy limitados: al ser la variante Tiny, es adecuada cuando el presupuesto de cómputo es mínimo y se acepta una tasa de error claramente superior, según la guía de selección del propio autor.
- Punto de partida para fine-tuning en colecciones específicas: si se transcribe, por ejemplo, una colección de cartas del siglo XVII, se puede afinar el modelo con una pequeña muestra transcrita manualmente para mejorar la precisión en ese dominio.
- Integración en eScriptorium: el modelo se puede usar dentro de flujos de trabajo de eScriptorium (>= 26.07) para transcripción asistida de documentos históricos.
- Investigación en HTR de bajo coste: sirve como baseline para comparar estrategias de segmentación, normalización Unicode o ajuste fino en corpus históricos suecos.
- Escenarios móviles hipotéticos: el autor indica que el tamaño Tiny podría permitir ejecución en dispositivos móviles, aunque este uso no está probado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona un artículo de evaluación futuro que analizará los compromisos y patrones de error entre los distintos tamaños, pero no se incluyen cifras en la model card. Como referencia cualitativa del propio autor, la variante Small es aproximadamente tan precisa como el modelo Kraken PP-OCRv6 Medium original (sin ajuste fino) con una quinta parte de su tamaño; para la variante Tiny solo se indica que presenta una tasa de error claramente superior y que está pensada para recursos extremadamente limitados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo tiene 0,70 M de parámetros y un fichero de 2,9 MB, por lo que es apto para ejecución en CPU.
- GPU recomendadas: no se especifican; el autor destaca que las variantes Kraken de Swedish Lion pueden ejecutarse en CPU de consumo, a diferencia de sus modelos TrOCR más grandes.
- Cabe en GPU de consumo: sí, con enorme margen, dado su tamaño mínimo; también en CPU.
- Opciones de despliegue: Kraken (>= 7.1 para fine-tuning), eScriptorium (>= 26.07), y pipelines propios de segmentación basada en líneas base (blla de Kraken o líneas base de Transkribus).
- Latencia y throughput estimados: no disponibles. El autor indica que la variante Medium es la más lenta de las tres en CPU de portátil y que Tiny está pensada para recursos extremadamente limitados, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño de fichero | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Swedish Lion Tiny Kraken (este modelo) | 0,70 M | 2,9 MB | Sueco histórico | CC-BY-4.0 | Variante más pequeña; mayor tasa de error |
| Swedish Lion Small Kraken | 3,25 M | 13,1 MB | Sueco histórico | CC-BY-4.0 | Precisión similar al Kraken PP-OCRv6 Medium original con una quinta parte del tamaño |
| Swedish Lion Medium Kraken | 15,93 M | 63,8 MB | Sueco histórico | CC-BY-4.0 | Mayor precisión; más lento en CPU de portátil |
| Kraken PP-OCRv6 Tiny (base) | No disponible | No disponible | Multilingüe (base) | No disponible | Modelo base de Benjamin Kiessling; salida en NFD |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Especialización lingüística: el modelo está especializado en sueco histórico y no funcionará bien en otros idiomas.
- Solo manuscrito histórico: la model card indica que no está pensado para texto impreso (la información disponible se corta en ese punto, pero se advierte explícitamente sobre texto impreso).
- Requiere segmentación previa: no procesa páginas completas; necesita un pipeline de análisis de layout y segmentación de líneas basada en líneas base.
- Normalización Unicode: la salida es NFC, a diferencia de los modelos base PP-OCRv6 (NFD). No mezclar ambos sin normalizar, o las búsquedas fallarán (por ejemplo, `år` no encontrará texto en NFD).
- Tasa de error superior: la variante Tiny está pensada para recursos extremadamente limitados y presenta una tasa de error claramente superior a Small y Medium.
- Uso móvil no probado: la posibilidad de ejecución en dispositivos móviles es hipotética y no ha sido testeada.
- Licencia CC-BY-4.0: permite uso comercial y adaptación, pero exige atribución al Archivo Nacional de Suecia (Riksarkivet), indicar si se han hecho cambios y acreditar a Kraken y Benjamin Kiessling cuando corresponda.
- Sin datos de benchmarks públicos: no hay cifras de rendimiento publicadas en la información disponible, lo que dificulta la evaluación cuantitativa previa al despliegue.
- Fine-tuning: requiere Kraken >= 7.1 (y eScriptorium >= 26.07 si se usa eScriptorium); se recomienda mantener la normalización NFC al afinar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-tiny-handwritten
- Modelo base: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-tiny
- Modelo base Small: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-small
- Modelo base Medium: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-medium
- Zenodo Tiny: https://doi.org/10.5281/zenodo.21788403
- Zenodo Small: https://doi.org/10.5281/zenodo.21788405
- Zenodo Medium: https://doi.org/10.5281/zenodo.21788410
- Colección PP-OCRv6 de PaddlePaddle: https://huggingface.co/collections/PaddlePaddle/pp-ocrv6
- Variante Small de Riksarkivet: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-small-handwritten
- Variante Medium de Riksarkivet: https://huggingface.co/Riksarkivet/swedish-lion-kraken-ppocrv6-medium-handwritten
