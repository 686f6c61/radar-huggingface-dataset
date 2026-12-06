# RzRz-Dev/vggface2-arcface-resnet34

## Resumen

VGGFace2 ArcFace ResNet-34 es un encoder de reconocimiento y verificación facial desarrollado por RzRz-Dev. Se trata de una ResNet-34 entrenada desde cero sobre el conjunto de datos VGGFace2 con la función de pérdida ArcFace, cuyo objetivo es proyectar una cara alineada de 112×112 píxeles en un vector unitario de 512 dimensiones donde las caras de la misma persona quedan próximas y las de personas distintas, alejadas. El modelo resuelve la tarea de verificación 1:1 (¿son la misma persona?) y de identificación 1:N (¿a quién corresponde esta cara?), devolviendo embeddings comparables por similitud coseno.

El checkpoint publicado corresponde a un entrenamiento con 8.531 identidades (426.000 recortes, 50 imágenes por identidad), completado en aproximadamente 4,3 horas sobre una única RTX 3060 de 12 GB. Es relevante por su ligereza (repo de 0,1 GB) y por documentar de forma transparente el protocolo de evaluación y los umbrales operativos, algo poco habitual en modelos de esta categoría.

No obstante, se trata de un modelo de carácter investigador y demostrativo, no de un sistema biométrico de producción: carece de detección de vida y sus pesos derivan de VGGFace2, cuyo uso está restringido a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN, encoder de caras) |
| Parametros totales | no disponible (consultar `model_summary.txt` del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 112×112×3) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch float32; no se publican variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (modelo de visión facial) |
| Licencia | other (derivada de VGGFace2, uso exclusivamente de investigación) |
| Formato de pesos | `encoder.pt` (state_dict de PyTorch) + `model.py` para reconstruir la red |

## Arquitectura y entrenamiento

La red es una ResNet-34 que actúa como extractor de características y produce un embedding de 512 dimensiones normalizado a norma unitaria. La entrada es una cara RGB alineada a la plantilla ArcFace de 112×112; la normalización aplicada es `(x - 127.5) / 128.0`. El entrenamiento emplea la pérdida ArcFace con margen m=0.5 y escala s=64, con warm-up del margen, optimizador SGD (momentum 0.9), weight decay 5e-4, learning rate 0.03, scheduler de warm-up más coseno, precisión mixta (AMP), batch de 128 y 18 épocas con early stopping sobre AUC de validación. El pico de VRAM durante el entrenamiento fue de 3,0 GiB.

El modelo liberado se entrenó con 8.531 identidades (426.000 recortes, 50 imágenes por identidad), aunque el linaje reportado de la ejecución de referencia usó 5.900 identidades y 295.000 imágenes. La alineación facial forma parte del contrato del modelo: se especifican cinco puntos de referencia para 112×112 (ojo izquierdo en (38,29, 51,70), ojo derecho en (73,53, 51,50), nariz en (56,03, 71,74), comisura izquierda en (41,55, 92,37) y comisura derecha en (70,73, 92,20)); usar otra alineación degrada la precisión de forma silenciosa.

## Capacidades

- Extracción de embeddings faciales de 512 dimensiones a partir de caras alineadas de 112×112.
- Verificación 1:1 mediante similitud coseno con umbral operativo (0,2517 para FAR = 1 %).
- Identificación 1:N en conjunto cerrado (rank-1 del 98,5 % sobre 200 identidades con galería de 4 fotos).
- Reconocimiento facial en imágenes RGB estáticas; no procesa vídeo de forma nativa ni secuencias temporales.
- No soporta tool calling, function calling ni razonamiento multi-step: es un encoder de visión, no un modelo generativo.
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No incluye detección de vida (liveness), visión genérica, audio ni modo de razonamiento.

## Casos de uso

- Verificación de identidad en aplicaciones de investigación: comparar el embedding de una selfie con el de una foto de referencia y aceptar si la similitud coseno supera 0,2517, con la advertencia de que no hay detección de vida y no debe usarse como control de acceso real.
- Docencia y trabajos de fin de grado sobre métricas biométricas: el modelo sirve para reproducir curvas ROC, calcular TAR/FAR y estudiar el efecto del umbral sobre un dataset de test independiente.
- Prototipado de pipelines de alineación facial: validar que la alineación a la plantilla ArcFace de cinco puntos es correcta antes de integrar un encoder mayor o comercial.
- Agrupación (clustering) de rostros en un archivo fotográfico de investigación: generar embeddings de todas las caras y agrupar por similitud coseno para organizar colecciones de estudio.
- Evaluación comparativa de encoders ligeros: usar el modelo como línea base de 0,1 GB frente a alternativas más pesadas en experimentos de verificación con VGGFace2.
- Demostraciones educativas de sesgo demográfico: el desglose por género publicado (TAR masculino 87,8 % / FAR 1,20 % frente a TAR femenino 84,4 % / FAR 2,02 %) permite ilustrar cómo un umbral global produce tasas de error desiguales entre grupos.

