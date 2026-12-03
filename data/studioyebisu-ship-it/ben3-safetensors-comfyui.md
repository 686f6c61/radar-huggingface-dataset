# StudioYebisu-ship-it/BEN3-safetensors-ComfyUI

## Resumen

BEN3 (Background Erase Network 3) es un modelo de segmentación de imágenes especializado en la eliminación de fondos (background removal) y en la generación de recortes con canal alfa. Lo desarrolla el equipo de BackgroundErase / Prama LLC (Maxwell Meyer y Jack Spruyt) y esta ficha describe la conversión a `.safetensors` publicada por `StudioYebisu-ship-it`, pensada para su uso directo en ComfyUI. El modelo original vive en `PramaLLC/BEN3`; esta versión no altera los pesos, solo los empaqueta en un formato compatible con el ecosistema ComfyUI.

Tecnicamente, BEN3 se apoya en una arquitectura de segmentación multi-hipotesis (MHFNet) construida sobre S3OD, con un decodificador de fusión multiescala derivado de DPT y un encoder visual DINOv3 (ViT-B/16, `facebook/dinov3-vitb16-pretrain-lvd1689m`). El resultado es un modelo de segmentación dicotómica (DIS) que produce máscaras alfa de alta calidad para recortes de sujetos, objetos y personajes, incluyendo ilustración y anime.

Su relevancia practica esta en que ofrece una alternativa abierta a los servicios comerciales de eliminación de fondos, con pesos redistribuibles (sujetos a la licencia DINOv3) y una integración lista para ComfyUI. El repo ocupa 0,7 GB e incluye pesos en FP32 y FP16. No es un modelo de lenguaje: no genera texto ni razona; su tarea es puramente de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Segmentación de imágenes multi-hipotesis (MHFNet sobre S3OD) con encoder DINOv3 ViT-B/16 y decodificador de fusión multiescala tipo DPT |
| Parametros totales | no disponible (no se indica el recuento exacto; el `state_dict` contiene 371 tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; no procesa secuencias de texto) |
| Tipos de cuantizacion | FP32 (`ben3.safetensors`) y FP16 (`ben3_fp16.safetensors`); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa lenguaje) |
| Licencia | `mit-and-dinov3` (MIT para el código y pesos BEN3, sujeta a la licencia DINOv3 de Meta para el encoder visual) |
| Formato de pesos | safetensors (FP32 y FP16), convertidos desde `ben3.pth` |
| Tamano del repo | 0,7 GB |
| Pipeline | image-segmentation |
| Libreria | pytorch |
| Modelo base | PramaLLC/BEN3 (revision `7b3e49e2b12e5ea3fc18ca52a410dc9fe3e9f538`) |
| Entrada / salida | imagen RGB a máscara alfa / recorte RGBA |

## Arquitectura y entrenamiento

BEN3 implementa una red de segmentación dicotómica (DIS) basada en el enfoque de múltiples hipótesis de S3OD (Kupyn, Kataoka y Rupprecht), que genera varias propuestas de máscara y las fusiona para mejorar la precisión en bordes y detalles finos. El backbone visual es DINOv3 en su variante ViT-B/16 preentrenada (`facebook/dinov3-vitb16-pretrain-lvd1689m`), y el decodificador incorpora bloques de fusión multiescala procedentes de DPT (Intel ISL). La red de fusión propietaria MHFNet que usa el servicio comercial de BEN3 no forma parte de la release publica.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF/DPO (no aplicables a un modelo de segmentación). La conversión a `.safetensors` es bit-idéntica en FP32 respecto al `state_dict` original en los 371 tensores; la variante FP16 castea los tensores flotantes a media precisión conservando los buffers enteros.

## Capacidades

