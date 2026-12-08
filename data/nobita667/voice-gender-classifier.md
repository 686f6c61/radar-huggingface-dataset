# nobita667/voice-gender-classifier

## Resumen

El voice-gender-classifier es un modelo de clasificación de audio desarrollado por el usuario nobita667 (basado en el trabajo original de JaesungHuh) que predice el género de la voz de un hablante a partir de una muestra de audio. Se trata de un clasificador binario construido sobre una arquitectura ECAPA-TDNN, un modelo de verificación de hablante del estado del arte, al que se le añadió una capa lineal final para adaptarlo a la tarea de clasificación de género. El modelo cuenta con 15.471.682 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de aproximadamente 0,1 GB.

El problema que resuelve es concreto: dada una grabación de voz, determinar si el hablante es hombre o mujer. La aproximación es inteligente, ya que parte de un modelo de verificación de hablante preentrenado que ya captura representaciones ricas de las características vocales, y solo requiere un ajuste fino sobre el conjunto de desarrollo de VoxCeleb2. Según la model card, alcanza un 98,7 % de precisión en el split de test de identificación de VoxCeleb1.

Es relevante para desarrolladores que necesitan un componente ligero y fácil de desplegar para tareas de segmentación de audio, análisis demográfico aproximado o enriquecimiento de metadatos en pipelines de procesamiento de voz. Su licencia MIT y su reducido tamaño lo hacen accesible para prototipado rápido. No obstante, no es un modelo de lenguaje ni un modelo generativo: es un clasificador de audio especializado y acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (con capa lineal de clasificación binaria añadida) |
| Parametros totales | 15.471.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de género, independiente del idioma en principio) |
| Licencia | MIT |
| Formato de pesos | safetensors (con soporte pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

El modelo se basa en ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network), una arquitectura de red neuronal convolucional con atención por canales diseñada originalmente para verificación de hablante. La innovación de ECAPA-TDNN reside en el uso de atención por canales en las capas convolucionales, agregación multi-capa de características y una capa de pooling estadístico que captura momentos de orden superior. Sobre esta base, el autor tomó los pesos preentrenados del repositorio de TaoRuijie, añadió una capa lineal para producir dos clases (hombre/mujer) y realizó un ajuste fino supervisado.

El entrenamiento se llevó a cabo sobre el conjunto de desarrollo de VoxCeleb2, un corpus de audio de habla extraído de entrevistas de YouTube con más de un millón de utterances de más de 6.000 hablantes. No se especifica en la información disponible el número exacto de tokens de audio, la composición detallada del dataset ni si se emplearon técnicas de aumento de datos más allá del ajuste fino estándar. No se menciona el uso de RLHF ni DPO, algo esperable en un clasificador discriminativo de este tipo.

## Capacidades

- Clasificación binaria de género (hombre/mujer) a partir de una muestra de audio de voz.
- Función `predict` que acepta una ruta a fichero de audio y devuelve la etiqueta predicha directamente.
- Inferencia sobre CPU y GPU (el código de ejemplo soporta `cuda` si está disponible).
- Integración con Hugging Face Hub mediante `from_pretrained` (pytorch_model_hub_mixin).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en el sentido de generación de texto; la clasificación es sobre señal de audio.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Segmentación demográfica en pipelines de análisis de audio: el modelo permite etiquetar automáticamente grabaciones de voz con el género estimado del hablante, útil en estudios de audiencia o análisis de contenido. Su reducido tamaño (0,1 GB) permite procesar grandes volúmenes en paralelo.
- Enriquecimiento de metadatos en plataformas de podcast o vídeo: al subir un fichero de audio, el clasificador puede añadir automáticamente un campo de género del hablante para mejorar la búsqueda y recomendación.
- Preprocesado para sistemas de verificación de hablante: la etiqueta de género puede usarse como característica auxiliar para separar modelos o reducir el espacio de búsqueda en sistemas de reconocimiento de hablante.
- Control de calidad en datasets de voz: permite detectar desequilibrios de género en corpus de entrenamiento o auditar la composición demográfica de un conjunto de datos antes de usarlo.
- Filtrado y moderación en aplicaciones de atención al cliente: en un sistema de call center, clasificar el género del interlocutor puede alimentar analíticas de diversidad o enrutamiento condicionado (con las cautelas éticas y legales correspondientes).
- Prototipado rápido y demos interactivas: gracias a su licencia MIT y su integración con Hugging Face Spaces (existe una demo online), sirve para validar ideas de producto basadas en clasificación de voz sin necesidad de entrenar desde cero.
- Investigación en sesgos de género en IA: al ser un modelo pequeño y abierto, es útil como caso de estudio para medir sesgos de género en clasificadores de voz entrenados sobre VoxCeleb.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| VoxCeleb1 identification test split (accuracy) | 98,7 % | Dato reportado en la model card |

