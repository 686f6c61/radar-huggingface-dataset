# Palind/voxguard-weights

## Resumen

VoxGuard es un sistema de deteccion explicable de audio deepfake que combina artefactos acusticos de alta frecuencia con representaciones de voz auto-supervisadas. El repositorio `Palind/voxguard-weights` publica los checkpoints entrenados y las exportaciones ONNX verificadas de los cuatro modelos que componen el sistema, descritos en el articulo "VoxGuard: An Explainable Audio Deepfake Detection System Combining High-Frequency Acoustic Artifacts and Self-Supervised Speech Representations" (repositorio GitHub: Palind-Rome/voxguard).

No se trata de un modelo generativo de lenguaje, sino de un conjunto de clasificadores binarios (bonafide vs. spoof) orientados a la deteccion de voz sintetica y ataques de replay. Los cuatro detectores son `mfcc_lcnn` (MFCC + LCNN con MFM), `lfcc_lcnn` (LFCC en banda 4-8 kHz + LCNN), `rawnet2` (RawNet2 end-to-end sobre audio crudo) y `xlsr_aasist` (Wav2Vec 2.0 XLS-R 300M + AASIST). Todos se entrenaron sobre ASVspoof 2019 Logical Access con semilla fija 42 y precision mixta BF16 en una unica NVIDIA A100-SXM4-80GB.

