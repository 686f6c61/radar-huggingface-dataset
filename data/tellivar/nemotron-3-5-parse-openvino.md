# tellivar/Nemotron-3.5-Parse-OpenVINO

## Resumen

Nemotron 3.5 Parse en OpenVINO es una conversión del modelo multimodal de NVIDIA Nemotron 3.5 Parse a grafos de OpenVINO con pesos de 8 bits, empaquetada por Tellivar. El modelo original lee páginas completas como documentos estructurados: extrae encabezados, texto, tablas con celdas combinadas y los valores subyacentes de gráficos, incluso cuando esos valores no están impresos en la imagen. La versión OpenVINO reduce el peso de 2,5 GB a 740 MB y permite ejecutar la inferencia en CPU o en GPU integrada sin PyTorch ni tarjeta NVIDIA.

Se trata de un modelo de pipeline image-text-to-text orientado a OCR y análisis documental. La conversión mantiene la salida del modelo original (se reporta coincidencia carácter a carácter en la mayoría de las pruebas realizadas por el autor) mientras acelera la inferencia entre 5 y 13 veces en un portátil con Intel Core i7-1355U e Iris Xe. La licencia es OpenMDW 1.1, heredada del modelo base.

Su relevancia radica en que acerca el parseo documental de calidad a equipos sin acelerador dedicado, con un despliegue de tres líneas y una huella de menos de 1 GB en disco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; grafo OpenVINO con pesos de 8 bits) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos de 8 bits (INT8) en grafos OpenVINO |
| Idiomas soportados | no disponible (la model card muestra ejemplos en inglés y alemán, pero no declara una lista) |
| Licencia | OpenMDW 1.1 (etiqueta `license: other`) |
| Formato de pesos | OpenVINO IR (dos grafos con pesos de 8 bits; 740 MB frente a 2,5 GB del original) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base NVIDIA Nemotron 3.5 Parse: la model card de esta conversión no describe el tipo de transformer, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO. Lo único documentado es que el modelo lee una página como tal y devuelve bloques tipificados (encabezados, texto, tablas y gráficos) con sus cajas delimitadoras, incluyendo tablas con encabezados combinados en varias filas y valores de gráficos que no aparecen impresos.

La innovación técnica de esta versión es la conversión a OpenVINO: dos grafos con pesos de 8 bits, con soporte para compilación en GPU integrada y caché de compilación (`kept="compiled"` o una ruta de carpeta) para reducir el tiempo de arranque de unos 30 segundos en la primera ejecución a unos 10 segundos en las posteriores. El script `make_graphs.py` del repositorio documenta cómo se generaron los grafos a partir de los pesos de NVIDIA. El drafter rápido DFlash2 del modelo original no está incluido.

## Capacidades

- OCR y parseo de documentos completos: extrae texto con bloques tipificados (encabezados, párrafos, tablas) y sus cajas delimitadoras.
- Extracción de tablas con encabezados combinados en varias filas, manteniendo la estructura.
- Conversión de gráficos a tabla (chart-to-table), incluyendo barras y líneas sin números impresos.
- Estimación de proporciones en gráficos de tarta sin etiquetas numéricas (con error documentado de hasta 12 puntos porcentuales).
- Procesamiento de recibos fotografiados en ángulo, facturas y cartas en varios idiomas (inglés y alemán en los ejemplos).
- Interfaz Python mínima (`Reader`, `blocks`) sobre OpenVINO, con selección automática de GPU integrada o CPU.
- No se documenta soporte de tool calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Digitalización de facturas en equipos de oficina sin GPU dedicada: el modelo procesa una factura de cinco líneas en 13 segundos sobre Iris Xe, con un 98,8 % de texto exacto, lo que permite integrarlo en flujos internos de contabilidad.
- Extracción de tablas complejas con encabezados combinados: útil para informes financieros o catálogos escaneados, donde el modelo reconstruye la estructura de varias filas de cabecera en 24 segundos frente a 310 segundos del código original en CPU.
- Procesamiento de recibos deformados o fotografiados en ángulo: en la prueba con diez recibos reales de CORD v2 dentro de Tellivar se acertaron 54 de 55 importes.
- Conversión de gráficos de barras y líneas a datos tabulados: en gráficos sin cifras impresas, el modelo genera filas con los valores inferidos en unos 6 a 10 segundos por página.
- Análisis documental en portátiles de desarrollo: la compilación en iGPU con caché permite iterar sobre páginas en unos 10 segundos de arranque más el tiempo de inferencia, sin PyTorch.
- Pipeline de OCR multilingüe sobre cartas y correspondencia: el ejemplo en alemán se resuelve en 8 segundos con coincidencia carácter a carácter frente a la versión de referencia.
- Validación cruzada con un OCR de texto plano: dado que el modelo a veces omite líneas, puede usarse como extractor estructurado acompañado de un reconocedor plano para verificaciones.

