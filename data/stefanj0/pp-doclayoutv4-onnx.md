# stefanj0/PP-DocLayoutV4-ONNX

## Resumen

PP-DocLayoutV4-ONNX es la exportación a formato ONNX (FP32) de PP-DocLayoutV4, el modelo de análisis de maquetación documental que forma parte de PaddleOCR-VL-1.8, desarrollado originalmente por el equipo de PaddlePaddle. Este repositorio concreto lo publica el usuario stefanj0 y su función es detectar la estructura de una página (25 clases de elementos como párrafos, tablas, figuras, títulos o fórmulas) mediante cajas cuadriláteras, además de predecir el orden de lectura y estimar la geometría de la página (inclinación, cizalladura y efecto keystone).

El modelo resuelve el problema de convertir el contenido visual de un documento en una estructura semántica ordenada, paso previo imprescindible para pipelines de OCR, extracción de información y digitalización de documentos. La exportación a ONNX permite ejecutarlo con onnxruntime tanto en Python como en .NET, sin depender del stack de PaddlePaddle, y con un rendimiento en CPU aproximadamente 0,74 veces el tiempo de PP-DocLayoutV3 en las mismas páginas.

Es relevante ahora porque ofrece una alternativa ligera (136 MB) y de licencia permisiva (Apache-2.0) para integrar análisis de maquetación en producción, con una validación explícita frente al modelo PyTorch original (etiquetas y orden de lectura idénticos en 40 páginas académicas, IoU mínimo de caja de 0,99993). La arquitectura subyacente es un detector tipo transformer (DETR-like con consultas) que opera sobre imágenes de 800×800 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector transformer tipo DETR con consultas y cabezas de orden de lectura (D²RO), exportado a ONNX (opset 17, formas estáticas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 800×800 píxeles) |
| Tipos de cuantizacion | FP32 únicamente (el autor desaconseja FP16 en GPU por reordenación de TopK) |
| Idiomas soportados | no disponible (depende del OCR posterior; el modelo detecta estructura, no texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 136 MB, sha256 `16474a93e29625c039920b2b07dee8ec5c1690fbde42b491582a45c664e2705b`) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos basado en transformer con consultas (esquema DETR), que produce hasta 300 detecciones por página. Cada detección incluye logits por clase (25 clases, aplicar sigmoid), una caja cuadrilátera codificada como centro más cuatro desplazamientos de esquina normalizados, y dos matrices de orden: `relative_order_logits` (antisimétrica, indica qué elemento se lee antes) y `successor_order_logits` (indica qué elemento sigue directamente a otro). Además emite `warp_params`, cinco valores que estiman el roll, la confianza del cuadrante de roll, la cizalladura y los factores kx/ky de la página.

La entrada es un tensor `pixel_values` float32 de forma `[1, 3, 800, 800]`, RGB en rango [0, 1] sin normalización mean/std, y requiere redimensionar la página a 800×800 sin preservar la relación de aspecto (el letterboxing queda fuera de distribución). La decodificación del orden de lectura no está incluida en el grafo ONNX: debe ejecutarse `PPDocLayoutV4ImageProcessor._decode_reading_order` (transformers ≥ 5.25) o un port fiel sobre las dos matrices de orden restringidas a las consultas conservadas. La exportación se realizó desde `PaddlePaddle/PP-DocLayoutV4_safetensors` (revisión `129c3f7a…`) con transformers 5.25.1, torch 2.15.0 y `torch.onnx.export` (exportador TorchScript, opset 17, formas estáticas). No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

## Capacidades

