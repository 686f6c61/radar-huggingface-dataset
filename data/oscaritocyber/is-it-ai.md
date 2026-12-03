# oscaritocyber/is-it-ai

## Resumen

Is It AI? es un clasificador de imágenes disenado para detectar contenido generado por IA y deepfakes, desarrollado por el usuario independiente oscaritocyber. Se trata de un fine-tuning completo del backbone DINOv3 ViT-S/16 de Meta (identificador `timm/vit_small_patch16_dinov3.lvd1689m`), un transformer de visión de 22,6 millones de parámetros. El modelo resuelve un problema concreto: ofrecer detección de imágenes sintéticas que se ejecuta íntegramente en el navegador mediante ONNX Runtime y WebGPU, sin subir imágenes a ningún servidor.

Su relevancia actual radica en la combinación de tamano reducido (0,2 GB de repositorio, 11,2 GFLOPs por vista, aproximadamente 1 segundo por imagen en CPU de portátil) con resultados reportados de detección superiores al 99 % sobre imágenes de GPT Image 2.5 no vistas durante el entrenamiento, manteniendo una tasa de falsos positivos del 2,56 % sobre el conjunto agregado de fotos reales. El modelo emplea una estrategia de multiple vista (hasta 7 recortes por imagen) y una prueba espectral de traza periódica de 2 píxeles para reforzar la decisión.

La licencia es la DINOv3 License de Meta, que restringe el uso a fines no comerciales, lo que limita su adopción en productos de producción. El proyecto se distribuye como extensión de navegador, código de entrenamiento e inferencia en un repositorio de GitHub, y no se ha publicado comparación con otros detectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 (Vision Transformer, patch 16, fine-tuning end-to-end) con cabeza de dos capas |
| Parametros totales | 22.574.849 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 256x256 px por vista) |
| Tipos de cuantizacion | ONNX en uint8 (normalización incluida en el grafo); pesos safetensors en PyTorch |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | dinov3-license (DINOv3 License de Meta, uso no comercial) |
| Formato de pesos | ONNX (`model.onnx`) y safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del backbone DINOv3 ViT-S/16 de Meta, un transformer de visión con parches de 16x16 píxeles, y se fine-tunea de extremo a extremo. La representación que alimenta la cabeza se construye tomando el token de clase de los bloques 3, 6, 9 y 12 junto con la media de los tokens de parche, lo que suma 1920 valores. Sobre esa representación se aplica una cabeza de dos capas con 512 unidades que produce un logit crudo por vista (no una probabilidad).

La inferencia agrega hasta 7 vistas por imagen: hasta 3 cuadrados completos redimensionados a 256 px y 4 recortes a resolución nativa. La imagen se marca como IA cuando la media de los logits supera un umbral predefinido (almacenado en `detector.json`) o cuando la prueba espectral de traza periódica de 2 píxeles resulta fuerte. El entrenamiento emplea más de 130.000 imágenes reales y 115.809 imágenes de IA con 161 etiquetas de generador, aplicando redimensionado, recorte, recompresión, desenfoque y nitidez sobre la marcha (aumentación on-the-fly). No se documenta en la información disponible el uso de RLHF ni DPO, algo esperable en un clasificador de visión.

## Capacidades

- Clasificación binaria de imágenes como generadas por IA o reales, con salida de logit crudo y decision por umbral.
- Detección de deepfakes y contenido sintético de múltiples generadores (GPT Image, Nano Banana, Midjourney, Qwen Image, FLUX, Grok Imagine, HiDream, Krea, entre otros).
- Detección de trazas periódicas de 2 píxeles mediante prueba espectral complementaria.
- Ejecución en navegador mediante ONNX Runtime y WebGPU, sin subida de imágenes a la nube.
- Agregación multi-vista (hasta 7 vistas) para robustez ante recortes y reescalados.
- Robustez parcial frente a recompresión JPEG (calidad 60) y reducción del lado corto a 512 px.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de visión).

## Casos de uso

- Verificación rápida en navegador: un usuario puede comprobar si una imagen recibida es sintética sin enviarla a terceros, gracias a la inferencia ONNX/WebGPU local y al tamano reducido del modelo.
- Extensión de navegador para marcado de contenido: integrada en el flujo de navegación, puede senalar imágenes generadas por IA en redes sociales o medios, usando la salida de logit y los umbrales de `detector.json`.
- Investigación en forense de imágenes: el código de entrenamiento e inferencia permite reproducir experimentos y analizar la prueba espectral de traza periódica sobre corpus propios.
- Filtrado preliminar en pipelines de curación de datasets: descartar candidatas sintéticas antes de anotación humana, aprovechando el bajo coste (11,2 GFLOPs por vista, ~1 s en CPU).
- Análisis de procedencia en periodismo y verificación de hechos: como indicio adicional (nunca como evidencia) al evaluar la autenticidad de una fotografía, con la advertencia de que "sin signos de IA" no implica autenticidad.
- Evaluación de robustez de generadores: comparar la tasa de detección entre generadores (GPT Image, Nano Banana, FLUX, etc.) para estudiar qué modelos dejan más rastros forenses.
- Docencia y demostraciones: ejemplo compacto de fine-tuning de DINOv3 y despliegue ONNX en navegador para cursos de visión por computador.

