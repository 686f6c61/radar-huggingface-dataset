# tayyab995/surfaceguard-weights

## Resumen

SurfaceGuard AI es un conjunto de pesos entrenados para segmentación de defectos a nivel de píxel en tiras de acero industrial de 128 × 800 píxeles. Lo desarrolla Mohammad Tayyab (IIT Madras, BS in Data Science) y se publica bajo licencia MIT. El modelo resuelve un problema concreto de inspección visual automatizada: localizar y clasificar defectos superficiales (`defect_a` a `defect_d`) en imágenes de acero, una tarea crítica en control de calidad industrial donde la inspección manual es lenta y subjetiva.

El repositorio contiene tres checkpoints: dos miembros de un ensemble basados en `smp.Unet` con encoders EfficientNet-B4 (20,2 M parámetros) y SegFormer MiT-B3 (47,3 M parámetros), más una U-Net escrita desde cero (7,8 M parámetros) como baseline. La predicción final combina ambos modelos del ensemble con pesos fijos (0,305 para B4 y 0,695 para MiT-B3) y aplica test-time augmentation con volteos horizontal y vertical.

Es relevante ahora porque demuestra un flujo completo de segmentación industrial con resultados verificables en una competición de Kaggle (0,73275, puesto 83 de 1.429) y un score de validación ajustado fuera de ajuste de 0,7699. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de visión por computador especializado, empaquetado como pesos de PyTorch para integrarse en un pipeline de inspección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos U-Net (`smp.Unet`) con encoders EfficientNet-B4 y SegFormer MiT-B3, más una U-Net custom desde cero |
| Parametros totales | 20,2 M (EfficientNet-B4) + 47,3 M (MiT-B3) + 7,8 M (scratch) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada fija 128 × 800) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints PyTorch con state dict) |

## Arquitectura y entrenamiento

El modelo principal es un ensemble de dos segmentadores semánticos construidos con la librería `segmentation_models_pytorch` (`smp.Unet`). El primero usa un encoder EfficientNet-B4 preentrenado con entrada de 1 canal y cabezas de 4 clases de máscara más una cabeza de presencia de 4 clases. El segundo sustituye el encoder por un SegFormer MiT-B3 con las mismas cabezas. Ambos operan sobre imágenes de acero de 128 × 800 píxeles. El tercer checkpoint es una U-Net escrita desde cero de 7,8 M parámetros, pensada como baseline o demo.

Cada checkpoint es un diccionario con `model` (state dict), `epoch`, `name`, `ema` y `aug2`, lo que sugiere entrenamiento con media móvil de pesos (EMA) y un esquema de augmentación en dos fases. No se especifican en la información disponible el número de tokens (no aplica), el tamaño del dataset de entrenamiento, la composición exacta ni si hubo ajuste fino con RLHF/DPO (no aplica a visión). La innovación técnica destacable es la estrategia de inferencia: normalización `(x/255 - 0.5)/0.5`, test-time augmentation promediando predicciones identidad, volteo horizontal y volteo vertical, mezcla ponderada de ambos modelos y filtrado por clase con umbral, compuerta y área mínima.

## Capacidades

- Segmentación semántica a nivel de píxel de defectos superficiales en tiras de acero industrial.
- Clasificación de cuatro clases de defecto (`defect_a` a `defect_d`) mediante máscaras y cabeza de presencia.
- Detección de presencia de defecto por clase (cabeza auxiliar de 4 clases).
- Ensemble con test-time augmentation (identidad, flip horizontal, flip vertical) para robustez.
- Filtrado post-proceso por umbral, compuerta y área mínima por clase.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la segmentación de imágenes industriales.

## Casos de uso

