# pyronear/skyseg

## Resumen

Skyseg es un modelo de segmentación semántica de cielo basado en U²-Netp (la variante reducida de U²-Net), empaquetado en formato ncnn con cuantización fp16. Lo mantiene Pyronear, una organización centrada en detección temprana de incendios forestales mediante cámaras, y su función es localizar la línea del horizonte (skyline) en la vista de una cámara para tareas de registro y calibración de inclinación dentro del ecosistema pyro-engine.

El modelo no ha sido entrenado por Pyronear: los archivos son copias byte a byte del repositorio de xiongzhu666 publicado en 2021, espejadas en Hugging Face para que los dispositivos de Pyronear no dependan de la disponibilidad del repositorio original. Es un modelo pequeño orientado a inferencia en dispositivos con recursos limitados, con entrada RGB de 384×384 y salida de probabilidad de cielo del mismo tamaño.

Su relevancia es acotada pero práctica: resuelve un problema concreto de visión por computador en pipelines de vigilancia forestal, con licencia MIT y despliegue ligero mediante ncnn. No es un modelo de propósito general ni un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U²-Netp (U²-Net reducida, red de segmentación con estructura U anidada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | fp16 (ncnn) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | MIT (copyright 2021 xiongzhu666) |
| Formato de pesos | ncnn (`skysegsmall_sim-opt-fp16.param` y `.bin`) |

## Arquitectura y entrenamiento

El modelo emplea U²-Netp, una versión compacta de U²-Net, una arquitectura de segmentación de objetos salientes con estructura en U anidada (nested U-structure) que combina bloques residuales dentro de un encoder-decoder multi-escala. La entrada es una imagen RGB de 384×384 reescalada al rango [0, 1], con blob de entrada `input.1` y blob de salida `1959`, que devuelve un mapa de probabilidad de cielo de 384×384.

Los datos de entrenamiento no han sido publicados por el autor original. No hay información sobre número de tokens, composición del dataset ni procesos de ajuste como RLHF o DPO, dado que no es un modelo de lenguaje. La innovación técnica relevante es el empaquetado en ncnn con cuantización fp16, que permite ejecutar la inferencia en dispositivos embebidos o de bajo consumo sin dependencias pesadas de frameworks de deep learning.

## Capacidades

- Segmentación binaria de cielo frente a no-cielo en imágenes RGB de 384×384.
- Localización de la línea del horizonte (skyline) en la vista de una cámara.
- Salida como mapa de probabilidad de cielo por píxel (384×384).
- Inferencia ligera en dispositivos mediante ncnn (fp16).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades.

## Casos de uso

- Registro y recorte de imagen en pyro-engine: el modelo proporciona la máscara de cielo para alinear y recortar la vista de la cámara antes de procesar el resto del pipeline de detección de humo.
- Calibración de inclinación (tilt) en localización de humo: la posición del skyline permite estimar la inclinación de la cámara y corregir la geometría de la escena.
- Detección temprana de incendios en cámaras fijas: al separar cielo de terreno, el pipeline puede restringir la búsqueda de penachos de humo a las zonas relevantes y reducir falsos positivos.
- Despliegue en dispositivos embebidos de vigilancia: el formato ncnn fp16 permite ejecutar la segmentación en hardware de bajo consumo sin GPU dedicada.
- Monitorización de condiciones de visibilidad: la proporción de cielo detectada puede usarse como señal auxiliar para detectar niebla, noche o cambios de encuadre.
- Preprocesado en sistemas de visión multi-cámara: la máscara de cielo sirve como paso previo común para normalizar vistas de múltiples cámaras antes de tareas de detección o clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es lo suficientemente pequeño para ejecutarse en CPU y dispositivos embebidos con ncnn.
- GPU recomendadas: no disponible; no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, aunque su despliegue previsto es en CPU o hardware embebido mediante ncnn.
- Opciones de despliegue: ncnn (formato nativo del modelo); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| pyronear/skyseg | U²-Netp | RGB 384×384 | MIT | ncnn fp16 | Hugging Face (espejo) |
| U²-Net original (xuebinqin) | U²-Net | RGB variable | Apache 2.0 | PyTorch | GitHub |
| Sky-Segmentation-and-Post-processing (xiongzhu666) | U²-Netp | RGB 384×384 | MIT | ncnn | GitHub (origen) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El skyline se coloca demasiado bajo en aproximadamente el 9 % de las imágenes de pose de Pyronear, especialmente en condiciones de noche o niebla.
- Los datos de entrenamiento no están publicados, por lo que se desconoce su composición y posibles sesgos.
- El modelo está especializado en segmentación de cielo; no es adecuado para otras tareas de visión ni para generación de texto.
- La licencia MIT permite uso comercial, pero el crédito de entrenamiento y pesos corresponde a xiongzhu666.
- Es un espejo de un repositorio de 2021; no hay garantía de mantenimiento ni de actualizaciones por parte del autor original.
- El repositorio en Hugging Face aparece con 0 descargas y 0 likes, y tamaño de repo de 0.0 GB, lo que sugiere que los archivos pueden no estar disponibles o el repositorio está vacío en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/pyronear/skyseg
- Repositorio original: https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing
- Commit espejado: https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing/tree/1f7811b32b64ddc957269defff84bc87a3f0b74f
- U²-Net: https://github.com/xuebinqin/U-2-Net
- Paper U²-Net: Qin et al., "U²-Net: Going Deeper with Nested U-Structure for Salient Object Detection", Pattern Recognition, vol. 106, 107404, 2020.
