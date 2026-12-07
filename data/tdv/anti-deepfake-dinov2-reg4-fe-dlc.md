# TDV/anti-deepfake-dinov2-reg4-fe-dlc

## Resumen

El modelo `TDV/anti-deepfake-dinov2-reg4-fe-dlc` es un clasificador binario de imágenes y vídeo diseñado para detectar deepfakes generados mediante face-swapping en tiempo real, en concreto los producidos por la herramienta Deep-Live-Cam. Lo desarrolla el usuario TDV y se distribuye con licencia MIT. Se trata de un backbone DINOv2-ViT-S/14 con cuatro registros de memoria, afinado sobre capturas físicas reales obtenidas con la aplicación Flashmark y emparejadas con sus correspondientes falsificaciones.

El modelo resuelve un problema acotado pero crítico: distinguir una captura de cámara auténtica de una manipulación facial generada por software de intercambio de rostro. La innovación metodológica principal no está en la arquitectura, sino en el protocolo de evaluación: el conjunto de datos se divide de forma estanca por identificador de dispositivo Android (`appInstanceId`), de modo que no hay solapamiento de teléfonos, pares de captura ni identidades objetivo entre entrenamiento, validación y test. Esto evita la fuga de información que infla artificialmente las métricas en muchos detectores publicados.

Con 22 millones de parámetros, el checkpoint es ligero y desplegable en hardware modesto. Reporta un ROC-AUC de 0,9427 en el conjunto de test físico no visto y de 0,9875 en el suite OOD (out-of-distribution) C, frente a 0,6562 y 0,7750 respectivamente antes del ajuste fino. Es relevante ahora porque demuestra que un backbone genérico de visión, con un ajuste fino cuidadoso y una partición de datos honesta, puede alcanzar detección robusta de deepfakes sin necesidad de ensamblados multi-modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2-ViT-S/14 con 4 registros (DINOv2 with registers) |
| Parámetros totales | 22.059.650 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un Vision Transformer pequeño (ViT-S) con parches de 14×14 y cuatro tokens de registro adicionales, la variante DINOv2 con registers que mitiga los artefactos de atención en tokens de alta norma. Sobre el backbone se añade una cabeza de clasificación binaria. No hay componente de lenguaje ni de texto: la entrada es una secuencia de fotogramas de vídeo o una imagen, y la salida es una probabilidad normalizada de falsificación.

El ajuste fino se realizó estrictamente sobre la partición física `fe_dlc_paired_v1`, con 81 pares de entrenamiento, 19 de validación y 24 de test no visto, agrupados por dispositivo Android para garantizar cero solapamiento de teléfonos, pares de captura o identidades objetivo entre particiones. Los pares combinan capturas reales de la aplicación Flashmark con sus correspondientes face-swaps de Deep-Live-Cam. La evaluación se realizó con encuadre completo de cámara (`face_crop=False`), 16 fotogramas uniformes y pooling de media. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de los pares citados, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un clasificador de visión).

## Capacidades

