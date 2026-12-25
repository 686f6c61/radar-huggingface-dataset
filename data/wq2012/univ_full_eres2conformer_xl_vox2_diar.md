# wq2012/univ_full_eres2conformer_xl_vox2_diar

## Resumen

`univ_full_eres2conformer_xl_vox2_diar` es un modelo de extraccion de embeddings de hablante (speaker verification/recognition) desarrollado por el usuario wq2012 dentro del proyecto FlaxSpeaker, una reimplementacion desde cero en JAX/Flax de algoritmos publicados de reconocimiento de locutor. No es un producto oficial de Google: se ha construido exclusivamente a partir de papers (GE2E, Dr-Vectors, ATP y PFAS), sin codigo ni datos propietarios.

El modelo usa un backbone ERes2Conformer en variante XL con pooling temporal CAtP y se entrena con Sub-Center ArcFace (K=3, scale=32, margin=0.32). Produce embeddings de 256 dimensiones y se evalua mediante similitud coseno. Su interes principal es que es un checkpoint universal entrenado con 22.929 hablantes y 2.345.502 enunciados limpios de siete corpus (VoxCeleb2-dev, CN-Celeb 1+2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome), excluyendo estrictamente todos los hablantes de VoxCeleb1 para permitir evaluacion zero-shot.