No se han publicado resultados adicionales de benchmarks (por ejemplo, en otros conjuntos o con métricas de F1, precisión/recall por clase) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (15,5 M de parámetros, ~62 MB de pesos) más el overhead de activaciones, que es mínimo para audios de pocos segundos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece holgura. También funciona en CPU para volúmenes moderados.
- Cabe en cualquier GPU de consumo (RTX 20xx, 30xx, 40xx) e incluso en dispositivos de borde con PyTorch.
- Opciones de despliegue: PyTorch nativo (el código de ejemplo usa `model.predict`), exportación a TorchScript u ONNX no documentada pero viable por la simplicidad de la arquitectura. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido, se espera latencia de milisegundos por utterance en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nobita667/voice-gender-classifier | 15,5 M | Clasificación de género | no aplica (audio) | MIT | Hugging Face |
| JaesungHuh/voice-gender-classifier | no disponible | Clasificación de género | no aplica (audio) | no disponible | Hugging Face |
| ECAPA-TDNN (TaoRuijie) | no disponible | Verificación de hablante | no aplica (audio) | no disponible | GitHub |

No se dispone de datos de benchmarks comparativos con otros clasificadores de género en la información proporcionada. La comparativa se limita a señalar la relación directa con el modelo original de JaesungHuh y con la arquitectura base ECAPA-TDNN.

## Limitaciones y advertencias

- Sesgo demográfico: el propio autor advierte que VoxCeleb no representa a la población global; el modelo puede tener sesgos no intencionados por edad, etnia, acento o calidad de grabación.
- Riesgo de clasificación errónea en voces no binarias, infantiles, ancianas o con patologías vocales, ya que el modelo solo contempla dos clases.
- Riesgo de alucinación no aplica (es un clasificador, no generativo), pero sí de falsos positivos/negativos con alta confianza.
- Limitaciones de idioma: no se especifican idiomas soportados; aunque la tarea es acústica, el rendimiento puede degradarse en idiomas poco representados en VoxCeleb (predominantemente inglés).
- Restricciones de licencia: MIT permite uso comercial, pero el uso para perfilado de género puede estar sujeto a regulaciones de protección de datos (RGPD) y a consideraciones éticas; se recomienda evaluar el impacto antes de desplegarlo en producción.
- Caveat de producción: el modelo se distribuye con código de inferencia que depende de un repositorio GitHub externo y de pesos que también se ofrecen por Google Drive; conviene verificar la integridad y la reproducibilidad de la carga de pesos.
- No se han publicado métricas de calibración ni curvas ROC/precisión-recall en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nobita667/voice-gender-classifier
- Modelo original en Hugging Face: https://huggingface.co/JaesungHuh/voice-gender-classifier
- Demo online: https://huggingface.co/spaces/JaesungHuh/voice-gender-classifier
- Repositorio GitHub original: https://github.com/JaesungHuh/voice-gender-classifier
- Repositorio ECAPA-TDNN de TaoRuijie: https://github.com/TaoRuijie/ECAPA-TDNN
- Paper ECAPA-TDNN: https://arxiv.org/abs/2005.07143
- Pesos preentrenados (Google Drive): https://drive.google.com/file/d/1ojtaa6VyUhEM49F7uEyvsLSVN3T8bbPI/view?usp=sharing
- Dataset VoxCeleb (referencia): https://www.robots.ox.ac.uk/~vgg/data/voxceleb/