## Benchmarks y rendimiento

La model card incluye tiempos de inferencia medidos el 1 de enero de 2027 en un Intel Core i7-1355U con Iris Xe y 32 GB de RAM, comparando el código de NVIDIA en PyTorch (32 bits, seis hilos de CPU) con los grafos OpenVINO en la GPU integrada, sobre imágenes sintéticas con ruido, ligera rotación y luz desigual:

| Documento | PyTorch en CPU | Grafos OpenVINO en iGPU | Coincidencia de texto |
|---|---|---|---|
| Tabla con dos filas de encabezados combinados | 310 s | 24 s | carácter a carácter |
| Factura de cinco líneas | 196 s | 13 s | 98,8 % |
| Gráfico de barras sin números | 58 s | 6 s | carácter a carácter |
| Gráfico de dos líneas | 115 s | 10 s | carácter a carácter |
| Gráfico de tarta sin números | 48 s | 6 s | 99,5 % |
| Carta en alemán | 149 s | 8 s | carácter a carácter |
| Recibo fotografiado en ángulo | 217 s | 10 s | carácter a carácter |

Además, con diez recibos reales de CORD v2 (primeros diez del split de test) procesados dentro de Tellivar, se obtuvieron 54 de 55 importes correctos. No se han publicado resultados de benchmarks de precisión estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: pesos de 740 MB en OpenVINO INT8; la model card no detalla el consumo total de memoria en ejecución, pero cabe holgadamente en un portátil con 32 GB y probablemente en equipos con bastante menos.
- GPU recomendadas: funcionan en CPU sin acelerador; el rendimiento citado usa Intel Iris Xe integrada. Se mencionan etiquetas para Intel y NVIDIA, pero no hay datos medidos en GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier iGPU moderna de Intel; no se reportan pruebas en RTX 4090 ni similares.
- Opciones de despliegue: OpenVINO Runtime mediante el script Python incluido (`nemotron_parse_openvino.py`, con `Reader` y `blocks`), con selección automática de GPU o CPU y caché de compilación opcional.
- Latencia y throughput: entre 6 y 24 segundos por página en Iris Xe según complejidad; el coste crece con el cuadrado del tamaño de la página, y la primera compilación tarda unos 30 segundos (unos 10 con caché).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Parse (OpenVINO, este) | no disponible | no disponible | 6–24 s/página en iGPU; 54/55 importes en CORD v2 | OpenMDW 1.1 | Hugging Face, 0 descargas |
| nvidia/Nemotron-3.5-Parse (original) | no disponible | no disponible | 48–310 s/página en CPU PyTorch según la model card | no disponible | Hugging Face |
| Otros sistemas OCR/document parsing | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos en la información proporcionada para comparar con alternativas de la misma categoría como Donut, Kosmos o PaddleOCR.

## Limitaciones y advertencias

- El coste de inferencia crece con el cuadrado del tamaño de la página: una foto de móvil a resolución completa aumenta mucho el tiempo; la letra muy pequeña debe ampliarse.
- En gráficos con varias líneas puede confundir a qué serie pertenece cada valor cuando la imagen es pequeña; recortar y reenviar a mayor tamaño corrige el problema según el autor.
- En gráficos de tarta sin números, la estimación de proporciones puede desviarse hasta 12 puntos porcentuales.
- Puede omitir líneas sueltas, como un nombre bajo una carta; conviene contrastar con un OCR de texto plano cuando cada línea importa.
- No incluye el drafter rápido DFlash2 del modelo original.
- No se documentan sesgos, idiomas soportados ni resultados de benchmarks de precisión.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; el modelo base tiene licencia "other".
- No es un producto de NVIDIA; el empaquetado OpenVINO es de Tellivar.
- El repositorio registra 0 descargas y 0 likes a fecha de creación, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tellivar/Nemotron-3.5-Parse-OpenVINO
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Tellivar: https://tellivarai.com
