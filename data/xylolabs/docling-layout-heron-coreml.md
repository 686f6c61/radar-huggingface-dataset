# Xylolabs/docling-layout-heron-CoreML

## Resumen

`docling-layout-heron-CoreML` es la conversión a Core ML del modelo de análisis de maquetación de documentos `docling-layout-heron`, desarrollado originalmente por el proyecto Docling (IBM) y empaquetado aquí por Xylolabs. Resuelve la tarea de detección de regiones en páginas de documento (texto, títulos, tablas, imágenes y otras clases hasta un total de 17), paso previo habitual en pipelines de extracción de información y parsing de PDF.

La pieza publicada es un paquete Core ML con pesos cuantizados a int8 de 44 MB, derivado del checkpoint `docling-project/docling-layout-heron` en la revisión `8f39ad3c0b4c`. Su interés está en el despliegue en Apple silicon: el paquete está optimizado para ejecutarse en el Neural Engine, con 49,0 ms por página y 249 mJ por página en un Mac mini M4, frente a 46,3 ms y 774 mJ de una build FP16 en GPU.

La información disponible sobre arquitectura, entrenamiento y contexto es limitada: la model card solo documenta que el modelo base es un detector de tipo RT-DETR v2, las formas de entrada/salida y los resultados sobre DocLayNet v1.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR v2 (detector de objetos end-to-end), empaquetado en Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640 x 640) |
| Tipos de cuantizacion | int8 (package publicado); existe tambien una build FP16 en GPU para comparacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlpackage); tamano del paquete int8: 44 MB |

## Arquitectura y entrenamiento

El modelo base es `docling-layout-heron`, un detector RT-DETR v2 orientado a análisis de maquetación de documentos. RT-DETR es una familia de detectores end-to-end sin necesidad de anclas ni de supresión de no máximos en cascada; la variante v2 sustituye el codificador por un transformer híbrido para mejorar la velocidad y la precisión. La model card no detalla el número de parámetros, la profundidad del backbone ni la composición del dataset de entrenamiento.

El paquete Core ML expone una única entrada de imagen RGB redimensionada a 640 x 640 sin preservar el aspecto, y devuelve `logits` (1 x 300 x 17, puntuaciones por clase antes de sigmoide) y `boxes` (1 x 300 x 4, centro x, centro y, ancho y alto relativos a la página). Los nombres de las clases están en `config.json`. La cuantización int8 se aplica sobre el checkpoint original; no se documentan en la información disponible detalles sobre el procedimiento de calibración ni sobre el proceso de conversión.

## Capacidades

- Detección de 17 tipos de regiones en páginas de documento, entre ellas texto, títulos, tablas e imágenes.
- Salida de cajas delimitadoras normalizadas a la página y puntuaciones por clase (300 candidatos por página).
- Ejecución en Neural Engine de Apple silicon con `computeUnits = .cpuAndNeuralEngine`.
- Uso en pipelines de análisis documental complementarios a Docling.
- Inferencia de una página completa en un único paso (640 x 640).
- No se documentan capacidades de generación de texto, visión generalista, tool calling, agentes ni multilingüismo; es un modelo estrictamente de detección.

## Casos de uso

- Extracción de estructura en PDF escaneados: ejecutar el detector sobre cada página para localizar tablas y figuras antes de aplicar OCR o extracción de tablas; la latencia de 49 ms por página lo hace viable en lotes grandes.
- Digitalización de archivos en macOS: procesar documentos locales en el Neural Engine con 249 mJ por página, reduciendo consumo frente a una build en GPU (774 mJ) y manteniendo los datos en el dispositivo.
- Pipeline de RAG sobre documentos: segmentar páginas en regiones de texto y tablas para construir chunks más coherentes antes de la indexación.
- Revisión de contratos y facturas: localizar de forma sistemática tablas, sellos y bloques de firma para alimentar validaciones posteriores.
- Indexación de informes técnicos: separar títulos, párrafos, imágenes y leyendas para generar un índice estructural automático.
- Automatización de oficina en macOS: integrar el package en apps nativas mediante Core ML en lugar de depender de servidores PyTorch.
- Auditoría de calidad de digitalización: detectar páginas con maquetación anómala (ausencia de regiones de texto esperadas) para reenviar a revisión manual.

