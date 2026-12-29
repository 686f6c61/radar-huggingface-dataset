# perennialtech/koharu-layout-3-onnx

## Resumen

`koharu-layout-3-onnx` es la exportación a ONNX del modelo `mayocream/koharu-layout-3-rc` (variante `apexM7`), un sistema de detección y segmentación de rotulación en páginas de manga y cómic desarrollado por perennialtech para su proyecto Koharu. Detecta regiones de texto de diálogo y onomatopeyas (SFX) y genera máscaras de píxel a resolución completa de los trazos y contornos de la tinta, lo que permite flujos de traducción, limpieza de página o reentintado automático.

El modelo no es un transformer monolítico, sino un pipeline de cuatro etapas que combina `ConvNeXt-Tiny` y `DINOv3 ViT-L/16` como codificadores visuales, cabezas detectoras `RT-DETRv4`/`D-FINE` con módulos `Check` y `Letters`, un decodificador de tinta `BiRefNet-V2` y un refinador `ViTMatte Detail`. La exportación se ofrece en dos variantes de precisión (`bf16/` y `fp16/` quirúrgico) pensadas para ONNX Runtime y TensorRT-RTX, con tamaños de 712,1 MiB y 728,5 MiB respectivamente.

Su relevancia es práctica: ofrece detección de rotulación de alta cobertura (recall 0,961 en manga) con latencia de ~240 ms por página en una NVIDIA L4, y resuelve el problema de desbordamiento a NaN en FP16 de DINOv3 mediante una mezcla de precisión selectiva que mantiene el flujo residual del ViT en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 4 etapas: `ConvNeXt-Tiny` + `DINOv3 ViT-L/16` + detector `RT-DETRv4`/`D-FINE` con cabezas `Check`/`Letters` → decodificador de tinta `BiRefNet-V2` → refinador `ViTMatte Detail` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen completa con relleno a uno de 5 buckets de aspecto estáticos: `(1536, 1088)`, `(1088, 1536)`, `(1280, 1280)`, `(1536, 768)`, `(864, 1536)` |
| Tipos de cuantizacion | dos variantes exportadas: `bf16` (Ampere SM 8.0+) y `fp16` quirúrgico con flujo residual del ViT en FP32 (Turing SM 7.5+) |
| Idiomas soportados | no disponible (modelo de visión; no procesa idioma de forma explícita) |
| Licencia | DINOv3 License (campo `license: other`, `license_name: dinov3-license`) |
| Formato de pesos | ONNX (4 subgrafos por variante), con opciones de despliegue en ONNX Runtime CUDA y TensorRT-RTX |

## Arquitectura y entrenamiento

La etapa 1 codifica la página rellenada con `ConvNeXt-Tiny` y `DINOv3 ViT-L/16` y predice hasta 100 propuestas de rotulación mediante las cabezas `Check` y `Letters`. Las etapas 2 y 3 decodifican logits de tinta a resolución completa en 8 tiras horizontales con `halo = 8`, y la etapa 4 refina los límites finos de trazo y contorno con `ViTMatte Detail` (`halo = 48`), con normalización por lotes plegada.

La exportación `bf16/` se corresponde con la precisión nativa del checkpoint; la `fp16/` de Turing mantiene en FP32 el flujo residual del ViT, las LayerNorms y `vit.layer.0.mlp`, y aplica recorte en `ink.gate_proj`, porque el FP16 plano desborda a NaN en `DINOv3 vit.layer.0.layer_scale2` (los tokens de prefijo/registro superan 65.504). Los detalles de entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Detección de regiones de texto de diálogo y de onomatopeyas (SFX) con cajas delimitadoras.
- Hasta 100 propuestas de rotulación por página.
- Segmentación a nivel de píxel de trazos y contornos de tinta a resolución completa, mediante decodificación por tiras.
- Separación de la tinta de rotulación frente al arte de fondo (`Art FPPI` reportado como métrica de falsos positivos por página).
- Funcionamiento con 5 buckets de aspecto estáticos que cubren páginas verticales, horizontales y cuadradas.
- Inferencia Torch-free en TensorRT-RTX con selección automática de `bf16`/`fp16` según la capacidad de cómputo de la GPU.
- No dispone de tool calling, razonamiento simbólico ni capacidades multilingües explícitas.

## Casos de uso

- Traducción automática de manga: el modelo extrae cajas de texto y SFX con recall 0,981 en texto y 0,911 en SFX sobre el conjunto de test de manga, de modo que el pipeline OCR posterior recibe únicamente las zonas rotuladas y no el arte.
- Limpieza de página (lettering removal): las máscaras de trazo y contorno a resolución completa permiten borrar la tinta original con precisión de píxel (precisión de píxel de rotulación 0,991 en manga) sin dañar el dibujo subyacente.
- Reentintado y recoloreado: al disponer de máscaras separadas de trazo y contorno por caja, un pipeline de recoloreado puede tratar contornos y rellenos de forma independiente.
- Digitalización de archivos de cómic occidentales: el modelo se evaluó en 107 páginas de cómic occidental con F1 0,941 y precisión de píxel 0,989, lo que lo hace apto para digitalizar catálogos con mezcla de estilos.
- Servicio de preprocesado en servidor de bajo coste: en una NVIDIA L4 el pipeline completo tarda 238,6 ms de p50 y 269,1 ms de p95 por página, con 2,7 GiB de VRAM pico, suficiente para atender lotes de digitalización a escala.
- Despliegue en estaciones de trabajo con GPU Turing (serie RTX 20): la variante `fp16/` quirúrgica evita los NaN de DINOv3 en SM 7.5 con paridad de máscara IoU 0,9961 frente al modelo PyTorch BF16.
- Integración en herramientas de edición: el proyecto Koharu usa el modelo como paso de segmentación previa a la traducción asistida por editor humano, aprovechando las cajas y máscaras por región.

