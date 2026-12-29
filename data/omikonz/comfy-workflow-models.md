# Omikonz/comfy-workflow-models

## Resumen

`Omikonz/comfy-workflow-models` no es un modelo de lenguaje ni una arquitectura entrenada por el autor, sino un repositorio agregador de 53,9 GB que reúne copias de modelos de terceros empleados en flujos de trabajo de ComfyUI, ya ordenadas según la estructura de carpetas `models/` de ComfyUI. Incluye checkpoints de segmentación (SAM 3.1), detectores YOLOv8/YOLOv9, ControlNets SDXL, codificadores de texto (Qwen3-VL 4B), VAE, upscalers de difusión (SeedVR2-7B, RelayVSR x4, Kandinsky ImageSR 2.0, VOSR 2.0, Fibo 2.0 edit turbo) y modelos de elimiación de fondo y de reconstrucción corporal 3D.

El valor del repositorio es operativo: evita descargar decenas de ficheros dispersos de forma manual y fija versiones concretas de cada componente con su licencia enumerada por fichero, algo relevante dado que conviven licencias permisivas (Apache-2.0, MIT), copyleft (AGPL-3.0 para YOLOv8s) y no comerciales (CC BY-NC 4.0 para los modelos de Bria). Está pensado para usuarios que clonan un workflow de ComfyUI y necesitan reproducir exactamente las mismas dependencias.

