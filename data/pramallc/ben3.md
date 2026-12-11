# PramaLLC/BEN3

## Resumen

BEN3 (Background Erase Network 3) es un modelo de segmentación de primer plano y eliminación de fondos para imágenes y vídeo, desarrollado por Prama LLC bajo la marca BackgroundErase. Se distribuye como un generador de segmentación multi-hipótesis construido sobre un codificador visual DINOv3, y está pensado para producir máscaras de alta calidad con buena preservación de detalles finos, además de soportar procesamiento por lotes, generación de vídeo con transparencia y sustitución de fondo.

El modelo se publica en dos variantes: una versión abierta (este repositorio, con pesos, código de inferencia y pipeline de imagen y vídeo bajo licencia MIT) y una versión comercial completa que incorpora una red propietaria de fusión multi-hipótesis (MHFNet) que no se incluye en la release pública. Por tanto, el repositorio abierto contiene el generador, pero no la etapa de fusión que mejora la calidad de los bordes y los detalles.

Es relevante ahora porque combina un encoder de última generación (DINOv3) con un esquema de múltiples hipótesis de máscara y ranking de logits, y porque ofrece exportación a ONNX con batch dinámico y soporte de vídeo transparente (VP9 WebM), lo que facilita su integración en pipelines de producción tanto en GPU como en entornos con ONNX Runtime. El repositorio ocupa 1,4 GB y acumula más de 500 likes y unas 2.000 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de segmentación multi-hipótesis sobre encoder visual DINOv3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024×1024 en ONNX) |
| Tipos de cuantizacion | FP32 (grafo ONNX publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`ben3.safetensors`), PyTorch (`ben3.pth`), ONNX (`ben3.onnx`) |

## Arquitectura y entrenamiento

BEN3 es un modelo de segmentación de imágenes, no un modelo de lenguaje. Su diseño se apoya en un codificador visual DINOv3 y en un generador que produce varias hipótesis de máscara de primer plano junto con logits de ranking que permiten seleccionar o combinar las propuestas. La variante ONNX publicada es un grafo FP32 que acepta un lote dinámico de imágenes RGB de 1024×1024 en formato `[B, 3, H, W]` escaladas a `[0, 1]`, y devuelve tres máscaras de primer plano junto con sus logits de ranking.

La arquitectura completa de referencia, MHFNet, añade una red de fusión multi-hipótesis que combina las propuestas del generador para refinar bordes y preservar detalles finos. Esa red de fusión es propietaria y no está incluida en este repositorio: la release abierta contiene únicamente el generador. En la model card no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de visión); esos datos figuran como no disponibles.

## Capacidades

