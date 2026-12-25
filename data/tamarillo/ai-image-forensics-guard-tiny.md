# Tamarillo/ai-image-forensics-guard-tiny

## Resumen

`Tamarillo/ai-image-forensics-guard-tiny` es un clasificador de imágenes ViT-Small de 21,8 millones de parámetros desarrollado por Tamarillo, entrenado para distinguir imágenes generadas por IA o manipuladas (deepfakes) de imágenes auténticas. Deriva del checkpoint `WinKawaks/vit-small-patch16-224` y se distribuye bajo licencia Apache 2.0, con pesos en `safetensors` y versiones ONNX (incluida una FP16 de 43,9 MB) pensadas para ejecución en CPU y navegador.

Su relevancia reside en el despliegue: el modelo está diseñado para funcionar en `Transformers.js` (WASM, 100 % en cliente) y en ONNX Runtime sobre CPU con latencias declaradas de 88,4 ms a 384 px, sin subir la imagen a un servidor ni requerir `trust_remote_code`. El autor informa de métricas de detección en dominios externos (EER medio de 0,2453 y ROC-AUC medio de 0,8112 en un conjunto OOD de cuatro suites).

La ficha se apoya únicamente en los metadatos del Hub y en la model card oficial; los resultados declarados no están verificados (`verified: false`) y no se han publicado especificaciones de contexto, idiomas ni entrenamiento detalladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small, patch 16, 224 px de entrada), clasificación de imágenes |
| Parametros totales | 21.812.354 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen; entrada de 224 px según el base model) |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16 (43,9 MB); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica: tarea de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo es un ViT-Small con parches de 16×16 y resolución nativa de 224×224, heredado de `WinKawaks/vit-small-patch16-224` y afinado como clasificador binario (`artificial` frente a `human`). El autor etiqueta el proceso como *distillation*, aunque la model card no detalla el docente utilizado, la pérdida ni el esquema de destilación. Tampoco se informa del número de tokens o imágenes vistas, la composición exacta del dataset ni del uso de RLHF o DPO, que no aplican a un clasificador de visión.

Los conjuntos de datos declarados en los metadatos son `Tamarillo/ai-image-forensics-bfree-2026`, `Tamarillo/dit-image-forensics-2026`, `OwensLab/CommunityForensics` y `finedet/openimages`, orientados a cubrir generadores basados en difusión y en transformers de imagen (DiT) junto con imágenes reales. La model card incluye un `calibration.json` con un escalado de temperatura opcional (T = 0,7100) que, según el autor, es estrictamente monótono y no altera ROC-AUC ni EER; por defecto se emiten probabilidades softmax sin calibrar (T = 1,0).

## Capacidades

- Clasificación binaria de imágenes: salida con etiquetas `artificial` y `human` y probabilidades softmax.
- Detección de imágenes generadas por IA y de deepfakes, con etiquetas del Hub orientadas a *image-forensics* y seguridad.
- Robustez declarada frente a recompresión social (prueba de estrés con JPEG Q45 en la demo).
- Ejecución en CPU mediante ONNX Runtime y en navegador mediante `Transformers.js` (WASM), sin subida de imágenes al servidor y sin `trust_remote_code`.
- Compatibilidad con el pipeline `image-classification` de `transformers` (requiere `transformers>=4.49.0`).
- SDK Python propio: `tamarillo-guardrails[onnx,vision]`, con `AIImageForensicsGuard` y el método `detect(ruta, threshold=0.50)`.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades multilingües.

## Casos de uso

