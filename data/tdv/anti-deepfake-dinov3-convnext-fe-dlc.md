# TDV/anti-deepfake-dinov3-convnext-fe-dlc

## Resumen

Anti-Deepfake DINOv3-ConvNeXt-Tiny es un detector de deepfakes en vídeo e imagen desarrollado por TDV. Se trata de un clasificador binario de una sola columna vertebral (backbone) que distingue entre capturas reales y caras manipuladas mediante face-swap. El modelo parte de DINOv3-ConvNeXt-Tiny, una arquitectura puramente convolucional, y se ha ajustado finamente sobre un conjunto emparejado de capturas físicas Flashmark y sustituciones faciales generadas con Deep-Live-Cam.

El checkpoint está pensado para escenarios de verificación de identidad y autenticidad de vídeo, no para generación de contenido. Su relevancia radica en que aborda un caso concreto y difícil: detectar deepfakes en tiempo real generados por herramientas de face-swap de consumo, manteniendo robustez frente a generadores no vistos durante el entrenamiento. El modelo reporta 0,9236 de ROC-AUC en un conjunto de test físico no visto y 1,0000 en un suite OOD (out-of-distribution).

El repositorio es pequeño (aproximadamente 0,1 GB) y la licencia es MIT, lo que facilita su integración en pipelines de producción. No se especifican los idiomas soportados, ya que la tarea es de clasificación visual y no lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3-ConvNeXt-Tiny (CNN pura, single-backbone) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea visual, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,1 GB; se infiere checkpoint de PyTorch, no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura ConvNeXt-Tiny adaptada desde DINOv3, es decir, una red convolucional pura sin componentes de atención tipo transformer. Se trata de un clasificador binario de una sola columna vertebral, sin ensemble híbrido multi-modelo, lo que simplifica el despliegue. La entrada es vídeo o imagen; en la evaluación se usan K=16 fotogramas uniformes con pooling de tipo `mean` y encuadre completo de cámara (`face_crop=False`).

El ajuste fino se realizó sobre el split físico `fe_dlc_paired_v1`, compuesto por 81 pares de entrenamiento, 19 de validación y 24 de test no visto, agrupados por `appInstanceId` de Android para garantizar que ningún teléfono, par de captura ni identidad objetivo se solape entre splits. El entrenamiento parte de un checkpoint previo (fase "Before FT") y se ajusta durante 2 épocas (fase "After FT"). No se detalla el número de tokens ni la composición completa del dataset, ni si hubo RLHF o DPO, dado que no es un modelo generativo de lenguaje.

## Capacidades

- Clasificación binaria real/fake de vídeo e imagen (salida `fake_prob` normalizada en [0,1], clase 0 = REAL, clase 1 = FAKE).
- Detección de face-swaps generados por Deep-Live-Cam y capturas físicas Flashmark.
- Procesamiento de vídeo con muestreo uniforme de K=16 fotogramas y pooling `mean` o `top5`.
- Robustez cross-generator y cross-device (evaluada en suite OOD con fakes de SOTA).
- Umbral calibrado configurable (recomendado 0,74) con curva de compromiso FPR/recall.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni capacidades multilingües.

## Casos de uso

- Verificación de identidad en onboarding remoto: el detector puede puntuar capturas de vídeo en directo y marcar posibles face-swaps antes de aprobar una alta de usuario, usando el umbral calibrado de 0,74 para equilibrar falsos positivos y recall.
- Moderación de contenido en plataformas de vídeo: integrado como filtro previo, clasifica clips subidos y deriva a revisión humana aquellos con `fake_prob` elevada, aprovechando su robustez cross-generator.
- Autenticación en banca y fintech: como capa adicional en procesos KYC, analiza vídeos de prueba de vida y detecta sustituciones faciales en tiempo real generadas por herramientas de consumo.
- Monitorización de reuniones y entrevistas remotas: el modelo puede procesar fotogramas de una videollamada para alertar de posibles suplantaciones, dado su bajo coste computacional al ser una CNN Tiny.
- Análisis forense y periodismo de verificación: los equipos pueden ejecutar el detector sobre material sospechoso y usar la probabilidad como indicio cuantitativo, con la curva de calibración como referencia para interpretar el score.
- Investigación en detección de deepfakes: sirve como baseline reproducible (licencia MIT, split leak-free documentado) para comparar nuevos detectores frente a un modelo con métricas publicadas en test físico no visto y suite OOD.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación con `face_crop=False`, K=16, pooling `mean`):

| Suite de evaluacion | Fase | ROC-AUC (mean / top5) | AP (mean) | Pares Fake > Real | @0.50 (FPR / Recall fake) | Punto calibrado |
|---|---|---|---|---|---|---|
| Test físico no visto (N=48: 24 reales FE + 24 Deep-Live-Cam) | Antes de FT | 0,8611 / 0,8715 | 0,8631 | 100,0% | 0,0% / 20,83% | τ*=0,0401: 12,5% FP / 70,83% recall |
| Test físico no visto (N=48) | Después de FT (ép. 2) | 0,9236 / 0,8958 | 0,9287 | 100,0% | 33,33% / 95,83% | τ*=0,7390: 25,0% FP / 95,83% recall (85,42% acc) |
| Validación (N=38, 1 teléfono no visto) | Después de FT | 1,0000 / 1,0000 | 1,0000 | 100,0% | 0,0% / 73,68% | τ*=0,1245: 0,0% FP / 100,0% recall |
| OOD Suite C (4 reales BE SGOD_ENHANCED vs 20 fakes SOTA) | Antes → después de FT | 1,0000 → 1,0000 | 1,0000 | — | 0,0% / 100,0% | Mantiene robustez cross-generator y BE Flashmark |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de ConvNeXt-Tiny (repo de 0,1 GB), la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas; por tamaño, una RTX 4090 o incluso GPUs de gama media serían suficientes, aunque no se confirma.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del checkpoint, aunque no se aporta confirmación oficial.
- Opciones de despliegue: el repositorio incluye `predict_video.py` y una API Python (`DINOv3ConvNeXtBEPredictor`) con parámetros `device`, `threshold`, `num_frames` y `pooling`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TDV/anti-deepfake-dinov3-convnext-fe-dlc | no disponible (ConvNeXt-Tiny) | no aplica | 0,9236 test físico / 1,0000 OOD | MIT | Hugging Face |
| Alternativas de detección de deepfakes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El conjunto de entrenamiento tiene 65 de 81 capturas de un solo teléfono (`6f1ceced`), lo que provoca que en teléfonos no vistos los scores brutos se desplacen hacia arriba alrededor de 0,50; se recomienda usar el umbral calibrado 0,74.
- Aunque el ranking se mantiene, la calibración absoluta puede requerir recalibración en dominios de dispositivo muy distintos.
- El modelo está ajustado específicamente para face-swaps de Deep-Live-Cam y capturas Flashmark; su comportamiento frente a otros generadores no se detalla más allá del suite OOD C.
- No se aportan datos sobre sesgos demográficos, de género o de tono de piel.
- Riesgo de alucinación no aplica (no es generativo), pero sí de falsos positivos y negativos según el umbral elegido (25% FP / 95,83% recall en el punto calibrado del test no visto).
- No se especifican limitaciones de idioma (tarea visual).
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los pesos base DINOv3-ConvNeXt-Tiny y de los datos de entrenamiento antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/TDV/anti-deepfake-dinov3-convnext-fe-dlc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
