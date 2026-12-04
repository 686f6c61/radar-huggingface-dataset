# octamap/line-detection

## Resumen

ScaleLSD es un detector de segmentos de linea basado en aprendizaje profundo, publicado en CVPR 2025 por Ke, Tan, Zheng, Shen, Wu y Xue. El modelo original vive en el repositorio `cherubicxn/scalelsd` y este repositorio (`octamap/line-detection`) ofrece una conversion de sus pesos para la crate de Rust `line-detection`, con dos formatos: MLX (GPU de Apple Silicon) y ONNX Runtime (CPU en el resto de plataformas). La red no se modifica; solo cambia su empaquetado.

El modelo resuelve la deteccion de segmentos de linea y uniones (wireframe) en imagenes, una tarea clasica de vision por computador con aplicaciones en reconstruccion 3D, vectorizacion de planos, document analysis y robotica. Se distribuye en dos variantes (v1 y v2), siendo la v2 la recomendada por los autores por incorporar LayerScale y entrenamiento con AdamW. La arquitectura subyacente es una ViT-base con stem ResNet, segun se deduce del nombre de los checkpoints (`scalelsd-vitbase-*`).

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo fundacional generativo, sino un extractor de caracteristicas de imagen especializado. Su interes practico esta en que ofrece pesos listos para inferencia en formatos ligeros (ONNX, MLX) con un contrato de entrada/salida fijo, lo que facilita su integracion en pipelines de vision sin depender de PyTorch en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-base con stem ResNet (ScaleLSD), segun nombre de checkpoints; detalles internos no disponibles |
| Parametros totales | no disponible (pesos ONNX ~487 MB, MLX ~492 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 512x512) |
| Tipos de cuantizacion | no disponible; pesos en precision de entrenamiento (safetensors y ONNX) |
| Idiomas soportados | no aplica (vision; sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); codigo original MIT |
| Formato de pesos | safetensors (MLX) y ONNX (opset 18) |
| Entrada | imagen gris 1x1x512x512 en rango 0..1 |
| Salida | mapa 1x9x256x256 (3 canales de direccion de linea, distancia, residual, 2 de clase de union, 2 de offset de union) |
| Variantes | v1 y v2 (v2 recomendada por los autores) |
| Tamano del repo | 2.0 GB |

## Arquitectura y entrenamiento

La red es la ScaleLSD original, descrita en el paper *ScaleLSD: Scalable Deep Line Segment Detection Streamlined* (CVPR 2025). Por el nombre de los checkpoints (`scalelsd-vitbase-v1-train-sa1b.pt` y `scalelsd-vitbase-v2-train-sa1b.pt`) se trata de una ViT-base con un stem ResNet, entrenada sobre el dataset SA1B (Segment Anything 1B). La v2 introduce LayerScale y optimizacion con AdamW respecto a la v1. No se dispone de mas detalle sobre composicion del dataset, numero de tokens de entrenamiento ni si hubo etapas de refinamiento adicionales.

La conversion realizada en este repositorio aplica varias transformaciones para dejar la red lista para inferencia: estandarizacion de pesos del stem ResNet, plegado de batch norm en las convoluciones, redimensionado de los embeddings posicionales a la rejilla de 32x32 tokens, eliminacion del clasificador ImageNet y reordenacion de convoluciones al layout de MLX `(out, kh, kw, in)`. La fidelidad de la conversion esta verificada: una reimplementacion construida solo con los pesos convertidos reproduce los logits originales con una diferencia maxima de 4e-4 (hasta 29), y la exportacion ONNX con 1e-3. El decodificado de los 9 mapas en segmentos y uniones queda a cargo del consumidor, replicando el `forward_test` del codigo original.

## Capacidades

