# wq2012/univ_full_eres2conformer_base_diar

## Resumen

`univ_full_eres2conformer_base_diar` es un modelo de extraccion de embeddings de hablante (speaker embeddings) de 256 dimensiones, implementado en JAX/Flax dentro de la libreria `flaxspeaker` por el autor `wq2012`. Se trata de una reimplementacion desde cero, basada unicamente en articulos publicados (GE2E, Dr-Vectors, ATP y PFAS) y sin codigo ni datos propietarios, de algoritmos de reconocimiento de hablante. El modelo combina un backbone `eres2conformer` en configuracion `base` con pooling temporal `catp` y un objetivo de entrenamiento Sub-Center ArcFace (K=3, escala 32, margen 0.32), y se evalua con similitud coseno.

El checkpoint es un modelo universal entrenado sobre 22.929 hablantes y 2.345.502 enunciados limpios procedentes de siete corpus (VoxCeleb2-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), con augmentation MUSAN/RIR y perturbacion de velocidad, excluyendo estrictamente todos los hablantes de VoxCeleb1 para permitir evaluacion zero-shot en VoxCeleb1-O/E/H. La variante `diar` esta orientada a tareas de diarizacion y verificacion de hablante.

Su relevancia radica en que ofrece un pipeline completo reproducible (frontend de audio, VAD, CMVN y cabezas de scoring) con pesos en SafeTensors, Msgpack, TFLite y ONNX, bajo licencia Apache 2.0, y con presupuesto de entrenamiento y semillas documentados: 140.000 pasos con batch de 512 y semilla 42, aproximadamente 29,47 epocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `eres2conformer` (`base`) con pooling temporal `catp` |
| Parametros totales | 7.278.042 (metadatos del Hub); 7.249.162 de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 180 frames (1,8 s) en exportaciones TFLite; inferencia JAX con mascara hasta 3000 frames (30 s) |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite y ONNX) |
| Idiomas soportados | no disponible (modelo de hablante, independiente del idioma; entrenado con corpus en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`), Flax Msgpack (`flax_model.msgpack`), TFLite (`model_fp32.tflite`, `model_int8.tflite`), ONNX (`model_fp32.onnx`, `model_int8.onnx`) |

## Arquitectura y entrenamiento

El backbone es un `eres2conformer` en tamano `base`, una arquitectura conformer orientada a reconocimiento de hablante, seguida de pooling temporal atencional `catp` (repurposed de un articulo de identificacion de idioma, arXiv:2202.12163) y una cabeza de clasificacion Sub-Center ArcFace (Deng et al. 2020) con K=3 subcentros, escala 32 y margen 0.32. La verificacion se realiza por similitud coseno sobre embeddings de 256 dimensiones. El frontend de audio es un `flaxspeaker.AudioFrontend` propio: Mel de 80 dimensiones en escala logaritmica natural a 16 kHz, VAD a nivel de frame y CMVN; no es un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se realizo durante 140.000 pasos con batch de 512 enunciados (unas 29,47 epocas), warmup de 2500 pasos y semilla 42, sobre 22.929 hablantes y 2.345.502 enunciados limpios expandidos con perturbacion de velocidad en tres vias y augmentation MUSAN/RIR. Los corpus empleados son VoxCeleb2-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome con turnos conversacionales sin solapamiento, excluyendo todos los hablantes de VoxCeleb1. Los recortes de entrenamiento fueron variables en `U(80, 220)` frames con mascara de validez exacta; la huella de perdida en el paso 0 archivada es 12,3947 y la reproducida con el codigo actual y recortes `U(80, 220)` es 12,3946. La desviacion estandar entre semillas 0-2 del EER agrupado de 1 utterance es de 0,08-0,41 % absoluto, y el intervalo de confianza bootstrap del 95 % con 8000 ensayos tiene una semianchura de aproximadamente 0,8 %.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones para verificacion e identificacion.
- Verificacion de hablante por similitud coseno (scorer `cosine`).
- Reconocimiento de hablante en modalidad zero-shot sobre VoxCeleb1-O/E/H.
- Entrenamiento y evaluacion con metricas EER, minDCF y ROC-AUC a 1 y 3 utterances.
- Diarizacion de hablante (variante `diar`) con turnos conversacionales sin solapamiento.
- Procesamiento de audio de hasta 30 s (3000 frames) con inferencia JAX enmascarada.
- Exportacion a TFLite y ONNX en FP32 e INT8 para despliegue en dispositivos.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: es un modelo de audio de extraccion de caracteristicas.

## Casos de uso

- Verificacion biométrica de voz en control de acceso: el modelo genera un embedding de 256 dimensiones por utterance y se compara por coseno contra una plantilla enrollada del usuario; el EER de 1,12 % en VoxCeleb1-O con inferencia JAX completa lo hace adecuado para umbrales de seguridad moderados.
- Diarizacion de reuniones y llamadas: con entrada conversacional de hasta 30 s por ventana y la variante `diar` entrenada con AMI, ICSI y CallHome, se pueden segmentar y agrupar intervenciones por hablante en actas automaticas.
- Autenticacion en call centers y banca telefonica: el pipeline incluye VAD y CMVN, lo que permite descartar silencios y normalizar la senal antes de comparar la voz del cliente con su plantilla.
- Indexado y busqueda de archivos de audio: los embeddings de 256 dimensiones se pueden almacenar en una base vectorial para recuperar fragmentos por voz de hablante.
- Despliegue en dispositivo con TFLite/ONNX cuantizado: con `model_int8.tflite` y una ventana fija de 180 frames (1,8 s) se obtiene un EER de 2,74 % en VoxCeleb1-O y una fidelidad coseno media frente a FP32 de 0,999403, adecuado para aplicaciones moviles o embebidas.
- Investigacion reproducible en reconocimiento de hablante: el codigo JAX y los pesos permiten reentrenar y comparar variantes de pooling, cabezas ArcFace y esquemas de aumento sin depender de infraestructura propietaria.
- Evaluacion de sesgos y robustez acustica: la documentacion de corpus y augmentation MUSAN/RIR facilita analizar el comportamiento bajo ruido y reverberacion en entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados exhaustivos de benchmarks en la informacion disponible, pero la model card aporta datos parciales de EER en VoxCeleb1-O:

| Metrica | Valor | Condiciones |
|---|---|---|
| EER 1-utt (VoxCeleb1-O oficial, 37.611 trials) | 1,12 % | Inferencia JAX enmascarada de secuencia completa (hasta 3000 frames / 30 s) |
| EER 1-utt (VoxCeleb1-O) | 2,73 % | TFLite FP32, recorte central de 180 frames |
| EER 1-utt (VoxCeleb1-O) | 2,74 % | TFLite INT8, recorte central de 180 frames |
| Fidelidad coseno FP32 vs INT8 | 0,999403 (media) | Medida en entradas de 180 frames |

No hay datos de comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Con 7,25 millones de parametros de inferencia, el modelo cabe en cualquier GPU de consumo, incluso en CPU.
- VRAM estimada en FP32: alrededor de 30 MB para pesos, mas activaciones segun la longitud de secuencia (hasta 30 s).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente. El entrenamiento se realizo en TPU segun la model card.
- Despliegue: inferencia nativa en JAX/Flax; exportaciones TFLite (ventana fija de 180 frames) y ONNX (longitud dinamica `(B, T, 80)`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_base_diar` | 7,28 M totales (7,25 M inferencia) | Hasta 3000 frames (30 s) en JAX; 180 frames en TFLite | EER 1,12 % en VoxCeleb1-O (JAX, 1-utt); 2,73 % FP32 / 2,74 % INT8 en TFLite | Apache 2.0 | Hugging Face, GitHub y PyPI (`flaxspeaker`) |
| Otros modelos `eres2conformer` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado modelos comparable con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara explicitamente que no es un producto oficialmente soportado por Google; es una reimplementacion independiente.
- Las exportaciones TFLite usan una ventana fija y sin mascara de 180 frames (1,8 s), lo que degrada el EER de 1,12 % a 2,73-2,74 %; para secuencias largas hay que usar JAX enmascarado o las exportaciones ONNX de longitud dinamica.
- Frontend propio (`flaxspeaker.AudioFrontend`): no es compatible directamente con `AutoFeatureExtractor` de Hugging Face, por lo que el pipeline de inferencia debe respetar exactamente el Mel de 80 dimensiones a 16 kHz, el VAD y el CMVN.
- Idiomas soportados no documentados; el entrenamiento se realizo con corpus en ingles y chino (LibriSpeech, Fisher, VoxCeleb, CN-Celeb, AMI, ICSI, CallHome), lo que puede introducir sesgo en otros idiomas.
- Riesgo de confusion en condiciones acusticas adversas no evaluadas (solapamiento de hablantes, microfonos lejanos, ruido extremo); los resultados publicados son en gran parte zero-shot sobre VoxCeleb1.
- La cuantizacion INT8 mantiene fidelidad alta (coseno medio 0,999403) pero incrementa el EER ligeramente frente a FP32.
- No hay garantia de equidad entre generos, edades o acentos: no se documentan evaluaciones demograficas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el rendimiento en el dominio propio antes de produccion.
- La variante `diar` esta entrenada con turnos sin solapamiento, por lo que puede fallar en escenas con habla simultanea.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_base_diar
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- GE2E, arXiv:1710.10467: https://arxiv.org/abs/1710.10467
- Dr-Vectors, arXiv:2104.01989: https://arxiv.org/abs/2104.01989
- ATP, arXiv:2202.12163: https://arxiv.org/abs/2202.12163
- PFAS, arXiv:2203.05642: https://arxiv.org/abs/2203.05642