## Benchmarks y rendimiento

Evaluación sobre el split de test de DocLayNet v1.2 (4.999 páginas), puntuada sobre las 11 clases etiquetadas en ese conjunto. Velocidad y energía medidas en un Mac mini con Apple M4 y macOS 27.3, una página cada vez.

| Build | Ejecucion | Box AP | Tiempo por pagina | Energia por pagina |
|---|---|---:|---:|---:|
| Original, PyTorch FP32 | Servidor CPU | 68.9 | no disponible | no disponible |
| Este paquete, int8 | Neural Engine | 68.7 | 49.0 ms | 249 mJ |
| Core ML FP16 | GPU | no disponible | 46.3 ms | 774 mJ |

La caída de precisión respecto al original en FP32 es de 0,2 puntos de Box AP. La energía es la estimación del propio chip para CPU, GPU, Neural Engine y memoria, incluida la potencia en reposo, sin contar la carga y el redimensionado de la página.

## Requisitos de hardware

- Apple silicon (M1 o posterior) con macOS 15 o superior para el package publicado.
- Modelo en int8 de 44 MB: cabe holgadamente en la memoria unificada de cualquier Mac con Apple silicon; no es un modelo destinado a GPU discretas.
- Ejecución recomendada en Neural Engine mediante `computeUnits = .cpuAndNeuralEngine`; en GPU el paquete es más lento y consume más energía.
- La primera carga tarda unos segundos porque macOS compila el paquete para el Neural Engine.
- Despliegue mediante `coremltools`, `pillow` y `huggingface_hub`; el script `layout.py` del repositorio descarga el paquete, imprime regiones con score y caja, y dibuja las cajas.
- Rendimiento en el hardware de referencia: 49,0 ms por página y 249 mJ por página.
- Latencia y throughput en otros equipos: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Entrada | Licencia | Destino |
|---|---|---|---|---|---|
| docling-layout-heron-CoreML (este) | no disponible | 17 | 640 x 640 | Apache-2.0 | Apple silicon, Neural Engine |
| docling-project/docling-layout-heron (FP32 original) | no disponible | 17 | 640 x 640 | Apache-2.0 | CPU servidor (PyTorch) |
| Build Core ML FP16 | no disponible | 17 | 640 x 640 | Apache-2.0 | Apple silicon, GPU |

No se dispone de datos comparativos frente a otros detectores de maquetación (por ejemplo, modelos tipo LayoutLMv3 o YOLO específicos) en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos ni evaluación fuera de DocLayNet, por lo que la precisión en dominios distintos (formularios manuscritos, documentos no occidentales) es desconocida.
- El modelo devuelve clasificación y cajas: no extrae texto ni interpreta contenido, por lo que los errores de detección afectan directamente a etapas posteriores del pipeline.
- La entrada se redimensiona a 640 x 640 sin preservar el aspecto; documentos con maquetaciones muy apaisadas o muy verticales pueden sufrir distorsión.
- Requiere macOS 15 o superior y hardware Apple silicon; no es desplegable en Linux ni en GPUs discretas.
- En GPU con Core ML el paquete es más lento y consume más energía que en Neural Engine (774 mJ frente a 249 mJ); usar `.cpuAndNeuralEngine`.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia pública de uso en producción más allá de la evaluación reportada por el autor.
- Licencia Apache-2.0, heredada del modelo original, permisiva para uso comercial con atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/docling-layout-heron-CoreML
- Modelo base: https://huggingface.co/docling-project/docling-layout-heron/tree/8f39ad3c0b4c58e9c2d2c84a38465abf757272d8
- Repositorio con BENCHMARKS.md: https://huggingface.co/Xylolabs/docling-layout-heron-CoreML/blob/main/BENCHMARKS.md
- Repositorio con NOTICE: https://huggingface.co/Xylolabs/docling-layout-heron-CoreML/blob/main/NOTICE
- Script de ejemplo: https://huggingface.co/Xylolabs/docling-layout-heron-CoreML/blob/main/layout.py
- Organización Xylolabs (repo de assets): https://github.com/XylolabsInc/tensix-bfp-gptq