## Benchmarks y rendimiento

### Detección y segmentación (`mayocream/manga-layout`), umbrales texto = 0,25, 

| Split | Precision | Recall | F1 | Text recall | SFX recall | Art FPPI | Lettering pixel precision | Box AP50 (text / SFX) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Manga test (398 páginas) | 0,879 | 0,961 | 0,918 | 0,981 (2.758/2.810) | 0,911 (1.028/1.128) | 0,043 | 0,991 | 0,879 / 0,714 |
| Cómic occidental val (107 páginas) | 0,934 | 0,947 | 0,941 | 0,993 (854/860) | 0,737 (137/186) | 0,112 | 0,989 | 0,949 / 0,665 |

### Paridad y latencia en TensorRT-RTX (NVIDIA L4, 15 páginas multi-bucket)

| Variante | Mean mask IoU vs. PyTorch BF16 | Min mask IoU | Latencia p50 / p95 en caliente | Scratch compartido | VRAM pico (NVML) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `bf16/` (SM 8.0+) | 0,9958 | 0,9669 | 238,6 ms / 269,1 ms | 369,8 MiB | 2.734 MiB |
| `fp16/` quirúrgico (SM 7.5+) | 0,9961 | 0,9671 | 242,1 ms / 273,0 ms | 369,8 MiB | 2.772 MiB |

## Requisitos de hardware

- VRAM pico medida en NVIDIA L4 con TensorRT-RTX: 2.734 MiB (`bf16/`) y 2.772 MiB (`fp16/`), más 369,8 MiB de scratch compartido.
- GPU recomendadas: NVIDIA Ampere (`SM 8.0+`), Ada, Hopper y Blackwell para `bf16/`; NVIDIA Turing (`SM 7.5+`) y posteriores para `fp16/`.
- Memoria en disco: 712,1 MiB (`bf16/`) y 728,5 MiB (`fp16/`) de ONNX totales; repositorio de 1,5 GB.
- Cabe en GPU de consumo: sí, el pico de 2,7 GiB está dentro del margen de tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o RTX 20 con SM 7.5 (usando la variante `fp16/`).
- Opciones de despliegue: TensorRT-RTX `>= 1.8.2.18` u ONNX Runtime CUDA; el runner de referencia está en `koharu/src/koharu/models/layout3.py`.
- Latencia estimada: p50 de 238,6 ms y p95 de 269,1 ms por página en NVIDIA L4 (pipeline completo de 4 etapas, 8 tiras de tinta, 2 tiras de detalle).
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `perennialtech/koharu-layout-3-onnx` | Pipeline de detección + segmentación (ONNX, 4 etapas) | no disponible | 5 buckets estáticos hasta 1536 px | F1 0,918 manga / 0,941 cómic occidental; 238,6 ms p50 en L4 | DINOv3 License | Hugging Face, ONNX |
| `mayocream/koharu-layout-3-rc` (`apexM7`) | Modelo original PyTorch BF16 | no disponible | mismos buckets | Referencia de paridad (IoU 0,996 frente a la exportación) | no disponible | Hugging Face |
| Otras alternativas de detección de layout para manga | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La categoría SFX en cómic occidental presenta un recall notablemente inferior (0,737 frente a 0,911 en manga), por lo que su uso en cómics occidentales puede requerir revisión manual de onomatopeyas.
- El modelo está especializado en rotulación de manga y cómic; su rendimiento en otros dominios de imagen no está documentado.
- Riesgo de falsos positivos sobre arte: Art FPPI de 0,043 en manga y 0,112 en cómic occidental, es decir, puede confundir trazos artísticos con rotulación en páginas con acabado denso.
- La licencia DINOv3 impone condiciones de uso comercial que deben verificarse antes de desplegar; no es una licencia permisiva tipo Apache 2.0.
- La caja de salida está limitada a 100 propuestas por página; páginas con rotulación muy densa podrían truncar detecciones.
- El FP16 convencional produce NaN en DINOv3: es obligatorio usar la variante `fp16/` quirúrgica en GPUs Turing o pasar a `bf16/` en Ampere o superior.
- La entrada exige relleno a uno de los 5 buckets de aspecto con resize bilineal y pad blanco a derecha/abajo; usar otra geometría degrada la precisión de las máscaras.
- No se han publicado datos de entrenamiento (tokens, dataset, alineamiento), por lo que no puede evaluarse la cobertura compositiva ni los sesgos del modelo original.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/perennialtech/koharu-layout-3-onnx
- Modelo original: https://huggingface.co/mayocream/koharu-layout-3-rc
- Repositorio Koharu: https://github.com/perennialtech/koharu
- Runner ONNX/TensorRT-RTX de referencia: https://github.com/perennialtech/koharu/blob/master/src/koharu/models/layout3.py
- Licencia DINOv3: https://huggingface.co/perennialtech/koharu-layout-3-onnx/blob/main/licenses/DINOv3.md
