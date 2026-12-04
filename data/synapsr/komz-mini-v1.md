# Synapsr/komz-mini-v1

## Resumen

Komz Mini v1 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (br) y francés (fr), desarrollado por Synapsr dentro de su familia de modelos Komz. Se trata de un fine-tuning del checkpoint NVIDIA FastConformer Hybrid (CTC + RNN-T) `nvidia/stt_fr_fastconformer_hybrid_large_pc`, adaptado para transcribir audio de radio en bretón y francés con un tokenizer BPE dedicado de 1.024 tokens (Peurunvan para bretón y francés). El modelo resuelve el problema de la escasez de ASR de calidad para lenguas minoritarias como el bretón, y lo hace con un paquete INT8 de solo 136,5 MB pensado para despliegue en móvil y CPU mediante `sherpa-onnx`.

La relevancia actual del modelo es doble: por un lado, demuestra que es posible obtener WER competitivos en bretón con un modelo compacto (~115M parámetros) y velocidad de 75× tiempo real en CPU con 4 hilos; por otro, su model card lo marca explícitamente como versión legacy/archivada (v1.0), conservada por reproducibilidad y benchmarking histórico. Para producción, el autor recomienda migrar a `Synapsr/komz-mini-v3` o `Synapsr/komz-pro-v3`, que mejoran los resultados manteniendo el mismo tamaño de paquete.

