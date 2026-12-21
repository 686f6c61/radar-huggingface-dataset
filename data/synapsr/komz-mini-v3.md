# Synapsr/komz-mini-v3

## Resumen

Komz Mini v0.3 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón, con soporte secundario de francés, desarrollado por Synapsr. Se construye sobre el checkpoint NVIDIA FastConformer Hybrid (CTC + RNN-T) `nvidia/stt_fr_fastconformer_hybrid_large_pc`, adaptado mediante fine-tuning con un corpus curado de 544,7 horas de audio en bretón y bilingüe bretón-francés. El modelo se distribuye como paquete listo para usar en `sherpa-onnx` con pesos ONNX cuantizados a INT8, ocupando 136,5 MB, lo que lo hace apto para despliegue en CPU y dispositivos con recursos limitados.

La relevancia del modelo radica en que cubre una lengua de bajos recursos como el bretón con un rendimiento competitivo frente a alternativas basadas en Whisper, siendo 12 veces más pequeño que Whisper Large-v3-Turbo (1.620 MB) y con 0 bucles de alucinación en las pruebas declaradas. Incluye un tokenizador BPE específico de 1.024 tokens para bretón (Peurunvan) y francés, y una arquitectura híbrida CTC + RNN-T de 115 millones de parámetros.

