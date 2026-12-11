# Synapsr/komz-pro-v0.4

## Resumen

Komz Pro v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`) con soporte bilingüe para francés, desarrollado por Synapsr dentro de la familia Komz. Se construye mediante ajuste fino del checkpoint `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA, un modelo de arquitectura Parakeet-TDT (FastConformer con transductor Token-and-Duration) de 627 millones de parámetros. Resuelve el problema de la transcripción de una lengua de bajos recursos como el bretón, para la que existen pocos modelos competitivos fuera del ecosistema Whisper.

La versión 0.4 se distribuye empaquetada para `sherpa-onnx` en formato ONNX con cuantización INT8, lo que permite despliegue en móvil, escritorio y servidores CPU sin GPU. Según el autor, alcanza un WER del 18,15 % (INT8) y 17,82 % (BF16) sobre el conjunto Selaou Gold Breton Radio, con cero bucles de repetición, y se presenta como el mejor modelo ASR bretón no basado en Whisper. El repositorio ocupa 3,4 GB e incluye tanto el paquete ONNX como el checkpoint NeMo original.

Es relevante ahora porque el autor lo marca como versión heredada (sustituida por `Synapsr/komz-pro-v0.5`, que mejora en 7 de 7 benchmarks) y, al mismo tiempo, como la última versión recomendada para producción en el momento de su publicación. La licencia CC-BY-4.0 facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; el autor menciona etiquetas de 134,7 h de contexto largo en entrenamiento, sin cifra de ventana) |
| Tipos de cuantizacion | INT8 (encoder MatMul per_channel QInt8, decoder/joiner FP32) y BF16 |
| Idiomas soportados | Breton (`br`) y frances (`fr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (INT8, para sherpa-onnx) y NeMo `.nemo` (BF16) |
| Modelo base | `nvidia/parakeet-tdt-0.6b-v3` |
| Tokenizer | BPE dedicado bretón (Peurunvan) + frances, 2.048 tokens |
| Entrada de audio | PCM mono a 16 kHz, `feature_dim=128` |
| Tamano del paquete INT8 | 922,7 MB |
| Tamano del repo | 3,4 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT de NVIDIA: un encoder FastConformer combinado con un transductor Token-and-Duration (TDT), que predice conjuntamente tokens y duraciones. Sobre el checkpoint base `nvidia/parakeet-tdt-0.6b-v3` se realizó un ajuste fino con un tokenizer BPE bretón dedicado (Peurunvan) y frances de 2.048 tokens, cuatro veces más compacto que el del modelo v3. El corpus de entrenamiento declarado asciende a 854,2 horas de audio bretón y bilingüe equilibrado por dialectos, compuesto por 89,3 h de oro humano puro, 586 h de radio bretona de seis emisoras con consenso de doble arquitectura (incluidas 134,7 h de etiquetas de contexto largo de Komz Max v0.4) y 14,2 h de frances.

El entrenamiento incorpora técnicas como FOCUS subword warm-start, restauración de TDTLoss, SpeedPerturbation, BPE-dropout (0,1), un pulido Gold de 25 h por emisora en seis dialectos y un Cross-Phase SWA Soup. La innovación técnica destacada es la cuantización híbrida sin pérdida: el encoder se cuantiza solo en las operaciones MatMul con QInt8 per_channel, mientras que decoder y joiner permanecen en FP32. Según el autor, esto elimina el colapso de los logits de duración del TDT (de +9,64 a +0,58 puntos en CV22) manteniendo compatibilidad total con `sherpa-onnx`. No se documentan fases de RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Transcripción de voz a texto en bretón (variantes dialectales equilibradas) y en frances.
- Reconocimiento bilingüe con cambio de código (code-switching) bretón-frances; el autor reporta 10,71 % de WER en una prueba de estrés de 20 clips de radio.
- Inferencia en CPU, móvil y escritorio mediante `sherpa-onnx` con el paquete INT8 de 922,7 MB.
- Inferencia en GPU en BF16 a través del checkpoint NeMo incluido.
- Robustez frente a silencios y música: 100 % de aprobación en pruebas de estrés con VAD Silero, sin alucinaciones.
- Cero bucles de repetición (0 loops) en los conjuntos de evaluación declarados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión ni de audio más allá de la transcripción.

## Casos de uso

- Subtitulado y transcripción de radio y televisión en bretón: el modelo transcribe audio de 16 kHz mono con un WER del 18,15 % en INT8 sobre radio bretón, adecuado para generar subtítulos automáticos de emisiones regionales con revisión humana posterior.
- Archivo y documentación de patrimonio lingüístico: digitalización de grabaciones orales en bretón con un CER del 9,47 %, útil para proyectos de preservación de lenguas minoritarias.
- Aplicaciones móviles de dictado en bretón: el paquete INT8 de 922,7 MB y la velocidad de 49,0× tiempo real en CPU de 4 hilos permiten integrar la transcripción en apps sin conexión a través de `sherpa-onnx`.
- Atención al cliente bilingüe bretón-frances: el soporte de cambio de código (10,71 % de WER en la prueba de estrés) permite transcribir conversaciones mixtas en servicios públicos o call centers de Bretaña.
- Transcripción de reuniones y actas en entornos sin GPU: la inferencia en CPU a 49,0× tiempo real posibilita procesar horas de audio en servidores convencionales sin acelerador.
- Investigación lingüística y corpus: la salida con CER bajo (8,13–9,47 %) facilita la anotación automática de corpus orales para estudios fonéticos y dialectológicos.
- Filtrado y moderación de audio en producciones multimedia: la robustez frente a silencio y música (100 % de aprobación con VAD Silero) evita transcripciones espurias en segmentos no hablados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos de test estrictamente reservados, sin solapamiento de hablantes ni episodios con el entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.4 (CPU INT8) | 922,7 MB | 49,0× RT CPU (4 hilos) | 18,15 % / 9,47 % | 46,25 % / 24,36 % | 20,25 % / 8,50 % | 0 |
| Komz Pro v0.4 (GPU BF16) | NeMo | 610,2× RT GPU | 17,82 % / 9,22 % | 45,49 % / 23,79 % | 19,67 % / 8,13 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Notas adicionales del autor: prueba de estrés de cambio de código al frances con 10,71 % de WER (20 clips de radio); pruebas de silencio y música con VAD Silero con 100 % de aprobación. El model-index oficial declara además 45,49 % de WER en Public Gold Breton Dev (600 segs) y 19,67 % en Common Voice 22.0 bretón (1.000 segs) para la variante BF16.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible con cifra concreta; el checkpoint NeMo en BF16 de un modelo de 627 M de parámetros requiere del orden de 1,3 GB solo para pesos, más memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; el autor no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Inferencia en CPU: viable y optimizada; 49,0× tiempo real con 4 hilos y paquete INT8 de 922,7 MB.
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque no se detallan modelos concretos.
- Opciones de despliegue: `sherpa-onnx` (móvil, escritorio y servidor CPU) con los ficheros `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `tokens.txt` y `config.json`; NeMo para GPU BF16.
- Latencia y throughput: 49,0× tiempo real en CPU de 4 hilos y 610,2× tiempo real en GPU BF16, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER Selaou Gold | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.4 (INT8) | 627 M | audio 16 kHz mono | 18,15 % | 20,25 % | CC-BY-4.0 | Hugging Face, ONNX y NeMo |
| `Synapsr/bretagne-whisper-ct2` | no disponible (1.620 MB) | audio 16 kHz | 15,10 % | 17,14 % | no disponible | Hugging Face |
| `Synapsr/komz-pro-v0.5` | 627 M (base Parakeet-TDT) | audio 16 kHz mono | no disponible (mejora -15,52 pts en Vannetais ciego) | 15,87 % (CV22 limpio) | CC-BY-4.0 | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` | 627 M | audio 16 kHz | no disponible | no disponible | no disponible | Hugging Face |

La comparativa muestra que `bretagne-whisper-ct2` obtiene mejor WER en Selaou Gold y CV22, pero peor en Public Gold (52,21 % frente a 46,25 %) y presenta un bucle de repetición. La versión 0.5 supera a la 0.4 en todos los benchmarks declarados por el autor.

## Limitaciones y advertencias

- Modelo marcado como heredado: el autor lo sustituye por `Synapsr/komz-pro-v0.5`, que mejora en 7 de 7 benchmarks; para nuevos despliegues conviene evaluar la versión 0.5.
- Resultados de benchmarks no verificados (`verified: false`): todas las métricas proceden del propio autor y no han sido auditadas de forma independiente.
- Rendimiento desigual entre conjuntos: el WER en Public Gold Dev (45,49–46,25 %) es muy superior al de Selaou Gold (17,82–18,15 %), lo que indica sensibilidad a la variabilidad del dominio y de los hablantes.
- Cobertura lingüística limitada a bretón y frances; no es un modelo multilingüe general.
- Riesgo de alucinación en segmentos no hablados mitigado solo con VAD externo (Silero); sin VAD no se garantiza el comportamiento en silencio o música.
- Sesgos dialectales: aunque el entrenamiento se declara equilibrado por dialectos (seis dialectos, 25 h por emisora), no se documentan evaluaciones por dialecto individual.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no se detallan restricciones adicionales.
- El paquete INT8 usa decoder y joiner en FP32, por lo que el tamaño de 922,7 MB no es íntegramente INT8.
- No se documentan requisitos de VRAM ni GPUs concretas para producción en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.4
- Versión sucesora: https://huggingface.co/Synapsr/komz-pro-v0.5
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo de referencia Whisper: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Proyecto Komz: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Conjunto Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
