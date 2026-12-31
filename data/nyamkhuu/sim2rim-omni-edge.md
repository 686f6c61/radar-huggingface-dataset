# nyamkhuu/sim2rim-omni-edge

## Resumen

Sim2Rim-Omni v2 (identificador `nyamkhuu/sim2rim-omni-edge`) es un modelo de percepción visual multitarea y en tiempo real para baloncesto, desarrollado por el usuario nyamkhuu. Combina una columna vertebral compartida DINOv3 ConvNeXt-Tiny a resolución 512×288 con un tallo de movimiento de alta resolución (640×384) y una memoria recurrente ConvGRU para el seguimiento temporal del balón.

Su rasgo diferencial es que se ha entrenado íntegramente con datos sintéticos (10 horas de renders de Blender del conjunto Sim2Rim), sin anotaciones reales de baloncesto, y se evalúa en modo zero-shot sobre retransmisiones reales de la NBA. En una sola pasada de streaming predice simultáneamente 57 puntos clave de pista y aro, detección libre de NMS de jugadores, árbitros, aro y balón (64 consultas tipo DETR) y el portador del balón, además de un seguimiento temporal del balón con memoria espacial.

Es relevante porque demuestra que el sim-to-real funciona en analítica deportiva con un modelo compacto (32,7 millones de parámetros, 125 MB en safetensors) que alcanza 33,5 FPS en BF16 sobre una NVIDIA L4 y más de 30 FPS en WebGPU en navegador, lo que abre la puerta a despliegues en edge y en cliente sin infraestructura pesada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv3 ConvNeXt-Tiny (backbone compartido) + tallo de movimiento de alta resolución + cabezas multitarea (heatmap de puntos clave, Box-DETR sin NMS con 64 consultas, cabeza de portador) + ConvGRU recurrente para memoria temporal del balón |
| Parámetros totales | 32.742.444 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión en streaming; ventana temporal de 3 fotogramas a 30 FPS más memoria ConvGRU actualizada a 3 Hz con BPTT de T=8, es decir, 2,67 s) |
| Tipos de cuantización | FP32 (ONNX), Safe-FP16 (ONNX para WebGPU), BF16 (PyTorch); no se documentan cuantizaciones de menor precisión (INT8/INT4) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch/Transformers), ONNX FP32, ONNX Safe-FP16, subgrafo ONNX `ball_step_fp16.onnx` |

## Arquitectura y entrenamiento

El modelo parte de un backbone DINOv3 ConvNeXt-Tiny que opera a 512×288 píxeles y alimenta tres cabezas especializadas. La primera produce un heatmap de 72×128 con 57 puntos clave de pista y aro, destilado de un especialista de pista de 512×288, orientado a calibración de cámara y homografía 3D. La segunda es un Box-DETR sin NMS con 64 consultas sobre tokens multiescala de 18×32 y 9×16, que detecta jugador, árbitro, aro y balón, e incorpora una cabeza por consulta de confianza de portador del balón (`det_holder_scores`). La tercera es un rastreador temporal del balón que combina señales de movimiento de TrackNetV4/TOTNet en 3 fotogramas a 30 FPS con una memoria espacial ConvGRU condicionada por la visibilidad (`mem_h` de forma [1, 32, 48, 80]) y por un `holder_map`.

El entrenamiento se realizó al 100 % con renders sintéticos de Sim2Rim (10 horas de Blender), sin anotaciones reales. La fase B añade entrenamiento temporal con BPTT de T=8 (2,67 s) y aumento de datos con apagones del balón de varios segundos a prueba de atajos, lo que mejora la recuperación tras oclusiones prolongadas. No se documenta el uso de RLHF o DPO, algo esperable en un modelo de percepción.

## Capacidades

- Extracción de características de imagen y percepción visual multitarea en una sola pasada de streaming.
- Detección de 57 puntos clave de pista y aro con heatmap de 72×128 para calibración de cámara y homografía 3D.
- Detección de objetos sin NMS (jugador, árbitro, aro y balón) con 64 consultas DETR y puntuaciones por clase.
- Identificación del portador del balón mediante `det_holder_scores` por consulta.
- Seguimiento temporal del balón de largo alcance con señales de movimiento de 3 fotogramas y memoria ConvGRU actualizada a 3 Hz.
- Estimación de visibilidad del balón con cuatro estados: fuera de cuadro, visible nítido, borroso y ocluido.
- Procesamiento en tiempo real: 29,8 ms (33,5 FPS) en BF16 sobre NVIDIA L4 y más de 30 FPS en WebGPU en navegador.
- Ejecución en cliente web mediante ONNX Safe-FP16 y el subgrafo ligero `ball_step_fp16.onnx` de 0,57 MB.
- No dispone de capacidades de texto, tool calling, agentes, audio ni visión genérica más allá de la tarea de percepción deportiva.

