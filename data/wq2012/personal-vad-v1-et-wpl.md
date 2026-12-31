# wq2012/personal-vad-v1-et-wpl

## Resumen

`wq2012/personal-vad-v1-et-wpl` es una reproducción open source del modelo Personal VAD 1.0 (Ding et al., Odyssey 2020), un detector de actividad de voz personalizado (personal VAD) que decide, trama a trama, si la voz activa pertenece a un hablante objetivo concreto. Lo desarrolla el usuario wq2012 dentro del proyecto `personal-vad`, entrenado desde cero en TensorFlow sobre el benchmark multilingüe MLS (ocho idiomas), ante la imposibilidad de acceder a los datos internos de Google usados en el artículo original.

El modelo es deliberadamente pequeño: 129.795 parámetros entrenables, una LSTM de 2 capas con 64 unidades y una capa fully connected de 64 dimensiones, condicionada por un vector de hablante (d-vector) de 256 dimensiones. La variante `et` (embedding-conditioned training) emplea una pérdida pairwise ponderada (`weighted_pairwise`, con `w_<ns,ntss>=0.1`) y se distribuye tanto en safetensors como en TFLite en FP32 y cuantizado a 8 bits, pensado para despliegue en dispositivo.

Su relevancia práctica radica en que resuelve un problema de producción muy concreto —filtrar la voz del usuario objetivo frente a otros hablantes y ruido de fondo en streaming— con un coste computacional mínimo y sin dependencias de PyTorch, SpeechBrain o JAX: todo el pipeline, incluido el extractor de embeddings de hablante, funciona en TensorFlow/NumPy puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (64 unidades) + capa FC de 64 dimensiones, condicionada por d-vector de 256 dimensiones |
| Parametros totales | 129.795 entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana causal de 14 tramas (140 ms) para los scores de hablante a nivel de trama |
| Tipos de cuantizacion | FP32 y cuantizacion dinamica de rango 8 bits (TFLite) |
| Idiomas soportados | no disponible (entrenado con datos de 8 idiomas: de, en, es, fr, it, nl, pl, pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Keras HDF5 (`model.weights.h5`), TFLite FP32 y TFLite cuantizado 8 bits |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Personal VAD 1.0: una red recurrente ligera (`backbone` `lstm_v1`, dos capas LSTM de 64 unidades) seguida de una capa fully connected de 64 dimensiones que recibe como entrada log-Mel filterbank de 100 dimensiones y se condiciona con un d-vector de hablante de 256 dimensiones normalizado L2. La salida es una probabilidad por trama de que la voz activa corresponda al hablante objetivo. La variante `et` aplica entrenamiento condicionado por embedding con pérdida pairwise ponderada (`weighted_pairwise`, `w_<ns,ntss>=0.1`), que penaliza de forma asimétrica las confusiones entre hablante no objetivo y objetivo.

El entrenamiento se realizó desde cero con la librería `personal-vad` sobre 98 hablantes de entrenamiento (1.159 enunciados) del benchmark MLS de 8 idiomas, combinando las 7 lenguas no inglesas de `facebook/multilingual_librispeech` con LibriSpeech (OpenSLR 12) para el inglés. Cada enunciado se recorta a un máximo de 1,45 s con márgenes de 0,12 s de ruido de sala, y las etiquetas binarias de referencia se generan mediante umbralización de energía log-Mel en banda vocal y varianza espectral con suavizado morfológico de hang-over, en lugar de alineamiento forzado de ASR. Se optimizó con Adam (`lr = 2.5e-3`) durante 8 épocas sobre audio limpio y mezclas contrafactuales multi-objetivo sintéticas (MTR). Para converger sin un encoder neural de hablante preentrenado, se inicializaron las capas de condicionamiento con proyecciones ridge lineales calculadas solo con el split de entrenamiento (`w_x_v1`, `w_x_v2`, `w_e_32` en `speaker_subspace.npz`).

Una innovación destacable es el extractor de embeddings de hablante propio: en lugar del modelo LSTM de 3 capas y 4,88 M de parámetros entrenado con pérdida GE2E sobre datos propietarios, se usa un subespacio lineal abierto (`OpenSetSpeakerSubspace`, 472,8 KB) que combina un resumen acústico causal multi-resolución de 360 dimensiones (log-Mel de 40 bandas con media, desviación, desviaciones positivas y negativas y delta RMS, más log-Mel de 80 bandas con media y desviación) con una proyección LDA regularizada + WCCN + PCA de rango completo a 256 dimensiones, normalizada L2. Este extractor alcanza un ROC-AUC de 0,9579 en 16 hablantes de desarrollo no vistos y 0,9449 en 40 hablantes de test no vistos (480 enunciados en 8 idiomas), con similitud coseno media de 0,5424 en positivos frente a -0,0166 en negativos.

## Capacidades

- Detección de actividad de voz personalizada a nivel de trama: distingue la voz del hablante objetivo frente a otros hablantes y ruido de fondo.
- Condicionamiento por hablante: acepta d-vectors de 256 dimensiones normalizados L2, tanto los generados por `speaker_subspace.npz` como cualquier embedding neural externo.
- Inferencia en streaming con estado: los flatbuffers TFLite son stateful (`state_in` -> `(probs, state_out)`), aptos para procesamiento continuo trama a trama.
- Evaluación multilingüe: entrenado y evaluado sobre 8 idiomas (alemán, inglés, español, francés, italiano, neerlandés, polaco y portugués).
- Verificación de hablante en conjunto abierto mediante el subespacio LDA+WCCN+PCA incluido.
- Despliegue en dispositivo: versión cuantizada a 8 bits de 265,37 KB.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Wake word y activación por voz en dispositivos: el modelo filtra las tramas que no pertenecen al usuario registrado antes de pasar el audio al reconocedor, reduciendo activaciones falsas por voces de terceros o televisión de fondo con solo 129.795 parámetros.
- Asistentes de voz personales en el móvil: al ser un flatbuffer TFLite stateful de 265 KB cuantizado, cabe en el presupuesto de memoria de un DSP o NPU móvil y puede ejecutarse de forma continua sin agotar batería.
- Transcripción de reuniones con separación de hablante: combinado con un d-vector del usuario, se usa para marcar qué segmentos corresponden al propietario del dispositivo y priorizar su transcripción o diarización.
- Grabación selectiva y privacidad: en aplicaciones de notas de voz o dictado, el modelo decide cuándo abrir el micrófono o almacenar audio solo cuando habla la persona autorizada, evitando capturar conversaciones ajenas.
- Preprocesado para ASR en entornos ruidosos: como etapa previa a un sistema de reconocimiento, recorta silencios y voz de otros hablantes, reduciendo el coste de decodificación y las inserciones espurias.
- Evaluación de calidad de llamadas y atención al cliente: permite medir la proporción de tiempo de habla del agente frente al cliente en grabaciones multilingües, con umbrales ajustables por el score por trama.
- Investigación en reproducción de Personal VAD: sirve como referencia reproducible y ligera para comparar variantes de condicionamiento (`et` frente a otras) y funciones de pérdida sobre el benchmark MLS de 8 idiomas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| micro-mAP en conjunto de test concatenado (40 hablantes no vistos) | 0,8463 |
| Exactitud global por trama (frame accuracy) | 0,7684 |
| ROC-AUC de verificación de hablante, 16 hablantes de desarrollo no vistos (192 enunciados) | 0,9579 |
| ROC-AUC de verificación de hablante, 40 hablantes de test no vistos (480 enunciados, 8 idiomas) | 0,9449 |
| Similitud coseno media en pares positivos / negativos | 0,5424 / -0,0166 |

No se han publicado en la información disponible resultados comparativos frente a los modelos originales de los artículos de Personal VAD 1.0 y 2.0, ya que estos se entrenaron con datos internos no públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 (checkpoint safetensors de 507,75 KB; TFLite FP32 de 630,22 KB) y alrededor de 265 KB en la versión cuantizada a 8 bits, sin contar el estado recurrente de la LSTM.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte TensorFlow (T4, L4, A100, H100, RTX 4090) ejecuta la inferencia con latencia despreciable.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores o DSP con soporte TFLite Micro, dado el tamaño del flatbuffer cuantizado.
- Opciones de despliegue: TensorFlow/Keras con `model.safetensors` o `model.weights.h5`, TensorFlow Lite (intérprete estándar o TFLite Micro) con los flatbuffers stateful, y la librería `personal-vad` para el pipeline completo de extracción de embeddings y entrenamiento.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La ventana causal de 14 tramas (140 ms) para los scores de hablante a nivel de trama marca el orden de magnitud del retardo algorítmico del condicionamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/personal-vad-v1-et-wpl` | 129.795 | ventana causal de 14 tramas (140 ms) para scores de hablante | micro-mAP 0,8463; ROC-AUC de hablante 0,9449 en test | Apache 2.0 | Hugging Face, safetensors y TFLite |
| Personal VAD 1.0 original (Ding et al., 2020) | no disponible | no disponible | no disponible (datos internos de Google) | no disponible | no disponible públicamente |
| Personal VAD 2.0 original (Ding et al., 2022) | no disponible | no disponible | no disponible (datos internos de Google) | no disponible | no disponible públicamente |
| Silero VAD | no disponible | no disponible | no disponible en esta información | no disponible en esta información | no disponible en esta información |

La comparativa directa con los modelos originales no es posible porque sus pesos y conjuntos de evaluación no son públicos; además, Silero VAD es un detector de voz genérico, no condicionado por hablante, por lo que no cubre la misma tarea.

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google; se trata de una reproducción independiente y sus métricas no son directamente comparables con las de los artículos originales, que usaron datos propietarios.
- El extractor de embeddings de hablante es un subespacio lineal entrenado con solo 98 hablantes y 1.159 enunciados, muy lejos de la cobertura de un encoder neural GE2E; el ROC-AUC de 0,9449 en test refleja ese compromiso y puede degradarse con hablantes, canales o acentos fuera de distribución.
- Las etiquetas de referencia se generan con umbralización de energía y varianza espectral, no con alineamiento forzado de ASR, por lo que la exactitud por trama de 0,7684 está medida contra un objetivo aproximado.
- Los enunciados de entrenamiento y evaluación se recortan a 1,45 s con márgenes de 0,12 s; el comportamiento en grabaciones muy largas o con cambios de canal no está caracterizado en la información disponible.
- La lista de idiomas soportados no está declarada explícitamente en los metadatos del Hub; los 8 idiomas citados corresponden al conjunto de entrenamiento.
- Riesgo de confusión entre hablantes con timbres similares o en condiciones de ruido severo, inherente a un modelo de 129.795 parámetros y a un condicionamiento lineal.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantía de idoneidad para producción ni de exactitud en dominios no evaluados.
- El modelo solo realiza detección de actividad de voz personalizada; no transcribe, no genera texto y no debe emplearse para tareas fuera de ese ámbito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/personal-vad-v1-et-wpl
- Librería `personal-vad`: https://github.com/wq2012/personal_vad
- Artículo Personal VAD 1.0 (Ding et al., Odyssey 2020): https://arxiv.org/abs/1908.04284
- Artículo Personal VAD 2.0 (Ding et al., INTERSPEECH 2022): https://arxiv.org/abs/2204.03793
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- OpenSLR 12 (LibriSpeech): https://www.openslr.org/12
