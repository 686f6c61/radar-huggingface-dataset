# wq2012/univ_full_resnet34_arcface

## Resumen

`wq2012/univ_full_resnet34_arcface` es un modelo de extracción de embeddings de locutor (speaker embeddings) desarrollado por el usuario wq2012 dentro de la biblioteca de código abierto FlaxSpeaker, una reimplementación en JAX/Flax de algoritmos de reconocimiento de locutor publicados en artículos científicos (GE2E, Dr-Vectors, ATP y PFAS). El modelo produce vectores de 256 dimensiones pensados para tareas de verificación e identificación de locutor mediante similitud coseno.

Se trata de un checkpoint de arquitectura ResNet-34 de tamaño `large` con pooling temporal de estadísticas (`stats`), entrenado con pérdida ArcFace sobre un corpus universal de 12.193 locutores y 464.557 enunciados que combina VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1/2 y LibriSpeech 960h, con 81.000 pasos de entrenamiento (batch 512) y aumento de datos MUSAN/RIR/muestreo de velocidad.

El autor lo archiva explícitamente como baseline de su "Ablation Zoo" para comparaciones de paper y compatibilidad descendente, y recomienda usar los checkpoints flagship ERes2Conformer para despliegues nuevos en producción. Su relevancia reside en ser un checkpoint ligero (unos 24,5 millones de parámetros) con exportaciones ONNX y TFLite int8, útil como referencia reproducible y para integración en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (`large`) con pooling temporal `stats` |
| Parametros totales | 24.589.488 (metadatos Hub); 24.551.472 de inferencia (encoder + cabeza de scoring, excluye clasificador solo de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto de texto: ventana de audio completa de hasta 3000 frames (30 s) con máscara en JAX; ventana fija de 180 frames (1,8 s) sin máscara en las exportaciones TFLite |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite `model_fp32.tflite` y `model_int8.tflite`) |
| Idiomas soportados | No disponible (modelo de audio independiente del idioma; entrenado con datos en inglés y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (FP32/INT8), ONNX (según tags del repositorio) |
| Dimension de embedding | 256 |
| Funcion de perdida | ArcFace |
| Frontend de audio | Mel log-natural de 80 dimensiones a 16.000 Hz, VAD por energía a nivel de frame y CMVN (`flaxspeaker.AudioFrontend`, no es un `AutoFeatureExtractor` de Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de red convolucional ResNet-34 (`large`) sobre espectrogramas Mel de 80 dimensiones, con pooling temporal basado en estadísticas (`stats`) y una cabeza de clasificación entrenada con pérdida ArcFace. La verificación se resuelve por similitud coseno entre embeddings de 256 dimensiones. Las cabezas incluidas en los pesos son las de GE2E (`w,b`), Dr-Vector o PFAS según corresponda, y los archivos TFLite exportan únicamente el encoder con entrada fija de 1,8 segundos (`[1, 180, 80]` → `[1, 256]`).

El entrenamiento se realizó durante 81.000 pasos con batch de 512 enunciados (unas 86 épocas, semilla 42, warmup de 2.500 pasos) sobre 12.193 locutores y 464.557 enunciados limpios de VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, sin solapamiento de locutores con los conjuntos de evaluación, y con aumento de datos MUSAN/RIR y perturbación de velocidad de 3 vías. El checkpoint se entrenó con recortes variables de longitud `U(140, 200)` frames y máscara exacta de validez. La fidelidad coseno de las exportaciones TFLite frente a JAX es de al menos 0,9999.

## Capacidades

- Extracción de embeddings de locutor de 256 dimensiones para verificación e identificación.
- Verificación de locutor por similitud coseno a partir de un número arbitrario de enunciados de registro.
- Identificación de locutor cerrada o abierta mediante comparación 1-N contra una galería de embeddings.
- Procesamiento de audio a 16.000 Hz con frontend propio (Mel de 80 dimensiones, VAD por energía, CMVN).
- Inferencia en secuencia completa enmascarada (hasta 30 s) en JAX; inferencia sobre ventana fija de 1,8 s en TFLite.
- Exportaciones portables a ONNX y TFLite (FP32 e INT8) para despliegue fuera de JAX.
- No dispone de soporte de tool calling, agentes, generación de texto, visión ni razonamiento multi-paso.

## Casos de uso

- Control de acceso por voz: el modelo compara el embedding de una muestra de voz contra el embedding registrado del usuario con similitud coseno y decide aceptar o rechazar según un umbral calibrado con las métricas EER y minDCF publicadas en `eval_results.json`.
- Verificación biométrica en banca telefónica: se agregan embeddings de 3 enunciados (evaluación de 3-utt incluida en el checkpoint) para reducir el EER frente a una única muestra y validar la identidad del cliente durante la llamada.
- Autenticación en dispositivos embebidos: las exportaciones `model_int8.tflite` con ventana fija de 1,8 s y encoder de unos 24,5 millones de parámetros permiten ejecutar verificación local en móviles o placas sin depender de la nube.
- Diarización o agrupación de hablantes: los embeddings por segmento se clusterizan (por ejemplo, con k-means o agglomerative clustering) para separar quién habla en cada tramo de una grabación de reuniones o entrevistas.
- Detección de locutor en catálogos de audio: se precalculan embeddings de un archivo de podcasts y se buscan apariciones de un locutor concreto mediante búsqueda vectorial 1-N.
- Pipeline de evaluación y referencia de investigación: al ser un baseline del Ablation Zoo con `eval_results.json` incluido (EER, minDCF, ROC-AUC, intervalos bootstrap del 95 % y subconjunto VoxCeleb1-O de 10 locutores), sirve para reproducir comparaciones entre backbones ResNet y ERes2Conformer.
- Limpieza y filtrado de datasets de voz: se calculan embeddings de todo el corpus para detectar duplicados de locutor o fugas entre particiones de entrenamiento y evaluación.

## Benchmarks y rendimiento

La model card referencia `eval_results.json` y tablas de métricas (1-utt y 3-utt EER, minDCF, ROC-AUC, intervalos bootstrap del 95 % y subconjunto VoxCeleb1-O), pero los valores numéricos de esas tablas no están incluidos en la información proporcionada. Datos citados en el texto: desviación estándar entre semillas 0-2 de 0,08-0,41 % absoluto en EER agrupado 1-utt, y semiancho de intervalo bootstrap del 95 % de ~0,8 % con 8.000 ensayos.

No se han publicado resultados de benchmarks numéricos completos en la información disponible.

## Requisitos de hardware

- Con 24,5 millones de parámetros, el peso en FP32 ocupa aproximadamente 98 MB y en INT8 unos 25 MB; el repositorio completo mide 0,4 GB incluyendo todas las exportaciones.
- Inferencia en GPU consumer: cabe holgadamente en cualquier GPU con 4 GB o más de VRAM (RTX 3060, RTX 4090, incluso iGPU con memoria compartida), ya que el modelo es de tamaño pequeño y procesa ventanas de 1,8 s a 30 s.
- GPU de centro de datos (A100, H100) solo serían necesarias para procesamiento masivo en lotes de miles de embebidos por segundo; no aportan precisión adicional.
- El tamaño de lote y el rendimiento (throughput y latencia) exactos no están disponibles en la información proporcionada.
- Opciones de despliegue: JAX/Flax (biblioteca `flaxspeaker`, inferencia con máscara y secuencia completa), TFLite (FP32/INT8, ventana fija de 1,8 s), ONNX para runtimes estándar, y SafeTensors/Msgpack para conversión a otros frameworks.
- La model card no documenta soporte explícito en vLLM, llama.cpp u Ollama, que no aplican a un modelo de audio de este tipo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_resnet34_arcface` (este modelo) | 24,5 M (inferencia) | ResNet-34 + ArcFace | Audio hasta 30 s en JAX; 1,8 s en TFLite | Apache-2.0 | Hugging Face, PyPI `flaxspeaker`, GitHub |
| `wq2012/univ_full_eres2conformer_base_diar` | No disponible | ERes2Conformer base | No disponible | No disponible | Hugging Face (FlaxSpeaker Collection) |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | No disponible | ERes2Conformer XL | No disponible | No disponible | Hugging Face (FlaxSpeaker Collection) |
| `wq2012/univ_full_eres2conformer_xl_vox2_diar` | No disponible | ERes2Conformer XL | No disponible | No disponible | Hugging Face (FlaxSpeaker Collection) |

El autor indica que los tres ERes2Conformer son los flagship recomendados para nuevos despliegues frente a este baseline ResNet, pero no se proporcionan parámetros, métricas ni licencias de esos checkpoints en la información disponible. Tampoco hay datos de comparación con modelos de terceros (por ejemplo, de la familia ECAPA-TDNN o WeSpeaker).

## Limitaciones y advertencias

- El autor lo marca como checkpoint legacy/baseline de su Ablation Zoo y desaconseja su uso en producción nueva en favor de los flagship ERes2Conformer.
- No es un producto oficial de Google; la implementación se reconstruyó desde cero a partir de los papers, sin código ni datos propietarios.
- El frontend de audio es la clase `AudioFrontend` de `flaxspeaker` (Mel de 80 dimensiones, VAD por energía, CMVN), no un `AutoFeatureExtractor` de Hugging Face: integrarlo con pipelines estándar requiere adaptación.
- Las exportaciones TFLite solo aplican sobre una ventana fija de 180 frames (1,8 s) con recorte central y sin máscara; para grabaciones largas se pierde contexto y no coincide exactamente con la inferencia JAX de secuencia completa.
- Los datos de evaluación de la model card proceden de inferencia JAX enmascarada de hasta 30 s; los números TFLite son aproximaciones con fidelidad coseno ≥ 0,9999.
- El conjunto de entrenamiento es de inglés y chino (LibriSpeech, VoxCeleb y CN-Celeb); el comportamiento en otras lenguas o acentos no se documenta.
- La variabilidad entre semillas (0,08-0,41 % EER) y el semiancho del intervalo bootstrap (~0,8 %) implican que diferencias pequeñas en EER entre checkpoints no son significativas; el umbral operativo debe calibrarse localmente.
- No se documentan sesgos por género, edad o acento, ni riesgos de suplantación (deepfakes, grabaciones reproducidas); en verificación biométrica se recomienda combinar con detección de replay y pruebas anti-spoofing.
- La licencia Apache-2.0 permite uso comercial, pero no se aclara en la información disponible la licencia de los datasets subyacentes ni el cumplimiento de los términos de VoxCeleb y CN-Celeb.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_resnet34_arcface
- Colección Ablation Zoo (55 modelos): https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Colección principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Checkpoint flagship recomendado (diarización adapt): https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Checkpoint flagship recomendado (Vox2 diar): https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Checkpoint flagship recomendado (base diar): https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
