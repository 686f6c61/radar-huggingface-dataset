# Yurup/open-body-tracker

## Resumen

open-body-tracker es un conjunto de modelos de estimación de pose humana desarrollado por Yurup (yuru-lab) que detecta 23 puntos clave del cuerpo completo en 2D y en 3D métrico a partir de una única cámara RGB. Incluye además un modelo complementario de manos (en fase beta) que predice 21 puntos por mano. Los pesos se distribuyen en formato ONNX y PyTorch, con variantes en FP32, FP16 e INT8 para CPU, y están pensados para ejecutarse tanto en servidor como en navegador mediante WebGPU.

La familia se organiza en dos líneas: los modelos de cuerpo (obt-body) con variantes ViT-S/14 y ViT-B/14, y el modelo de manos (obt-hand) en versión small. La versión por defecto, obt-body-v0.5.0-small con obt-hand-v0.5.2-small, prioriza la latencia (52 ms + 17 ms en CPU INT8 para una persona) mientras que obt-body-v0.4.0 con backbone ViT-B/14 ofrece la mayor precisión publicada (45,2 mm de PA-MPJPE en Harmony4D y 72,8 AP en COCO val2017).

El modelo resulta relevante porque combina reconstrucción 3D métrica relativa a la cadera, salida de puntos clave 2D con puntuaciones por articulación y un pipeline de inferencia ligero que cabe en CPU y en navegador, todo bajo licencia Apache-2.0. Está orientado a aplicaciones de captura de movimiento, análisis deportivo, ergonomía y realidad aumentada donde no se dispone de hardware especializado ni de múltiples cámaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14 en v0.5.0-small y v0.4.0-small; ViT-B/14 en v0.4.0) con cabeza de regresión de puntos clave 2D y 3D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija: crop 256×192 para cuerpo, 140×140 para mano) |
| Tipos de cuantizacion | FP32, FP16, INT8 (CPU) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (.onnx, -fp16.onnx, -int8.onnx) y PyTorch (.safetensors; el fichero v0.5.0 incluye el pase de manos) |

## Arquitectura y entrenamiento

La familia se basa en un Vision Transformer con parche de 14×14 que procesa un recorte de persona de 256×192 píxeles en RGB con valores 0–255 en float32. La salida incluye coordenadas 2D en píxeles del recorte (`xy`), una puntuación por articulación (`score`) y coordenadas 3D en metros relativas al punto medio de la cadera (`xyz`). Desde la versión v0.4.0, las coordenadas 3D en bruto usan el marco de rayos del recorte; la clase `PosePipeline(..., focal=focal_px)` las convierte a ejes de cámara. La versión v0.5.0-small añade además las salidas `hand_xy` y `hand_score`, que sirven para colocar los recortes de mano que consume el modelo de manos.

El modelo de manos (obt-hand-v0.5.2-small) toma un recorte de mano derecha de 140×140 píxeles (las manos izquierdas deben espejarse previamente) y devuelve `xy` en píxeles del recorte, `score` y `xyz` en metros relativos a la muñeca en el marco de rayos del recorte. La versión 0.5.2 tiene los mismos pesos que la 0.5.0 pero con el redimensionado de embeddings de posición precalculado, lo que permite ejecutarla en stacks WebGPU que no compilan el Resize bicúbico, con salidas idénticas. En cuanto a datos de entrenamiento, la model card indica que desde v0.5.0 las etiquetas de manos provienen de SAM 3D Body y se validaron con MediaPipe Hand Landmarker; no se especifica el número de tokens ni la composición completa del dataset, y no se documenta el uso de RLHF o DPO (no aplica a un modelo de regresión visual).

## Capacidades

