# tayyab995/steelsight-weights

## Resumen

SurfaceGuard AI es un conjunto de pesos entrenados para segmentación de defectos a nivel de píxel en tiras de acero industrial de 128 × 800 píxeles. Lo desarrolla Mohammad Tayyab (IIT Madras, BS in Data Science) y se publica bajo licencia MIT en Hugging Face. El problema que resuelve es la inspección visual automatizada de superficies de acero: identificar y localizar cuatro clases de defecto (`defect_a` a `defect_d`) sobre imágenes de tiras metálicas, una tarea típica de control de calidad en línea de producción.

El repositorio no contiene un modelo único, sino tres checkpoints complementarios: un U-Net con encoder EfficientNet-B4 (20,2 M de parámetros), un U-Net con encoder SegFormer MiT-B3 (47,3 M de parámetros) y un U-Net escrito desde cero como línea base (7,8 M). Los dos primeros se combinan en un ensemble con pesos fijos (0,305 y 0,695 respectivamente) y se complementan con test-time augmentation (identidad, flip horizontal, flip vertical). Cada checkpoint incluye una cabeza de segmentación de 4 clases y una cabeza de presencia de 4 clases.

Es relevante ahora porque aborda un caso de uso industrial concreto con un rendimiento verificado en competición (0,73275 en el dataset de Kaggle `industrial-surface-defect-detection`, puesto 83 de 1.429) y porque publica tanto los pesos como el código de inferencia y una demo funcional, lo que permite reproducir el pipeline completo. No es un modelo de lenguaje: es un modelo de visión por computador especializado, y la ficha se adapta a esa naturaleza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net (smp) con encoder EfficientNet-B4; U-Net (smp) con encoder SegFormer MiT-B3; U-Net custom from scratch |
| Parámetros totales | 20,2 M (B4) + 47,3 M (MiT-B3) + 7,8 M (scratch); ensemble efectivo de 67,5 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 128 × 800 píxeles, 1 canal |
| Tipos de cuantización | no disponible (pesos en PyTorch float; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (modelo de visión, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | `.pt` (state dict de PyTorch con claves `model`, `epoch`, `name`, `ema`, `aug2`) |

## Arquitectura y entrenamiento

Los tres checkpoints son segmentadores semánticos binarios multiclase con resolución de entrada 128 × 800 y un solo canal (escala de grises). Los dos modelos principales usan la librería `segmentation_models_pytorch` (`smp.Unet`) con encoders preentrenados: EfficientNet-B4 y SegFormer MiT-B3. Ambos comparten dos cabezas: una de segmentación de 4 clases (máscara por píxel) y una de presencia de 4 clases (clasificación a nivel de imagen de qué defectos están presentes). El tercer checkpoint es un U-Net escrito desde cero, sin encoder preentrenado, pensado como línea base y opción de demo.

El entrenamiento se realizó sobre el dataset de Kaggle `industrial-surface-defect-detection`. La model card no especifica el número de tokens ni la composición exacta del dataset, ni si hubo fases de RLHF/DPO (no aplica en visión). Sí documenta el pipeline de inferencia: normalización `(x/255 - 0.5)/0.5`, test-time augmentation con promedio de predicciones identidad, flip horizontal y flip vertical, mezcla ponderada `0,305 × B4 + 0,695 × MiT-B3`, y filtrado por clase con umbral, puerta de presencia y área mínima. Los checkpoints incluyen pesos EMA (`ema`) y un flag `aug2`, lo que sugiere entrenamiento con media móvil exponencial y una segunda política de aumento de datos.

## Capacidades

- Segmentación semántica a nivel de píxel de cuatro clases de defecto (`defect_a` a `defect_d`) sobre tiras de acero de 128 × 800.
- Clasificación de presencia de defecto a nivel de imagen mediante la cabeza de 4 clases, útil para descartar falsos positivos de segmentación.
- Ensemble ponderado de dos arquitecturas complementarias (CNN con EfficientNet-B4 y transformer con SegFormer MiT-B3) para robustez frente a distintos tipos de defecto.
- Test-time augmentation integrada (identidad, flip horizontal, flip vertical) que mejora la estabilidad de la máscara.
- Filtrado post-proceso por clase con umbral, puerta de presencia y área mínima, orientado a reducir detecciones espurias en producción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Inspección en línea de tiras de acero: el modelo procesa imágenes de 128 × 800 en un solo pase y devuelve máscaras por clase, lo que permite integrarlo en una cámara industrial y un PLC para marcar o rechazar segmentos con defecto en tiempo real.
- Control de calidad post-laminación: la cabeza de presencia de 4 clases permite clasificar cada tira como apta o no apta antes de la segmentación fina, reduciendo el coste computacional cuando solo se necesita un veredicto binario.
- Priorización de revisiones manuales: las máscaras y el área mínima filtrada permiten ordenar las tiras por gravedad o extensión del defecto, de modo que los operarios revisen primero las más críticas.
- Generación de datasets etiquetados: el ensemble puede usarse como preetiquetador sobre nuevas imágenes de planta para acelerar el etiquetado humano, con revisión posterior de las máscaras de baja confianza.
- Monitorización de deriva del proceso: al ejecutarse sobre lotes históricos, la distribución de clases detectadas sirve para detectar cambios en el proceso de fabricación (nuevos patrones de defecto, aumento de frecuencia de una clase).
- Demo y validación de concepto: el checkpoint `scratch.pt` (7,8 M) y la demo de Streamlit permiten desplegar una prueba funcional en un portátil o en un servicio cloud pequeño sin GPU dedicada.
- Investigación en segmentación industrial: la combinación CNN + transformer con pesos publicados y métrica Dice sirve como línea base reproducible para comparar nuevas arquitecturas en el mismo dataset.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Kaggle `industrial-surface-defect-detection` (leaderboard) | 0,73275 | Puesto 83 de 1.429 participantes |
| Validación out-of-fit del blend entrenado solo con train | 0,7699 | Métrica interna del autor, no directamente comparable con el leaderboard |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje. Tampoco se documentan métricas por clase (Dice o IoU desglosados por `defect_a` a `defect_d`), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint mayor (MiT-B3, 47,3 M de parámetros) ocupa aproximadamente 190 MB en float32; el ensemble completo ronda los 270 MB de pesos. Con activaciones para entrada 128 × 800, la inferencia cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeño que la GPU dedicada no es imprescindible.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo con el paquete `surfaceguard` del repositorio de GitHub; exportación a ONNX o TorchScript no está documentada pero es viable. No hay soporte oficial para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo y la resolución de entrada, se espera inferencia en milisegundos por imagen en GPU moderna, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard AI (ensemble B4 + MiT-B3) | 67,5 M | 128 × 800, 1 canal | Segmentación de 4 defectos en acero | MIT | Pesos en HF + código en GitHub |
| U-Net custom (incluido en el repo) | 7,8 M | 128 × 800, 1 canal | Segmentación de 4 defectos en acero | MIT | Incluido |
| Segmentadores genéricos de `smp` (EfficientNet-B4 / MiT-B3 sin fine-tuning) | 20-47 M | variable | Segmentación semántica general | según encoder (mayoritariamente Apache-2.0/MIT) | Amplia |
| Modelos de inspección industrial propietarios | no disponible | no disponible | Detección de defectos | propietaria | Comercial |

La comparación con alternativas públicas específicas de defectos en acero no está disponible en la información proporcionada. Frente a segmentadores genéricos, la ventaja de SurfaceGuard AI es el fine-tuning sobre el dataset concreto y el ensemble CNN + transformer; la desventaja es que solo cubre cuatro clases y una geometría de entrada fija.

## Limitaciones y advertencias

- Modelo especializado: solo detecta cuatro clases de defecto (`defect_a` a `defect_d`) sobre tiras de acero de 128 × 800 en escala de grises; no generaliza a otras geometrías, materiales ni canales sin reentrenamiento.
- Sin datos de sesgo documentados: la model card no describe la composición del dataset ni posibles desequilibrios entre clases, por lo que el rendimiento por clase es desconocido.
- Riesgo de alucinación trasladado al dominio visual: puede generar máscaras espurias en regiones sin defecto, mitigado parcialmente por la cabeza de presencia y el filtrado por área mínima, pero no eliminado.
- Rendimiento moderado: 0,73275 en el leaderboard de Kaggle no es estado del arte; para producción de alta criticidad conviene validar con datos propios de la planta antes de desplegar.
- Sin métricas por clase ni matriz de confusión publicadas: difícil estimar el coste de falsos positivos frente a falsos negativos en un contexto industrial.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; el usuario asume la responsabilidad de validación.
- Dependencia del paquete `surfaceguard` del repositorio de GitHub para cargar los pesos (función `build_model`); no se documenta una API alternativa ni exportación a formatos estándar de despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/tayyab995/steelsight-weights
- Repositorio de código: https://github.com/23f3000174/surfaceguard-ai
- Demo en Streamlit: https://23f3000174-surfaceguard-ai-app-c15lwn.streamlit.app
- Dataset de Kaggle: `industrial-surface-defect-detection` (referenciado en la model card, sin URL directa en la información disponible)
- Paper, blog o documentación adicional: no disponible
