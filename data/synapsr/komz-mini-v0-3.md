# Synapsr/komz-mini-v0.3

## Resumen

Komz Mini v0.3 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón, con soporte bilingüe bretón-francés, desarrollado por Synapsr. Se trata de un ajuste fino del checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc` de NVIDIA, redistribuido en formato ONNX y empaquetado para su uso directo con `sherpa-onnx`, lo que permite desplegarlo en CPU y dispositivos móviles sin dependencias pesadas.

El modelo emplea la arquitectura FastConformer Hybrid (CTC + RNN-T) con aproximadamente 115 millones de parámetros y un tokenizador BPE de 1.024 tokens dedicado a bretón (ortografía Peurunvan) y francés. Su principal valor reside en cubrir una lengua con muy pocos recursos ASR de calidad: el paquete INT8 ocupa 136,5 MB y alcanza 86,3× tiempo real en 4 hilos de CPU, con un WER del 19,02 % en el conjunto Selaou Gold Breton Radio y del 22,52 % en Common Voice 22 bretón.

Es relevante ahora porque demuestra que un modelo de 115M parámetros ajustado con 544,7 horas de audio curado puede superar a Whisper Large-v3-Turbo en varias métricas de bretón siendo 12 veces más pequeño. No obstante, el propio autor marca esta versión como legacy y recomienda migrar a `Synapsr/komz-mini-v1` o `v0.4` para nuevos proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | ~115M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz mono PCM, `feature_dim=80`) |
| Tipos de cuantizacion | INT8 (136,5 MB) y BF16 (formato NeMo) |
| Idiomas soportados | bretón (br) y francés (fr), con code-switching |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (paquete `sherpa-onnx`) y checkpoint NeMo BF16 |
| Modelo base | `nvidia/stt_fr_fastconformer_hybrid_large_pc` |
| Tokenizador | BPE de 1.024 tokens (bretón Peurunvan + francés) |
| Tamano del repo | 0,7 GB |
| Libreria | sherpa-onnx |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer Hybrid, una variante de Conformer con decodificación conjunta CTC y RNN-T. Esta doble cabeza permite elegir entre decodificación greedy (CTC, más rápida) y decodificación con transductor (RNN-T, generalmente más precisa). La entrada es audio PCM mono a 16 kHz con 80 características mel.

El ajuste se realizó sobre 544,7 horas de audio bretón y bilingüe: 452 horas de radio bretona de seis emisoras obtenidas mediante consenso de doble arquitectura, 29,2 horas de bretón Gold humano y 14,2 horas de radio francesa. El entrenamiento fue en dos etapas: una fase mixta completa seguida de un pulido de alta precisión sobre datos Gold. El tokenizador BPE de 1.024 tokens se diseñó específicamente para bretón y francés, lo que reduce el número de tokens por palabra frente a vocabularios multilingües genéricos.

## Capacidades

- Transcripción de voz a texto en bretón con ortografía Peurunvan.
- Reconocimiento bilingüe bretón-francés, incluyendo code-switching dentro de una misma locución (10,71 % WER en 20 clips de radio).
- Decodificación CTC y RNN-T (híbrida), seleccionable según el equilibrio velocidad/precisión deseado.
- Ejecución en CPU con `sherpa-onnx` a 86,3× tiempo real en 4 hilos, y en GPU BF16 a 1.458,9× tiempo real con NeMo.
- Cero bucles de alucinación en pruebas de silencio y música con Silero VAD.
- No soporta tool calling, agentes, visión ni otras modalidades: es exclusivamente ASR.

## Casos de uso

- Subtitulado de radio y televisión en bretón: el modelo transcribe audio de emisoras a 16 kHz con un WER del 19 % en el conjunto Selaou Gold, adecuado para generar subtítulos automáticos revisables por humanos en archivos de radio pública bretona.
- Transcripción de archivos de patrimonio oral: con 136,5 MB INT8 y 86× tiempo real en CPU, se pueden procesar horas de grabaciones etnográficas en servidores sin GPU, algo crítico para proyectos de documentación lingüística con presupuesto limitado.
- Aplicaciones móviles de dictado en bretón: el paquete ONNX de 136,5 MB cabe en un APK y se ejecuta en CPU de smartphone mediante `sherpa-onnx`, permitiendo dictado offline sin conexión.
- Atención al ciudadano en oficinas públicas bilingües: el soporte de code-switching bretón-francés (10,71 % WER) permite transcribir conversaciones mixtas en ventanillas o servicios administrativos de Bretaña.
- Evaluación y anotación de corpus: el modelo puede pre-anotar transcripciones de Common Voice 22 bretón (22,52 % WER) para acelerar la revisión humana en proyectos de crowdsourcing lingüístico.
- Sistemas de accesibilidad para personas con discapacidad auditiva: integrado en un pipeline con VAD de Silero, transcribe en tiempo real conversaciones presenciales en bretón y francés sin bucles de alucinación en silencios.
- Investigación en ASR de lenguas minoritarias: como checkpoint de 115M parámetros con licencia CC-BY-4.0, sirve de línea base reproducible para comparar técnicas de ajuste en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.3 (CPU INT8) | 136,5 MB | 86,3× RT CPU (4t) | 19,02 % / 10,20 % | 46,00 % / 25,42 % | 22,52 % / 10,10 % | 0 |
| Komz Mini v0.3 (GPU BF16) | NeMo | 1.458,9× RT GPU | 18,76 % / 10,01 % | no disponible | 21,50 % / 9,24 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Datos adicionales declarados: 10,71 % WER en la prueba de code-switching francés (20 clips de radio); 100 % de aprobado en pruebas de silencio y música con Silero VAD; pérdida de solo 0,26 puntos de WER al cuantizar de BF16 a INT8 (18,76 % → 19,02 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete INT8 de 136,5 MB cabe holgadamente en cualquier GPU consumer y en memoria de móvil.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime o NeMo; el autor reporta 1.458,9× tiempo real en GPU BF16 sin especificar modelo.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU de escritorio o móvil.
- Opciones de despliegue: `sherpa-onnx` (recomendado para CPU y móvil), ONNX Runtime, NeMo (para BF16 en GPU).
- Latencia y throughput: 86,3× tiempo real en 4 hilos de CPU con INT8; 1.458,9× tiempo real en GPU con BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER bretón (Selaou / CV22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Mini v0.3 | ~115M | audio 16 kHz mono | 19,02 % / 22,52 % | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| `Synapsr/bretagne-whisper-ct2` | ~809M (Whisper Large-v3-Turbo) | audio 16 kHz | 15,10 % / 17,14 % | no disponible en la informacion | Hugging Face |
| `Synapsr/komz-mini-v1` | no disponible | audio 16 kHz | 16,67 % / no disponible | no disponible en la informacion | Hugging Face |
| `Synapsr/komz-mini-v0.4` | no disponible | audio 16 kHz | no disponible | no disponible en la informacion | Hugging Face |

`bretagne-whisper-ct2` obtiene mejor WER en Selaou y Common Voice, pero es 12 veces más grande, más lento (2,6× CPU frente a 86,3×) y presenta un bucle de alucinación. Las versiones `v1` y `v0.4` de Komz Mini son sucesoras recomendadas por el autor con mejor precisión y menor tamaño.

## Limitaciones y advertencias

- Versión legacy: el autor recomienda explícitamente usar `Synapsr/komz-mini-v1` o `v0.4` para nuevos proyectos; v0.3 se mantiene solo por reproducibilidad.
- WER elevado en Public Gold Dev (46,00 %), lo que sugiere menor robustez en dominios distintos a la radio.
- Sesgos de dominio: entrenado principalmente con radio bretona; el rendimiento puede degradarse en habla espontánea, acentos no representados o audio de baja calidad.
- Riesgo de alucinación reducido pero no descartable fuera de las condiciones de prueba (con Silero VAD se reporta 0 bucles).
- Licencia CC-BY-4.0: permite uso comercial con atribución; no hay restricciones adicionales documentadas.
- No soporta otras modalidades ni tareas distintas de ASR; no es un modelo de propósito general.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.3
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Sucesor recomendado: https://huggingface.co/Synapsr/komz-mini-v1
- Versión v0.4: https://huggingface.co/Synapsr/komz-mini-v0.4
- Komz Max v0.4: https://huggingface.co/Synapsr/komz-max-v0.4
- Komz Pro v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
