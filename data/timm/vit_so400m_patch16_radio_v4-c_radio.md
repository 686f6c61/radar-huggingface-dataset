# timm/vit_so400m_patch16_radio_v4.c_radio

## Resumen
vit_so400m_patch16_radio_v4.c_radio es un codificador de características de imagen (image feature encoder) de tipo Vision Transformer, publicado por NVIDIA dentro de la familia C-RADIOv4 (Agglomerative Vision Foundation Model) y redistribuido por el proyecto timm como remapeo nativo de pesos sin entrenamiento adicional. El modelo tiene 413,5 millones de parámetros y trabaja sobre imágenes de 512x512 con patches de 16x16, produciendo tanto un resumen global (embedding) como mapas de características espaciales de 32x32.

Se entrena mediante destilación multi-profesor a partir de tres modelos fundamentales: SigLIP2-g, DINOv3-7B y SAM3. Esta combinación aglutina capacidades semánticas (SigLIP2), de representación visual densa (DINOv3) y de segmentación (SAM3) en un único backbone de tamaño medio, lo que lo hace relevante para pipelines de visión que necesitan un extractor versátil sin multiplicar el coste de inferencia.

Su publicación en timm facilita el uso inmediato con `timm.create_model` y transformaciones de datos integradas (normalización OpenAI CLIP aplicada automáticamente), y es útil como base para clasificación, segmentación, detección o recuperación multimodal cuando ya se dispone de cabezales propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), patch size 16x16 |
| Parametros totales | 413.543.664 (~413,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; imagen de entrada 512x512 (1024 patch tokens + 10 tokens de prefijo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |

Datos adicionales de la model card: GMACs 492,8; activaciones 776,2 M; tamaño del repositorio 1,7 GB; dimensión de embedding 1152; malla de posición 32x32 (resampleada desde la malla 128x128 original de RADIO). Modelo base: nvidia/C-RADIOv4-SO400M (revisión c0457f5dc26ca145f954cd4fc5bb6114e5705ad8).

## Arquitectura y entrenamiento
El modelo es un Vision Transformer con patch embedding de 16x16 y 10 tokens de prefijo: un token CLS por profesor (SigLIP2-g y DINOv3-7B) más tokens de registro (registers). timm los modela como `cls_token` y `reg_token`; la salida de resumen estilo RADIO se obtiene concatenando los tokens [0, 1] (dimensión 2304), mientras que `global_pool='token'` usa solo el primer CLS. La proyección lineal original de patch embedding sin sesgo se remapea a una convolución con sesgo cero, y las posiciones se resamplean con interpolación bilineal sin antialiasing desde la malla 128x128 a 32x32, de modo que las salidas coinciden con el modelo original a 512x512.

El entrenamiento se basa en destilación multi-profesor (multi-teacher distillation) a partir de SigLIP2-g, DINOv3-7B y SAM3, con la técnica PHI-S de equilibrado de distribuciones para destilación sin etiquetas. Los datos de entrenamiento son el NV-CC-Img-Text-Dataset según la model card de NVIDIA. No se incluyen cabezales adaptadores de los profesores, por lo que no está disponible el alineamiento texto-imagen zero-shot del repositorio original. No se menciona RLHF/DPO, al no ser un modelo generativo de lenguaje.

## Capacidades
- Extracción de embeddings globales de imagen (vector de 1152 dimensiones con el primer CLS, o 2304 concatenando los dos CLS).
- Extracción de características espaciales densas: 1024 patch tokens de 1152 dimensiones para una imagen de 512x512.
- Obtención de mapas de características intermedias (por ejemplo, `(1, 1152, 32, 32)` en NCHW) mediante `forward_intermediates`.
- Base para tareas descendentes de visión: clasificación, segmentación semántica, detección y recuperación visual.
- Compatible con `dynamic_img_size=True` para resoluciones distintas, aunque con deriva respecto al modelo original (para comportamiento fiel a cualquier resolución se indica `naflexvit_so400m_patch16_radio_v4`).
- No incluye cabezal de texto ni adaptadores SigLIP2, por lo que no ofrece alineamiento texto-imagen zero-shot.
- No dispone de tool calling, agentes ni capacidades multilingües (es un codificador visual sin componente lingüístico).

## Casos de uso
- Recuperación de imágenes por similitud visual: usar el embedding global (1152 o 2304 dimensiones) como índice vectorial en bases de datos como FAISS o Milvus para búsqueda por imagen o por vecindad semántica.
- Segmentación semántica con cabezal lineal: aprovechar los 1024 patch tokens (32x32) o los mapas intermedios para entrenar un decodificador ligero sobre ADE20k o VOC con buenos resultados (55,14 mIoU en ADE20k según datos de NVIDIA).
- Clasificación de imágenes con pocas etiquetas: el modelo muestra 85,75 Top-1 en ImageNet kNN, útil para clasificación few-shot o con kNN sobre embeddings congelados.
- Extracción de características para detección de objetos: usar los mapas intermedios `(1152, 32, 32)` como backbone congelado en pipelines tipo DETR o FPN, reduciendo coste de entrenamiento.
- Control de calidad visual en producción: calcular embeddings de imágenes de entrada y comparar contra referencias para detectar desviaciones (defectos, cambios de dominio) sin reentrenar.
- Base para modelos multimodal: congelar el encoder y entrenar proyectores hacia un LLM para tareas de captioning o VQA, aprovechando la combinación de capacidades semánticas y densas de los profesores.
- Análisis de imágenes médicas o industriales: usar características densas e intermedias como entrada a clasificadores especializados cuando se dispone de pocos datos etiquetados.

## Benchmarks y rendimiento
Resultados publicados por NVIDIA en las model cards originales de C-RADIOv4. Nota: los resultados zero-shot emplean el adaptador SigLIP2 y el text encoder originales, que no están incluidos en este checkpoint de timm.

| Benchmark | C-RADIOv3-B | C-RADIOv3-L | C-RADIOv4-SO400M | C-RADIOv3-H | C-RADIOv4-H |
|---|---|---|---|---|---|
| ImageNet Zero-Shot (Top-1) | 71,30 | 79,95 | 82,01 | 82,65 | 83,09 |
| ImageNet kNN (Top-1) | 81,22 | 84,33 | 85,75 | 86,23 | 86,68 |
| ADE20k Semantic Segmentation (mIoU) | 49,79 | 51,87 | 55,14 | 52,75 | 55,20 |
| Pascal VOC Semantic Segmentation (mIoU) | 84,68 | 86,12 | 87,22 | 86,41 | 87,24 |

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1,0-1,5 GB para pesos (0,83 GB de pesos + activaciones de ~776 M y memoria de trabajo), cómodamente por debajo de 4 GB en una imagen de 512x512.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4070, RTX 4090, A100, H100 funcionan sin problema. En GPUs de datacenter se puede procesar en lotes grandes (por ejemplo, batch 64-256 en A100 80 GB).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria; también en Apple Silicon vía MPS.
- Opciones de despliegue: `timm` con PyTorch (uso nativo), exportación a ONNX/TorchScript, integración en pipelines de TorchServe o Triton; vLLM, llama.cpp, Ollama y TGI no aplican porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependerá de la GPU y del tamaño de lote. La model card indica 492,8 GMACs por imagen de 512x512, lo que da una referencia para estimar coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_so400m_patch16_radio_v4.c_radio (este) | 413,5 M | 512x512 (fija; resampleo para otras) | ImageNet kNN 85,75; ADE20k 55,14 | NVIDIA Open Model License | Hugging Face (timm) |
| nvidia/C-RADIOv4-SO400M (original) | 413,5 M | 512x512 y otras resoluciones | Igual rendimiento | NVIDIA Open Model License | Hugging Face |
| timm/naflexvit_so400m_patch16_radio_v4.c_radio | 413,5 M | Resoluciones variables nativas | Comportamiento original a cualquier resolución | NVIDIA Open Model License | Hugging Face (timm) |
| C-RADIOv4-H | no disponible en detalle | no disponible | ImageNet kNN 86,68; ADE20k 55,20 | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| SigLIP2-g / DINOv3-7B | hasta 7 B | texto e imagen; 384-512 | distintos por profesor | licencias propias | Hugging Face |

El checkpoint de timm es equivalente en rendimiento al original a 512x512, y la variante naflexvit es la opción recomendada si se necesita comportamiento fiel a cualquier resolución.

## Limitaciones y advertencias
- No incluye adaptadores de los profesores ni text encoder, por lo que no es posible el alineamiento texto-imagen zero-shot del repositorio original sin añadir componentes externos.
- El grid de posición está resampleado a 32x32; usar resoluciones distintas de 512x512 con `img_size` o `dynamic_img_size=True` provoca deriva respecto al modelo original. Para resolución variable se recomienda la variante naflexvit.
- Licencia NVIDIA Open Model License con condiciones específicas; revisar el texto del acuerdo antes de uso comercial o redistribución.
- Como modelo de visión sin componente lingüístico, no se puede evaluar multilingüismo ni sesgos de texto; los sesgos visuales derivan de los profesores y del dataset NV-CC-Img-Text-Dataset.
- Al ser un extractor de características, no genera texto ni respuesta; su calidad depende del cabezal o pipeline al que se conecte.
- La normalización de entrada (media y desviación de OpenAI CLIP) se aplica vía `pretrained_cfg`; si se usa sin las transformaciones de timm, hay que replicarla manualmente.
- Sin resultados publicados de cuantización; si se necesita cuantizar para despliegue, habrá que evaluarlo empíricamente.

## Enlaces
- Hugging Face: https://huggingface.co/timm/vit_so400m_patch16_radio_v4.c_radio
- Modelo original NVIDIA: https://huggingface.co/nvidia/C-RADIOv4-SO400M
- Repositorio NVlabs RADIO: https://github.com/NVlabs/RADIO
- Variante naflexvit en timm: https://huggingface.co/timm/naflexvit_so400m_patch16_radio_v4.c_radio
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Tech Report C-RADIOv4: https://arxiv.org/abs/2601.17237
- RADIOv2.5: https://arxiv.org/abs/2412.07679
- FeatSharp: https://arxiv.org/abs/2502.16025
- PHI-S: https://arxiv.org/abs/2410.01680
- AM-RADIO: https://arxiv.org/abs/2312.06709
- PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- SigLIP2-g: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- DINOv3-7B: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- SAM3: https://huggingface.co/facebook/sam3
