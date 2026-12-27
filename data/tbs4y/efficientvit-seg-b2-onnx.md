# Tbs4y/EfficientViT-Seg-B2-ONNX

## Resumen

EfficientViT-Seg B2 (ADE20K) as ONNX es una exportación a formato ONNX del modelo de segmentación semántica EfficientViT-Seg en su variante B2, desarrollado originalmente por Han Cai y colaboradores y publicado por el usuario Tbs4y en Hugging Face. El modelo resuelve el problema de segmentación semántica de imágenes densa sobre las 150 clases del conjunto de datos ADE20K, ofreciendo una arquitectura eficiente de visión (EfficientViT) pensada para equilibrar latencia y precisión en entornos de producción.

La relevancia de esta ficha reside en que distribuye los pesos en un formato empaquetado propio (`*.lpq.zst`) con cuantización a 8 bits (una escala por bloque de 64) y compresión Zstandard, lo que reduce el tamaño en disco y facilita el despliegue en inferencia con runtimes ONNX. El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, y su tamaño declarado es de 0.0 GB (artefacto empaquetado o vacío en el momento de la consulta).

La licencia es Apache-2.0, heredada del modelo base, y el pipeline declarado es `image-segmentation`. No se dispone de datos sobre parámetros totales, contexto (no aplica a un modelo de visión) ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente), variante B2; no se detalla si es híbrida con operaciones lineales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada es imagen RGB con H y W en múltiplos de 32) |
| Tipos de cuantizacion | int8 con una escala por bloque de 64 (empaquetado `*.lpq.zst`); también pesos fp32 tras desempaquetar a ONNX |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX empaquetado en `*.lpq.zst` (int8 + Zstandard); salida ONNX estándar tras desempaquetar |

## Arquitectura y entrenamiento

EfficientViT-Seg es una arquitectura de segmentación semántica basada en el backbone EfficientViT, diseñada para reducir coste computacional en comparación con transformers de visión convencionales. En esta ficha solo se dispone de la variante B2 con pesos entrenados en ADE20K (150 clases). La salida del modelo es un mapa de puntuaciones de las 150 clases a la octava parte de la resolución de entrada, con una entrada de imagen RGB normalizada con media y desviación de ImageNet y dimensiones en múltiplos de 32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de ADE20K, ni sobre posibles fases de RLHF/DPO. Tampoco se detalla si el modelo base utilisó técnicas como atención lineal o decodificación especulativa. Esta exportación concreta no añade entrenamiento: es una conversión del modelo base `han-cai/efficientvit-seg` realizada con el script `conversion/seg_to_onnx.py` y empaquetada mediante `conversion/pack-int8.py`.

## Capacidades