- Eliminación de fondo (background removal) y generación de recortes con canal alfa (RGBA) a partir de imágenes RGB.
- Segmentación dicotómica de sujetos y objetos con máscaras de alta calidad en bordes y detalles finos.
- Generación de máscaras alfa independientes, útiles para composición y postproceso.
- Funciona sobre fotografías y también sobre ilustración y personajes de anime (se muestran ejemplos generados con Krea 2 Turbo).
- Salida directa en PNG transparente (RGBA) en los ejemplos documentados.
- Integración nativa con ComfyUI mediante el nodo personalizado `ComfyUI-BEN3` y el nodo `BEN3 Model Loader`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Automatización de recortes para e-commerce: procesar lotes de fotos de producto para generar imágenes con fondo transparente listas para catálogo, aprovechando la calidad de borde del decoder multiescala.
- Postproducción fotográfica: extraer sujetos de retratos y composiciones para sustituir fondos en flujos de edición, usando la máscara alfa como capa independiente.
- Generación de assets para videojuegos e ilustración: recortar personajes de anime o arte conceptual para sprites, avatares o material promocional, un escenario cubierto por los ejemplos de la model card.
- Pipelines de diseño gráfico automatizados: integrar el modelo en ComfyUI junto con otros nodos (generación, upscaling, composición) para crear flujos end-to-end de creación de imágenes con fondo transparente.
- Preprocesado para otros modelos de visión: generar máscaras de sujeto que alimenten tareas posteriores de inpainting, matting o segmentación semántica.
- Moderación y anonimización de imágenes: aislar sujetos para censurar o sustituir regiones sensibles en flujos de revisión de contenido.
- Prototipado rápido en investigación de segmentación: usar los pesos abiertos como baseline para experimentos de DIS comparando con S3OD u otras arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (IoU, F-measure, S-measure, MAE) ni comparaciones numéricas con otros modelos de segmentación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al tratarse de un ViT-B/16 con decodificador DPT, el consumo es moderado; el repo pesa 0,7 GB y la variante FP16 reduce el footprint en disco y memoria.
- GPU recomendadas: los ejemplos de la model card se generaron en una GPU CUDA; no se especifica el modelo concreto. Por tamaño, debería ejecutarse en GPUs consumer modernas (RTX 3060 en adelante) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs con suficiente VRAM para un ViT-B; no se confirma el mínimo exacto.
- Opciones de despliegue: ComfyUI (nodo `ComfyUI-BEN3`, ComfyUI >= 0.21.0 recomendado); al ser pesos PyTorch (`state_dict`), puede cargarse con PyTorch directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BEN3 (esta ficha) | Segmentación DIS / background removal | DINOv3 ViT-B/16 | MIT + DINOv3 | Pesos abiertos en HF, integración ComfyUI | Multi-hipotesis MHFNet sobre S3OD |
| S3OD | Segmentación multi-hipotesis | no disponible en la información | MIT | GitHub `KupynOrest/s3od` | Base arquitectónica de BEN3 |
| BiRefNet | Background removal | no disponible en la información | no disponible | Cargador integrado en ComfyUI | Alternativa mencionada indirectamente por compartir carpeta de modelos |
| DINOv3 | Backbone visual (no segmentador) | ViT | DINOv3 License | `facebook/dinov3-vitb16-pretrain-lvd1689m` | Encoder usado por BEN3, no es un modelo de recorte |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La red de fusión MHFNet propietaria del servicio comercial BEN3 no esta incluida; los resultados pueden diferir de los del servicio de pago.
- La licencia es `mit-and-dinov3`: el uso y la redistribución estan sujetos también a la licencia DINOv3 de Meta, que incluye condiciones de redistribución (§1.b.i), reconocimiento para investigación (§1.b.ii) y restricciones de control de exportaciones (§1.b.v). Es imprescindible revisar `DINOV3_LICENSE.md` antes de un uso comercial.
- Riesgo de fallo en imágenes con sujetos ambiguos, fondos complejos o bordes muy finos (pelo, transparencias); no se documentan métricas de robustez.
- No se documentan sesgos específicos, pero como modelo de visión puede comportarse de forma desigual segun el tipo de imagen, iluminación o dominio.
- La carpeta `ComfyUI/models/background_removal/` se comparte con el cargador integrado de BiRefNet; hay que seleccionar los archivos BEN3 solo en `BEN3 Model Loader` para evitar conflictos.
- No se especifican requisitos mínimos de VRAM ni latencias, lo que dificulta el dimensionado en producción.
- El modelo se publicó en diciembre de 2026 y cuenta con pocas descargas (97) y likes (47); la validación comunitaria es todavía limitada.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- Repositorio GitHub de BEN3: https://github.com/PramaLLC/BEN3
- Nodo ComfyUI: https://github.com/yebisu0529-ship-it/ComfyUI-BEN3
- Sitio del autor: https://backgrounderase.com/
- Paper MHFNet (arXiv:2611.38399): https://arxiv.org/abs/2611.38399
- Paper S3OD (arXiv:2510.21605): https://arxiv.org/abs/2510.21605
- Repositorio S3OD: https://github.com/KupynOrest/s3od
- DPT (Intel ISL): https://github.com/isl-org/DPT
- DINOv3 (Meta AI): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI/blob/main/DINOV3_LICENSE.md