La relevancia actual del proyecto reside en su enfoque en explicabilidad (artefactos de alta frecuencia) y en la publicacion de exportaciones ONNX con error maximo absoluto verificado frente a los checkpoints PyTorch, lo que facilita el despliegue en produccion. El repositorio ocupa 1,3 GB, dominado por el checkpoint de `xlsr_aasist` (1204,45 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 4 detectores: MFCC + LCNN (MFM), LFCC + LCNN, RawNet2 end-to-end, Wav2Vec 2.0 XLS-R 300M + AASIST |
| Parametros totales | No disponible (XLS-R 300M en el detector `xlsr_aasist`; el resto son modelos ligeros de 0,25-0,81 MB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa utterances de duracion fija segun ASVspoof 2019 LA) |
| Tipos de cuantizacion | No disponible (exportaciones ONNX en precision original; no se documentan variantes INT8/FP16) |
| Idiomas soportados | No disponible (el dataset ASVspoof 2019 LA es predominantemente ingles; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) y ONNX (`model.onnx` para tres de los cuatro modelos) |

## Arquitectura y entrenamiento

El sistema agrupa cuatro detectores independientes que cubren distintas representaciones de la senal de audio. `mfcc_lcnn` y `lfcc_lcnn` emplean LCNN (Light Convolutional Neural Network) con Max Feature Map sobre caracteristicas cepstrales; en el caso de `lfcc_lcnn` se extrae la banda lineal de 4 a 8 kHz, precisamente donde se concentran los artefactos de alta frecuencia de la sintesis neuronal. `rawnet2` opera directamente sobre la forma de onda con una arquitectura end-to-end, sin extraccion manual de caracteristicas. `xlsr_aasist` combina el extractor auto-supervisado Wav2Vec 2.0 XLS-R (300M parametros) con el clasificador AASIST, aprovechando representaciones aprendidas de voz para la deteccion de spoofing.

El entrenamiento se realizo sobre ASVspoof 2019 Logical Access (25.380 utterances de train, 24.844 de dev), con semilla fija 42 y precision mixta BF16 en una A100-SXM4-80GB. Los estados del optimizador se eliminaron para reducir el tamano de distribucion, verificandose una diferencia maxima de logits de 0,0 frente a los checkpoints completos de entrenamiento. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion adicional del dataset mas alla de ASVspoof 2019 LA.

## Capacidades

- Deteccion binaria de audio deepfake (bonafide vs. spoof) en utterances de voz.
- Deteccion de ataques de sintesis y conversion de voz del corpus ASVspoof 2019 LA.
- Analisis de artefactos acusticos de alta frecuencia (banda 4-8 kHz) mediante LFCC.
- Procesamiento end-to-end de forma de onda cruda con RawNet2, sin pipeline de features.
- Extraccion de representaciones auto-supervisadas de voz con XLS-R 300M para clasificacion con AASIST.
- Exportacion ONNX verificada numericamente (`max_abs_err` entre 1,43e-6 y 3,68e-4) para integracion en runtimes sin PyTorch.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni modos de razonamiento extendido: es un clasificador de audio, no un modelo de lenguaje.

## Casos de uso

- Verificacion anti-spoofing en sistemas de autenticacion por voz: los cuatro detectores pueden votar en ensemble sobre una utterance de acceso para rechazar intentos de suplantacion sintetica antes de validar la identidad del hablante.
- Moderacion de contenido en plataformas de audio: integracion del detector `xlsr_aasist` en pipelines de subida para marcar posibles voces clonadas en podcasts, audiolibros o mensajes de voz.
- Analisis forense de grabaciones: uso combinado de `lfcc_lcnn` y `rawnet2` para inspeccionar artefactos de alta frecuencia y patrones en la forma de onda en pericias sobre audio sospechoso.
- Deteccion de fraude telefonico (vishing): despliegue en pasarelas de telefonia IP para puntuar en tiempo real llamadas entrantes y alertar de voces sinteticas.
- Investigacion en seguridad de voz: banco de pruebas reproducible (semilla 42, checkpoints publicos) para comparar tecnicas anti-spoofing sobre ASVspoof 2019 LA.
- Despliegue en entornos edge o sin GPU: los modelos `mfcc_lcnn`, `lfcc_lcnn` y `rawnet2` (0,25-0,81 MB en `.pth`) y sus exportaciones ONNX permiten inferencia en CPU o dispositivos embebidos para filtrado previo.
- Proteccion de datasets de voz: filtrado automatico de utterances sinteticas antes de incorporar audio a corpus de entrenamiento de sistemas ASR o TTS.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ASVspoof 2019 LA (split dev):

| Modelo | Arquitectura | Mejor epoch | Dev EER (%) | Tamano (`best.pth`) | Error ONNX (`max_abs_err`) |
|---|---|---|---|---|---|
| `mfcc_lcnn` | MFCC + LCNN (MFM) | 22 | 4,6555 | 0,25 MB | 8,58e-6 |
| `lfcc_lcnn` | LFCC (4-8 kHz) + LCNN | 16 | 0,0628 | 0,25 MB | 3,68e-4 |
| `rawnet2` | End-to-End RawNet2 | 25 | 0,3140 | 0,81 MB | 1,43e-6 |
| `xlsr_aasist` | Wav2Vec 2.0 (XLS-R 300M) + AASIST | 8 | 0,0179 | 1204,45 MB | No disponible (solo checkpoint PyTorch) |

No se han publicado resultados de benchmarks comparativos con otros sistemas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. `xlsr_aasist` (XLS-R 300M + AASIST, 1204,45 MB en disco) requiere una GPU con al menos unos pocos GB de VRAM en FP32; los otros tres modelos son ligeros (0,25-0,81 MB) y caben holgadamente en cualquier GPU consumer, CPU o dispositivo embebido.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A100-SXM4-80GB; para inferencia, `xlsr_aasist` puede ejecutarse en RTX 3090/4090 o superiores, mientras que `mfcc_lcnn`, `lfcc_lcnn` y `rawnet2` funcionan en CPU.
- Cabe en GPU consumer: si, todos los modelos; `xlsr_aasist` en GPUs con suficiente VRAM (no se especifica el minimo exacto).
- Opciones de despliegue: PyTorch para los cuatro modelos; ONNX Runtime para `mfcc_lcnn`, `lfcc_lcnn` y `rawnet2`. La descarga se realiza con `python -m training.download_weights --manifest training/weights_manifest.json` desde la raiz del repositorio `voxguard`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros sistemas anti-spoofing (por ejemplo, AASIST original, RawNet2 original u otros detectores de ASVspoof 2019).

## Limitaciones y advertencias

- Entrenado exclusivamente sobre ASVspoof 2019 Logical Access; el rendimiento fuera de esa distribucion (otros corpus, acentos, idiomas, condiciones de canal) no esta documentado y puede degradarse.
- El dataset ASVspoof 2019 LA es predominantemente en ingles; no se declara cobertura multilingue.
- Riesgo de falsos positivos y negativos en audio real con ruido, codecs agresivos o reverberacion; no se publican metricas fuera del split dev de ASVspoof.
- `xlsr_aasist` no tiene exportacion ONNX verificada en la informacion disponible, solo checkpoint PyTorch.
- No se documentan sesgos demograficos (genero, edad, acento) ni evaluaciones de equidad.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones de uso de los datos ASVspoof 2019 y de los pesos preentrenados XLS-R subyacentes.
- Es un clasificador binario, no un modelo generativo: no debe emplearse para tareas de sintesis, ASR ni comprension de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Palind/voxguard-weights
- Repositorio GitHub: https://github.com/Palind-Rome/voxguard
- Articulo: "VoxGuard: An Explainable Audio Deepfake Detection System Combining High-Frequency Acoustic Artifacts and Self-Supervised Speech Representations" (referenciado en la model card; enlace directo no disponible)
- Dataset de entrenamiento: ASVspoof 2019 Logical Access (enlace no disponible en la informacion proporcionada)