- Inspección visual en línea de producción de acero: el ensemble procesa tiras de 128 × 800 píxeles y genera máscaras de defectos en tiempo de inferencia, adecuado para integrarse en cámaras industriales que alimentan el pipeline.
- Control de calidad automatizado en laminación: la cabeza de presencia de 4 clases permite descartar o marcar tiras con defectos antes de etapas posteriores, reduciendo inspección manual.
- Monitorización de desgaste de utillaje: la localización pixel-level de `defect_a` a `defect_d` permite correlacionar patrones de defecto con estados de maquinaria.
- Generación de datasets etiquetados: las máscaras predichas pueden usarse como preetiquetado para revisión humana y reentrenamiento, dado el bajo coste del baseline scratch de 7,8 M.
- Demo y validación de concepto: el checkpoint `scratch.pt` y la demo en Streamlit permiten probar el flujo completo sin infraestructura pesada.
- Investigación en segmentación industrial: los tres checkpoints con state dicts completos y semilla de entrenamiento documentada sirven como referencia reproducible para comparar encoders (EfficientNet vs. MiT) en dominios de defectos superficiales.
- Despliegue en entornos con recursos limitados: el modelo scratch de 7,8 M parámetros y los checkpoints de 20–47 M caben en GPU de consumo, lo que facilita prototipado en planta.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Kaggle `industrial-surface-defect-detection` (leaderboard) | 0,73275 (puesto 83 de 1.429) |
| Validación fuera de ajuste del blend solo-entrenamiento | 0,7699 |
| Métrica declarada | Dice |

No se han publicado resultados desglosados por clase ni comparaciones con MMLU, HumanEval o GSM8K (no aplican a este modelo). Los únicos datos disponibles son los dos scores anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint mayor (MiT-B3, 47,3 M parámetros) requiere del orden de 1–2 GB en FP32 para pesos y activaciones a 128 × 800; el ensemble completo con TTA triplica el cómputo por las tres pasadas de augmentación.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es pequeño y no aprovecha GPUs de gama alta.
- Cabe en GPU de consumo: sí, en RTX 3050/3060, GTX 1660 o superiores; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load` y `build_model` del repositorio `surfaceguard-ai`), exportación a TorchScript u ONNX no documentada pero viable; la demo usa Streamlit.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y de si se aplica TTA (tres pasadas) y del ensemble (dos modelos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard AI (ensemble) | 67,5 M (B4 + MiT-B3) | 128 × 800 px | Dice 0,73275 (Kaggle) | MIT | Hugging Face |
| SurfaceGuard scratch | 7,8 M | 128 × 800 px | No disponible | MIT | Hugging Face |
| U-Net estándar (Ronneberger et al.) | ~7–30 M según variante | Variable | No comparable directamente | BSD/académica | Múltiple |
| SegFormer MiT-B3 (encoder solo) | ~44 M | Variable | No comparable sin fine-tuning | NVIDIA Source Code License | Hugging Face |

No se dispone de comparaciones directas con otros modelos de segmentación de defectos industriales en la información proporcionada. La comparativa con U-Net estándar y SegFormer es estructural, no de rendimiento en esta tarea concreta.

## Limitaciones y advertencias

- Modelo altamente especializado: solo funciona con imágenes de acero de 128 × 800 píxeles y las cuatro clases de defecto del dataset de Kaggle; no generaliza a otras geometrías, materiales ni clases sin reentrenamiento.
- Sesgos conocidos: no documentados en la información disponible; el dataset de origen puede tener desbalance de clases y sesgos de captura (iluminación, cámara, línea de producción).
- Riesgo de alucinación: en segmentación, el equivalente es la predicción de máscaras espurias en regiones sin defecto; el post-proceso con área mínima y compuerta mitiga parcialmente este riesgo, pero no se cuantifica su tasa de falsos positivos.
- Limitaciones de contexto o idioma: no aplica idioma; la ventana de entrada es fija a 128 × 800, sin soporte para resoluciones mayores sin redimensionado.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el score de validación fuera de ajuste (0,7699) es superior al de leaderboard (0,73275), lo que sugiere posible sobreajuste al conjunto de validación o diferencias de distribución; conviene revalidar en la línea de producción real antes de desplegar.
- Dependencia del repositorio externo `surfaceguard-ai` para `build_model` e `inference.py`; los checkpoints no son autónomos sin ese código.
- Sin datos publicados sobre latencia, throughput ni consumo de VRAM medidos, lo que dificulta dimensionar la infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/tayyab995/surfaceguard-weights
- Repositorio de código: https://github.com/23f3000174/surfaceguard-ai
- Demo en vivo: https://surfaceguard-ai.streamlit.app
- Dataset de referencia: `industrial-surface-defect-detection` (Kaggle, referenciado en la model card)
- Perfil del autor: Mohammad Tayyab (23f3000174), IIT Madras BS in Data Science
