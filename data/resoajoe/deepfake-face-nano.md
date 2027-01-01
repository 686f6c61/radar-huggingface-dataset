# resoajoe/deepfake-face-nano

## Resumen

deepfake-face-nano es un clasificador de imágenes binario ultraligero (46.913 parámetros, 187 KB en formato ONNX) desarrollado por el usuario resoajoe para la detección de rostros sintéticos o generados por IA en flujos de vídeo en tiempo real, concretamente en llamadas WebRTC (el autor cita el proyecto 4kChat). El modelo se apoya en una doble rama de análisis DCT 2D (luma y residuo cromático R-B) para extraer firmas frecuenciales típicas de generadores de difusión, lo que le permite operar con latencias inferiores a 1 ms.

Su relevancia actual radica en la combinación de tamaño mínimo y velocidad: es viable en el borde (navegador, dispositivos con poca capacidad, pipelines WebRTC) donde los detectores basados en CNN o ViT son inviables. El autor reporta ROC-AUC de 0,9766 sobre rostros no vistos del generador visto en entrenamiento (SD-Turbo) y 0,9511 en transferencia cero-disparo a un generador estrictamente no visto (LCM-Dreamshaper-v7), en condiciones de recompresión JPEG equivalente a WebRTC (Q 75-95).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector dual-channel 2D-DCT (luma + residuo cromático R-B); detalles de capas no disponibles |
| Parámetros totales | 46.913 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación por imagen) |
| Tipos de cuantización | no disponible (pesos ONNX ya en precisión de despliegue) |
| Idiomas soportados | no disponible (clasificador de imagen, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (187 KB) |
| Pipeline | image-classification |
| Entrada mínima recomendada | Rostros de al menos 64 px (el autor indica devolver `unknown` por debajo) |

## Arquitectura y entrenamiento

El modelo emplea una representación de doble canal sobre la transformada discreta del coseno 2D: un canal de luminancia (luma) y un canal de residuo cromático R-B, diseñados para capturar artefactos espectrales característicos de los generadores de difusión. El clasificador resultante es minúsculo (46.913 parámetros) y se exporta a ONNX para inferencia sub-milisegundo. El informe detalla rendimiento pero no la composición exacta de capas, función de pérdida ni hiperparámetros de entrenamiento.

El conjunto de evaluación publicado se basa en retratos reales de CelebA (sujetos disjuntos) frente a retratos generados por `stabilityai/sd-turbo` y por un generador no visto en entrenamiento, `SimianLuo/LCM_Dreamshaper_v7` (transferencia cero-disparo), con recompresión JPEG al 50% en el rango Q 75-95 aplicada por igual a reales y sintéticos para simular las condiciones de WebRTC. En una auditoría posterior sin marcos negros (safety_checker desactivado), el autor reporta además resultados sobre `stabilityai/sdxl-turbo`. No se especifica número de tokens ni proceso de RLHF/DPO (no aplicable a un clasificador); no se documenta el proceso de selección ni el número exacto de ejemplos de entrenamiento.

## Capacidades

- Clasificación binaria de imagen: rostro real frente a rostro generado por IA.
- Extracción de características en dos canales DCT (luma y residuo cromático R-B).
- Inferencia en tiempo real inferior a 1 ms en el dispositivo (según el autor).
- Compatible con flujos WebRTC y con pipelines de detección de deepfakes en directo.
- Exportación a ONNX, pensada para despliegue en el borde (edge-ai).
- Estrategia de abstención: el autor recomienda devolver `unknown` cuando la cara es menor de 64 px, hay desenfoque de movimiento severo o la puntuación cae en [0,35; 0,65].
- Capacidad de transferencia cero-disparo a generadores no vistos (reportada sobre LCM-Dreamshaper-v7 y SDXL-Turbo).
- No dispone de capacidades de generación de texto, código, visión descriptiva, tool calling ni agentes; no es un modelo multimodal conversacional.
- No se documenta soporte multilingüe (no aplica).

## Casos de uso

- Moderación de llamadas WebRTC en tiempo real: se integraría como etapa de filtrado por fotograma en el pipeline de captura del navegador, aprovechando su tamaño de 187 KB y latencia sub-milisegundo para evaluar rostros sin degradar la llamada.
- Antifraude en verificaciones de identidad remotas (KYC): como señal adicional en la decisión de aceptar o rechazar una sesión, combinada con procedencia criptográfica (el autor cita `resoa-sframe`) y con reglas de abstención cuando la cara es pequeña.
- Filtro preventivo en plataformas de vídeo social: clasificación por frame antes de difundir contenido de usuarios en directo, usando el umbral de confianza del autor y aplicando la salida `unknown` en los casos ambiguos.
- Investigación en forensia de imágenes generadas: el modelo sirve como baseline ligero de referencia para comparar con detectores más grandes y para estudiar la transferencia entre generadores de difusión (SD-Turbo, LCM-Dreamshaper, SDXL-Turbo).
- Detección en el borde en dispositivos con poca capacidad (móviles, Raspberry Pi, televisores): 187 KB en ONNX corre en CPU sin necesidad de GPU dedicada, lo que habilita aplicaciones domésticas de vigilancia o grabación.
- Protección de menores y verificación de contenido: clasificación de sesiones grabadas para marcar de forma preliminar clips sospechosos antes de escalar a revisión humana, siempre con la advertencia de que no es prueba concluyente.
- Monitorización de campañas de desinformación: aplicación sobre lotes de imágenes descargadas para realizar un triaje rápido de rostros sospechosos antes de un análisis forense más profundo.

## Benchmarks y rendimiento

Resultados publicados por el autor (condiciones con recompresión JPEG al 50%, Q 75-95 aplicadas a reales y sintéticos):

| Split de evaluación | ROC-AUC | EER | AP | Mejor baseline escalar (AUC / AP) |
|---|---:|---:|---:|---:|
| SD-Turbo (generador visto, caras no vistas) | 0,9766 | 8,2% | 0,9729 | 0,7404 / 0,7687 |
| LCM-Dreamshaper-v7 (generador no visto, cero-disparo) | 0,9511 | 10,9% | 0,9606 | 0,8823 / 0,9000 |

Auditoría posterior sin marcos negros (safety_checker=None, 160 caras reales de CelebA con idx ≥ 2500 frente a 160 sintéticas por generador):

| Generador no visto | Marcos negros | ROC-AUC | EER | AP |
|---|---:|---:|---:|---:|
| SimianLuo/LCM_Dreamshaper_v7 | 0 | 0,9418 | 14,06% | 0,9393 |
| stabilityai/sdxl-turbo (arquitectura SDXL no vista) | 0 | 0,9675 | 7,81% | 0,9676 |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica uso intensivo de GPU; el modelo pesa 187 KB en ONNX y puede ejecutarse en CPU. No se publica consumo de VRAM.
- GPU recomendadas: cualquiera, incluidas CPU y GPUs integradas; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo, y también en dispositivos sin GPU (móviles, Raspberry Pi, navegadores). No se indica VRAM mínima específica.
- Opciones de despliegue: runtime ONNX (onnxruntime, onnxruntime-web); integración directa en flujos WebRTC; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagen ONNX).
- Latencia: el autor declara inferencia inferior a 1 ms por fotograma; no se especifica throughput medido ni plataforma concreta.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores de deepfake en la información disponible. El autor únicamente compara con baselines escalares ("Cheap Scalar AUC / AP") sin identificarlos con modelos concretos. No se dispone de tabla comparativa frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos: no se han publicado análisis de sesgo por género, edad o etnia de los rostros de CelebA ni en las métricas de fallo. El entrenamiento y evaluación se centran en retratos de CelebA, por lo que la generalización a otros dominios (vídeo comprimido agresivamente, iluminación extrema, grupos étnicos distintos) no está documentada.
- Riesgo de falsos positivos y negativos: EER reportado entre 7,8% y 14,1% según el generador. Los falsos positivos pueden afectar a usuarios legítimos en contexto de moderación.
- Dominio de despliegue no verificado: el autor declara explícitamente que no se han probado face-swap en directo (DeepFaceLive/Roop) ni generadores propietarios como Midjourney o Flux. No usar como prueba única.
- Umbral de uso: se recomienda devolver `unknown` en caras menores de 64 px, en desenfoque severo de movimiento y en puntuaciones entre 0,35 y 0,65. Sin aplicar esta abstención, las decisiones sobre casos ambiguos serán poco fiables.
- Dependencia de recompresión: el detector fue endurecido con recompresión JPEG Q 75-95 al 50%; otros códecs o niveles de compresión pueden alterar las firmas DCT.
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre conservando la atribución de la licencia; no impone cláusulas específicas de uso.
- Advertencia general del autor: emparejar con procedencia criptográfica (resoa-sframe) y no usar como única evidencia.
- Repositorio pequeño y comunidad reducida: 0 descargas, 1 like y sin información de idiomas; no se han publicado hojas de datos ni documentación sobre el conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/resoajoe/deepfake-face-nano
- Proyecto de procedencia citado por el autor: https://github.com/resoajoe/resoa-sframe
- Archivo de evaluación citado: `eval_clean_unseen.json` (referenciado en la model card; no se ha proporcionado URL directa)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