- Clasificación binaria de imágenes y vídeo: distingue capturas reales de face-swaps de Deep-Live-Cam.
- Detección de deepfakes en vídeo con agregación de múltiples fotogramas (por defecto 16, pooling de media).
- Salida de probabilidad calibrada (`fake_prob` en [0,0; 1,0]) con umbral de operación recomendado de 0,84.
- Robustez cross-generador y cross-dispositivo según el suite OOD C (ROC-AUC 0,9875).
- Inferencia autocontenida mediante script `predict_video.py` y API Python (`DINOv2Reg4Predictor`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Moderación de contenido en plataformas de vídeo: integrado como filtro previo sobre fotogramas muestreados para marcar posibles face-swaps antes de la revisión humana, aprovechando el umbral calibrado de 0,84 y el pooling de 16 fotogramas para reducir falsos positivos.
- Verificación de identidad en onboarding remoto: como señal auxiliar en un pipeline de KYC que detecte capturas de cámara manipuladas con Deep-Live-Cam, alimentando el frame completo sin recorte facial para respetar las condiciones de entrenamiento.
- Monitorización de reuniones y videollamadas: análisis periódico de fotogramas para alertar de suplantaciones en tiempo real, dado el bajo coste computacional de un ViT-S de 22 millones de parámetros.
- Investigación en forense digital: herramienta de referencia para comparar detectores de deepfake bajo particiones estancas por dispositivo, replicando el protocolo `fe_dlc_paired_v1`.
- Filtrado en pipelines de datos de entrenamiento: descartar muestras falsificadas de conjuntos de imágenes o vídeo antes de usarlas para entrenar otros modelos.
- Despliegue en el borde (edge): al caber en GPUs de consumo e incluso en CPU con latencia aceptable, puede ejecutarse localmente en estaciones de captura para validar la autenticidad de la fuente antes de transmitir.
- Auditoría de contenido generado por aplicaciones de face-swap: detectar el uso no autorizado de la herramienta Deep-Live-Cam en material subido por usuarios.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados con encuadre completo (`face_crop=False`), K=16 fotogramas y pooling de media:

| Suite de evaluación | Fase | ROC-AUC (media / top5) | AP (media) | Pares Fake > Real | @ 0,50 (FPR / recall fake) | Punto de operación calibrado |
|---|---|---|---|---|---|---|
| Test físico no visto (N=48: 24 reales FE + 24 Deep-Live-Cam) | Antes del ajuste fino | 0,6562 / 0,6649 | 0,6728 | 75,0 % | 41,67 % / 50,0 % | τ*=0,1259: 62,5 % FP / 100,0 % recall |
| Test físico no visto (N=48) | Después del ajuste fino (época 6) | 0,9427 / 0,9531 | 0,9398 | 100,0 % | 37,5 % / 100,0 % | τ*=0,8443: 16,67 % FP / 95,83 % recall (89,58 % accuracy) |
| Validación (N=38, 1 teléfono no visto) | Después del ajuste fino | 0,9778 / 0,9695 | 0,9813 | 100,0 % | 0,0 % / 68,42 % | τ*=0,1588: 0,0 % FP / 89,47 % recall |
| OOD Suite C (4 reales BE SGOD_ENHANCED vs. 20 fakes SOTA) | Antes → después del ajuste fino | 0,7750 → 0,9875 | 0,9976 | — | 25,0 % / 95,0 % | Mantiene robustez cross-generador y BE Flashmark |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22 millones de parámetros del backbone; el cuello de botella real es el almacenamiento en memoria de los 16 fotogramas de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 3060 o superiores son sobradas. También funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio incluye `predict_video.py` y la clase `DINOv2Reg4Predictor`; al ser un modelo de visión con safetensors, puede servirse con TorchServe, Triton, ONNX Runtime o FastAPI. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / entrada | ROC-AUC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TDV/anti-deepfake-dinov2-reg4-fe-dlc | 22,06 M | Clasificador binario de visión (DINOv2-ViT-S/14) | Imagen o 16 fotogramas | 0,9427 test físico / 0,9875 OOD C | MIT | Hugging Face |
| DINOv2-ViT-S/14 base (sin ajuste fino) | ~22 M | Backbone de visión auto-supervisado | Imagen | 0,6562 en el mismo test (según la model card) | Apache 2.0 / MIT (según variante) | Hugging Face / Meta |
| Detectores de deepfake genéricos (p. ej. ensamblados multi-backbone) | Variable, habitualmente >100 M | Clasificadores o ensamblados | Imagen o vídeo | No disponible en la información proporcionada | Variable | Variable |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada; la comparativa se limita a la línea base del propio backbone sin ajuste fino.

## Limitaciones y advertencias

- El ajuste fino se realizó exclusivamente sobre face-swaps de Deep-Live-Cam; la generalización a otros generadores (GANs, difusión, otras herramientas de face-swap) no está garantizada, aunque el suite OOD C sugiere cierta robustez cross-generador.
- El conjunto de entrenamiento tiene un sesgo de dispositivo: 65 de 81 capturas provienen de un único teléfono (`6f1ceced`), lo que desplaza las puntuaciones crudas en teléfonos no vistos alrededor de 0,50 y obliga a usar el umbral calibrado de 0,84.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí de falsos positivos y negativos: en el test no visto, con el umbral 0,84, se reporta un 16,67 % de falsos positivos y un 95,83 % de recall.
- Requiere alimentar el frame completo de cámara (`face_crop=False`); un recorte facial ajustado degrada el rendimiento respecto a las condiciones de entrenamiento.
- La salida es una probabilidad, no una explicación: no proporciona mapas de atención ni localización de la manipulación.
- El modelo no procesa texto ni audio; no es adecuado para detección de deepfakes de voz ni de vídeo generado íntegramente por difusión.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el umbral en el dominio de despliegue concreto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de terceros sobre las métricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/TDV/anti-deepfake-dinov2-reg4-fe-dlc
- Repositorio de código: incluido en el propio repo de Hugging Face (`predict_video.py`, `model.py`)
- Figuras de resultados: `assets/fig18_fe_dlc_v1_before_vs_after_finetune.png` y `assets/fig19_fe_dlc_v1_finetune_training_and_calibration.png` dentro del repositorio
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
