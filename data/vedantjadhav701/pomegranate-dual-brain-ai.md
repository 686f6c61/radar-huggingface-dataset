# vedantjadhav701/pomegranate-dual-brain-ai

## Resumen

Pomegranate Dual-Brain AI es un sistema robótico de percepción y control desarrollado por Vedant Jadhav y publicado bajo el identificador `vedantjadhav701/pomegranate-dual-brain-ai`. No se trata de un modelo de lenguaje único, sino de una arquitectura compuesta por dos subsistemas: un detector de objetos YOLOv8s entrenado sobre imágenes de huertos de granado y un supervisor cognitivo basado en Qwen2.5-3B-Instruct ajustado con LoRA para tareas de dosificación agrícola y verificación de seguridad. El objetivo es habilitar la verificación autónoma de cultivos, la localización de profundidad monocular en 3D, la planificación de brazos de 6 grados de libertad sin colisiones y la dosificación de fertilizante líquido de precisión.

La relevancia del proyecto radica en su planteamiento de "doble cerebro": un sistema 1 rápido (CNN a más de 30 Hz) para reflejos perceptivos y un sistema 2 cognitivo (SLM a 1-2 Hz) para supervisión y razonamiento de seguridad. Esta separación de frecuencias es coherente con las arquitecturas de control robótico que combinan percepción reactiva y planificación deliberativa. El repositorio ocupa 41,3 GB e incluye pesos en PyTorch, ONNX y GGUF, con 494 millones de parámetros reportados en safetensors (correspondientes al componente Qwen2.5-3B fusionado, aunque la cifra declarada no coincide con los 3B nominales del modelo base).

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la documentación disponible es escasa en cuanto a detalles de entrenamiento, composición del dataset y evaluación del componente lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual: YOLOv8s (CNN, sistema 1) + Qwen2.5-3B-Instruct con LoRA (SLM, sistema 2) |
| Parametros totales | 494.032.768 (safetensors); Qwen2.5-3B nominal no confirmado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se incluyen pesos GGUF y ONNX, pero sin detallar variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), ONNX, safetensors, GGUF |

## Arquitectura y entrenamiento

El sistema se compone de dos módulos. El sistema 1 es un YOLOv8s entrenado sobre 13.840 imágenes de huertos (9.798 de entrenamiento y 4.042 de validación) del dataset PG-YOLO-Dataset, con 13.815 instancias anotadas en validación. El entrenamiento se realizó en una AMD Instinct MI300X con 192 GB de VRAM. El sistema 2 es un Qwen2.5-3B-Instruct ajustado con LoRA sobre comandos de dosificación agrícola, control de confianza y rechazo de objetivos no válidos. No se especifican el número de tokens de entrenamiento del SLM, la composición exacta del dataset de instrucciones ni si se aplicaron técnicas de RLHF o DPO adicionales.

La innovación principal es la separación de frecuencias: el detector CNN opera a más de 30 Hz para reflejos rápidos, mientras que el SLM actúa como supervisor cognitivo a 1-2 Hz para validar decisiones y evitar dosificaciones erróneas. No se documentan mecanismos de decodificación especulativa, atención lineal ni otras optimizaciones de inferencia más allá de la exportación a ONNX para despliegue en el borde.

## Capacidades

- Detección de objetos en imágenes de huertos de granado con mAP@50 de 0,9449 y mAP@50-95 de 0,5944.
- Verificación de cultivos y control de confianza para evitar falsos positivos en dosificación.
- Rechazo de objetivos no válidos mediante el supervisor SLM.
- Generación de comandos de dosificación de fertilizante líquido ajustados por LoRA.
- Localización de profundidad monocular en 3D (según la model card, aunque no se detalla el método).
- Planificación de brazos robóticos de 6 grados de libertad sin colisiones (declarado, sin especificar el algoritmo).
- Inferencia en el borde mediante exportación ONNX y GGUF.
- Capacidades conversacionales heredadas de Qwen2.5-3B-Instruct (no evaluadas en la documentación).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Verificación autónoma de cultivos en campo: el sistema 1 detecta granados en imágenes de huerto a 190 FPS (5,3 ms por inferencia), lo que permite inspección en tiempo real sobre vídeo de dron o cámara fija.
- Dosificación de precisión de fertilizante líquido: el supervisor SLM valida los comandos generados antes de ejecutarlos, reduciendo el riesgo de sobredosificación en parcelas con heterogeneidad de suelo.
- Robótica agrícola de recolección: la planificación de brazos de 6 DOF sin colisiones permite integrar el sistema en robots cosechadores que deben evitar ramas y frutos no maduros.
- Monitorización de huertos en el borde: la exportación ONNX y GGUF facilita el despliegue en dispositivos con recursos limitados, como Jetson o Raspberry Pi con acelerador, para vigilancia continua.
- Control de calidad post-cosecha: el detector puede adaptarse a la clasificación de granados por estado sanitario, aunque requeriría reentrenamiento del sistema 1.
- Investigación en arquitecturas duales: el proyecto sirve como referencia para estudiar la interacción entre percepción reactiva y supervisión deliberativa en robótica de precisión.
- Sistemas de alerta temprana: el rechazo de objetivos no válidos del SLM puede emplearse para filtrar falsas alarmas en sistemas de monitorización de plagas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 | 0,9449 |
| mAP@50-95 | 0,5944 |
| Precision | 0,8811 |
| Recall | 0,8933 |
| Latencia de inferencia | 5,3 ms |
| FPS | 190 |