## Casos de uso

- Analítica de retransmisiones NBA en directo: el modelo procesa el vídeo a más de 30 FPS y devuelve cajas de jugadores, árbitros, aro y balón, además del portador, lo que permite generar estadísticas en tiempo real sin anotadores humanos.
- Calibración automática de cámara y homografía: los 57 puntos clave de pista permiten estimar la transformación entre la imagen y el plano del campo para proyectar posiciones a coordenadas reales y calcular distancias o zonas.
- Seguimiento del balón en streaming con oclusiones: la memoria ConvGRU y las señales de movimiento mantienen el balón localizado tras apagones controlados de 1,33 s, útil para resúmenes automáticos y detección de posesiones.
- Detección de eventos y posesión: la cabeza de portador y las cajas detectadas permiten segmentar posesiones, tiros y pérdidas sin modelos adicionales, simplificando el pipeline.
- Aplicaciones web interactivas en navegador: el ONNX Safe-FP16 y el subgrafo de 0,57 MB permiten ejecutar el rastreo del balón en WebGPU a 30+ FPS en el cliente, por ejemplo en visores de vídeo con superposiciones.
- Entrenamiento y evaluación de sistemas sim-to-real: el modelo sirve como referencia para pipelines que sustituyen anotaciones reales por renders sintéticos, replicable en otras ligas o deportes.
- Control y arbitraje asistido en edge: al caber en GPU de consumo y en L4, se puede desplegar en instalaciones locales con latencia de 29,8 ms por fotograma para asistencia en pista.

## Benchmarks y rendimiento

Resultados zero-shot sobre vídeo real de NBA y baloncesto profesional, entrenados solo con renders sintéticos:

| Benchmark (zero-shot real) | Omni v1 (384×224) | Omni v2 (512×288 + ConvGRU) | Delta |
|---|---:|---:|---:|
| Roboflow-33 NBA Court (valid) error mediano | 5,85 px | 4,42 px | -1,43 px (-24,4 %) |
| Roboflow-33 NBA Court (valid) PCK@5px / PCK@10px | 42,9 % / 73,1 % | 55,4 % / 81,1 % | +12,5 % / +8,0 % |
| Roboflow-33 NBA Court (test) error mediano | ~6,1 px | 4,76 px (PCK@10 80,1 %, PCK@20 92,7 %) | — |
| Roboflow Real NBA Player AP@50 (valid / test) | 80,3 % / 85,7 % | 82,5 % / 86,5 % | +2,2 % / +0,8 % |
| Roboflow Real NBA Referee AP@50 (valid) | 54,3 % | 57,4 % | +3,1 % |
| Roboflow Real NBA Rim AP@50 (valid / test) | 42,7 % / 42,2 % | 73,1 % / 68,7 % | +30,4 % / +26,5 % |
| Real NBA Streaming `suns_mavs_18s` (540 fotogramas) | 100 % lock · 87 % ball | 100 % lock · 98,2 % ball · 72,6 % holder | +11,2 % ball recall |
| Real NBA Streaming `celtics_knicks_720p` (238 fotogramas) | — | 100 % lock · 96,2 % ball · 78,2 % holder | — |
| Real NBA Streaming `tvdl-x-media-1080p` (540 fotogramas) | — | 93,7 % lock · 94,5 % ball · 95,7 % holder | — |

Validación sintética y ablación de oclusión prolongada:

| Métrica | Fase A (paso único) | Fase A+B (v2 + ConvGRU BPTT) |
|---|---:|---:|
| Sim Val Court RF-33 PCK@5px (mediana) | 93,7 % (1,6 px) | 93,7 % (1,6 px), congelado |
| Sim Val Detection mAP@50 (P / R / Rim / Ball) | 91,6 % (96,8 / 95,5 / 93,4 / 80,6) | 91,6 %, congelado |
| Sim Val Ball-Holder Top-1 Accuracy | 90,5 % | 90,5 %, congelado |
| Sim Val Visible Ball Acc@10px (mediana) | 97,9 % (0,9 px) | 97,7 % (0,9 px) |
| Sim Val Natural Occluded Ball Acc@20px | 80,9 % | 83,3 % (+2,4 %) |
| Apagón controlado de 1,33 s (130×150 px, offset aleatorio + distractor) | 6,4 % (64,4 px mediana) | 42,3 % (26,4 px mediana, +12,6 % sobre sin memoria) |

