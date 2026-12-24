# noahzhy/OmniSKU-SigLIP2-L-384

## Resumen

OmniSKU-SigLIP2-L-384 es un codificador de visión especializado en recuperación de productos de retail de grano fino, desarrollado por el usuario de Hugging Face noahzhy. Se obtiene mediante ajuste fino supervisado de la torre de visión de `google/siglip2-large-patch16-384` (`SiglipVisionModel`), descartando la torre de texto, y produce embeddings L2-normalizados de 1024 dimensiones para búsqueda de imágenes por similitud.

El modelo aborda un problema concreto del comercio minorista: distinguir variantes de SKU visualmente casi idénticas (por ejemplo, 250 ml frente a 1 L, botella individual frente a multipack, o botella frente a lata). Para ello introduce un preprocesamiento con letterbox que preserva la relación de aspecto rellenando con gris neutro (128, 128, 128) hasta 384x384, en lugar de estirar la imagen. El ajuste se realizó sobre el conjunto OmniSKU-120K con emparejamiento dual, minería de negativos duros y una combinación de pérdidas SupCon multi-positivo y Triplet.

Es relevante porque las alternativas zero-shot (SigLIP 2 y DINOv3 sin ajuste) obtienen un R@1 del 58-61 % en el split `test_unseen_clusters` con 56.516 SKUs, mientras que OmniSKU alcanza el 86,65 %, con una tasa de intercambio entre gemelos (TSR) del 5,20 % frente al 13,86 % del SigLIP 2 base. El modelo pesa 316,28 millones de parámetros y se distribuye en FP32 (~1,3 GB).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/16 (SiglipVisionModel, 24 capas, entrada 384x384, salida 1024-d con pooling por atención) |
| Parametros totales | 316.283.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, sin torre de texto) |
| Tipos de cuantizacion | FP32 en el repositorio; compatible con BF16/FP16 en GPU según la model card; no se detallan cuantizaciones enteras (GGUF, INT8) |
| Idiomas soportados | No disponible (etiqueta de idiomas vacía; tarea de visión sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32, ~1,26 GB), librería `transformers` |
| Pipeline | `image-feature-extraction` |
| Modelo base | `google/siglip2-large-patch16-384` |
| Preprocesamiento obligatorio | Letterbox LB-128 a 384x384 con gris (128, 128, 128); normalización mean/std = (0,5, 0,5, 0,5) |
| Dimensión del embedding | 1024 (L2-normalizado) |

## Arquitectura y entrenamiento

El modelo es una torre de visión aislada de SigLIP 2 Large: 24 bloques ViT-L/16 con parches de 16x16 sobre una entrada de 384x384, más `post_layernorm` y *attention pooling* como cabecera. Durante el ajuste se congelaron las capas 0-11 y se entrenaron las capas 12-23, la normalización final y la cabecera de pooling. La torre de texto se eliminó para obtener un artefacto de despliegue ligero de solo visión.

El entrenamiento se realizó durante 3 épocas en BF16 con un lote efectivo de 192 pares (384 imágenes por paso) sobre el split `train_full` de OmniSKU-120K, sin fuga train-test: 100.788 SKUs, 751.807 recortes reales de estantería y producción, y 51.051 anclas de catálogo sobre fondo blanco. Se usó emparejamiento cruzado para SKUs con ambas modalidades (Catálogo-Real), emparejamiento Real-Real para SKUs solo con imágenes reales, y una objetivo combinado de SupCon multi-positivo (temperatura 0,05) más Triplet con margen coseno hard de lote (margen 0,25, peso 0,5). En la época 1 los negativos se agruparon por clúster; en las épocas 2 y 3 se aplicó minería distribuida de vecinos duros con FAISS Top-50. El *letterbox* LB-128 con gris neutro es la pieza clave de preprocesamiento para conservar proporciones físicas de los envases.

## Capacidades

