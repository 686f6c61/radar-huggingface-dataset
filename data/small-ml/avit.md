# Small-ML/aViT

## Resumen

aViT (Active Vision Transformers) es una familia de checkpoints de inferencia para un transformer de visión activa desarrollado por Small-ML, con autores del Imperial College London y la Universidad de Toronto según la cita del paper (Fry, Kim, Lewandowski, Taher, Dudek, Kelly y Davison). El modelo acumula información a través de una secuencia de "glimpses" foveados y actualiza una memoria tras cada uno, en lugar de procesar la imagen completa de una sola pasada como un ViT estándar.

La colección publicada en Hugging Face incluye doce checkpoints `.pt` construidos sobre distintos backbones preentrenados: DINOv3 ViT-B/16, DINOv2 ViT-B/14 con registros, C-RADIOv3-B, iBOT ViT-B/16 y el encoder de VGGT-Ω (ViT-L/16). Los frames (canvas) son de 512 px (32 x 32 tokens) o 720 px (45 x 45 tokens), con 1 o 3 pasadas de lectura-escritura por glimpse y entre 100k y 150k pasos de entrenamiento sobre frames de vídeo de SA-V (y mezcla 50/50 con Ego-Exo4D en los checkpoints `egomix`).

Es relevante porque propone un paradigma alternativo al ViT denso para percepción visual: atención selectiva con foveación, memoria persistente entre frames y la posibilidad de entrenar desde cero o desde un backbone preentrenado aplicando LoRA en lugar de fine-tuning end-to-end. El repo ocupa 7,9 GB y cada `.pt` es un fichero de inferencia exportado que incluye el modelo de memoria, el encoder ajustado y las estadísticas de estandarización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con memoria y foveación (active vision transformer); backbones: DINOv3 ViT-B/16, DINOv2 ViT-B/14 con registros, C-RADIOv3-B, iBOT ViT-B/16, VGGT-Ω encoder (ViT-L/16) |
| Parametros totales | No disponible de forma explícita; los backbones ViT-B rondan 86M y el ViT-L de VGGT-Ω ronda 300M, más el modelo de memoria (cifra exacta no publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en tokens de texto; el canvas es de 512 px (32 x 32 tokens) o 720 px (45 x 45 tokens) por frame, con memoria persistente entre frames |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en `.pt` de precisión completa; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Backbone-specific: DINOv3 License (Meta) para `avit_dinov3_*`; Apache 2.0 para `avit_dinov2_*` y `avit_ibot_*`; NVIDIA Open Model License para `avit_cradio_v3_*`; FAIR Noncommercial Research License para `avit_vggt_omega_enc_*` |
| Formato de pesos | `.pt` (PyTorch, fichero de inferencia exportado con `export.py`, que incluye memoria, encoder y estadísticas) |

## Arquitectura y entrenamiento

aViT es un transformer de visión activa: en lugar de codificar la imagen entera en una pasada, el modelo recibe una secuencia de glimpses foveados (regiones de la imagen con resolución decreciente hacia la periferia) y tras cada glimpse ejecuta un bucle de lectura-escritura sobre una memoria latente. El parámetro `passes` controla el número de bucles por glimpse (1 o 3 según el checkpoint, modificable tras la carga vía `model.passes`; la model card indica que 1 funciona mejor en muchos casos). La salida es un mapa de características por glimpse, por ejemplo `(1, 2, 32, 32, 768)` tras dos fijaciones en un canvas de 512 px, y la memoria puede reutilizarse entre frames consecutivos pasando `canvas=out["last"]`.

Los checkpoints se entrenaron sobre frames de vídeo de SA-V, salvo los dos `egomix` de VGGT-Ω que mezclan SA-V y Ego-Exo4D al 50/50. El número de pasos oscila entre 100k (modelos base) y 150k + 4k (variante `cls`), con fine-tunes adicionales de 5k a 20k pasos para vídeo con write gate aprendido (`--write-gate`), múltiples fijaciones (`multifovea`), level sets y el ajuste `egomix_multifovea` con `tile64` usado en la demo de móvil en vivo. El modelo se puede entrenar desde cero o partir de un backbone preentrenado, y la model card recomienda aplicar LoRA en lugar de fine-tuning end-to-end. No se documentan detalles de RLHF/DPO ni de composición detallada del dataset más allá de las fuentes citadas.

## Capacidades

- Codificación visual por foveación activa: procesa secuencias de glimpses con resolución variable según la excentricidad.
- Memoria persistente entre glimpses y entre frames consecutivos de vídeo (`canvas=out["last"]`).
- Predicción de mapas de características densos por glimpse (por ejemplo 32 x 32 x 768 en canvas de 512 px).
- Soporte de múltiples fijaciones por glimpse y level sets en los checkpoints `multifovea` y `levelsets`.
- Write gate aprendido para vídeo en el checkpoint `gated_video`.
- Predicción del token CLS en el checkpoint `avit_dinov3_vitb16_512_cls.pt` (`out["cls"]`).
- Cajas personalizadas, zoom y configuraciones de glimpse avanzadas según el README del repositorio.
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Seguimiento visual en vídeo con memoria: el modelo mantiene un canvas latente entre frames (`canvas=out["last"]`), lo que permite procesar secuencias de vídeo sin recomputar la escena completa en cada frame y centrar la atención en regiones de interés.
- Robótica y navegación con foveación: un agente puede elegir fijaciones sucesivas sobre la escena (por ejemplo `fixations=[(256, 256), (100, 400)]`) y obtener un mapa de características actualizado tras cada una, útil para localización y planificación visual con presupuesto computacional acotado.
- Demo de percepción en móvil: el checkpoint `avit_vggt_omega_enc_512_egomix_multifovea.pt` se usó en la demo de móvil en vivo del proyecto, con canvas de 512 px y `tile64` para múltiples fijaciones.
- Extracción de características para tareas downstream: los mapas de 32 x 32 x 768 (o 45 x 45 en canvas de 720 px) sirven como entrada a cabezales de segmentación, detección o clasificación, aprovechando backbones como DINOv3 o DINOv2.
- Investigación en visión activa: la colección permite comparar backbones (DINOv3, DINOv2, C-RADIOv3, iBOT, VGGT-Ω) bajo el mismo paradigma de foveación y memoria, con checkpoints de 1 y 3 pasadas.
- Procesamiento de vídeo egocéntrico: los checkpoints `egomix` entrenados con Ego-Exo4D están orientados a escenas en primera persona, donde la foveación y la memoria entre frames son especialmente relevantes.
- Fine-tuning ligero con LoRA: la model card recomienda LoRA en lugar de fine-tuning end-to-end, lo que facilita adaptar los checkpoints a dominios concretos con menos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, los backbones ViT-B (DINOv3, DINOv2, C-RADIOv3, iBOT) rondan 86M de parámetros y el ViT-L de VGGT-Ω ronda 300M, a lo que se suma el modelo de memoria; el repo completo ocupa 7,9 GB, pero cada checkpoint individual es mucho menor.
- GPU recomendadas: no especificadas en la información disponible; por tamaño de backbone, los ViT-B deberían caber en GPUs consumer (RTX 4090, RTX 3090) y los ViT-L de VGGT-Ω en GPUs de 24 GB o superiores.
- Cabe en GPU consumer: previsiblemente sí para los checkpoints ViT-B; no confirmado para VGGT-Ω ViT-L.
- Opciones de despliegue: carga mediante el paquete `avit` desde `github.com/nmjfry/active-vision-transformers` y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / canvas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aViT (DINOv3 ViT-B/16) | Backbone ViT-B + memoria | 512 px (32 x 32) o 720 px (45 x 45) por frame, memoria entre frames | Vision transformer activo con foveación | DINOv3 License (Meta) | Hugging Face `Small-ML/aViT` |
| aViT (DINOv2 ViT-B/14 reg) | Backbone ViT-B + memoria | 512 px (32 x 32), 3 pasadas | Vision transformer activo con foveación | Apache 2.0 | Hugging Face `Small-ML/aViT` |
| aViT (VGGT-Ω encoder, ViT-L/16) | Backbone ViT-L + memoria | 512 px (32 x 32), 1 pasada | Vision transformer activo con foveación | FAIR Noncommercial Research License | Hugging Face `Small-ML/aViT` |
| DINOv3 ViT-B/16 (`facebook/dinov3-vitb16-pretrain-lvd1689m`) | ViT-B | Imagen completa (sin memoria) | ViT autosupervisado denso | DINOv3 License (Meta) | Hugging Face |
| DINOv2 ViT-B/14 con registros | ViT-B | Imagen completa (sin memoria) | ViT autosupervisado denso | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Licencias heterogéneas: los checkpoints DINOv3 están sujetos a la DINOv3 License de Meta, los VGGT-Ω a la FAIR Noncommercial Research License (uso no comercial) y C-RADIOv3 a la NVIDIA Open Model License; solo los DINOv2 e iBOT son Apache 2.0. Es imprescindible revisar `NOTICE.md` del repositorio antes de uso comercial.
- Modelo exclusivamente visual: no procesa texto ni tiene capacidades de generación, tool calling ni agentes.
- Riesgo de sesgo heredado de los datos de entrenamiento (SA-V y Ego-Exo4D) y de los backbones preentrenados; no se documentan análisis de sesgo.
- El número de pasadas por glimpse (`passes`) afecta al rendimiento y debe ajustarse; la model card indica que 1 funciona mejor en muchos casos, lo que implica que el valor por defecto de algunos checkpoints (3) puede no ser óptimo.
- La recomendación de usar LoRA en lugar de fine-tuning end-to-end sugiere que el ajuste completo puede degradar el modelo o ser costoso.
- No se publican benchmarks ni métricas de latencia, lo que dificulta evaluar su rendimiento frente a ViT densos en tareas concretas.
- El repo tiene 0 descargas y 6 likes en el momento de la consulta: es un proyecto de investigación reciente (paper arXiv 2611.39952, 2026) con validación comunitaria limitada.
- Los checkpoints `egomix` están entrenados con Ego-Exo4D, por lo que su dominio es el vídeo egocéntrico y pueden generalizar peor a otras escenas.

## Enlaces

- Hugging Face: https://huggingface.co/Small-ML/aViT
- Paper (arXiv): https://arxiv.org/abs/2611.39952
- Código: https://github.com/nmjfry/active-vision-transformers
- Project page: https://www.shinjeongkim.com/avit/
- Vídeo: https://youtu.be/8SmHFj2sOOQ
- Backbone DINOv3: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Backbone C-RADIOv3-B: https://huggingface.co/nvidia/C-RADIOv3-B
- Backbone VGGT-Ω: https://huggingface.co/facebook/VGGT-Omega