- Estimación de pose humana de cuerpo completo con 23 puntos clave en 2D y 3D métrico desde una sola cámara RGB.
- Estimación de pose de manos con 21 puntos por mano (beta) mediante el modelo obt-hand, incluyendo posición 3D relativa a la muñeca.
- Puntuación de confianza por articulación (`score`), útil para filtrar detecciones poco fiables.
- Salida 3D en metros relativa al punto medio de la cadera, convertible a ejes de cámara mediante la focal conocida.
- Ejecución en navegador con WebGPU y en CPU con ONNX Runtime (variantes INT8).
- Integración con pipelines de vídeo multi-persona mediante recortes de persona (person boxes) y procesamiento por lotes (`N` en la dimensión de entrada).
- No incluye tool calling, function calling, razonamiento multi-paso ni capacidades de lenguaje; es un modelo puramente visual.

## Casos de uso

- Captura de movimiento sin marcadores: el modelo reconstruye 23 puntos clave en 3D métrico desde una sola cámara, suficiente para animación de avatares o análisis biomecánico básico en estudios sin equipamiento de captura dedicado.
- Análisis deportivo: con salidas 2D y 3D por fotograma y puntuaciones por articulación, se puede evaluar la postura de un atleta (por ejemplo, ángulos de rodilla o cadera) en secuencias de vídeo grabadas con un móvil.
- Ergonomía y prevención de riesgos laborales: detectar posturas forzadas en puestos de trabajo mediante una cámara fija, aprovechando la latencia de 52 ms en CPU INT8 para procesamiento en tiempo real.
- Realidad aumentada en navegador: la variante ONNX con WebGPU permite superponer un esqueleto 3D sobre el vídeo del usuario sin instalar software, útil para probadores virtuales o tutoriales interactivos.
- Interacción persona-ordenador: el modelo de manos (beta) aporta 21 puntos por mano para gestos, control por señas o interfaces sin contacto en aplicaciones web.
- Telemedicina y rehabilitación: seguimiento de rangos de movimiento articular en sesiones remotas, con la ventaja de que el modelo cabe en CPU y no requiere GPU en el equipo del paciente.
- Robótica e industria: estimación de la pose de operarios para seguridad en zonas de maquinaria, integrada en pipelines de vídeo con ONNX Runtime.
- Análisis de vídeo archivado: el pipeline acepta lotes de recortes y puede procesar secuencias largas en servidor con las variantes FP16 o INT8 según el compromiso latencia/precisión.

## Benchmarks y rendimiento

Datos publicados en la model card. La columna Harmony4D corresponde a la partición 06/16, reservada hasta fijar los modelos v0.4.0 y puntuada una sola vez por release. Los tiempos de CPU son para una persona en un Core i5-12600 con cuatro hilos de ONNX Runtime.

| Modelo | Manos | Harmony4D 06/16 PA-MPJPE | COCO val2017 clean AP | CPU INT8 |
|---|---|---:|---:|---:|
| obt-body-v0.5.0-small (ViT-S/14) + obt-hand-v0.5.2-small | 21 puntos por mano (beta) | 48,8 mm | 69,1 | 52 ms + 17 ms (ambas manos) |
| obt-body-v0.4.0 (ViT-B/14) | — | 45,2 mm | 72,8 | 120 ms |
| obt-body-v0.4.0-small (ViT-S/14) | — | 49,4 mm | 69,9 | 48 ms |

