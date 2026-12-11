# StudioYebisu-ship-it/OmniSAM-v1-Unified

## Resumen

OmniSAM v1 Unified es un checkpoint empaquetado de un solo archivo para tareas de segmentación de imagen y vídeo, matting alfa y eliminación de fondo. Lo publica el usuario StudioYebisu-ship-it y combina cinco componentes de distintos orígenes en un único `safetensors` de 5.684.582.708 bytes (~5,29 GiB): el backbone lingüístico-visual Molmo3-4B podado y cuantizado a INT8, el puente SuperSAM Plato's Key v12, el modelo de segmentación SAM 3.1 Multiplex con tronco selectivo en FP8, el encoder BEN3 en FP16 y una cabeza de fusión propia denominada OmniAlphaFusionHead v2 (`v2_bn_aspp`).

El objetivo declarado es evitar que el usuario tenga que descargar cinco repositorios upstream distintos y ejecutar el proceso `omnisam pack`. El paquete incluye además el directorio `molmo3_config/` con configuración, tokenizer y scripts de modelado de `allenai/Molmo3-4B`, de modo que ComfyUI y la CLI puedan cargar el modelo directamente. Está pensado para integrarse con los nodos personalizados ComfyUI-OmniSAM y ComfyUI-BEN3.

La relevancia de este checkpoint es sobre todo práctica: unifica en un solo artefacto un pipeline de segmentación con prompt visual, matting de alta calidad y seguimiento en vídeo. La licencia es múltiple (`license: other`, nombre `sam-dinov3-multi`), con obligaciones detalladas en el archivo `NOTICE`, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: backbone vision-lenguaje Molmo3-4B (transformer) + puente SuperSAM Plato's Key v12 (LoRA rank 32) + SAM 3.1 Multiplex (ViTDet con tronco FP8) + encoder BEN3 (DINOv3) + cabeza de fusión OmniAlphaFusionHead v2 (`v2_bn_aspp`) |
| Parámetros totales | No disponible de forma explícita; el payload del checkpoint suma 5.684.582.708 bytes. La cabeza de fusión tiene 4.632.044 parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `int8_convrot` (Molmo3, 276 lineales cuantizadas), `selective_fp8_vitdet_trunk+fp16_rest` (SAM 3.1, 128 lineales FP8 E4M3FN en tronco), FP16 (BEN3, puente y cabeza), FP32 para estadísticas BatchNorm |
| Idiomas soportados | No disponible |
| Licencia | `other` / `sam-dinov3-multi` (multi-licencia: SAM License, DINOv3 License, MIT, Apache-2.0, GPL-3.0; ver `NOTICE`) |
| Formato de pesos | safetensors (`omnisam_v1_unified.safetensors`) |

## Arquitectura y entrenamiento

El checkpoint no es un modelo único entrenado de cero, sino un ensamblaje de componentes con cuantizaciones mixtas. El backbone `molmo3_l28.*` contiene 1.220 tensores (4.086.536.904 bytes) de Molmo3-4B en INT8 con esquema `int8_convrot`, podado en el bloque 28 y con 129 tensores no usados omitidos. El componente `sam31.*` aporta 1.718 tensores (1.300.727.768 bytes) de SAM 3.1 Multiplex, con 128 lineales del tronco ViTDet en FP8 E4M3FN y detector, tracker y decoder en FP16. El encoder `ben3.*` (371 tensores, 232.212.492 bytes) se mantiene en FP16 para preservar fidelidad de features.

El puente `bridge.*` corresponde a SuperSAM Plato's Key v12 (196 tensores, 55.292.952 bytes), con capas donantes en los índices [16, 22, 28], LoRA de rango 32 y alpha 32.0. La cabeza `alpha_fusion.*` (218 tensores, 9.294.192 bytes) es la única parte entrenada por el autor, con estadísticas de BatchNorm conservadas en FP32. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Segmentación de imagen con prompt (pipeline `image-segmentation`).
- Matting alfa de alta calidad mediante la cabeza OmniAlphaFusionHead v2.
- Matting y segmentación en vídeo (existe un modelo ONNX específico `omnisam-video-512.onnx` en el repositorio hermano).
- Eliminación de fondo (background removal).
- Codificación visual con DINOv3 a través de BEN3.
- Comprensión vision-lenguaje heredada del backbone Molmo3-4B.
- Integración con ComfyUI mediante 7 nodos personalizados y CLI/API Python.
- Exportación a ONNX Runtime sin PyTorch en el repositorio AlphaCut-maxxing-ONNX.