## Benchmarks y rendimiento

Protocolo de evaluación: 40.000 pares de las 500 identidades de test reservadas de VGGFace2 (20.000 del mismo sujeto, 20.000 de sujetos distintos), nunca vistas en entrenamiento.

| Identidades de entrenamiento | AUC | TAR @ FAR 1 % | FRR @ FAR 1 % | TAR @ FAR 0,1 % | Precisión máxima |
|---|---|---|---|---|---|
| 900 | 0,9462 | 63,7 % | 36,3 % | 40,7 % | 87,8 % |
| 5.900 | 0,9718 | 83,1 % | 16,9 % | 72,1 % | 92,6 % |
| 8.531 (checkpoint liberado) | 0,9758 | 86,4 % | 13,6 % | 77,2 % | 93,6 % |

Identificación en conjunto cerrado (200 identidades, galería de 4 fotos): rank-1 del 98,5 %, rank-5 del 98,5 %. Umbral operativo para FAR = 1 %: 0,2517 (86,4 % de intentos genuinos aceptados, 1,00 % de intentos impostores aceptados). Desglose por género con el mismo umbral global: TAR masculino 87,8 % / FAR 1,20 %; TAR femenino 84,4 % / FAR 2,02 %.

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: muy reducida; el entrenamiento con batch 128 alcanzó un pico de 3,0 GiB, por lo que la inferencia en float32 con lotes pequeños cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM; incluso en CPU es viable para demostraciones.
- Opciones de despliegue: PyTorch nativo con `model.py` y `encoder.pt`; no se publican exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos generativos, no aplicables aquí).
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento completo de 18 épocas sobre 426.000 recortes en una RTX 3060 en 4,3 horas sugiere una capacidad de procesamiento de decenas de miles de imágenes por hora en inferencia, pero no se publica una medición directa.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. Como referencia de categoría, los encoders faciales habituales (ArcFace con ResNet-100, MobileFaceNet, AdaFace) se entrenan sobre datasets de mayor escala como MS1M o Glint360K y suelen publicar resultados en LFW, CFP-FP o IJB-C; este modelo solo reporta métricas sobre el conjunto de test de VGGFace2, por lo que una comparación directa exigiría reevaluar todos los modelos bajo el mismo protocolo.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| VGGFace2 ArcFace ResNet-34 (este) | no disponible | 112×112 | other (investigación) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de detección de vida: una foto impresa o la reproducción en pantalla de una persona enrolada sería aceptada por el sistema.
- Sesgo demográfico medido solo por género: la brecha entre TAR masculino (87,8 %) y femenino (84,4 %), junto con FAR de 1,20 % frente a 2,02 %, demuestra que el sistema no es uniforme entre grupos. Edad, pose y tono de piel no están etiquetados en VGGFace2, por lo que su comportamiento en esos grupos no está medido.
- Escala limitada: 8.531 identidades con solo 50 imágenes cada una (426.000 de los 3,14 millones de recortes disponibles).
- Umbral único global evaluado sobre pares muestreados aleatoriamente, que son más fáciles que las consultas reales; el rendimiento en producción sería inferior.
- Ruido de etiquetas en VGGFace2, que infla ligeramente las tasas de error reportadas.
- La alineación facial es parte del contrato del modelo: usar otra plantilla de cinco puntos degrada la precisión sin aviso.
- Licencia restrictiva: los pesos derivan de VGGFace2, distribuido solo para investigación; se prohíbe expresamente el uso en vigilancia, seguimiento de identidad o cualquier aplicación que decida derechos de las personas. Solo investigación, docencia y demostración.
- El autor declara explícitamente que no es un sistema biométrico de producción.
- Riesgo de alucinación: no aplica (no es un modelo generativo), pero sí existe riesgo de falsos positivos y falsos negativos según el umbral elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RzRz-Dev/vggface2-arcface-resnet34
- Repositorio de código: https://github.com/RzRz-dev/ai_project_face_recognition
- Dataset VGGFace2 (referencia del autor, sin enlace directo en la model card): no disponible
