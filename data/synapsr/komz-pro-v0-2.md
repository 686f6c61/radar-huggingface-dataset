# Synapsr/komz-pro-v0.2

## Resumen

Komz Pro v0.2 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`), con soporte secundario de francés (`fr`), desarrollado por Synapsr. Se construye mediante ajuste fino del checkpoint NVIDIA Parakeet-TDT 0.6B v3 (627 millones de parámetros) y se distribuye empaquetado para el runtime `sherpa-onnx` en formato ONNX cuantizado a INT8, con un tamaño de 670,6 MB. El objetivo es cubrir la transcripción de una lengua minoritaria con recursos limitados, un caso habitualmente mal atendido por los sistemas ASR multilingües generalistas.

El modelo se entrenó sobre 208 horas de audio en bretón y francés (167 h de radio bretona de cuatro emisoras, 29,2 h de corpus Gold Breton humano y 12 h de radio francesa) y declara resultados en tres conjuntos de test bretón estrictamente reservados. Es relevante para desarrolladores que necesiten transcripción offline de bretón en dispositivos móviles, escritorio o servidores sin GPU, dado su rendimiento declarado de 18,8× tiempo real en CPU con 4 hilos y la ausencia de bucles de repetición en las pruebas del autor.

No obstante, el propio autor marca esta versión como **legacy/archivada**: recomienda usar `Synapsr/komz-pro-v1` o `Synapsr/komz-pro-v0.3` para proyectos nuevos, que reducen el WER entre 5 y 19 puntos porcentuales según el conjunto de evaluación. v0.2 se mantiene únicamente por reproducibilidad y trazabilidad de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (transducer token-and-duration) |
| Parametros totales | 627 millones (checkpoint base de 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio dependiente del runtime) |
| Tipos de cuantizacion | INT8 (paquete `sherpa-onnx`); BF16 en evaluación GPU con NeMo |
| Idiomas soportados | bretón (`br`), francés (`fr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`); NeMo para evaluación BF16 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT, un transducer de tipo token-and-duration (TDT) que predice simultáneamente el token siguiente y su duración, lo que permite emitir varios tokens por paso de decodificación y reduce la latencia frente a transducers convencionales. El checkpoint base es `nvidia/parakeet-tdt-0.6b-v3`, con tokenizador SentencePiece multilingüe (8.192 tokens) que cubre 25 lenguas europeas más bretón. La entrada de audio es PCM mono a 16 kHz con `feature_dim=128`.

El ajuste fino se realizó sobre 208 horas de audio en bretón y francés: 167 horas de radio bretona procedente de cuatro emisoras, 29,2 horas de corpus Gold Breton anotado por humanos y 12 horas de radio francesa. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación o preferencia (RLHF/DPO). Tampoco se especifican innovaciones adicionales más allá de las propias de Parakeet-TDT y del empaquetado para `sherpa-onnx`.

## Capacidades

- Transcripción de voz a texto en bretón (`br`), con soporte secundario de francés (`fr`).
- Reconocimiento de cambios de código bretón-francés: el autor declara un WER del 11,66 % en una prueba de estrés de 20 clips de radio con code-switching.
- Inferencia offline en CPU, GPU y dispositivos móviles mediante `sherpa-onnx` (paquete plug-and-play de 5 archivos en la raíz del repositorio).
- Robustez frente a silencio y música: 100 % de aprobación en pruebas de estrés con Silero VAD, sin alucinaciones declaradas.
- Sin bucles de repetición en las pruebas del autor (0 loops).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento: es exclusivamente un modelo ASR.

## Casos de uso

- **Transcripción de radio bretona**: el modelo se entrenó con 167 h de radio de cuatro emisoras bretonas, por lo que es adecuado para generar transcripciones automáticas de archivo radiofónico con un WER declarado del 29,48 % en el conjunto Selaou Gold Radio.
- **Aplicaciones móviles offline de dictado en bretón**: el paquete INT8 de 670,6 MB y el runtime `sherpa-onnx` permiten integrar dictado en apps Android/iOS sin conexión, con 18,8× tiempo real en CPU de 4 hilos.
- **Subtitulado y accesibilidad en medios en bretón**: la ventana de audio y el soporte de VAD con Silero permiten segmentar emisiones largas y transcribir sin alucinaciones en tramos de silencio o música.
- **Investigación lingüística y corpus orales**: útil para construir transcripciones preliminares de grabaciones en bretón que luego se revisan manualmente, especialmente en variantes con poco material anotado.
- **Transcripción de contenido bretón-francés con code-switching**: el WER del 11,66 % en la prueba de estrés de clips de radio con mezcla de lenguas lo hace viable para programas bilingües.
- **Integración en pipelines de servidor sin GPU**: al ejecutarse en CPU con `sherpa-onnx`, puede desplegarse en contenedores sin acelerador para procesamiento por lotes de archivos de audio.
- **Evaluación comparativa de ASR para lenguas minoritarias**: sirve como referencia reproducible (versión archivada) frente a otros modelos como `bretagne-whisper-ct2` en benchmarks de bretón.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en tres conjuntos de test bretón con cero solapamiento de hablantes o episodios con el entrenamiento:

| Modelo | Tamaño | Velocidad | Selaou Gold Radio (WER) | Public Gold Dev (WER) | Common Voice 22 Test (WER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.2 (CPU INT8) | 670,6 MB | 18,8× RT CPU (4 hilos) | 29,48 % | 56,32 % | 45,12 % | 0 |
| Komz Pro v0.2 (GPU BF16) | NeMo | 234,6× RT GPU | 26,60 % | no disponible | no disponible | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % | 52,21 % | 17,14 % | 1 |

Datos adicionales declarados por el autor:
- Prueba de estrés de code-switching francés (20 clips de radio): WER del 11,66 %.
- Pruebas de estrés de silencio y música con Silero VAD: 100 % de aprobación, cero alucinaciones.
- Mejora de la versión sucesora `Synapsr/komz-pro-v0.3` frente a v0.2: -5,49 puntos en Selaou y -18,79 puntos en Common Voice 22.
- La versión `Synapsr/komz-pro-v1` declara Vannetais 12,73 %, Public Gold 40,41 % y Selaou 16,11 % con 65-85× RT en CPU.

## Requisitos de hardware

- **VRAM estimada**: el paquete INT8 de 670,6 MB puede ejecutarse íntegramente en CPU sin GPU; en GPU BF16 el checkpoint base NeMo de 627 M de parámetros ocupa aproximadamente 1,3-1,5 GB de VRAM.
- **GPU recomendadas**: cualquier GPU NVIDIA con al menos 2 GB de VRAM para BF16; el autor reporta 234,6× tiempo real en GPU (modelo no especificado).
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) en modo BF16, y en CPU sin GPU en modo INT8.
- **Opciones de despliegue**: `sherpa-onnx` (runtime principal, con paquete de 5 archivos en la raíz del repo), NeMo para evaluación BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR transducer).
- **Latencia y throughput**: 18,8× tiempo real en CPU con 4 hilos (INT8); 234,6× tiempo real en GPU (BF16). No se detalla el modelo de GPU empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Selaou Gold (WER) | Public Gold (WER) | CV22 (WER) | Licencia | Estado |
|---|---:|---:|---:|---:|---:|---|---|
| Komz Pro v0.2 | 627 M | 670,6 MB INT8 | 29,48 % | 56,32 % | 45,12 % | CC-BY-4.0 | Legacy / archivado |
| `Synapsr/bretagne-whisper-ct2` | no disponible (Whisper) | 1.620 MB | 15,10 % | 52,21 % | 17,14 % | no disponible | Referencia del autor |
| `Synapsr/komz-pro-v0.3` | 627 M | no disponible | ~24 % (implícito por -5,49 pts) | no disponible | ~26,3 % (implícito por -18,79 pts) | no disponible | Recomendado |
| `Synapsr/komz-pro-v1` | no disponible | no disponible | 16,11 % | 40,41 % | no disponible (Vannetais 12,73 %) | no disponible | Recomendado |

El modelo de referencia `bretagne-whisper-ct2` obtiene mejor WER en Selaou y Common Voice 22, pero es 2,4 veces más grande y presenta 1 bucle de repetición. Las versiones posteriores de la familia Komz mejoran sustancialmente el WER de v0.2 en todos los conjuntos evaluados.

## Limitaciones y advertencias

- **Versión obsoleta**: el autor marca explícitamente v0.2 como legacy/archivada y recomienda `komz-pro-v1` o `komz-pro-v0.3` para cualquier proyecto nuevo.
- **WER elevado en algunos conjuntos**: 56,32 % en Public Gold Dev y 45,12 % en Common Voice 22, cifras altas para producción sin revisión humana.
- **Resultados no verificados**: todos los benchmarks están marcados como `verified: false` en el model-index; proceden del propio autor.
- **Cobertura lingüística limitada**: solo bretón y francés; no se declara soporte para otras lenguas pese al tokenizador multilingüe del checkpoint base.
- **Sin datos de sesgo**: la model card no documenta sesgos conocidos ni evaluación por variantes dialectales del bretón (salvo la mención a Vannetais en la versión v1).
- **Riesgo de alucinación**: el autor declara cero alucinaciones con Silero VAD en pruebas de silencio y música, pero no se especifica el comportamiento sin VAD.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución; no se declaran restricciones adicionales, pero conviene verificar la licencia del checkpoint base `nvidia/parakeet-tdt-0.6b-v3`.
- **Dependencia de `sherpa-onnx`**: el paquete está pensado para ese runtime; usar otros frameworks requiere conversión desde el checkpoint NeMo.
- **Sin información de contexto**: no se especifica la duración máxima de audio procesable por llamada; depende de la segmentación que haga el runtime.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.2
- Versión recomendada v1: https://huggingface.co/Synapsr/komz-pro-v1
- Versión recomendada v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Checkpoint base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo de referencia: `Synapsr/bretagne-whisper-ct2` (referenciado en la model card)