Comparativa con literatura (según la model card):

| Modelo | Base | mAP@50 | mAP@50-95 |
|---|---|---|---|
| PG-YOLO (Wang et al., 2024) | YOLOv8 | 93,4% | no disponible |
| YOLO-Punica (2024) | YOLOv8n | 92,6% | no disponible |
| YOLO-MSNet (2025) | YOLOv11n | 91,9% | no disponible |
| Ours (sistema 1) | YOLOv8s | 94,5% | 59,4% |

No se han publicado resultados de benchmarks del componente SLM (Qwen2.5-3B con LoRA) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el sistema 1 (YOLOv8s) requiere menos de 1 GB en FP16; el sistema 2 (Qwen2.5-3B) requiere aproximadamente 6-7 GB en FP16, 3-4 GB en cuantización de 4 bits y 2-3 GB en 8 bits (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: AMD Instinct MI300X para entrenamiento (192 GB VRAM); para inferencia, NVIDIA A100, H100 o RTX 4090 son adecuadas para el SLM; el detector puede ejecutarse en GPUs de gama media.
- Cabe en GPU de consumo: sí, el sistema 1 en cualquier GPU con más de 2 GB; el sistema 2 en RTX 3060 12 GB o superior con cuantización.
- Opciones de despliegue: ONNX Runtime para el detector, llama.cpp u Ollama para el SLM en formato GGUF, vLLM o TGI para el SLM en FP16.
- Latencia y throughput: 5,3 ms y 190 FPS para el sistema 1; no se reportan métricas del sistema 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pomegranate Dual-Brain AI | 494M (safetensors) + YOLOv8s | no disponible | 94,5% | Apache 2.0 | Hugging Face |
| PG-YOLO (Wang et al., 2024) | YOLOv8 | no disponible | 93,4% | no disponible | Literatura |
| YOLO-Punica (2024) | YOLOv8n | no disponible | 92,6% | no disponible | Literatura |
| YOLO-MSNet (2025) | YOLOv11n | no disponible | 91,9% | no disponible | Literatura |

La comparativa se limita al componente de detección; no hay alternativas documentadas para el componente SLM agrícola en la información disponible.

## Limitaciones y advertencias

- La cifra de 494 millones de parámetros en safetensors no concuerda con los 3B nominales de Qwen2.5-3B-Instruct; podría tratarse de un subconjunto de pesos o de un error de publicación.
- No se documentan sesgos conocidos del detector ni del SLM; el dataset PG-YOLO-Dataset se centra en granados, por lo que el rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinación del SLM en comandos de dosificación: el control de confianza y el rechazo de objetivos no válidos mitigan pero no eliminan este riesgo.
- No se especifican los idiomas soportados por el componente lingüístico; Qwen2.5-3B-Instruct soporta principalmente inglés y chino, lo que puede limitar su uso en castellano.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre los pesos de Qwen2.5-3B (que tiene su propia licencia Apache 2.0).
- La documentación es escasa en cuanto a metodología de entrenamiento, composición del dataset de instrucciones y evaluación del SLM; no se recomienda su uso en producción sin validación adicional.
- El repositorio de 41,3 GB incluye múltiples formatos de pesos, lo que puede dificultar la selección del artefacto adecuado para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/vedantjadhav701/pomegranate-dual-brain-ai
- GitHub: https://github.com/VedantJadhav701/Farm-robot
- Paper o blog: no disponible
- Demo: no disponible