- Deteccion de segmentos de linea en imagenes en escala de grises de 512x512.
- Deteccion de uniones (junctions) entre segmentos, con clase y offset.
- Produccion de mapas intermedios: direccion de linea (3 canales), distancia, residual, clase de union (2 canales) y offset de union (2 canales).
- Extraccion de caracteristicas de imagen para pipelines de vision (pipeline_tag: image-feature-extraction).
- Inferencia en GPU de Apple Silicon via MLX y en CPU via ONNX Runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Vectorizacion de planos y dibujos tecnicos: el modelo detecta segmentos y uniones en imagenes de planos escaneados, permitiendo reconstruir geometria vectorial a partir de raster. Adecuado por su salida estructurada de lineas y junctions.
- Reconstruccion 3D y SLAM: los segmentos detectados sirven como primitivas geometricas para estimacion de estructura en escenas urbanas o de interior, donde las aristas rectas son abundantes.
- Document analysis: deteccion de lineas de tabla, subrayados y bordes en documentos digitalizados, alimentando etapas posteriores de OCR y layout analysis.
- Robotica y navegacion: extraccion de lineas de carretera, bordes de pasillo o marcas de suelo en tiempo de ejecucion sobre CPU via ONNX Runtime, sin necesidad de GPU.
- Inspeccion industrial: deteccion de bordes y aristas en imagenes de piezas para control de calidad o alineacion, aprovechando la salida de mapas de distancia y residual.
- Preprocesado para modelos generativos o de edicion: extraccion de wireframe como condicionamiento estructural en pipelines de imagen-a-imagen o ControlNet-like.
- Aplicaciones en Apple Silicon: integracion en apps macOS/iOS mediante MLX, con pesos ya plegados y listos para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan ~487 MB (ONNX) y ~492 MB (MLX), por lo que la huella en memoria es moderada y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU Apple Silicon para la ruta MLX; para ONNX Runtime, CPU es suficiente y GPU opcional (CUDA, DirectML) segun proveedor.
- Cabe en GPU de consumo: si, con amplio margen (pesos por debajo de 0,5 GB); tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), MLX (Apple Silicon), y la crate de Rust `line-detection`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScaleLSD (esta conversion) | ViT-base (no disponible exacto) | 512x512 gris | Deteccion de segmentos y uniones | Apache-2.0 (pesos), MIT (codigo) | Hugging Face, ONNX y MLX |
| LSD (Line Segment Detector clasico) | no aplica (algoritmo) | imagen completa | Deteccion de segmentos | GPL (segun implementacion) | OpenCV y otras |
| DeepLSD | no disponible | imagen completa | Deteccion de segmentos | no disponible | Repositorio academico |
| LETR | no disponible | imagen completa | Deteccion de segmentos (transformer) | no disponible | Repositorio academico |

La comparativa con detectores clasicos y academicos es orientativa: no se dispone de datos de rendimiento en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrada fija de 512x512 en escala de grises: no admite imagenes en color ni resoluciones arbitrarias sin preprocesado externo (redimensionado y conversion a gris).
- El modelo no decodifica segmentos por si mismo: entrega 9 mapas de logits y el consumidor debe implementar el decodificado (como hace la crate `line-detection` o el `forward_test` original).
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo ni tool calling.
- Riesgo de falsos positivos y negativos en escenas con texturas complejas o lineas curvas; la deteccion esta sesgada hacia segmentos rectos.
- Sesgos de dominio: entrenado sobre SA1B; el rendimiento puede degradarse en dominios muy alejados (imagenes medicas, satelitales de alta resolucion, etc.).
- Licencia Apache-2.0 permite uso comercial de los pesos; el codigo original es MIT. Verificar la procedencia de los datos de entrenamiento (SA1B) para cumplimiento en produccion.
- La conversion es responsabilidad de `octamap`, no de los autores originales; aunque la fidelidad esta verificada numericamente, conviene validar en el caso de uso concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/octamap/line-detection
- Modelo original: https://huggingface.co/cherubicxn/scalelsd
- Codigo original: https://github.com/ant-research/scalelsd
- Paper: Ke, Tan, Zheng, Shen, Wu, Xue, *ScaleLSD: Scalable Deep Line Segment Detection Streamlined*, CVPR 2025 (enlace directo no disponible en la informacion proporcionada).