- Moderación de contenido en redes sociales: puntuar cada imagen subida antes de publicarla y marcarla o enviarla a revisión humana si la probabilidad de `artificial` supera el umbral, ejecutando el ONNX en CPU para no depender de GPU.
- Verificación en el navegador de plataformas de periodismo ciudadano: usar `Transformers.js` con el modelo FP16 de 43,9 MB para señalar imágenes sospechosas sin enviar el archivo a un servidor, lo que reduce problemas de privacidad y transferencia.
- Detección de fraude documental y de identidad: filtrar fotos de perfil o documentos escaneados en procesos de KYC y activar una segunda revisión cuando la probabilidad de imagen sintética sea alta.
- Control de calidad de catálogos de comercio electrónico: detectar imágenes de producto generadas sintéticamente o retocadas de forma encubierta para cumplir políticas de transparencia de anuncios.
- Señal auxiliar en pipelines de investigación de desinformación: combinar la puntuación del modelo con metadatos EXIF y búsqueda inversa para priorizar qué imágenes revisar en una campaña de bulos.
- Filtrado en el borde (edge) para dispositivos con recursos limitados: integrar el ONNX FP16 en una pasarela que procesa imágenes de cámaras o sensores y descarta las sintéticas antes de reenviarlas a la nube.
- Evaluación y monitorización interna: usar el SDK `tamarillo-guardrails` como línea base ligera en pruebas A/B frente a detectores más grandes antes de adoptar un sistema de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`), tomados del `model-index` de la model card:

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] | Mean EER (menor es mejor) | 0,2453 |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,81124 |
| OOD OpenFake Core | EER | 0,331 |
| OOD OpenFake Reddit | EER | 0,29812 |
| OOD Synthbuster | EER | 0,095 |
| OOD Social-Recompressed | EER | 0,25707 |
| Held-Out CommFor-Eval‡ (86+ generadores) | EER | 0,267 |

No se han publicado comparaciones numéricas con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: no disponible de forma oficial. Con 21,8 M de parámetros, el modelo en FP32 ocupa aproximadamente 87 MB de pesos y el ONNX FP16 43,9 MB; la memoria adicional depende del tamaño de lote y de la imagen de entrada.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cualquier GPU con ONNX Runtime o PyTorch puede ejecutarlo.
- GPU de consumo: cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), `transformers` (pipeline `image-classification`), `Transformers.js` en navegador vía WASM y el SDK `tamarillo-guardrails`. No se mencionan adaptaciones específicas para vLLM, TGI o llama.cpp, que no aplican a un clasificador de visión.
- Latencia y throughput declarados: 88,4 ms por imagen en CPU a 384 px con `onnx/model.onnx`. El throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tamarillo/ai-image-forensics-guard-tiny` | 21,8 M | Imagen ViT 224 px | 4Z Mean EER 0,2453, ROC-AUC 0,8112; CommFor-Eval‡ EER 0,267 | Apache 2.0 | Hugging Face, ONNX, `Transformers.js`, PyPI |
| `WinKawaks/vit-small-patch16-224` (base) | ~21,7 M | Imagen ViT 224 px | No disponible (clasificación general, no específica de forense) | No disponible en la información | Hugging Face |
| Otros detectores de imágenes IA comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos de género, raza o estilo; la ausencia de información al respecto impide descartarlos en imágenes de dominios no representados en el entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos; el EER de 0,331 en OpenFake Core indica un rendimiento limitado en ese dominio externo.
- Generalización OOD: las métricas empeoran en dominios fuera de distribución y en imágenes recompresionadas o de redes sociales (EER de 0,25707 en Social-Recompressed); el umbral debe calibrarse por caso de uso.
- Dominio de entrada: es un clasificador de imagen a 224 px; no procesa vídeo, audio ni texto, y puede degradarse con cambios de resolución o recortes no vistos en entrenamiento.
- Idiomas: no aplica ni se documenta.
- Licencia: Apache 2.0 permite uso comercial y modificación con atribución; no hay restricciones adicionales indicadas en la información disponible.
- Verificación de resultados: todas las métricas del `model-index` figuran con `verified: false`, por lo que proceden del autor y no han sido auditadas de forma independiente.
- Producción: la temperatura de calibración (`T = 0,7100`) es opcional; si el sistema depende de probabilidades bien calibradas, hay que aplicar `calibration.json` de forma explícita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-tiny
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- SDK Python en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset Tamarillo/ai-image-forensics-bfree-2026: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset Tamarillo/dit-image-forensics-2026: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Dataset OwensLab/CommunityForensics: https://huggingface.co/datasets/OwensLab/CommunityForensics
- Dataset finedet/openimages: https://huggingface.co/datasets/finedet/openimages
- Modelo base WinKawaks/vit-small-patch16-224: https://huggingface.co/WinKawaks/vit-small-patch16-224
- Resultados de búsqueda web: todos los hallazgos corresponden a la fruta tamarillo (Solanum betaceum) y no son relevantes para este modelo.