## Casos de uso

- Eliminación de fondo en producción gráfica: la cabeza de fusión y el matting alfa permiten generar recortes con canal alfa de calidad, integrándose en pipelines de diseño o e-commerce mediante los nodos de ComfyUI.
- Rotoscopia y matting en vídeo: el checkpoint incluye soporte de vídeo (con variante ONNX `omnisam-video-512.onnx`) para separar sujetos del fondo fotograma a fotograma en postproducción.
- Segmentación interactiva con prompt visual: el backbone Molmo3 permite condicionar la segmentación por lenguaje o referencia visual, útil en herramientas de anotación de datasets.
- Automatización de flujos en ComfyUI: al empaquetar todos los componentes, se puede desplegar un nodo de segmentación sin gestionar cinco repositorios, reduciendo fricción en equipos de diseño.
- Procesamiento por lotes vía CLI/API: el repositorio incluye CLI y API Python para ejecutar segmentación y matting sobre carpetas de imágenes en pipelines de render.
- Despliegue sin PyTorch con ONNX Runtime: la variante ONNX permite servir segmentación en entornos ligeros o edge donde no se quiere instalar PyTorch.
- Investigación en visión por computador: la combinación de SAM 3.1, DINOv3 y Molmo3 en un solo artefacto facilita experimentos de comparación de encoders y cabezas de fusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa ~5,29 GiB en disco; en inferencia con pesos en FP16/INT8/FP8 mixtos se puede estimar un consumo en torno a 6-8 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información; por tamaño, una GPU con 8-12 GB podría ser suficiente, pero no se confirma.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: ComfyUI (nodos ComfyUI-OmniSAM y ComfyUI-BEN3), CLI y API Python del repositorio, y ONNX Runtime mediante el repositorio AlphaCut-maxxing-ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniSAM v1 Unified | Pipeline segmentación + matting | No disponible (checkpoint ~5,29 GiB) | No disponible | Multi-licencia (`other`) | Hugging Face (este repo) |
| SAM 3.1 Multiplex (Meta) | Segmentación | No disponible | No disponible | SAM License | Upstream Meta |
| BEN3 (DINOv3) | Encoder visual | No disponible | No disponible | MIT + DINOv3 License | Upstream |
| Molmo3-4B (AllenAI) | Vision-lenguaje | 4B (podado aquí) | No disponible | Apache-2.0 | Hugging Face (`allenai/Molmo3-4B`) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia es múltiple y restrictiva: incluye SAM License y DINOv3 License de Meta, además de GPL-3.0 para el empaquetado de SuperSAM; el uso comercial exige revisar el archivo `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-11), por lo que no hay validación de la comunidad.
- El tamaño del repo figura como 0.0 GB pese a que el checkpoint declara 5,29 GiB, lo que puede indicar un problema de subida o de metadatos.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la evaluación para tareas de lenguaje.
- Al ser un ensamblaje de componentes con cuantizaciones mixtas (INT8, FP8, FP16, FP32), puede haber pérdida de precisión acumulada frente a los modelos upstream en precisión completa.
- La cabeza de fusión es la única parte entrenada por el autor; el resto son pesos de terceros, con las obligaciones de atribución y redistribución correspondientes.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad de segmentación o matting frente a alternativas.
- Riesgo de alucinación en las partes vision-lenguaje heredadas de Molmo3; no se documenta mitigación.

## Enlaces

- [Hugging Face: StudioYebisu-ship-it/OmniSAM-v1-Unified](https://huggingface.co/StudioYebisu-ship-it/OmniSAM-v1-Unified)
- [Repositorio OmniSAM (solo cabeza de fusión, Apache-2.0)](https://huggingface.co/StudioYebisu-ship-it/OmniSAM)
- [AlphaCut-maxxing-ONNX](https://huggingface.co/StudioYebisu-ship-it/AlphaCut-maxxing-ONNX)
- [ComfyUI-OmniSAM (GitHub)](https://github.com/yebisu0529-ship-it/ComfyUI-OmniSAM)
- [ComfyUI-BEN3 (GitHub)](https://github.com/yebisu0529-ship-it/ComfyUI-BEN3)
- [Molmo3-4B (AllenAI)](https://huggingface.co/allenai/Molmo3-4B)
- [NOTICE de licencias](https://huggingface.co/StudioYebisu-ship-it/OmniSAM-v1-Unified/blob/main/NOTICE)