- Detección de maquetación documental en 25 clases: abstract, algorithm, aside_text, chart, content, display_formula, doc_title, figure_title, footer, footer_image, footnote, formula_number, header, header_image, image, inline_formula, number, paragraph_title, reference, reference_content, seal, table, text, vertical_text y vision_footnote.
- Localización con cajas cuadriláteras (no solo rectangulares), útil para texto inclinado o perspectivas.
- Predicción del orden de lectura mediante dos cabezas de orden (relativo y sucesor), que permiten reconstruir la secuencia de lectura de la página.
- Estimación de geometría de página: roll (grados), confianza del cuadrante de roll, cizalladura (grados) y factores kx/ky.
- Ejecución en onnxruntime 1.32 tanto en Python como en .NET, con puntuaciones idénticas entre ambos.
- No incluye reconocimiento de texto (OCR) ni generación de lenguaje; es exclusivamente un modelo de análisis de estructura visual.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Digitalización de documentos académicos y científicos: el modelo detecta secciones como abstract, referencias, fórmulas y figuras, y predice el orden de lectura, lo que permite reconstruir el flujo textual antes de pasarlo a un OCR. Su validación sobre 40 páginas académicas reales lo hace adecuado para este dominio.
- Preprocesado de pipelines OCR: al segmentar la página en bloques con etiqueta y orden, se puede dirigir cada región a un motor de OCR especializado (texto, fórmulas, tablas) y evitar mezclar contenido.
- Extracción de información estructurada de facturas, informes y formularios: la detección de tablas, números y campos con etiquetas permite aislar regiones de interés para su posterior parseo.
- Análisis de maquetación en aplicaciones .NET de escritorio o servidor: la exportación ONNX funciona con onnxruntime en .NET, lo que facilita integrar el modelo en entornos Microsoft sin dependencias de Python.
- Corrección de geometría de escaneos: los parámetros de roll, cizalladura y keystone permiten enderezar páginas inclinadas o con perspectiva antes de continuar el procesado.
- Indexación y búsqueda documental: el orden de lectura y las etiquetas de bloque permiten construir índices semánticos y resúmenes por sección en repositorios de documentos.
- Moderación y control de calidad de digitalizaciones: detectar sellos, encabezados o notas al pie permite clasificar y filtrar páginas según su contenido estructural.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Etiquetas vs PyTorch (40 páginas, 1 097 detecciones) | Idénticas en todas las páginas |
| Orden de lectura vs PyTorch | Idéntico en todas las páginas |
| IoU mínimo de caja vs PyTorch | 0,99993 |
| Tiempo CPU vs PP-DocLayoutV3 ONNX | ≈ 0,74× (paired, 4 hilos intra-op) |
| Consistencia Python/.NET | Puntuaciones idénticas |

No se han publicado resultados de benchmarks estándar (mAP, F1 por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el archivo ONNX pesa 136 MB en FP32 y la entrada es de 800×800, por lo que la huella es moderada. Una GPU consumer con 4-6 GB debería ser suficiente en la práctica, aunque no se confirma en la información.
- GPU recomendadas: no se especifican; el autor advierte que en GPU se use el archivo FP32 y no una conversión FP16, porque la selección de consultas es un TopK sobre puntuaciones casi empatadas que el redondeo FP16 reordena.
- CPU: validado en onnxruntime 1.32 con 4 hilos intra-op, con un tiempo ≈ 0,74× el de PP-DocLayoutV3 ONNX.
- Cabe en GPU consumer: previsiblemente sí por tamaño, aunque no se confirma.
- Opciones de despliegue: onnxruntime (Python y .NET) es el entorno validado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput: no se publican cifras absolutas, solo la comparación relativa con PP-DocLayoutV3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Orden de lectura | Licencia | Formato |
|---|---|---|---|---|---|
| PP-DocLayoutV4-ONNX (este) | no disponible | 800×800 fijo | Sí (D²RO) | Apache-2.0 | ONNX FP32 |
| PP-DocLayoutV3 (ONNX) | no disponible | no disponible | no disponible | Apache-2.0 (presumible) | ONNX |
| PP-DocLayoutV4 (PyTorch) | no disponible | 800×800 | Sí | Apache-2.0 | safetensors |

La información disponible solo permite comparar con PP-DocLayoutV3 (referencia de rendimiento CPU) y con el checkpoint PyTorch original. No se dispone de datos de otros modelos de análisis de maquetación en la información proporcionada.

## Limitaciones y advertencias

- La decodificación del orden de lectura no está en el grafo ONNX: es necesario ejecutar código Python adicional (transformers ≥ 5.25) o un port fiel; un consumidor que solo cargue el ONNX no obtendrá el orden de lectura.
- El letterboxing está fuera de distribución y fragmenta listas de referencias en bloques por entrada; es obligatorio redimensionar a 800×800 sin preservar aspecto.
- No usar conversiones FP16 en GPU: el redondeo reordena el TopK de selección de consultas y altera las detecciones.
- El modelo detecta estructura, no texto: no sustituye a un OCR y no ofrece capacidades lingüísticas ni multilingües por sí mismo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de detecciones espurias o etiquetas incorrectas en páginas muy alejadas del dominio de entrenamiento (no se documenta la composición del dataset).
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del checkpoint original; se recomienda citar el informe técnico arXiv:2612.04209.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: es una exportación de terceros, no oficial de PaddlePaddle, aunque validada numéricamente frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/stefanj0/PP-DocLayoutV4-ONNX
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_safetensors
- Repositorio del proyecto: https://github.com/sjvrensburg/RailReaderCore
- Herramientas de reproducción y mediciones: https://github.com/sjvrensburg/RailReaderCore/tree/main/tools/v4-probe
- Informe técnico citado: arXiv:2612.04209