- Extracción de características de imagen: genera embeddings de 1024 dimensiones L2-normalizados aptos para búsqueda por similitud coseno o índice vectorial (FAISS y similares).
- Recuperación de productos de grano fino: distingue volúmenes, formatos de envase, escalas y variantes de sabor (pack twins).
- Alineación catálogo-real sin supervisión adicional: empareja recortes de estantería con anclas de catálogo sobre fondo blanco.
- Alineación real-real: permite construir vecinos entre imágenes de estantería para SKUs sin imagen de catálogo.
- Recuperación one-shot: en `test_1shot` alcanza 94,50 % de R@1 con un ejemplo por SKU.
- Robustez geométrica: mantiene la similitud ante estiramientos del ±20 % (variación máxima de similitud de 0,01338) y pérdida de 1,33 pp con inclinaciones del 12 %.
- Capacidad de generalización cross-dataset: zero-shot sobre el benchmark RP2K (0 imágenes de entrenamiento de RP2K).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un codificador de visión exclusivamente.

## Casos de uso

- Búsqueda visual en catálogo de retail: indexar los embeddings de las imágenes de catálogo en FAISS y consultar con fotos tomadas por operarios o clientes; con R@1 del 87 % en SKUs no vistos es adecuado para recuperar la referencia exacta en catálogos de decenas de miles de artículos.
- Revisión de planogramas en tienda: fotografiar la estantería, recortar productos y emparejar cada recorte contra el catálogo para detectar huecos, productos fuera de sitio o sustituciones, gracias a la alineación catálogo-real aprendida.
- Control de precios y etiquetado: usar la capacidad de distinguir variantes por volumen y formato para verificar que la etiqueta de precio de un estante corresponde al SKU correcto, un caso donde la TSR baja (5,20 %) reduce confusiones entre gemelos.
- Alta de productos sin imagen de catálogo: emplear la alineación real-real para asignar un producto fotografiado en estantería a un SKU existente o a un grupo de variantes antes de crear la ficha.
- Relevo de producto y control de multipacks: dectectar errores de surtido entre formato unitario, pack y caja comparando embeddings, dado que el letterbox preserva la relación de aspecto del envase.
- Extracción de catalogación para inventario automatizado: integrar el encoder en un pipeline de visión por lote (174,8 imágenes/s en L20 con lote 32) que procese vídeo o ráfagas de fotos y deduplica observaciones por SKU.
- Reconocimiento offline en dispositivo: con pesos FP32 de ~1,26 GB y 2,38 GB de pico de VRAM en lote 32, se puede desplegar en servidores modestos o en CPU en FP32 para auditorías puntuales de catálogo.

## Benchmarks y rendimiento

Recuperación sobre el catálogo completo de OmniSKU-120K (56.516 SKUs, sin solapamiento entre SKUs de entrenamiento y prueba):

| Split | Modelo | R@1 | R@5 | Volume R@1 | AR | Scale | MicroText | Flavor R@1 | TSR ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `test_unseen_clusters` (5.497 q) | Cat2Real-DINOv3-384 (Resize) | 67,66 % | 89,25 % | 64,10 % | 63,21 % | 66,67 % | 64,42 % | 72,78 % | 10,97 % |
| `test_unseen_clusters` | Cat2Real-DINOv3-384 (LB-W255) | 68,42 % | 90,01 % | 64,56 % | 63,84 % | 66,94 % | 64,04 % | 73,98 % | 11,21 % |
| `test_unseen_clusters` | Zero-Shot SigLIP 2-L-384 (LB-128) | 58,45 % | 84,94 % | 55,47 % | 54,20 % | 59,62 % | 54,68 % | 62,74 % | 13,86 % |
| `test_unseen_clusters` | **OmniSKU-SigLIP2-L-384** | **86,65 %** | **98,02 %** | **86,63 %** | **87,32 %** | **86,45 %** | **81,27 %** | **86,68 %** | **5,20 %** |
| `test_coldstart` (5.385 q) | Cat2Real-DINOv3-384 (LB-W255) | 72,26 % | 87,47 % | 63,36 % | 61,40 % | 67,70 % | 75,61 % | 74,13 % | 5,91 % |
| `test_coldstart` | Zero-Shot SigLIP 2-L-384 (LB-128) | 61,60 % | 81,36 % | 53,62 % | 52,44 % | 54,04 % | 69,51 % | 60,48 % | 7,17 % |
| `test_coldstart` | **OmniSKU-SigLIP2-L-384** | **87,99 %** | **96,71 %** | **86,46 %** | **86,32 %** | **84,78 %** | **95,12 %** | **89,83 %** | **2,34 %** |
| `test_1shot` (2.690 q) | Cat2Real-DINOv3-384 (Resize) | 86,88 % | 96,28 % | 76,96 % | 75,73 % | 78,26 % | 90,24 % | 85,54 % | 7,17 % |
| `test_1shot` | Zero-Shot SigLIP 2-L-384 (LB-128) | 82,38 % | 96,58 % | 69,61 % | 67,26 % | 76,40 % | 78,05 % | 78,04 % | 11,52 % |
| `test_1shot` | **OmniSKU-SigLIP2-L-384** | **94,50 %** | **99,03 %** | **91,05 %** | **90,72 %** | **91,30 %** | **95,12 %** | **95,00 %** | **2,12 %** |