Arquitectónicamente es un transformer FastConformer híbrido con decodificación CTC y RNN-T (transducer), entrada de audio a 16 kHz mono PCM con `feature_dim=80`, y pesos exportados a ONNX en cuantización INT8 para integración plug-and-play en `sherpa-onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T / transducer) |
| Parametros totales | 115 M (aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | INT8 (pesos ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | breton (br), frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt + config.json |

## Arquitectura y entrenamiento

El modelo es un FastConformer Hybrid de NVIDIA, es decir, un encoder Conformer con downsampling agresivo combinado con dos cabezas de decodificación: CTC y RNN-T (transducer). El checkpoint base es `nvidia/stt_fr_fastconformer_hybrid_large_pc`, sobre el que Synapsr realizó un fine-tuning con un tokenizer BPE específico de 1.024 tokens que cubre bretón (ortografía Peurunvan) y francés. La entrada es audio PCM mono a 16 kHz con `feature_dim=80`, y la exportación final se realiza a ONNX en INT8 para su uso con `sherpa-onnx` en móvil, escritorio y servidor CPU.

El corpus de entrenamiento declarado asciende a 208 horas de audio bretón y francés: 167 h de radio bretona de 4 emisoras, 29,2 h de "Gold Breton" transcrito por humanos y 12 h de radio francesa. No se documentan en la información disponible detalles sobre RLHF, DPO ni técnicas de aumento de datos más allá de la composición del corpus. El modelo se evalúa con foco explícito en ausencia de fuga de test (sin solapamiento de hablantes ni episodios con los conjuntos de evaluación).

## Capacidades

- Transcripción de voz a texto (ASR) en bretón y francés, incluyendo audio de radio.
- Manejo de code-switching bretón-francés: el autor reporta un 11,85% WER en una prueba de estrés de 20 clips de radio con cambio de código.
- Robustez ante silencio y música: con VAD Silero, las pruebas de estrés reportan 100% PASS con cero alucinaciones.
- Cero bucles de repetición ("0 repetition loops") en la decodificación, según el autor.
- Despliegue en `sherpa-onnx` con decodificación greedy search y modo `nemo_transducer`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo; solo transcribe audio de entrada.
- Capacidades multilingües limitadas a br y fr.

## Casos de uso

- Subtitulado de emisiones de radio bretona: el modelo transcribe audio de 4 emisoras de radio con las que se entrenó, y su ventana de audio y velocidad (75× RT en CPU) permiten procesar programas completos en minutos en un servidor modesto.
- Aplicaciones móviles de dictado en bretón: el paquete INT8 de 136,5 MB y la integración nativa con `sherpa-onnx` permiten incluirlo en apps Android/iOS sin depender de la nube.
- Transcripción de archivos audiovisuales de patrimonio lingüístico: las 29,2 h de "Gold Breton" y el tokenizer Peurunvan facilitan digitalizar entrevistas y grabaciones históricas en bretón.
- Asistentes de voz para interfaces en bretón: la baja latencia en CPU y la ausencia de bucles de repetición lo hacen adecuado para comandos de voz en dispositivos embebidos.
- Investigación lingüística y corpus: útil para generar transcripciones preliminares de grabaciones de campo en bretón que luego se corrigen manualmente, con un WER de referencia del 21,70% en Selaou Gold.
- Evaluación comparativa de ASR para lenguas minoritarias: al estar archivado por reproducibilidad, sirve como baseline histórico frente a Komz Mini v3 y Komz Pro v3 en benchmarks de bretón.
- Transcripción de contenido bilingüe bretón-francés: el soporte de code-switching (11,85% WER en la prueba de estrés) lo hace útil en medios de comunicación regionales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre tres conjuntos de test estrictamente reservados de bretón:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v1 (CPU INT8) | 136,5 MB | 75,0× RT CPU (4 hilos) | 21,70% / 11,91% | 50,62% / no disponible | 27,25% / 12,45% | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

Pruebas adicionales reportadas por el autor: 11,85% WER en code-switching francés (20 clips de radio) y 100% PASS en pruebas de estrés de silencio y música con VAD Silero (cero alucinaciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU; en GPU, el paquete INT8 de 136,5 MB requiere menos de 1 GB de VRAM, aunque el autor no publica cifras exactas.
- GPU recomendadas: no disponibles en la información; el modelo está optimizado para CPU y móvil, no para GPU de datacenter.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos móviles, dado su tamaño INT8 de 136,5 MB.
- Opciones de despliegue: `sherpa-onnx` (móvil, escritorio y servidor CPU) con `OfflineRecognizer.from_transducer`, decodificación greedy search y `model_type="nemo_transducer"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR de este tipo).
- Latencia y throughput: 75,0× tiempo real en CPU con 4 hilos según el autor; la referencia `bretagne-whisper-ct2` alcanza 2,6× en CPU y 54,9× en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER Selaou Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Mini v1 | ~115 M | audio 16 kHz, `feature_dim=80` | 21,70% | 27,25% | CC-BY-4.0 | Hugging Face (legacy) |
| `Synapsr/bretagne-whisper-ct2` | no disponible (Whisper, ~1,6 GB) | audio 16 kHz | 15,10% | 17,14% | no disponible en la informacion | Hugging Face |
| `Synapsr/komz-mini-v3` | ~115 M (mismo tamano INT8) | audio 16 kHz | -2,68 pts vs v1 | -4,73 pts vs v1 | no disponible en la informacion | Hugging Face (recomendado) |
| `Synapsr/komz-pro-v3` | 627 M (Parakeet-TDT) | audio 16 kHz | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Modelo marcado como legacy/archivado (v1.0): el propio autor recomienda no usarlo en producción y migrar a `komz-mini-v3` o `komz-pro-v3`, que mejoran el WER manteniendo el mismo tamaño de paquete.
- WER elevado en el conjunto Public Gold Dev (50,62%), lo que indica degradación notable fuera del dominio de radio y de los datos de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; el corpus se limita a radio bretona de 4 emisoras y radio francesa, por lo que puede tener peor rendimiento en otros acentos, registros o hablantes.
- Riesgo de alucinación: el autor reporta cero alucinaciones en pruebas de silencio y música solo cuando se usa VAD Silero; sin VAD no se garantiza ese comportamiento.
- Limitaciones de idioma: solo bretón y francés; no cubre otras lenguas minoritarias ni variantes dialectales no representadas en el corpus.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo base NVIDIA puede tener condiciones adicionales que conviene revisar antes de desplegar.
- Al ser un modelo ASR puro, no soporta tool calling, agentes ni razonamiento; no debe evaluarse como un LLM.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v1
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Versión recomendada Komz Mini v3: https://huggingface.co/Synapsr/komz-mini-v3
- Versión recomendada Komz Pro v3: https://huggingface.co/Synapsr/komz-pro-v3
- Catálogo Komz: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Checksums del paquete: https://huggingface.co/Synapsr/komz-mini-v1/resolve/main/sha256sums.txt
