# Synapsr/komz-mini-v0.3

## Resumen

Komz Mini v0.3 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (br) y francés (fr), desarrollado por Synapsr dentro de la familia de modelos Komz. Se trata de un ajuste fino del checkpoint NVIDIA `stt_fr_fastconformer_hybrid_large_pc`, una arquitectura FastConformer híbrida (CTC + RNN-T) de 115 millones de parámetros, adaptada al bretón mediante un tokenizador BPE dedicado (1.024 tokens) que cubre las grafías del bretón Peurunvan y el francés.

El modelo resuelve un problema concreto: la transcripción de voz en bretón, una lengua minoritaria con escasos recursos ASR de calidad. Komz Mini v0.3 se distribuye como paquete plug-and-play para `sherpa-onnx` con un tamaño de solo 136,5 MB en INT8, lo que lo hace viable en dispositivos móviles y CPU sin GPU. Según el autor, supera a la referencia Whisper CT2 en WER sobre el conjunto Public Gold (46,00% frente a 52,21%) y en CER sobre Common Voice 22 (10,10% INT8 frente a 11,79%).

Es relevante ahora porque demuestra que un ajuste fino cuidadoso sobre un modelo base multilingüe puede ofrecer ASR competitivo para una lengua de bajos recursos con un coste computacional mínimo. No obstante, el propio autor lo marca como versión legacy: recomienda `komz-mini-v0.4`, `komz-max-v0.4` o `komz-pro-v0.3` para producción. El modelo se entrenó con 544,7 horas de audio bretón y bilingüe curado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, feature_dim=80) |
| Tipos de cuantizacion | INT8 (CPU) y BF16 (GPU, formato NeMo) |
| Idiomas soportados | bretón (br), francés (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder/decoder/joiner en INT8 para sherpa-onnx), BF16 en NeMo |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `nvidia/stt_fr_fastconformer_hybrid_large_pc`, un FastConformer híbrido que combina decodificación CTC y RNN-T sobre una misma red encoder. La adaptación al bretón incluye un tokenizador BPE específico de 1.024 tokens que cubre la ortografía Peurunvan del bretón y el francés, permitiendo transcripción bilingüe y manejo de code-switching. La entrada de audio es PCM mono a 16 kHz con 80 dimensiones de features.

El entrenamiento utilizó 544,7 horas de audio curado: 452 horas de radio en bretón de seis emisoras con consenso de doble arquitectura, 29,2 horas de bretón Gold anotado por humanos y 14,2 horas de radio en francés. El proceso fue en dos etapas: una fase completa con datos mixtos y una fase de pulido de alta precisión sobre el conjunto Gold. El autor reporta cero bucles de alucinación en pruebas de estrés con silencio y música usando Silero VAD, y una pérdida de solo 0,26 puntos de WER al pasar de BF16 a INT8 (18,76% a 19,02% en Selaou Gold Radio).

## Capacidades

- Transcripción de voz a texto en bretón y francés, incluyendo audio bilingüe con code-switching (10,71% WER en prueba de estrés de radio francesa).
- Reconocimiento sobre audio de radio, con robustez declarada frente a silencio y música (100% PASS con Silero VAD, cero alucinaciones).
- Decodificación en tiempo real sobre CPU: 86,3× RT con 4 hilos; 1.458,9× RT en GPU BF16.
- Ejecución en dispositivos móviles y edge gracias al paquete INT8 de 136,5 MB para `sherpa-onnx`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es exclusivamente ASR.
- Capacidad multilingüe limitada a los dos idiomas entrenados (br, fr).

## Casos de uso