Transferencia zero-shot al benchmark RP2K (43.929 consultas, 2.374 SKUs, cero imágenes y cero solapamiento de títulos con RP2K):

| Modelo | Overall R@1 | R@5 | mAP@50 | Vol R@1 | Flv R@1 | Unseen Twin Full R@1 (Vol) | Unseen Twin Split R@1 (Vol) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SigLIP 2-L-384 vanilla (LB-128) | 36,01 % | 53,98 % | 44,48 % | 30,47 % | 30,48 % | 31,03 % (30,30 %) | 37,06 % (36,97 %) |
| DINOv3-L/16-384 vanilla (CLS, LB-128) | 47,33 % | 70,43 % | 57,80 % | 43,29 % | 40,91 % | 42,32 % (42,34 %) | 50,95 % (53,13 %) |
| Cat2Real-DINOv3-384 (Resize) | 67,41 % | 86,15 % | 75,81 % | 61,21 % | 68,38 % | 65,07 % (61,05 %) | 70,36 % (66,87 %) |
| Cat2Real-DINOv3-384 (LB-W255) | 69,72 % | 87,76 % | 77,78 % | 63,60 % | 69,50 % | 66,84 % (63,33 %) | 72,36 % (69,40 %) |
| **OmniSKU-SigLIP2-L-384** | **70,18 %** | 87,27 % | **77,86 %** | **66,08 %** | 68,10 % | **66,84 %** (64,14 %) | **72,44 %** (70,74 %) |

Robustez geométrica y velocidad de inferencia (NVIDIA L20, BF16):

| Modelo | max abs(Δsim) con ±20 % de estiramiento (n=600 Vol) | Caída con inclinación del 12 % (pp) | Latencia BS=1 | Throughput BS=32 | VRAM pico (BS=32) |
|---|---:|---:|---:|---:|---:|
| Cat2Real-DINOv3-384 (Resize) | 0,00080 | -1,17 | 11,62 ms | 133,1 img/s | 2,28 GB |
| Cat2Real-DINOv3-384 (LB-W255) | 0,00305 | -0,67 | 11,62 ms | 133,1 img/s | 2,28 GB |
| **OmniSKU-SigLIP2-L-384** | 0,01338 (16,7x) | -1,33 | **10,59 ms** | **174,8 img/s (+31 %)** | 2,38 GB |

