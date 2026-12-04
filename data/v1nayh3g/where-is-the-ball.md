# v1nayh3g/where-is-the-ball

## Resumen

Where Is The Ball? es un conjunto de checkpoints de PyTorch para el seguimiento de la pelota en vídeo de tenis, publicado por el autor Vinay (usuario v1nayh3g) bajo licencia MIT. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador especializado: una U-Net con backbone ResNet-18 que procesa tres fotogramas consecutivos y predice la posición de la pelota. Su interés técnico radica en la innovación de entrenamiento: el modelo recibe como décima entrada su propia predicción anterior renderizada como un blob gaussiano, lo que lo convierte en un tracker causal sin LSTM.

El modelo se enmarca en el artículo "Where Is The Ball? Feeding a Tracker Its Own Predictions in Degraded Video", y su hipótesis central es que un tracker puede realimentarse de sus propias predicciones sin degradarse, siempre que se entrene con scheduled sampling lineal. El checkpoint principal (Hint-SS) reduce el error de seguimiento en vídeo degradado hasta un 117,1 px de media en 14 condiciones de degradación, frente a los 138,7 px de una variante TrackNet sin canal de pista.

Es relevante ahora porque aborda un problema práctico de producción: los trackers de pelota fallan cuando el vídeo pierde calidad, y las arquitecturas recurrentes añaden complejidad y latencia. Este trabajo demuestra que un modelo convolucional causal con realimentación de predicciones puede ser más robusto y más simple que las alternativas con LSTM o teacher forcing. El repositorio pesa 0,2 GB e incluye 12 checkpoints de aproximadamente 14,5 MB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone ResNet-18, entrada de 3 fotogramas + canal de pista gaussiano |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; ventana de 3 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo es una U-Net con encoder ResNet-18 que toma tres fotogramas consecutivos a resolución 256×144. La innovación principal es una décima entrada: un canal adicional donde el modelo renderiza su propia predicción de posición del fotograma anterior como un blob gaussiano con desviación típica de 4 px, escalado por la visibilidad predicha. Este canal se inicializa a cero, de modo que al inicio del entrenamiento el modelo se comporta como un detector puro y aprende progresivamente a usar la pista.

El entrenamiento emplea scheduled sampling lineal: la probabilidad de teacher forcing decae de 1 a 0 durante el primer 75% del entrenamiento, tras lo cual el modelo opera siempre con sus propias predicciones. No se usa LSTM ni ningún componente recurrente explícito; la causalidad se logra únicamente mediante la realimentación del canal de pista. El dataset de entrenamiento es TrackNet-Tennis. Se publican cuatro variantes como ablaciones: Hint-SS (propuesta), TrackNet-style sin canal de pista, Hint-Noise con ruido sintético estilo CenterTrack y Hint-TF con teacher forcing, que colapsa en test.

## Capacidades

- Seguimiento de pelota en vídeo de tenis a partir de secuencias de tres fotogramas.
- Predicción de posición (coordenadas) y visibilidad de la pelota por fotograma.
- Funcionamiento causal en streaming: solo requiere el fotograma actual y los dos anteriores, más su propia predicción previa.
- Robustez ante vídeo degradado: evaluado en 14 condiciones de degradación (ruido, compresión, desenfoque, oclusión, etc.).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Analítica deportiva automatizada: el modelo permite extraer la trayectoria de la pelota en retransmisiones de tenis para calcular estadísticas de juego (velocidad, profundidad de golpeo, patrones de movimiento), funcionando en streaming gracias a su ventana causal de tres fotogramas.
- Arbitraje asistido y revisión de jugadas: al predecir posición y visibilidad por fotograma, puede alimentar sistemas de detección de botes y líneas, con la ventaja de que sigue funcionando en repeticiones de baja calidad.
- Procesamiento de archivos históricos degradados: su entrenamiento con scheduled sampling y su evaluación en 14 condiciones de degradación lo hacen adecuado para digitalizar y analizar vídeo antiguo con ruido, compresión agresiva o desenfoque.
- Integración en pipelines de visión en tiempo real: al no usar LSTM, la inferencia es paralelizable por secuencias y puede desplegarse en GPUs de consumo para procesar múltiples pistas simultáneamente.
- Investigación en tracking causal: sirve como baseline reproducible para estudiar realimentación de predicciones y scheduled sampling en tareas de seguimiento visual, con ablaciones publicadas (sin pista, con ruido, con teacher forcing).
- Generación de datasets anotados: las predicciones del modelo pueden usarse para preanotar secuencias de tenis y reducir el coste de etiquetado manual en proyectos de visión.

## Benchmarks y rendimiento

Resultados publicados en la model card (error en píxeles, menor es mejor):

| Modelo | Error en vídeo limpio (px) | Media en 14 condiciones (px) |
|---|---:|---:|
| Hint-SS (propuesto) | 49,4 | 117,1 ± 4,6 |
| TrackNet-style (sin pista) | 84,4 | 138,7 ± 9,0 |
| Hint-Noise (ruido sintético) | 112,7 | 165,1 ± 59,4 |
| Hint-TF (teacher forcing) | 126,3 | 208,4 ± 0,5 |

El modelo propuesto supera a TrackNetV2 en 8 de las 14 condiciones de degradación y no pierde en ninguna. La ablación con teacher forcing colapsa en test, lo que evidencia que la realimentación durante el entrenamiento es imprescindible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por secuencia con precisión FP32, dado el tamaño de los checkpoints (~14,5 MB) y la resolución de entrada de 256×144.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 o superior es suficiente para procesamiento en tiempo real de múltiples pistas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo, TorchScript o exportación a ONNX para inferencia optimizada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Recurrencia | Error en degradación | Licencia |
|---|---|---|---|---|---|
| Hint-SS (este) | U-Net ResNet-18 | 3 fotogramas + pista | Canal de pista gaussiano | 117,1 px (media 14 cond.) | MIT |
| TrackNet-style | U-Net ResNet-18 | 3 fotogramas | Ninguna | 138,7 px (media 14 cond.) | MIT |
| Hint-TF | U-Net ResNet-18 | 3 fotogramas + pista | Teacher forcing | 208,4 px (media 14 cond.) | MIT |
| TrackNetV2 | U-Net con arquitectura VGG-like | Secuencia de fotogramas | Ninguna | Inferior en 8/14 condiciones según el autor | No disponible |

La comparativa se limita a las variantes publicadas en el mismo repositorio y a TrackNetV2, citado como referencia. No se dispone de datos de otros trackers de pelota comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de visión específico para tenis; no generaliza a otros deportes ni a tareas de lenguaje sin reentrenamiento.
- El error absoluto en condiciones degradadas es elevado (117 px de media), lo que limita su uso en aplicaciones que requieran precisión subpíxel.
- La variante con teacher forcing (Hint-TF) colapsa en test; no debe desplegarse en producción.
- No se documentan sesgos demográficos ni de otro tipo, pero al entrenarse solo con TrackNet-Tennis puede heredar sesgos del dataset (condiciones de iluminación, superficies y cámaras concretas).
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí de predicciones falsas de visibilidad en oclusiones prolongadas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se especifican requisitos de atribución adicionales más allá de los de la licencia MIT.

## Enlaces

- Hugging Face: https://huggingface.co/v1nayh3g/where-is-the-ball
- Repositorio GitHub: https://github.com/v1nayh3g/where-is-the-ball
- Explorador web interactivo: https://v1nayh3g.github.io/where-is-the-ball/
- Dataset TrackNet-Tennis: no disponible en la información proporcionada
- Artículo o paper: no disponible en la información proporcionada
