# ridloabelian/Mistral-Multimodal-Embed-1B-ONNX

## Resumen

Mistral-Multimodal-Embed-1B-ONNX es una exportación a ONNX Runtime del modelo de embeddings multimodal Clipstral de Mistral AI (1.240 millones de parámetros, licencia Apache-2.0), realizada por el usuario ridloabelian. El paquete incluye dos torres independientes (texto y visión) cuantizadas con una estrategia Selective-INT8 que mantiene en FP32 las capas sensibles a la cuantización, reduciendo el peso combinado a 1,92 GB para ejecución en CPU y dispositivos edge.

El valor principal de esta ficha es técnico: el autor documenta que la exportación estándar a ONNX falla por el uso de RoPE con números complejos (`torch.polar`) y `F.rms_norm`, y que una cuantización INT8 dinámica ingenua degrada la torre de texto hasta una paridad coseno de 0,5713 frente al modelo original en FP32. La exportación resuelve ambos problemas con rotaciones reales `(cos, sin)` equivalentes y una cuantización selectiva que conserva una paridad coseno de 0,9897 en texto y 0,9977 en visión.

Es relevante para desarrolladores que necesiten generar embeddings multimodales en entornos sin GPU: el paquete funciona con `onnxruntime` y el proveedor de CPU, con latencias medidas de 59,70 ms (texto) y 217,90 ms (visión) en un Apple M4 Pro con 8 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder dual multimodal (torre de texto tipo Mistral con RoPE y torre de visión tipo CLIP) |
| Parametros totales | 1.240 millones (modelo base Clipstral) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Selective-INT8 (MatMul/Gemm en INT8, capas sensibles en FP32); el modelo base admite cuantización adicional |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opsets compatibles con ONNX Runtime; `onnx/text_model_int8.onnx` y `onnx/vision_model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo base `mistralai/Mistral-Multimodal-Embed-1B` (Clipstral) es un encoder dual que produce embeddings L2-normalizados de dimensión 1024 tanto para texto como para imagen. La torre de texto emplea una arquitectura tipo Mistral con atención y RoPE; la torre de visión sigue un diseño tipo CLIP con proyección a 1024 dimensiones. La model card de esta exportación no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO.

La contribución técnica de esta exportación es doble. Primero, reemplaza el RoPE con números complejos (`torch.polar` y `view_as_complex`) por rotaciones reales intercaladas `(cos, sin)` algebraicamente equivalentes, y sustituye `F.rms_norm` por una implementación explícita en FP32, lo que permite exportar a ONNX con una paridad coseno de 1,000000 y una diferencia absoluta máxima inferior a 1e-6 frente a PyTorch FP32. Segundo, aplica una cuantización Selective-INT8 que mantiene en FP32 el `down_proj` de SwiGLU, las `MatMul` de atención dinámica, las proyecciones de salida y las capas de frontera, cuantizando el resto de `MatMul`/`Gemm` y los `Gather` de embeddings del texto. Con ello se evita el colapso de la cuantización dinámica ingenua (0,5713 de paridad coseno en texto) y se reduce el tamaño más de un 58 %.

## Capacidades

- Generación de embeddings de texto L2-normalizados de 1024 dimensiones mediante la torre de texto.
- Generación de embeddings de imagen L2-normalizados de 1024 dimensiones mediante la torre de visión.
- Búsqueda multimodal texto-imagen e imagen-texto en un espacio vectorial compartido.
- Extracción de características (`feature-extraction`) como tarea principal del pipeline.
- Ejecución en CPU mediante ONNX Runtime con el proveedor `CPUExecutionProvider`.
- Compatibilidad con tokenizadores de Transformers (`AutoTokenizer`) para el preprocesado de texto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.

## Casos de uso

- Búsqueda semántica de texto en corpus documentales: la torre de texto genera embeddings de 1024 dimensiones en 59,70 ms por consulta en CPU, lo que permite indexar y recuperar documentos en servidores sin GPU.
- Búsqueda de imágenes por descripción textual: las dos torres comparten espacio vectorial, de modo que una consulta en texto puede recuperar imágenes indexadas previamente con la torre de visión.
- Clasificación y agrupación de imágenes en dispositivos edge: la torre de visión cuantizada ocupa 685,6 MB y se ejecuta en 217,90 ms en CPU, adecuada para pipelines de etiquetado o clustering offline.
- Sistemas de recomendación basados en contenido: los embeddings multimodales permiten calcular similitud entre productos descritos en texto e imágenes asociadas sin infraestructura de GPU.
- Moderación y deduplicación de contenido: la comparación de embeddings de texto e imagen permite detectar duplicados o contenido similar en grandes volúmenes con coste de cómputo bajo.
- Recuperación aumentada (RAG) en entornos con restricciones de hardware: el paquete ONNX se integra en aplicaciones de escritorio o servidores pequeños donde no es viable cargar el modelo original de 3 GB en FP32.
- Prototipado de aplicaciones multimodales en portátiles: el uso de `onnxruntime` con proveedor de CPU elimina la necesidad de CUDA y permite iterar localmente.

## Benchmarks y rendimiento

Datos de paridad y latencia publicados por el autor en la model card (Apple M4 Pro, 8 hilos, `onnxruntime 1.32.0`):

| Torre y variante | Coseno medio vs PT FP32 | Coseno mínimo | Diferencia absoluta máxima | Latencia CPU | Tamaño |
|---|---|---|---|---|---|
| Texto (PyTorch FP32) | 1,000000 | 1,000000 | 0,000000 | 109,11 ms | ~3.050 MB |
| Texto (INT8 ingenua, colapsada) | 0,571313 | 0,397932 | 0,359340 | 60,41 ms | 1.420,9 MB |
| Texto (Selective-INT8) | 0,989720 | 0,986897 | 0,018270 | 59,70 ms (1,83x) | 1.231,6 MB |
| Visión (PyTorch FP32) | 1,000000 | 1,000000 | 0,000000 | 277,88 ms | 1.559,5 MB |
| Visión (INT8 ingenua, degradada) | 0,913757 | 0,912677 | 0,091506 | 205,09 ms | 394,7 MB |
| Visión (Selective-INT8) | 0,997697 | 0,997475 | 0,007320 | 217,90 ms (1,28x) | 685,6 MB |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, ImageNet, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; el paquete combinado ocupa 1,92 GB en disco (1.231,6 MB texto + 685,6 MB visión).
- GPU recomendadas: no se documentan requisitos de GPU; el paquete está orientado a CPU y dispositivos edge con `CPUExecutionProvider`.
- Cabe en GPU consumer: no disponible (no se especifica compatibilidad con CUDA/TensorRT en la información proporcionada).
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con los ficheros `onnx/text_model_int8.onnx` y `onnx/vision_model_int8.onnx` descargados mediante `huggingface_hub`.
- Latencia y throughput estimados: 59,70 ms por inferencia de texto y 217,90 ms por inferencia de visión en Apple M4 Pro con 8 hilos; no se publican cifras de throughput por lotes ni en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-ONNX (esta ficha) | 1.240 M | No disponible | Texto + imagen | Apache-2.0 | ONNX Selective-INT8 |
| mistralai/Mistral-Multimodal-Embed-1B (base) | 1.240 M | No disponible | Texto + imagen | Apache-2.0 | PyTorch (safetensors) |
| Otros modelos de embeddings multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada en la información disponible es frente al modelo base en PyTorch FP32, con los datos de paridad y latencia de la tabla de benchmarks.

## Limitaciones y advertencias

- La cuantización Selective-INT8 introduce una pequeña pérdida de fidelidad: coseno medio de 0,9897 en texto y 0,9977 en visión, con mínimos de 0,9869 y 0,9975 respectivamente.
- La cuantización dinámica ingenua (sin la selección de capas en FP32) colapsa la torre de texto a 0,5713 de paridad coseno; no debe sustituirse por una cuantización estándar sin validar.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base de Mistral AI y de los pesos derivados.
- El código de ejemplo de la model card solo cubre la torre de texto; no se proporciona ejemplo de preprocesado de imagen para la torre de visión.
- La paridad medida se limita a un entorno concreto (Apple M4 Pro, 8 hilos, `onnxruntime 1.32.0`); el rendimiento en otras plataformas no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/Mistral-Multimodal-Embed-1B-ONNX
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