Test de McNemar sobre RP2K Overall frente a Cat2Real-DINOv3-384: +2,77 pp frente a Resize (p = 1,45e-40) y +0,46 pp frente a LB-W255 (p = 2,11e-02, IC 95 % [+0,05, +0,84]). No hay datos de benchmarks académicos generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,38 GB de pico con lote de 32 en BF16 (medido en NVIDIA L20); alrededor de 1,3 GB solo para los pesos en FP32.
- GPU recomendadas: NVIDIA L20 (medición publicada, 174,8 img/s con lote 32 y 10,59 ms por imagen con lote 1); cualquier GPU con al menos 4 GB de VRAM y soporte BF16/FP16 debería servir por encima de los 2,38 GB de pico.
- Consumer GPU: cabe en GPU de consumo con 4 GB o más de VRAM (orientativamente GTX 1650 4 GB, RTX 3050, RTX 4060, RTX 3060 6 GB y superiores); no se publican mediciones específicas en esas tarjetas.
- CPU: es viable en FP32 según la model card; latencia no disponible.
- Opciones de despliegue: librería `transformers` (clase `SiglipVisionModel`), exportación a `model.safetensors`, pipelines de extracción de características y endpoint compatible según las etiquetas del Hub. No se confirma soporte de GGUF, llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: 10,59 ms por imagen con lote 1 y 174,8 imágenes/s con lote 32 en L20 en BF16.
- Consideración de preprocesamiento: es obligatorio aplicar el letterbox LB-128 a 384x384 con gris (128, 128, 128) y normalizar con media y desviación 0,5; un `Resize((384, 384))` forzado degrada la discriminación de volumen y pack.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | R@1 (RP2K) | R@1 (`unseen_clusters`) | R@1 (`coldstart`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **OmniSKU-SigLIP2-L-384** | 316,28 M | Sin contexto de texto; entrada 384x384 | **70,18 %** | **86,65 %** | **87,99 %** | Apache 2.0 | Hugging Face + demo Space |
| Zero-Shot SigLIP 2-L-384 (LB-128) | Mismo backbone | Sin contexto de texto; entrada 384x384 | 36,01 % | 58,45 % | 61,60 % | Apache 2.0 (según heredado) | Hugging Face |
| Cat2Real-DINOv3-384 (Resize) | No disponible | Sin contexto de texto; entrada 384x384 | 67,41 % | 67,66 % | Split no reportado en la tabla (72,26 % para LB-W255) | No disponible en la información dada | No disponible en la información dada |
| Cat2Real-DINOv3-384 (LB-W255) | No disponible | Sin contexto de texto; entrada 384x384 | 69,72 % | 68,42 % | 72,26 % | No disponible en la información dada | No disponible en la información dada |
| DINOv3-L/16-384 vanilla (CLS) | No disponible | Sin contexto de texto; entrada 384x384 | 47,33 % | No disponible | No disponible | No disponible en la información dada | No disponible en la información dada |

Todas las comparativas son modelos de codificación de visión con salida de embedding; no hay modelos comparables de tarea generativa. La ventaja de OmniSKU es mayor en los splits de SKUs no vistos (+18,23 pp sobre Cat2Real-DINOv3 Resize en `test_unseen_clusters`) y menor en transferencia cross-dataset RP2K, donde las diferencias se reducen a +0,46 pp frente a LB-W255 con significación estadística marginal (p = 2,11e-02).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento se centra en recortes de retail de catálogo y estantería, por lo que su comportamiento fuera de esa distribución (documentos, escenas, objetos no comerciales) no está medido.
- Riesgo de alucinación: no aplica como generación, pero sí existe riesgo de falsos positivos en la recuperación: TSR del 5,20 % en `unseen_clusters`, 2,34 % en `coldstart` y 2,12 % en `one-shot`, es decir, una fracción no trivial de consultas devuelve como Top-1 el gemelo equivocado.
- Sensibilidad geométrica: la similitud varía hasta 0,01338 con estiramientos del ±20 %, 16,7 veces más que la variante Resize de Cat2Real-DINOv3 (0,00080) y 1,33 pp de caída con inclinaciones del 12 %. Conviene controlar la geometría de captura en producción.
- Dependencia estricta del preprocesamiento: usar un `Resize` cuadrado en lugar del letterbox LB-128 degrada la discriminación de volumen y pack; el pipeline debe replicar exactamente el padding con gris (128, 128, 128) y la normalización 0,5.
- Limitación de modalidad: el modelo es solo visión; no procesa texto ni consultas mixtas. Cualquier búsqueda por texto requiere un codificador independiente.
- Idiomas: no se especifican idiomas soportados; no siendo un modelo lingüístico, la relevancia de la etiqueta es nula.
- Licencia: Apache 2.0, sin restricciones de uso comercial conocidas, pero el modelo base `google/siglip2-large-patch16-384` también debe verificarse en sus términos, que no se detallan aquí.
- Madurez del artefacto: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día, sin revisión externa ni versión de librería fijada; conviene validarlo antes de llevarlo a producción.
- Cuantizaciones: solo se distribuye FP32; no hay pesos GGUF, INT8 ni INT4 publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noahzhy/OmniSKU-SigLIP2-L-384
- Demo Space: https://huggingface.co/spaces/noahzhy/OmniSKU-SigLIP2-L-384-Demo
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
- Referencia arXiv incluida en las etiquetas: arxiv:2006.12634 (https://arxiv.org/abs/2006.12634)
- Paper, repositorio y blog del modelo: no disponibles en la información proporcionada