Latencia medida: 29,8 ms por fotograma (33,5 FPS) en BF16 sobre NVIDIA L4. No se han publicado resultados de benchmarks en la información disponible para otras tareas (MMLU, HumanEval, GSM8K no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-1 GB en FP32/BF16 dado el tamaño de 125 MB de pesos más activaciones; el ONNX Safe-FP16 ocupa 62,7 MB y el subgrafo de rastreo 0,57 MB.
- GPU recomendadas: NVIDIA L4 (33,5 FPS en BF16, dato publicado), H100, A100 o RTX 4090 para mayor margen; también puede ejecutarse en GPU de consumo como RTX 3060 o superior.
- Cabe en GPU de consumo y en clientes web con WebGPU (30+ FPS en navegador con Safe-FP16 y `ball_step_fp16.onnx`), así como en CPU con latencia mayor no documentada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` en PyTorch, ONNX Runtime (FP32 o Safe-FP16) y WebGPU en navegador; no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 29,8 ms por fotograma y 33,5 FPS en BF16 sobre L4; más de 30 FPS en WebGPU. La actualización de memoria ConvGRU se realiza cada 10 fotogramas a 30 FPS (3 Hz).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento zero-shot real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sim2Rim-Omni v2 (`nyamkhuu/sim2rim-omni-edge`) | 32,7 M | 3 fotogramas + memoria ConvGRU (T=8, 2,67 s) | Court 4,42 px mediano (valid), Player AP@50 82,5 %, Rim AP@50 73,1 % | Apache-2.0 | Hugging Face, ONNX + WebGPU |
| Sim2Rim-Omni v1 | No disponible | No disponible (sin ConvGRU) | Court 5,85 px mediano, Player AP@50 80,3 %, Rim AP@50 42,7 % | No disponible | No disponible en esta ficha |
| Modelos de rastreo de balón tipo TrackNet/TOTNet | No disponible | Ventana de fotogramas variable | No disponible | No disponible | No disponible |
| Detectores y estimadores de pose genéricos (YOLO, DINO) | No disponible | No aplica (sin memoria temporal) | No disponible para las métricas NBA de esta ficha | No disponible | No disponible |

No se dispone en la información proporcionada de comparativas con otros modelos de analítica deportiva de la misma categoría más allá de la evolución v1 frente a v2.

## Limitaciones y advertencias

- Entrenado exclusivamente con renders sintéticos: el rendimiento zero-shot real depende de la similitud entre el render y la retransmisión; el propio modelo reporta diferencias entre escenas (94,5 % a 98,2 % de balón según el partido).
- Sesgo de dominio: los datos sintéticos de Sim2Rim y los benchmarks de Roboflow-33 pueden no cubrir todas las ligas, cámaras, iluminaciones o formatos de plano que se encuentren en producción.
- Riesgo de alucinación en detección: las cajas y puntuaciones del DETR pueden producir falsos positivos en escenas con oclusiones densas o fuera del dominio de entrenamiento.
- Limitación temporal: la memoria ConvGRU se actualiza a 3 Hz, de modo que movimientos rápidos o apagones muy prolongados pueden degradar el seguimiento; el rendimiento en apagón controlado de 1,33 s es del 42,3 %, no completo.
- Dependencia de `trust_remote_code=True` con código personalizado (`modeling_sim2rim_omni.py`, `configuration_sim2rim_omni.py`): habría que revisar su calidad y mantenimiento antes de desplegar en producción.
- Modelo de un solo autor con 67 descargas y 1 like: no hay evidencia de comunidad amplia ni de mantenimiento continuado.
- Sin capacidades de texto ni multilingües: no sirve para otras tareas más allá de la percepción deportiva.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; conviene verificar la licencia de los datos sintéticos Sim2Rim y de los benchmarks utilizados.
- Los requisitos de hardware en GPU de consumo y CPU no están medidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyamkhuu/sim2rim-omni-edge
- Repositorio y assets del modelo (contact sheets, archivos ONNX y safetensors): incluidos en el repositorio de Hugging Face del modelo
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