- Subtitulado y transcripción de emisiones de radio en bretón: el modelo se entrenó con 452 horas de radio de seis emisoras y logra 19,02% WER en Selaou Gold Radio, por lo que es adecuado para generar transcripciones de archivo y subtítulos de programas regionales.
- Aplicaciones móviles de dictado en bretón: el paquete INT8 de 136,5 MB se integra directamente en `sherpa-onnx` para Android/iOS, permitiendo dictado offline sin conexión ni GPU.
- Archivado y búsqueda de fondos sonoros en lenguas minoritarias: con 86,3× RT en 4 hilos de CPU, se pueden transcribir horas de archivo en minutos para indexación y búsqueda por texto.
- Atención al ciudadano en bretón: transcripción de llamadas o mensajes de voz en servicios públicos bilingües, con manejo de code-switching bretón-francés (10,71% WER en la prueba de estrés).
- Investigación lingüística y corpus: generación de transcripciones preliminares para anotación humana en proyectos de documentación del bretón, reduciendo el coste de transcripción manual.
- Evaluación comparativa de ASR para lenguas de bajos recursos: sirve como baseline reproducible (versión legacy conservada por el autor para reproducibilidad y benchmarking) frente a Whisper y otros sistemas.
- Procesamiento en servidor sin GPU: despliegue en contenedores CPU con `sherpa-onnx` para pipelines de transcripción por lotes, sin necesidad de aceleradores.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), sobre tres conjuntos de test estrictamente reservados sin solapamiento de hablantes ni episodios con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.3 (CPU INT8) | 136,5 MB | 86,3× RT CPU (4 hilos) | 19,02% / 10,20% | 46,00% / 25,42% | 22,52% / 10,10% | 0 |
| Komz Mini v0.3 (GPU BF16) | NeMo | 1.458,9× RT GPU | 18,76% / 10,01% | no disponible | 21,50% / 9,24% | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

Pruebas adicionales declaradas: 10,71% WER en code-switching francés (20 clips de radio) y 100% PASS en pruebas de estrés de silencio y música con Silero VAD.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU (INT8); en GPU BF16 el modelo es de 115 M de parámetros, por lo que ocupa del orden de cientos de MB, aunque el autor no publica la cifra exacta.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor reporta 1.458,9× RT en GPU BF16 sin especificar el modelo de tarjeta.
- Cabe en GPU de consumo: sí, con amplio margen (RTX 3060, RTX 4090, etc.), aunque el caso de uso principal es CPU y móvil.
- Opciones de despliegue: `sherpa-onnx` (CPU, móvil, escritorio y servidor) con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt` y `config.json`; también NeMo para BF16 en GPU.
- Latencia y throughput: 86,3× RT en CPU con 4 hilos (INT8) y 1.458,9× RT en GPU BF16, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER Selaou Gold | WER Common Voice 22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Mini v0.3 | 115 M | audio 16 kHz, feature_dim=80 | 19,02% (INT8) | 22,52% (INT8) | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| Synapsr/bretagne-whisper-ct2 | no disponible (1.620 MB) | audio Whisper | 15,10% | 17,14% | no disponible | Hugging Face |
| Komz Mini v0.4 | no disponible (177,8 MB INT8) | audio 16 kHz | no disponible | no disponible | no disponible | Hugging Face |
| Komz Pro v0.3 | 627 M (Parakeet-TDT) | audio 16 kHz | no disponible | no disponible | no disponible | Hugging Face |

Nota: el modelo de referencia Whisper obtiene mejor WER en Selaou Gold Radio y Common Voice 22, pero es 12 veces más grande y el autor reporta un bucle de alucinación; Komz Mini v0.3 gana en Public Gold (46,00% frente a 52,21%) y en CER de Common Voice 22 (10,10% frente a 11,79%).

## Limitaciones y advertencias

- Versión legacy: el autor marca explícitamente v0.3 como no la última release y recomienda v0.4 o Komz Pro para producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); no han sido replicados de forma independiente.
- WER elevado en Public Gold Dev (46,00%), lo que indica dificultad con audio fuera de dominio o de menor calidad.
- Sesgos conocidos: no documentados en la información disponible; el corpus se limita a radio bretón de seis emisoras, bretón Gold y radio francesa, por lo que puede degradarse con acentos, dialectos o dominios no representados.
- Riesgo de alucinación: el autor declara cero bucles en pruebas con Silero VAD, pero no hay garantía fuera de esas condiciones; se recomienda usar VAD en producción.
- Limitación de idioma: solo bretón y francés; no es un modelo multilingüe general.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se especifican restricciones adicionales.
- Requiere audio de entrada a 16 kHz mono PCM; no acepta otros formatos sin preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-mini-v0.3
- Catálogo de la familia Komz: https://komz.synapsr.io
- Modelo base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Versión recomendada Komz Mini v0.4: https://huggingface.co/Synapsr/komz-mini-v0.4
- Versión Komz Max v0.4: https://huggingface.co/Synapsr/komz-max-v0.4
- Versión Komz Pro v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
