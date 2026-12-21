# Synapsr/komz-pro-v0.4

## Resumen

Komz Pro v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón, con soporte bilingüe para francés, desarrollado por Synapsr. Se construye sobre el checkpoint NVIDIA Parakeet-TDT 0.6B v3 (arquitectura FastConformer con transductor Token-and-Duration, 627 millones de parámetros) y se distribuye en formato ONNX para su uso con sherpa-onnx, además de un paquete NeMo para inferencia en GPU.

El modelo resuelve la transcripción de audio en bretón, un idioma con recursos limitados donde los sistemas ASR genéricos tienen un rendimiento pobre. Su relevancia radica en que combina una cuantización híbrida sin pérdida apreciable (encoder QInt8 por canal, decoder y joiner en FP32) con un rendimiento de 49× tiempo real en CPU de cuatro hilos y 610× en GPU BF16, lo que permite desplegarlo en entornos sin GPU.

La versión v0.4 está marcada como legacy: el autor recomienda migrar a Komz Pro v1 (y menciona v0.5 como superación en 7 de 7 benchmarks), pero el repositorio se mantiene para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, feature_dim=128; ventana de contexto no especificada) |
| Tipos de cuantizacion | INT8 (encoder QInt8 per_channel, decoder/joiner FP32) y BF16 |
| Idiomas soportados | bretón (br) y francés (fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (sherpa-onnx) y NeMo (.nemo) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT de NVIDIA, un transductor Token-and-Duration (TDT) sobre un encoder FastConformer. El tokenizador es un BPE dedicado de 2.048 tokens para bretón (Peurunvan) y francés, cuatro veces más compacto que el del modelo base v3. La entrada de audio es PCM mono a 16 kHz con `feature_dim=128`.

El entrenamiento utilizó 854,2 horas de audio dialectalmente equilibrado en bretón y bilingüe: 89,3 horas de Gold humano puro, 586 horas de radio bretona de seis emisoras con consenso de doble arquitectura (incluidas 134,7 horas de etiquetas de contexto largo de Komz Max v0.4) y 14,2 horas de francés. El proceso incluyó warm-start de subpalabras FOCUS, restauración de TDTLoss, SpeedPerturbation, BPE-dropout (0,1), pulido Gold de seis dialectos a 25 h/emisora y Cross-Phase SWA Soup. La cuantización híbrida (encoder QInt8 per_channel solo en MatMul, decoder y joiner en FP32) elimina el colapso de los logits de duración del TDT, reduciendo la degradación en CV22 de +9,64 a +0,58 puntos.

## Capacidades

- Transcripción de voz a texto en bretón y francés (ASR).
- Reconocimiento bilingüe con tokenizador BPE compartido bretón-francés.
- Inferencia en CPU con sherpa-onnx (49,0× tiempo real en 4 hilos) y en GPU con NeMo (610,2× tiempo real en BF16).
- Cuantización INT8 sin pérdida significativa de precisión respecto a BF16 (18,15% vs 17,82% WER en Selaou).
- Cero bucles de repetición en los conjuntos de evaluación declarados.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento: es un modelo puramente ASR.

## Casos de uso

- Transcripción de emisiones de radio bretona: el modelo está entrenado con 586 horas de radio de seis emisoras y alcanza 18,15% WER en el conjunto Selaou Gold Radio, lo que lo hace adecuado para subtitulado y archivado de contenido radiofónico.
- Subtitulado en directo en CPU: con 49× tiempo real en cuatro hilos y un paquete INT8 de 922,7 MB, puede ejecutarse en servidores sin GPU para generar subtítulos casi en tiempo real.
- Aplicaciones móviles y embebidas: el formato ONNX y sherpa-onnx permiten integrar el modelo en dispositivos con recursos limitados para dictado o transcripción offline en bretón.
- Preservación lingüística y corpus: la combinación de bretón y francés con un tokenizador Peurunvan facilita la digitalización de archivos orales y la creación de corpus para investigación lingüística.
- Atención al cliente bilingüe bretón-francés: el soporte de ambos idiomas (10,71% WER / 4,83% CER en francés según el autor) permite transcribir llamadas y conversaciones en regiones bretonhablantes.
- Pipelines de transcripción por lotes en GPU: con 610× tiempo real en BF16 vía NeMo, es viable procesar grandes volúmenes de audio (horas de grabación) en minutos para análisis o indexación.
- Evaluación comparativa de ASR de bajos recursos: sirve como referencia reproducible (licencia CC-BY-4.0) para medir avances en reconocimiento de voz en lenguas minoritarias.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.4 (CPU INT8) | 922,7 MB | 49,0× RT CPU (4t) | 18,15% / 9,47% | 46,25% / 24,36% | 20,25% / 8,50% | 0 |
| Komz Pro v0.4 (GPU BF16) | NeMo | 610,2× RT GPU | 17,82% / 9,22% | 45,49% / 23,79% | 19,67% / 8,13% | 0 |
| Synapsr/bretagne-whisper-ct2 (ref.) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete INT8 ocupa 922,7 MB en disco y puede ejecutarse en CPU sin GPU; en GPU BF16 el modelo NeMo requiere aproximadamente 1,3-2 GB de VRAM (estimación a partir de 627 M de parámetros en BF16).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el autor reporta 610,2× tiempo real en GPU sin especificar modelo concreto.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas consumer como RTX 3060, RTX 4060 o superiores; también funciona en CPU (49,0× tiempo real en 4 hilos).
- Opciones de despliegue: sherpa-onnx (formato ONNX, plug-and-play), NeMo (formato .nemo para GPU).
- Latencia y throughput: 49,0× tiempo real en CPU de 4 hilos (INT8) y 610,2× tiempo real en GPU BF16, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Selaou | WER Public Gold | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.4 | 627 M | no disponible | 18,15% (INT8) / 17,82% (BF16) | 46,25% / 45,49% | cc-by-4.0 | Hugging Face (ONNX + NeMo) |
| Synapsr/bretagne-whisper-ct2 | no disponible | no disponible | 15,10% | 52,21% | no disponible | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 600 M | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Komz Pro v0.4 supera a bretagne-whisper-ct2 en Public Gold (46,25% vs 52,21% WER) y en Common Voice 22 (20,25% vs 17,14% WER, donde el modelo Whisper es mejor), pero es peor en Selaou Gold Radio (18,15% vs 15,10% WER). Frente a su modelo base Parakeet-TDT v3, el autor no publica comparativa directa en la información disponible.

## Limitaciones y advertencias

- Versión legacy: el autor marca v0.4 como superada por v0.5 y recomienda Komz Pro v1 para nuevos proyectos; usar v0.4 solo por reproducibilidad.
- Rendimiento desigual según el dominio: 45,49% WER en Public Gold Dev frente a 17,82% en Selaou Gold Radio y 19,67% en Common Voice 22; el modelo es sensible al tipo de audio y acento.
- Sesgos potenciales: entrenado con radio bretona de seis emisoras y Gold humano; puede degradarse con dialectos o acentos no representados en el corpus.
- Riesgo de alucinación en ASR: aunque el autor declara 0 bucles de repetición en los conjuntos evaluados, no hay garantía fuera de ellos.
- Contexto de audio limitado: no se especifica la ventana máxima de audio; el entrenamiento incluyó etiquetas de contexto largo, pero no se documenta el límite operativo.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no hay cláusulas adicionales documentadas.
- Benchmarks no verificados: todos los resultados están marcados como `verified: false` en el model-index.
- Cobertura lingüística limitada a bretón y francés; no soporta otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.4
- Versión recomendada v1: https://huggingface.co/Synapsr/komz-pro-v1
- Versión v0.5: https://huggingface.co/Synapsr/komz-pro-v0.5
- Colección Komz Breton Speech-to-Text: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base NVIDIA Parakeet-TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo de referencia bretagne-whisper-ct2: https://huggingface.co/Synapsr/bretagne-whisper-ct2