El modelo de manos no tiene cifras de precisión publicadas: el autor indica que no ha encontrado un benchmark público de manos cuya licencia permita publicar resultados. El ejemplo de la model card sobre un clip de ASPset-510 reporta 60 mm de PA-MPJPE con cajas de persona de ASPset y sin suavizado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 4,9 GB e incluye todas las variantes (FP32, FP16, INT8, PyTorch), por lo que cada modelo individual es mucho menor.
- Cabe en CPU: sí, con las variantes INT8 (52 ms para cuerpo y 17 ms para ambas manos en un Core i5-12600 con cuatro hilos).
- GPU recomendadas: no especificadas; al ser un ViT-S/14 o ViT-B/14 con entrada de 256×192, cualquier GPU consumer moderna (RTX 3060 o superior) debería ejecutarlo con holgura, aunque no se publican cifras de VRAM ni de throughput en GPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM; el dato concreto de VRAM no está disponible.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), WebGPU en navegador, PyTorch con los pesos .safetensors. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia: 52 ms (cuerpo, INT8 CPU) y 17 ms (ambas manos, INT8 CPU) para una persona; 120 ms para el ViT-B/14 en INT8 CPU. No se publican cifras de throughput por lotes ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parametros / backbone | Contexto / entrada | Precisión publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-body-tracker (obt-body-v0.4.0) | ViT-B/14 | crop 256×192 | 45,2 mm PA-MPJPE (Harmony4D), 72,8 AP (COCO) | Apache-2.0 | Hugging Face + GitHub |
| open-body-tracker (obt-body-v0.5.0-small) | ViT-S/14 | crop 256×192 | 48,8 mm PA-MPJPE (Harmony4D), 69,1 AP (COCO) | Apache-2.0 | Hugging Face + GitHub |
| MediaPipe Pose / Hand Landmarker | no disponible | imagen | no disponible en la información proporcionada | Apache-2.0 (MediaPipe) | Google |
| SAM 3D Body | no disponible | imagen | no disponible en la información proporcionada | no disponible | Meta |

No se dispone de datos comparativos directos con otros modelos de pose 3D en la información proporcionada; la comparación con MediaPipe y SAM 3D Body se limita a su mención como referencia en la model card (SAM 3D Body se usó para generar etiquetas de manos y MediaPipe Hand Landmarker para validarlas).

## Limitaciones y advertencias

- El modelo de manos está en fase beta y no tiene métricas de precisión publicadas; no debe usarse en producción crítica sin validación propia.
- La estimación 3D es relativa al punto medio de la cadera y al marco de rayos del recorte; requiere conocer la focal para convertirla a ejes de cámara, lo que introduce dependencia de la calibración.
- El rendimiento cae con oclusiones, recortes de persona imprecisos o cámaras muy alejadas; el ejemplo de ASPset reporta 60 mm de PA-MPJPE sin suavizado, un error considerable para aplicaciones de precisión milimétrica.
- No se documentan sesgos demográficos ni de condiciones de iluminación en la información disponible; conviene evaluar el modelo en la población y el entorno objetivo.
- Es un modelo puramente visual: no procesa lenguaje, no soporta tool calling y no tiene capacidades de razonamiento simbólico.
- La licencia Apache-2.0 permite uso comercial, pero la model card remite a las notas de licencia del repositorio para el historial y a NOTICE para créditos de terceros; conviene revisarlas antes de redistribuir.
- Las coordenadas 3D en bruto de v0.4.0 y posteriores usan el marco de rayos del recorte; un uso incorrecto del pipeline puede producir resultados en un sistema de referencia distinto al esperado.
- No se publican cifras de VRAM ni de throughput en GPU, lo que dificulta el dimensionado de despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Yurup/open-body-tracker
- Demo en navegador: https://yuru-lab.github.io/open-body-tracker/
- Código y quick start: https://github.com/yuru-lab/open-body-tracker
- Benchmarks y modelos anteriores: https://github.com/yuru-lab/open-body-tracker/blob/main/docs/MODELS.md
- Model card completa: https://github.com/yuru-lab/open-body-tracker/blob/main/MODEL_CARD.md
- Notas de licencia: https://github.com/yuru-lab/open-body-tracker/blob/main/docs/LICENSING.md
- Créditos de terceros: https://huggingface.co/Yurup/open-body-tracker/blob/main/NOTICE
- Checksums: https://huggingface.co/Yurup/open-body-tracker/blob/main/SHA256SUMS
- Código del pipeline de manos: https://github.com/yuru-lab/open-body-tracker/blob/main/src/open_body_tracker/hands.py
- Dataset ASPset-510: https://github.com/anibali/aspset-510