La relevancia actual es acotada: no aporta parámetros, contexto, benchmarks ni capacidad generativa propia; su interés reside en la reproducibilidad de pipelines de generación y edición de imagen de código abierto y en la claridad con la que el autor documenta la procedencia y la licencia de cada peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio agregador de modelos de terceros (difusion, deteccion, segmentacion, VAE y upscalers) |
| Parametros totales | No disponible (depende de cada fichero; el mayor declarado es SeedVR2-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (conversion convrot) en varios modelos; fp16 en SAM 3.1, RT-DETR, VAE de SeedVR2; fp32 en MediaPipe y VAE de RelayVSR; sin bfloat16 declarado |
| Idiomas soportados | No disponibles (solo se declara un codificador de texto Qwen3-VL 4B dentro de los modelos de Bria) |
| Licencia | Mixta, fichero a fichero (`mixed-see-table`): Apache-2.0, MIT, AGPL-3.0, CC BY 4.0, CC BY-NC 4.0, SAM License |
| Formato de pesos | `safetensors` mayoritariamente; tambien `.pt`/`.pth` (Ultralytics, 4xFaceUpSharpDAT); carpeta VOSR2 con safetensors convertidos; libreria diffusers |

## Arquitectura y entrenamiento

El repositorio no entrena nada ni define una única arquitectura. Contiene 22 entradas documentadas que cubren varias familias: segmentadores de prompt visual tipo SAM (`sam3.1_multiplex_fp16.safetensors`), detectores one-stage y segmentadores de instancia de la familia YOLO (`yolov8s.pt`, `yolov9c.pt`, `yolov8m-seg.pt`, `deepfashion2_yolov8s-seg.pt`), un detector RT-DETR x-hgnet, mallas de puntos faciales de MediaPipe y de cuerpo/mano (`sam_3d_body_dinov3_int8_convrot.safetensors`), upscalers basados en difusión y en VAE, un ControlNet SDXL union promax, un codificador de texto multimodal (Qwen3-VL 4B cuantizado a int8) y VAE auxiliares.

El único metadato de entrenamiento explícito es de los modelos originales, no del repositorio: los ficheros marcados `int8_convrot` están cuantizados a int8 respecto a los pesos originales, y `kandinsky-imagesr-2.0` se describe como conversión int8 del modelo original. No hay información disponible sobre número de tokens, composición de datasets, RLHF/DPO ni innovaciones de entrenamiento; esta ficha documenta un artefacto de empaquetado.

## Capacidades

- Segmentación de caras, manos y pies guiada por texto (SAM 3.1 multiplex).
- Detección y segmentación de personas, ropa y objetos generales con YOLOv8/YOLOv9 y RT-DETR.
- Reconstrucción de malla corporal y de manos (SAM 3D Body con DINOv3).
- Detección de puntos de referencia faciales (MediaPipe, fp32).
- Condicionamiento estructural generativo para SDXL mediante ControlNet union promax 1.0.
- Escalado de resolución x4 y restauración: RelayVSR x4, SeedVR2-7B, Kandinsky ImageSR 2.0, VOSR 2.0 y 4xFaceUpSharpDAT para caras.
- Edición de imagen turbo (Bria Fibo 2.0 edit turbo) y eliminación de fondo (Bria RMBG 3.0).
- Codificación de texto multimodal para los modelos de Bria (Qwen3-VL 4B int8) y VAE de Flux 2.
- Organización de pesos compatible con ComfyUI en carpetas `checkpoints/`, `controlnet/`, `detection/`, `diffusion_models/`, `text_encoders/`, `vae/`, `upscale_models/`, `ultralytics/` y `vosr2/`.
- No incluye generación de texto genérica, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reproducción exacta de workflows de ComfyUI: clonar el repositorio y copiar las carpetas directamente en `ComfyUI/models/` para disponer de los mismos pesos y versiones que emplea el autor, evitando discrepancias de versión entre ejecuciones.
- Retoque fotográfico automatizado de retratos: combinar `face_yolov8m.pt` y `4xFaceUpSharpDAT.pth` con `sam3.1_multiplex_fp16.safetensors` para localizar caras y reescalarlas x4 antes de aplicar ControlNet.
- Sustitución de fondo o generación de packshots: usar `rmbg3_int8_convrot.safetensors` para segmentar el objeto y `fibo2_edit_turbo_int8_convrot.safetensors` para reiluminar o cambiar el contexto, todo en local.
- Escalado de vídeo o imagen fija de baja resolución: `seedvr2_7b_int8_convrot.safetensors` aporta restauración de detalle y `relayvsr_x4_int8_convrot.safetensors` ofrece x4 con VAE propio para lotes que deban caber en memoria comercial.
- Condicionamiento estructural de SDXL: `controlnet-union-sdxl-1.0-promax.safetensors` permite pipelines de extremo a extremo con canny, depth o pose a partir de mapas generados por los detectores YOLO del mismo repositorio.
- Análisis de pose y moda en imagen: `person_yolov8m-seg.pt` y `deepfashion2_yolov8s-seg.pt` generan máscaras de persona y prenda válidas para medición y recorte antes de transferencia de estilo.
- Prototipado de reconstrucción corporal 3D: `sam_3d_body_dinov3_int8_convrot.safetensors` obtiene mallas de cuerpo y manos para animación o probadores virtuales dentro del propio grafo de ComfyUI.
- Auditoría de cumplimiento licencial en producción: el repositorio permite inventariar por fichero qué componentes son Apache-2.0/MIT y cuáles son CC BY-NC 4.0, para separar pipelines comerciales de los no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, FID, latencia ni throughput.

## Requisitos de hardware

- El repositorio completo ocupa 53,9 GB en disco; se recomienda descargar solo las carpetas necesarias del pipeline concreto.
- `seedvr2_7b_int8_convrot.safetensors` (7B en int8) junto con `seedvr2_ema_vae_fp16.safetensors`: el tamaño de pesos ronda los 7-8 GB, más activaciones de difusión de vídeo; asequible en GPUs de 16-24 GB con VRAM suficiente para el VAE.
- `qwen3vl_4b_int8_convrot.safetensors` y `flux2-vae.safetensors`: codificador multimodal de 4B en int8 (aprox. 4-5 GB), cargable en GPUs de 8-12 GB si no se instancia en paralelo con los modelos de difusión más grandes.
- `sam3.1_multiplex_fp16.safetensors` y `sam_3d_body_dinov3_int8_convrot.safetensors`: uso intensivo de memoria; se recomienda GPU de 24 GB o fragmentación de carga.
- Detectores Ultralytics (YOLOv8/YOLOv9) y MediaPipe fp32: caben en cualquier GPU comercial de 6-8 GB o incluso en CPU para inferencia puntual.
- Despliegue: exclusivamente sobre ComfyUI (foco del repositorio) o cargadores de `diffusers`; no hay soporte documentado de vLLM, Ollama o TGI, que no son aplicables a estos modelos de difusión y visión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Omikonz/comfy-workflow-models` | Agregador de pesos para ComfyUI, 53,9 GB | Variable (mayor: 7B) | No aplica | Mixta por fichero | Hugging Face, 0 descargas y 0 likes declarados |
| `Comfy-Org/Fibo-2.0` | Repositorio original de Fibo 2.0 | Incluye Qwen3-VL 4B y VAE Flux 2 | No disponible | CC BY-NC 4.0 | Hugging Face |
| `ByteDance-Seed/SeedVR2-7B` | Upscaler de vídeo/imagen | 7B | No disponible | Apache-2.0 | Hugging Face |
| `Phips/4xFaceUpSharpDAT` | Upscaler x4 de caras | No disponible | No aplica | CC BY 4.0 | Hugging Face |

El repositorio aportado no compite con esos modelos originales: los empaqueta y los cuantiza, por lo que la comparación relevante es de comodidad de despliegue (un único clon frente a descargas separadas) y de licencia unificada por fichero.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier defecto de calidad, sesgo o rendimiento proviene de los modelos originales; el autor lo declara explícitamente.
- Licencias heterogéneas: los ficheros de Bria (`fibo2_edit_turbo_int8_convrot`, `rmbg3_int8_convrot`, `qwen3vl_4b_int8_convrot`, `flux2-vae`) son CC BY-NC 4.0 y no admiten uso comercial; `yolov8s.pt` es AGPL-3.0, con obligaciones de copyleft para servicios en red; los modelos SAM tienen SAM License; `4xFaceUpSharpDAT.pth` es CC BY 4.0 y exige atribución a Helaman.
- Las cuantizaciones int8 con formato convrot son conversiones del autor: pueden degradar la fidelidad respecto a los pesos originales en fp16/bf16 y no están validadas con métricas.
- El repositorio no incluye `Eyeful_v2-Paired.pt` (detector de ojos) ni `foot-yolov8l.pt` (detector de pies) por falta de licencia declarada en el origen, de modo que algunos workflows pueden no ser reconstruibles solo con este repo.
- La carpeta `vosr2/VOSR2/` debe mantenerse intacta: contiene el VOSR 2.0 con el VAE de Qwen-Image y DINOv2 convertidos a safetensors, y depende de rutas relativas.
- El repositorio no declara idiomas, pipeline ni resultados de evaluación; cualquier expectativa de capacidad lingüística o conversacional es infundada.
- No se recomienda su descarga íntegra en entornos con cuota de banda limitada: 53,9 GB, de los cuales solo una parte es útil para un pipeline concreto.
- Al no haber descargas ni interacciones registradas, no existe comunidad documentada que haya verificado la integridad de las conversiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Omikonz/comfy-workflow-models
- Licencias y tabla de procedencias: https://huggingface.co/Omikonz/comfy-workflow-models/blob/main/README.md
- facebook/sam3.1: https://huggingface.co/facebook/sam3.1
- xinsir/controlnet-union-sdxl-1.0: https://huggingface.co/xinsir/controlnet-union-sdxl-1.0
- facebook/sam-3d-body-dinov3: https://huggingface.co/facebook/sam-3d-body-dinov3
- Comfy-Org/mediapipe: https://huggingface.co/Comfy-Org/mediapipe
- Comfy-Org/RT-DETR: https://huggingface.co/Comfy-Org/RT-DETR
- kopper/RelayVSR: https://huggingface.co/kopper/RelayVSR
- kandinskylab/Kandinsky-ImageSR-2.0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- ByteDance-Seed/SeedVR2-7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Comfy-Org/Fibo-2.0: https://huggingface.co/Comfy-Org/Fibo-2.0
- briaai/RMBG-3.0-Comfy: https://huggingface.co/briaai/RMBG-3.0-Comfy
- Phips/4xFaceUpSharpDAT: https://huggingface.co/Phips/4xFaceUpSharpDAT
- Bingsu/adetailer: https://huggingface.co/Bingsu/adetailer
- Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- CSWRY/VOSR: https://huggingface.co/CSWRY/VOSR
- Qwen/Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- DINOv2: https://github.com/facebookresearch/dinov2
- jayr23/Eyeful: https://huggingface.co/jayr23/Eyeful
- faizagull1/foot-yolov8l: https://huggingface.co/faizagull1/foot-yolov8l
- CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