## Benchmarks y rendimiento

Porcentaje de imágenes marcadas como IA con umbrales fijados de antemano (imágenes de IA nunca vistas en entrenamiento):

| Conjunto de IA (no entrenado) | n | Original | JPEG q60 | Lado corto 512 |
|---|---:|---:|---:|---:|
| GPT Image 2.5 (bigr.cz) | 300 | 99,7 | 99,3 | 99,3 |
| GPT Image 2.5 (WonderLines) | 400 | 100 | 100 | 100 |
| GPT Image 2.5 (SynthID) | 20 | 90,0 | 90,0 | 90,0 |
| GPT Image 2.5 generado (MNW) | 123 | 96,7 | 96,7 | 94,3 |
| GPT Image 2.5 inpainted (MNW) | 117 | 76,9 | 29,1 | 34,2 |
| OpenFake Reddit | 387 | 95,3 | 94,3 | 96,9 |
| WasItAIGenerated, originales | 128 | 85,9 | 85,9 | 85,9 |

Falsos positivos sobre imágenes reales:

| Conjunto real | n | Original | JPEG q60 | Lado corto 512 |
|---|---:|---:|---:|---:|
| Fotos de móvil | 500 | 0,2 | 0,2 | 0,4 |
| WhatsApp, móviles no vistos | 300 | 0,0 | 0,0 | 0,3 |
| Fotos web | 300 | 1,7 | 3,0 | 2,3 |
| WasItAIGenerated, originales | 240 | 5,0 | 2,5 | 5,4 |
| Reddit | 294 | 7,5 | 4,4 | 11,6 |

Tasa agregada de falsos positivos sobre todas las imágenes reales: 2,56 %. En el benchmark frontier WasItAIGenerated (muestras pequenas de 3 a 14 imágenes por generador) se reportan tasas del 93-98 % para Nano Banana Pro, 100 % para Qwen Image 3, FLUX 3, HiDream O1, Krea 2 Turbo, MAI Image 2.5 y Kling Image v3, y 80-83 % para Seedream 5 Pro, Z-Image Turbo y Meta Muse. No se ha publicado comparación con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo ONNX en uint8 ocupa una fracción de los 0,2 GB del repositorio, por lo que cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de portátil (~1 s por imagen). Con WebGPU puede acelerarse en navegadores modernos.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en dispositivos de gama baja; también en CPU y en el navegador.
- Opciones de despliegue: ONNX Runtime (CPU/GPU/WebGPU), inferencia Python con `inference.py` (onnxruntime, numpy, pillow, opencv-python), extensión de navegador del repositorio de GitHub.
- Latencia y throughput estimados: aproximadamente 1 segundo por imagen en CPU de portátil; no se dispone de cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Ejecución local | Comparación de rendimiento |
|---|---|---|---|---|---|
| Is It AI? (este modelo) | 22,6 M | DINOv3 ViT-S/16 + cabeza + prueba espectral | dinov3-license (no comercial) | ONNX, navegador, CPU | 99 % en GPT Image 2.5 no visto; 2,56 % falsos positivos |
| Detector basado en CLIP (genérico) | ~150 M | Clasificador sobre embeddings CLIP | variable | sí | no disponible |
| Detector comercial en la nube | no disponible | Servicio propietario | propietaria | no | no disponible |

No se dispone en la información proporcionada de comparaciones directas con otros detectores de imágenes IA; el autor indica explícitamente que no ha realizado dicha comparación. Los datos de alternativas se marcan como no disponibles.

## Limitaciones y advertencias

- Pensado como indicio para uso personal, no comercial y de investigación; la DINOv3 License restringe el uso comercial.
- No es evidencia: no debe usarse para acusar a personas, moderar automáticamente ni tomar decisiones sobre individuos.
- Falla en muchas imágenes inpainted o parcialmente editadas, especialmente tras recompresión (detección del 29,1 % en GPT Image 2.5 inpainted con JPEG q60).
- "Sin signos de IA" no significa auténtico; los falsos negativos son posibles.
- Algunos generadores se detectan con menos frecuencia que los listados y los nuevos pueden pasar desapercibidos.
- Falsos positivos no despreciables en fotos web (1,7-3,0 %) y Reddit (4,4-11,6 %).
- Las muestras del benchmark frontier son muy pequenas (3-14 imágenes por generador), por lo que deben leerse como indicio, no como medición.
- La salida `score` es un logit crudo, no una probabilidad calibrada.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con fuentes concretas puede tener sesgo de dominio hacia los generadores y tipos de imagen representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oscaritocyber/is-it-ai
- Repositorio GitHub (extensión, entrenamiento, documentación): https://github.com/oscaritocyber/is-it-ai
- Documentación de datos de entrenamiento: https://github.com/oscaritocyber/is-it-ai/blob/main/docs/DATA.md
- Licencia DINOv3 de Meta: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Modelo base en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
- Dataset WasItAIGenerated frontier benchmark: https://huggingface.co/datasets/wasitaigeneratedcom/frontier-image-video-bench-2026-10