La relevancia practica reside en su orientacion a diarizacion y reconocimiento de locutor en entornos abiertos y conversacionales, con licencia Apache 2.0 y exportaciones a SafeTensors, Flax Msgpack, TFLite y ONNX, lo que facilita el despliegue tanto en servidor como en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (backbone `eres2conformer`, variante `xl`) con pooling temporal CAtP |
| Parametros totales | 64.485.852 (metadatos del Hub); 64.376.300 de inferencia (encoder + cabeza de scoring, sin clasificador de entrenamiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija de contexto textual; ventana de audio evaluada hasta 3000 frames (30 s) en modo JAX con mascara. Exportaciones TFLite con ventana fija de 180 frames (1,8 s) |
| Tipos de cuantizacion | FP32 e INT8 (exportaciones TFLite y ONNX); pesos en SafeTensors y Msgpack sin cuantizar especificada |
| Idiomas soportados | No disponibles (modelo independiente del idioma; corpus multilingues en entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, `flax_model.msgpack`, `model_fp32.tflite`, `model_int8.tflite`, `model_fp32.onnx`, `model_int8.onnx` |

## Arquitectura y entrenamiento

El backbone es ERes2Conformer en tamano `xl`, una arquitectura convolucional-recurrente que combina bloques Conformer con agregacion de pooling temporal `catp` (Attentive Temporal Pooling). La salida es un embedding de 256 dimensiones que se compara con similitud coseno para verificar o identificar hablantes. El frontend de audio es especifico de la libreria `flaxspeaker.AudioFrontend`: Mel natural-log de 80 dimensiones a 16000 Hz, VAD a nivel de frame basado en energia y CMVN; no es un `AutoFeatureExtractor` estandar de Hugging Face.

El entrenamiento se realizo con Sub-Center ArcFace (K=3, scale=32, margin=0.32) durante 162.000 pasos con batch de 512 enunciados (aproximadamente 33,40 epocas), warmup de 3000 pasos y semilla 42. Los datos provienen de VoxCeleb2-dev, CN-Celeb 1 y 2, LibriSpeech 960h, Fisher, AMI, ICSI y CallHome (turnos conversacionales con solapamiento sustraido), con 22.929 hablantes base y 2.345.502 enunciados limpios, ampliados con perturbacion de velocidad de tres vias y MUSAN/RIR. Se excluyeron todos los hablantes de VoxCeleb1. El checkpoint se entreno con recortes variables `U(80, 220)` frames y mascara exacta de validez (`variable_length_training: true`), segun indica la model card.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones para verificacion (1:1) e identificacion (1:N).
- Soporte de diarizacion y reconocimiento en audio conversacional, incluido material con multiples hablantes.
- Scorer de verificacion por similitud coseno y cabeza de scoring PFAS.
- Funcionamiento independiente del idioma (no se declaran idiomas concretos; el entrenamiento es multilingue y multicorpus).
- Inferencia con audio de longitud variable (hasta 3000 frames / 30 s) en modo JAX con mascara; en TFLite, ventana fija de 180 frames.
- Exportaciones TFLite y ONNX para despliegue en entornos moviles y de servidor.
- No dispone de generacion de texto, vision, tool calling ni razonamiento multi-paso: es un extractor de features de audio.

## Casos de uso

- Verificacion de identidad por voz en banca o telefonia: se compara el embedding coseno del audio entrante con el enrolado del usuario; las metricas de EER (0,87 % en VoxCeleb1-O full-sequence JAX) lo hacen apto como segunda factor.
- Diarizacion de reuniones y llamadas: segmentar y etiquetar hablantes en grabaciones de AMI, ICSI o CallHome; el entrenamiento incluye turnos conversacionales solapados sustraidos.
- Identificacion de hablantes en plataformas de contenido: indexar y buscar fragmentos por locutor usando embeddings de 256 dimensiones.
- Despliegue en dispositivos con TFLite INT8: verificar hablante localmente con una ventana de 1,8 s y un modelo cuantizado (EER INT8 de 2,16 % en la evaluacion TFLite de 180 frames).
- Servicios de moderacion y analisis forense de audio: comparar muestras de voz para detectar coincidencias entre grabaciones.
- Sistemas de autenticacion continua en centros de contacto: verificacion periodica del operador o del cliente usando inferencia JAX con audio de hasta 30 s.
- Investigacion en reconocimiento de locutor: benchmark zero-shot sobre VoxCeleb1-O/E/H sin riesgo de fuga de hablantes.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| VoxCeleb1-O (JAX, secuencia completa con mascara, hasta 3000 frames) | EER 1-utt | 0,87 % |
| VoxCeleb1-O (TFLite FP32, 180 frames centro) | EER 1-utt | 2,20 % |
| VoxCeleb1-O (TFLite INT8, 180 frames centro) | EER 1-utt | 2,16 % |
| Fidelidad coseno TFLite INT8 vs FP32 (180 frames) | cos medio | 0,999269 |
| Fidelidad TFLite vs JAX (180 frames) | cos | >= 0,9999 |

La model card menciona resultados completos en `eval_results.json` (EER 1-utt y 3-utt, minDCF, ROC-AUC, intervalos bootstrap al 95 % y subconjunto de 10 hablantes de VoxCeleb1-O), pero no se incluyen en la informacion proporcionada. La variabilidad entre semillas del EER pooled 1-utt es de 0,08-0,41 % absoluto, con una semianchura de CI bootstrap al 95 % de ~0,8 % (8000 pruebas).

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~64,4 M parametros de inferencia; en FP32 ocupa aproximadamente 0,25 GB de pesos (el repo pesa 1,2 GB por las exportaciones duplicadas). Con activaciones y audio de hasta 30 s, la inferencia cabe en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento original se realizo en TPU, pero la inferencia funciona en CPU y GPU.
- Cabe en GPU consumer: si, incluso en GPUs integradas o CPU; las exportaciones TFLite y ONNX estan pensadas para dispositivos.
- Opciones de despliegue: `flaxspeaker` (JAX/Flax), TFLite (FP32/INT8), ONNX Runtime (FP32/INT8), con `config.json` para la configuracion del frontend y VAD.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `univ_full_eres2conformer_xl_vox2_diar` (este) | ~64,4 M | hasta 30 s (JAX), 1,8 s (TFLite) | Apache 2.0 | Hugging Face, GitHub, PyPI |
| Alternativas de speaker verification (ECAPA-TDNN, WavLM-large, etc.) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada, por lo que no se puede elaborar una comparativa numerica fiable.

## Limitaciones y advertencias

- Es un modelo de investigacion: la model card declara explicitamente que no es un producto oficial de Google.
- Sesgos: no se detallan sesgos conocidos; el entrenamiento mezcla corpus de distintos idiomas y dominios, pero no se aporta analisis de sesgo demografico.
- Riesgo de alucinacion no aplica (no genera texto); el riesgo principal es el falso positivo o negativo en la verificacion, con EER dependiente del canal y del idioma.
- Limitaciones de audio: las exportaciones TFLite usan una ventana fija de 1,8 s con recorte central, con EER notablemente superior (2,16-2,20 %) frente a la inferencia JAX completa (0,87 %). Para longitudes mayores hay que usar ONNX (longitud dinamica) o JAX.
- El frontend no es un `AutoFeatureExtractor` estandar: requiere usar `flaxspeaker.AudioFrontend`; usar otro pipeline de preprocesado degrada los resultados.
- La evaluacion con CIs tiene una semianchura de ~0,8 %, lo que limita comparaciones finas entre configuraciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; debe conservarse el aviso de que no es producto oficial de Google y respetar las licencias de los corpus de entrenamiento.
- Caveat de produccion: la cuantizacion INT8 y las exportaciones TFLite se validaron en ventanas de 180 frames; para otras longitudes debe verificarse la fidelidad coseno.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_xl_vox2_diar
- Coleccion FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- GitHub: https://github.com/wq2012/FlaxSpeaker
- PyPI: https://pypi.org/project/flaxspeaker/
- Paper GE2E: https://arxiv.org/abs/1710.10467
- Paper Dr-Vectors: https://arxiv.org/abs/2104.01989
- Paper ATP: https://arxiv.org/abs/2202.12163
- Paper PFAS: https://arxiv.org/abs/2203.05642
