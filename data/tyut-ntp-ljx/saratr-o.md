# TYUT-NTP-ljx/SARATR-O

## Resumen

SARATR-O es un repositorio de checkpoints de investigación publicado por el grupo TYUT-NTP-ljx (aparentemente vinculado a la Universidad de Taiyuan) orientado al reconocimiento automático de objetivos (ATR, *Automatic Target Recognition*) en imágenes de radar de apertura sintética (SAR). No se trata de un modelo de lenguaje generativo, sino de una colección de pesos entrenados de diversas arquitecturas de visión por computador (ResNet, ConvNeXt, EfficientNet, ViT/DINOv3, entre otras) evaluadas sobre varios conjuntos de datos SAR de referencia.

El repositorio acompaña a un artículo académico y publica 96 checkpoints (8,34 GB) correspondientes a 16 métodos sobre dos datasets completos: ATRNet-STAR/SOC-40 y SAR-AIRcraft-1.0, con tres semillas de entrenamiento por combinación (128, 129, 130) y selección de la mejor época de validación. El resto de datasets previstos (FUSAR-Ship, HRSAR-Vehicle, OpenSARShip, SAR-ACD) aparecen en el índice pero sin checkpoints publicados todavía.

Su relevancia es acotada y muy específica: sirve como material de reproducción para investigadores en visión SAR que quieran comparar arquitecturas backbone bajo un protocolo común, no como un modelo listo para producción ni para tareas de lenguaje. El tamaño del repo (10,7 GB) corresponde a la suma de pesos de múltiples redes, no a un único modelo de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Múltiples backbones de visión: aconvnet, convnext_base, crgan, dinov3_vits16, efficientnet_b2, esenet, fastvit_mci0, fennet, hdanet_repo_ce, hssl_cnn, inception_v3, manet, resnet18, resnet50, sel_cd, vgg16_bn |
| Parámetros totales | No disponible (depende de cada checkpoint; van desde ResNet-18 hasta ConvNeXt-Base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantización | No disponible; pesos en precisión original de entrenamiento (PyTorch) |
| Idiomas soportados | zh, en (metadatos y documentación; el modelo no procesa texto) |
| Licencia | No disponible como licencia unificada; los checkpoints derivados de DINOv3 se rigen por el DINOv3 License Agreement; el resto sigue los términos de sus fuentes upstream |
| Formato de pesos | Checkpoints PyTorch (`best.pt`) con parámetros y metadatos de experimento |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura única, sino que agrupa los resultados de 16 métodos de clasificación/detección aplicados a datasets SAR. Entre ellos hay CNN clásicas (ResNet-18/50, VGG16-BN, Inception-V3, EfficientNet-B2), arquitecturas modernas (ConvNeXt-Base, FastViT-MCI0), transformers de visión (DINOv3 ViT-S/16, inicializado desde el checkpoint LVD-1689M de Meta y ajustado con timm) y métodos específicos del dominio SAR (hdanet, fennet, esenet, manet, hssl_cnn, sel_cd, crgan, aconvnet).

Cada combinación dataset/método/semilla corresponde a un entrenamiento independiente con selección de la mejor época según validación. El dataset SAR-AIRcraft-1.0 se reentrenó tras deduplicar el conjunto de validación (se excluyeron 51 archivos de la versión anterior). El inventario histórico (`provenance.json`) cubre 357 experimentos sobre siete conjuntos de datos y 17 métodos, aunque solo una parte está publicada. No se documentan en la información disponible detalles sobre número de tokens (no aplica), composición exacta de los datasets ni uso de RLHF/DPO (no procede en visión).

## Capacidades

- Clasificación y reconocimiento de objetivos en imágenes SAR (vehículos, aeronaves, barcos, según el dataset).
- Extracción de características visuales mediante backbones preentrenados (DINOv3, ImageNet) y ajuste fino sobre dominio SAR.
- Comparación controlada de arquitecturas bajo un mismo protocolo experimental (tres semillas por configuración).
- Evaluación reproducible: cada checkpoint incluye metadatos de experimento y hash SHA-256 verificado.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica al modelo; la documentación está en chino e inglés.
- Capacidades especiales: ninguna más allá de la tarea ATR; no hay modo thinking, visión general, audio ni similares.

## Casos de uso

- Reproducción de resultados de artículo: cargar los checkpoints de `runs/aircraft-val-dedup-20261204/jobs/SAR-AIRcraft-1.0/<metodo>/seed-<n>/best.pt` para verificar las cifras publicadas en el paper con las mismas semillas 128, 129 y 130.
- Benchmarking de backbones en SAR: comparar ResNet-50, ConvNeXt-Base y DINOv3 ViT-S/16 sobre ATRNet-STAR/SOC-40 bajo idéntico protocolo, aislando el efecto de la arquitectura.
- Estudio de transferencia desde visión natural: usar los checkpoints DINOv3 ajustados para medir cuánto ayuda el preentrenamiento LVD-1689M en dominio SAR frente a entrenamiento desde cero.
- Validación de pipelines de ATR: integrar un checkpoint como baseline en un sistema de detección de aeronaves o buques en imágenes Sentinel-1 u otros sensores SAR, comparando latencia y precisión.
- Investigación en robustez: evaluar la variabilidad entre semillas (128, 129, 130) para estimar la estabilidad del entrenamiento en datasets SAR pequeños.
- Docencia y formación: usar el índice `public-weights.csv` y los hashes para enseñar prácticas de reproducibilidad y verificación de integridad en pesos publicados.
- Auditoría de modelos: emplear los metadatos de experimento incluidos en cada `best.pt` para trazar el origen de un resultado concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite al artículo asociado y al índice de archivos, pero no incluye tablas de métricas (exactitud, mAP, F1) en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; cada checkpoint individual es de tamaño moderado (los 96 checkpoints suman 8,34 GB, es decir, una media de ~87 MB por archivo), por lo que la inferencia de un único modelo cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia de un backbone individual (RTX 3060, RTX 4090, A100, H100). Para entrenamiento o evaluación por lotes de los 96 checkpoints conviene una GPU con 16 GB o más.
- Cabe en GPU consumer: sí, para inferencia de un checkpoint aislado; para cargar varios simultáneamente se necesita más memoria.
- Opciones de despliegue: PyTorch nativo (carga de `best.pt` con `torch.load` en modo restringido); exportación a ONNX o TorchScript no documentada; no aplican vLLM, llama.cpp ni Ollama por no ser modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SARATR-O | Colección de checkpoints ATR SAR | Variable por backbone | No aplica | Mixta / DINOv3 para derivados | Hugging Face, 96 checkpoints |
| DINOv3 ViT-S/16 (Meta) | Backbone visión | ~21 M | No aplica | DINOv3 License | Hugging Face, público |
| ResNet-50 (torchvision) | Backbone CNN | ~25 M | No aplica | BSD-3 | Público |
| ConvNeXt-Base | Backbone CNN | ~89 M | No aplica | MIT (implementación) | Público |

No se dispone de comparativas de rendimiento frente a otros repositorios ATR-SAR en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling; cualquier uso en ese sentido es inadecuado.
- Cobertura parcial: solo dos de los siete datasets previstos tienen checkpoints publicados (ATRNet-STAR/SOC-40 y SAR-AIRcraft-1.0); el resto aparece con 0 archivos.
- Licencia no unificada: el repositorio declara uso para investigación académica civil, pero no asigna una licencia pública común. Los checkpoints DINOv3 están sujetos al DINOv3 License Agreement, que restringe usos comerciales y requiere adjuntar el acuerdo completo al redistribuir.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos/negativos en clasificación SAR, no cuantificado en la información disponible.
- Sesgos: los datasets SAR tienen dominios acotados (sensores, resoluciones y clases concretas); el rendimiento fuera de esas condiciones no está garantizado.
- Seguridad de carga: la model card advierte de usar carga restringida de pesos y verificar los hashes SHA-256 en un entorno de confianza; los archivos no se han reempaquetado.
- El repositorio fuente es privado y no se incluyen imágenes originales, predicciones por muestra ni código fuente.
- Fechas de creación y actualización del repo (diciembre de 2026) resultan anómalas y deben verificarse antes de citar el recurso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TYUT-NTP-ljx/SARATR-O
- Índice de pesos públicos (CSV): https://huggingface.co/TYUT-NTP-ljx/SARATR-O/resolve/main/public-weights.csv
- Hashes SHA-256 públicos: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/blob/main/public-sha256.json
- Navegación por experimentos: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/tree/main/runs
- Dataset asociado: https://huggingface.co/datasets/TYUT-NTP-ljx/SARATR-O
- Inventario histórico: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/blob/main/provenance.json
- Resumen de hashes histórico: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/blob/main/sha256.json
- Licencia DINOv3: https://huggingface.co/TYUT-NTP-ljx/SARATR-O/blob/main/notices/DINOv3-LICENSE.md
- Checkpoint de ejemplo (SAR-AIRcraft-1.0 / aconvnet / seed 128): https://huggingface.co/TYUT-NTP-ljx/SARATR-O/resolve/main/runs/aircraft-val-dedup-20261204/jobs/SAR-AIRcraft-1.0/aconvnet/seed-128/best.pt
- DINOv3 ViT-S/16 en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