- Segmentación semántica densa de imágenes en 150 clases correspondientes a ADE20K.
- Entrada de imagen RGB con normalización ImageNet (media y desviación estándar) y dimensiones libres en múltiplos de 32.
- Salida de puntuaciones por clase a resolución 1/8 de la entrada.
- Inferencia mediante runtime ONNX (formato estándar tras desempaquetar).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingües; es un modelo exclusivamente de visión.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Segmentación semántica de escenas urbanas y paisajes: el modelo B2 de EfficientViT-Seg entrega mapas de 150 clases a 1/8 de resolución, adecuado para aplicaciones de conducción autónoma o análisis de entornos exteriores donde se requiere baja latencia.
- Análisis de imágenes médicas o de laboratorio con preetiquetado automático: las puntuaciones por clase permiten filtrar regiones de interés y alimentar pipelines posteriores de revisión humana.
- Segmentación de productos en catálogos de comercio electrónico: la salida densa por clase ayuda a separar fondo, persona, mobiliario y objetos en fotografías de producto.
- Etiquetado masivo de datasets de visión: el modelo exportado a ONNX puede ejecutarse por lotes en servidores con runtime ONNX para preetiquetar millones de imágenes y reducir el coste de anotación manual.
- Despliegue en dispositivos con recursos limitados: la cuantización int8 con bloques de 64 y la compresión Zstandard reducen el tamaño y permiten cargar el modelo en memoria en el borde cuando exista runtime ONNX compatible.
- Integración en pipeline de renderizado y edición de imagen: la segmentación semántica permite aplicar máscaras selectivas por clase (cielo, edificio, vegetación) de forma automática en aplicaciones de edición o composición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la resolución de entrada y del número de parámetros de EfficientViT-Seg B2, que no se documenta.
- GPUs recomendadas: no disponible. Al ser un modelo de visión eficiente y ONNX, es compatible con GPUs NVIDIA mediante CUDA/TensorRT y con CPUs x86/ARM, pero no se aportan recomendaciones concretas.
- Aptitud para GPU de consumo: probablemente ejecutable en GPUs de consumo (RTX 3060, RTX 4070, RTX 4090) y en CPU, pero no se aportan mediciones.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, TensorRT, OpenVINO, ejecución en CPU), con el requisito de desempaquetar primero los archivos `*.lpq.zst` a un ONNX estándar fp32 mediante `conversion/pack-int8.py --unpack`.
- Latencia y rendimiento estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tbs4y/EfficientViT-Seg-B2-ONNX | EfficientViT B2 (ONNX, int8 empaquetado) | no disponible | 150 (ADE20K) | imagen RGB, H/W múltiplo de 32 | Apache-2.0 | Hugging Face (repo de terceros) |
| han-cai/efficientvit-seg (modelo base) | EfficientViT B2 | no disponible | 150 (ADE20K) | imagen RGB | Apache-2.0 | Hugging Face |
| Segment Anything (SAM) | Vision transformer (encoder ViT + decoder) | variable según variante | segmentación por prompts (no 150 clases fijas) | imagen RGB | Apache-2.0 (según variante) | Hugging Face / repos oficiales |
| DeepLabV3+ | CNN con backbone ResNet/MobileNet | ~2-60 M (según backbone) | según dataset (ADE20K/VOC) | imagen RGB | diversa | PyTorch Hub / TorchVision |

No se dispone de datos de benchmarks para comparar precisiones objetivamente; la comparativa se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado benchmarks ni métricas de precisión (mIoU) en la información disponible, por lo que no es posible verificar la calidad real de la segmentación frente a otras variantes.
- El repositorio no incluye script de entrenamiento ni documentación de datos de entrenamiento, por lo que se desconoce la composición exacta más allá de ADE20K.
- El formato de pesos `*.lpq.zst` es propietario del repositorio y requiere un script de desempaquetado (`conversion/pack-int8.py --unpack`) antes de usar el ONNX en runtimes estándar; sin este paso el archivo no es un ONNX convencional.
- Riesgo de alucinación en el sentido de clasificación errónea de píxeles en clases no vistas durante el entrenamiento (limitación inherente a la segmentación semántica cerrada en 150 clases).
- Sesgos conocidos: no se documentan, pero cualquier modelo entrenado en ADE20K hereda sesgos de dicho conjunto (predominio de escenas interiores/exteriores comunes y clases del dataset).
- Restricciones de licencia: Apache-2.0 permite uso comercial siempre que se mantenga el aviso de licencia y las atribuciones; no se documentan restricciones adicionales.
- El estado del repositorio (0 descargas, 0 me gusta y tamaño declarado de 0.0 GB) sugiere posible ausencia de artefactos publicados o muy reciente publicación; conviene verificar la integridad de los archivos antes de integrarlo en producción.
- No hay soporte documentado de idiomas ni de texto; no debe usarse en tareas fuera de visión.

## Enlaces

- Hugging Face: https://huggingface.co/Tbs4y/EfficientViT-Seg-B2-ONNX
- Modelo base: https://huggingface.co/han-cai/efficientvit-seg
- Script de conversión y empaquetado (ruta declarada en la model card): `conversion/seg_to_onnx.py` y `conversion/pack-int8.py`
- No se han encontrado papers, blogs, repositorios de código adicionales ni demos en la información disponible.