- Segmentación de primer plano en imágenes individuales, devolviendo primer plano recortado y máscara.
- Inferencia por lotes sobre listas de imágenes.
- Segmentación de vídeo con salida en WebM VP9 transparente o MP4 con fondo sólido configurable.
- Conservación de audio en la salida de vídeo (requiere `ffmpeg` y `ffprobe`).
- Sustitución de fondo mediante valor RGB sólido.
- Generación de múltiples hipótesis de máscara con ranking por logits (tres máscaras en la salida ONNX).
- Exportación e inferencia vía ONNX Runtime con batch dinámico.
- Integración con el ecosistema PyTorch mediante `pytorch_model_hub_mixin` (`from_pretrained`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Eliminación de fondos en estudios fotográficos: el modelo genera primer plano y máscara en una sola pasada, lo que permite automatizar el recorte de catálogos de producto y mantener los bordes finos gracias al encoder DINOv3.
- Producción de vídeo con transparencia: `segment_video` con `webm=True` y `add_audio=True` genera clips VP9 con canal alfa y audio conservado, útiles para composición en editores de vídeo o para overlays en directo.
- Sustitución de fondo en tiempo de producción: la salida MP4 con `rgb_value` configurable permite cambiar el fondo por un color corporativo sin postprocesado adicional.
- Procesamiento por lotes de imágenes: la inferencia por lotes (`model.inference(images)`) encaja en pipelines de enriquecimiento de datasets o de preprocesado masivo de imágenes para entrenamiento de otros modelos.
- Integración en aplicaciones de escritorio o servidor sin GPU dedicada: el grafo ONNX FP32 con batch dinámico puede ejecutarse con ONNX Runtime, lo que facilita el despliegue en entornos con CPU o aceleradores variados.
- Automatización de flujos de diseño gráfico: la combinación de máscara y primer plano recortado permite insertar sujetos en plantillas, maquetas o composiciones publicitarias de forma programática.
- Extracción de sujetos para realidad aumentada o videoconferencia: la segmentación de vídeo con fondo sólido o transparente sirve como base para sustituir el fondo en tiempo de emisión, aunque la latencia dependerá del hardware.

## Benchmarks y rendimiento

La model card incluye resultados del framework de investigación MHFNet en el benchmark DIS5K (DIS-TE1–4, 2.000 imágenes de test). El autor advierte explícitamente que estos resultados corresponden a MHFNet y no al generador BEN3 publicado en este repositorio.

| Método | Weighted F ↑ | Max F ↑ | MAE ↓ | S-measure ↑ | Mean E-measure ↑ |
|:---|:---:|:---:|:---:|:---:|:---:|
| IS-Net | 0.725 | 0.799 | 0.070 | 0.819 | 0.858 |
| InSPyReNet | 0.838 | 0.891 | 0.039 | 0.900 | 0.922 |
| BiRefNet | 0.858 | 0.900 | 0.035 | 0.901 | 0.934 |
| GenPercept | 0.856 | 0.875 | 0.036 | 0.885 | 0.939 |
| MVANet | 0.861 | 0.908 | 0.035 | 0.904 | 0.938 |
| DiffDIS | 0.892 | 0.911 | 0.027 | 0.905 | 0.951 |
| PDFNet-L | 0.876 | 0.915 | 0.0 (truncado en la información disponible) | no disponible | no disponible |

Además, la model card indica que la fusión multi-hipótesis de MHFNet mejora el weighted F-measure de 0,8915 a 0,9054 y reduce el MAE de 0,0277 a 0,0255 frente a la selección de una sola hipótesis del mismo generador reentrenado. No se publican métricas específicas del generador BEN3 abierto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 1,4 GB y el grafo ONNX es FP32 con entrada de 1024×1024 y batch dinámico; el consumo real dependerá del tamaño del lote y del backend.
- GPU recomendadas: no especificadas por el autor. El ejemplo de la model card usa `device="cuda"` sin indicar modelo concreto; por el tamaño del repo, es razonable esperar que quepa en GPU de consumo, pero no hay confirmación oficial.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: paquete Python `ben3` instalable desde GitHub (`pip install git+https://github.com/PramaLLC/BEN3.git`), carga directa de `ben3.safetensors` o `ben3.pth`, y ONNX Runtime para el grafo `ben3.onnx`.
- Dependencias externas: `ffmpeg` y `ffprobe` para salida WebM transparente y muxing de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparativa se basa en los métodos incluidos en la tabla de benchmarks de la model card (DIS5K). No se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

| Modelo | Weighted F ↑ (DIS-TE) | MAE ↓ | Licencia | Disponibilidad |
|:---|:---:|:---:|:---|:---|
| BEN3 (generador abierto) | no disponible | no disponible | MIT | Hugging Face, GitHub, ONNX |
| MHFNet (referencia del autor) | 0.9054 | 0.0255 | propietaria (no publicada) | solo vía API o licencia on-device |
| BiRefNet | 0.858 | 0.035 | no disponible | no disponible |
| InSPyReNet | 0.838 | 0.039 | no disponible | no disponible |
| DiffDIS | 0.892 | 0.027 | no disponible | no disponible |

## Limitaciones y advertencias

- La release abierta no incluye la red de fusión multi-hipótesis (MHFNet), por lo que la calidad de segmentación del modelo público es inferior a la del modelo comercial completo.
- Los benchmarks publicados corresponden a MHFNet, no al generador BEN3 abierto; no deben atribuirse al modelo descargable.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni evaluación de robustez ante distintos tipos de imagen.
- Riesgo de fallos en bordes finos, objetos translúcidos, pelo o fondos con bajo contraste, habitual en modelos de segmentación dicotómica; no cuantificado en la información disponible.
- La licencia MIT permite uso comercial del código y pesos publicados, pero la variante completa y la red de fusión están sujetas a licencia propietaria y a contacto comercial.
- La salida de vídeo transparente depende de `ffmpeg` y `ffprobe`; sin ellos no se puede generar WebM con alfa ni conservar audio.
- El modelo no procesa lenguaje ni admite instrucciones textuales; su ámbito es exclusivamente visual.
- No se especifican requisitos mínimos de hardware ni latencias, lo que dificulta planificar despliegues en producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PramaLLC/BEN3
- Repositorio GitHub: https://github.com/PramaLLC/BEN3/
- Paper arXiv (BEN3): https://arxiv.org/abs/2611.38399
- Paper arXiv adicional: https://arxiv.org/abs/2510.21605
- Sitio web: https://backgrounderase.com/
- Documentación de la API: https://backgrounderase.com/docs
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/PramaLLC/BEN3
- Vídeo demo en YouTube: https://www.youtube.com/watch?v=zXS0MacHUfs
- Contacto comercial: sales@backgrounderase.com