Esta versión v0.3 está marcada como legacy por el autor: recomienda usar `Synapsr/komz-mini-v1` o `komz-mini-v0.4` para nuevos proyectos, aunque mantiene este repositorio por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio dependiente de la implementación) |
| Tipos de cuantizacion | INT8 (ONNX), BF16 (NeMo) |
| Idiomas soportados | bretón (br), francés (fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (paquete sherpa-onnx), NeMo |
| Modelo base | nvidia/stt_fr_fastconformer_hybrid_large_pc |
| Entrada de audio | PCM mono 16 kHz, feature_dim=80 |
| Tamano del paquete INT8 | 136,5 MB (repo 0,7 GB) |
| Tokenizador | BPE de 1.024 tokens (bretón Peurunvan + francés) |
| Corpus de entrenamiento | 544,7 h (452 h radio bretona de 6 emisoras, 29,2 h Gold Breton humano, 14,2 h radio francesa) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer Hybrid de NVIDIA, que combina una cabeza CTC y una cabeza RNN-T sobre un encoder FastConformer. Esta doble cabeza permite decodificación híbrida, con la RNN-T ofreciendo mayor precisión y la CTC mayor velocidad y simplicidad de integración. El checkpoint base es `nvidia/stt_fr_fastconformer_hybrid_large_pc`, originalmente entrenado para francés, sobre el que Synapsr realizó fine-tuning para incorporar el bretón.

El entrenamiento se realizó en dos etapas: una primera etapa con mezcla completa del corpus y una segunda etapa de pulido de alta precisión con datos Gold Breton. El corpus total son 544,7 horas, compuesto por 452 horas de radio bretona de seis emisoras obtenidas mediante consenso de doble arquitectura, 29,2 horas de Gold Breton anotado por humanos y 14,2 horas de radio francesa para preservar el comportamiento bilingüe. El tokenizador BPE de 1.024 tokens se diseñó específicamente para el bretón en ortografía Peurunvan junto con francés.

## Capacidades

- Reconocimiento automático del habla en bretón con tokenizador dedicado (Peurunvan).
- Reconocimiento en francés y en situaciones de cambio de código (code-switching) bretón-francés, con 10,71 % de WER declarado en una prueba de estrés de 20 clips de radio.
- Transcripción de audio PCM mono a 16 kHz con `feature_dim=80`.
- Integración directa con `sherpa-onnx` como paquete plug-and-play, sin necesidad de framework NeMo en producción.
- Decodificación híbrida CTC + RNN-T.
- Comportamiento sin bucles de alucinación (0 loops) en pruebas con Silero VAD sobre silencio y música.
- No soporta tool calling, agentes, visión ni otras modalidades: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de archivos de radio bretona: el modelo está entrenado con 452 h de radio de seis emisoras y alcanza 19,02 % de WER en Selaou Gold Radio, por lo que es adecuado para archivado y subtitulado de emisiones históricas o en directo.
- Subtitulado en tiempo real en dispositivos de bajos recursos: con 136,5 MB en INT8 y 86,3× tiempo real en 4 hilos de CPU, puede ejecutarse en Raspberry Pi o móviles para generar subtítulos en bretón sin GPU.
- Aplicaciones de dictado y accesibilidad en bretón: el tamaño reducido y la integración con `sherpa-onnx` permiten incrustarlo en aplicaciones de escritorio o móviles para dictado por voz en esta lengua de bajos recursos.
- Procesamiento de audio bilingüe bretón-francés: el modelo maneja code-switching con 10,71 % de WER en la prueba declarada, útil en entrevistas o programas donde se alternan ambos idiomas.
- Investigación lingüística y corpus orales: la licencia CC-BY-4.0 permite usar el modelo para transcribir grabaciones etnográficas o corpus de bretón con fines de investigación, citando la autoría.
- Integración en pipelines de transcripción por lotes en servidor: con 1.458,9× tiempo real en GPU BF16, puede procesar grandes volúmenes de audio en un servidor con GPU para generar transcripciones masivas.
- Filtrado de contenido con VAD: al no producir bucles de alucinación en silencio y música (prueba con Silero VAD declarada como 100 % PASS), es apto para pipelines que segmentan audio antes de transcribir.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.3 (CPU INT8) | 136,5 MB | 86,3× RT CPU (4 hilos) | 19,02 % / 10,20 % | 46,00 % / 25,42 % | 22,52 % / 10,10 % | 0 |
| Komz Mini v0.3 (GPU BF16) | NeMo | 1.458,9× RT GPU | 18,76 % / 10,01 % | no disponible | 21,50 % / 9,24 % | 0 |
| Synapsr/bretagne-whisper-ct2 (ref.) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

- Prueba de estrés de code-switching francés (20 clips de radio): 10,71 % WER.
- Pruebas de estrés de silencio y música con Silero VAD: 100 % PASS (0 alucinaciones).
- Pérdida por cuantización BF16 → INT8: 0,26 puntos de WER (18,76 % → 19,02 % en Selaou Gold Radio).
- Mejora frente a `Synapsr/bretagne-whisper-ct2` en Public Gold: -6,21 puntos de WER (46,00 % vs 52,21 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete INT8 de 136,5 MB cabe en cualquier GPU consumer y en CPU sin GPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime o NeMo; en BF16 el autor reporta 1.458,9× tiempo real en GPU (modelo no especificado).
- Cabe en GPU consumer: sí, con 136,5 MB en INT8 es trivial para cualquier RTX o integrada.
- Despliegue en CPU: 86,3× tiempo real en 4 hilos de CPU, apto para dispositivos embebidos.
- Opciones de despliegue: `sherpa-onnx` (paquete plug-and-play ONNX), NeMo (para BF16), ONNX Runtime.
- Latencia y throughput: 86,3× RT en CPU de 4 hilos; 1.458,9× RT en GPU BF16 (datos declarados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / audio | Rendimiento (Selaou / Public Gold / CV22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Mini v0.3 | 115 M / 136,5 MB INT8 | no disponible | 19,02 % / 46,00 % / 22,52 % | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| Synapsr/bretagne-whisper-ct2 | 1.620 MB | no disponible | 15,10 % / 52,21 % / 17,14 % | no disponible en la informacion | Hugging Face |
| Synapsr/komz-mini-v1 (sucesor) | 194 MB | no disponible | 16,67 % / 40,04 % / no disponible | no disponible en la informacion | Hugging Face |
| Synapsr/komz-mini-v0.4 (sucesor) | 177,8 MB INT8 | no disponible | no disponible | no disponible en la informacion | Hugging Face |

El modelo de referencia Whisper-CT2 obtiene mejor WER en Selaou Gold Radio (15,10 % vs 19,02 %) y Common Voice 22 (17,14 % vs 22,52 %), pero es 12 veces más grande y peor en Public Gold (52,21 % vs 46,00 %). El sucesor `komz-mini-v1` mejora el rendimiento con 194 MB y 156–202× RT en CPU.

## Limitaciones y advertencias

- Versión legacy: el autor marca explícitamente v0.3 como archivada y recomienda `Synapsr/komz-mini-v1` o `komz-mini-v0.4` para nuevos proyectos; usar v0.3 solo por reproducibilidad.
- WER elevado en Public Gold Dev (46,00 %): indica que en dominios fuera de la radio bretona el rendimiento cae notablemente.
- Sesgos conocidos: el corpus de entrenamiento está dominado por radio bretona de seis emisoras (452 de 544,7 h), por lo que el modelo puede estar sesgado hacia ese estilo y acento; no hay datos sobre otros dialectos o acentos.
- Riesgo de alucinación: el autor declara 0 bucles en pruebas con Silero VAD, pero no se han publicado evaluaciones independientes; el riesgo en audio muy ruidoso o fuera de dominio no está cuantificado.
- Cobertura de idiomas limitada a bretón y francés; no soporta otras lenguas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y mantener el aviso de licencia.
- El modelo base es `nvidia/stt_fr_fastconformer_hybrid_large_pc`, por lo que puede heredar sesgos del checkpoint original en francés.
- Todos los benchmarks declarados tienen `verified: false`; no hay verificación independiente en la información disponible.
- No se dispone de información sobre el contexto máximo de audio ni sobre el comportamiento con audio de más de unos segundos sin segmentación.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-mini-v3
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Sucesor recomendado: https://huggingface.co/Synapsr/komz-mini-v1
- Sucesor v0.4: https://huggingface.co/Synapsr/komz-mini-v0.4
- Sucesor Max: https://huggingface.co/Synapsr/komz-max-v0.4
- Sucesor Pro: https://huggingface.co/Synapsr/komz-pro-v0.3
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
