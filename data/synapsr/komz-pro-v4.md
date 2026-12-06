# Synapsr/komz-pro-v4

## Resumen

Komz Pro v4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (br) y francés (fr), desarrollado por Synapsr dentro de la familia Komz. Está construido sobre el checkpoint `nvidia/parakeet-tdt-0.6b-v3` y se distribuye en formato ONNX cuantizado para su uso con `sherpa-onnx`, lo que permite desplegarlo en CPU, dispositivos móviles y servidores sin dependencias de GPU. El modelo resuelve el problema de la transcripción de bretón, un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales, y se posiciona como la última versión de producción recomendada de la familia Komz.

La arquitectura es un transductor TDT (Token-and-Duration Transducer) con encoder FastConformer, de 627 millones de parámetros. El paquete INT8 ocupa 922,7 MB y está pensado como solución plug-and-play para `sherpa-onnx`. La innovación principal declarada por el autor es una cuantización híbrida que aplica QInt8 `per_channel` únicamente a las operaciones MatMul del encoder, manteniendo decoder y joiner en FP32, lo que evita el colapso de los logits de duración del TDT y preserva la calidad del reconocimiento.

El modelo se entrena sobre 854,2 horas de audio bretón y bilingüe, con énfasis en el equilibrio dialectal, y declara resultados de 17,82 % WER en BF16 y 18,15 % WER en INT8 sobre el conjunto de test Selaou Gold Radio, con cero bucles de repetición. Es relevante ahora porque ofrece una alternativa no-Whisper para una lengua minoritaria, con velocidad de inferencia en CPU de hasta 49× tiempo real y compatibilidad directa con integraciones móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio a 16 kHz mono PCM, `feature_dim=128`) |
| Tipos de cuantizacion | INT8 (encoder MatMul `per_channel` QInt8, decoder/joiner FP32) y BF16 |
| Idiomas soportados | bretón (br), francés (fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (INT8, tres ficheros: encoder, decoder, joiner) y NeMo `.nemo` (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Parakeet-TDT, que combina un encoder FastConformer con un decoder de tipo transductor Token-and-Duration (TDT). El tokenizador es un BPE dedicado de 2.048 tokens que cubre bretón (ortografía Peurunvan) y francés, descrito por el autor como cuatro veces más compacto que el de la versión v3. La entrada de audio es PCM mono a 16 kHz con `feature_dim=128`.

El entrenamiento se realizó sobre 854,2 horas de audio bretón y bilingüe con equilibrio dialectal. La composición declarada incluye 89,3 horas de audio humano "Gold" puro, 586 horas de radio bretón de seis emisoras con consenso de doble arquitectura (incluyendo 134,7 horas de etiquetas de contexto largo de Komz Max v4) y 14,2 horas de francés. El proceso incorpora warm-start de subpalabras FOCUS, restauración de TDTLoss, SpeedPerturbation, BPE-dropout con tasa 0,1, un pulido Gold de 25 horas por emisora en seis dialectos y un SWA Soup entre fases. La cuantización híbrida descrita (QInt8 solo en MatMul del encoder, decoder y joiner en FP32) es la innovación técnica central para mantener la calidad del TDT en producción sobre CPU.

## Capacidades

- Transcripción de voz a texto en bretón con ortografía Peurunvan y en francés.
- Reconocimiento bilingüe con cambios de código (code-switching) entre bretón y francés.
- Procesamiento de audio de radio y grabaciones de campo con seis dialectos bretones representados en el entrenamiento.
- Inferencia en CPU, GPU y dispositivos móviles mediante `sherpa-onnx`.
- Decodificación greedy search sobre transductor NeMo.
- Integración con detección de actividad de voz (Silero VAD) para descartar silencios y música; el autor declara 100 % de éxito en pruebas de silencio y música con VAD.
- No soporta tool calling, agentes, visión, audio generation ni modo de razonamiento; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de archivos de radio en bretón: el modelo está entrenado con 586 horas de radio de seis emisoras y declara 18,15 % WER en el conjunto Selaou Gold Radio, por lo que es adecuado para digitalizar y buscar contenido de archivo radiofónico bretón.
- Subtitulado de vídeo y emisiones bilingües bretón-francés: el tokenizador cubre ambos idiomas y el modelo declara 10,71 % WER en una prueba de code-switching con 20 clips de radio, lo que permite generar subtítulos que respeten los cambios de idioma.
- Aplicaciones móviles de dictado en bretón: el paquete INT8 de 922,7 MB y la integración con `sherpa-onnx` permiten empaquetar el modelo en apps Android e iOS con inferencia en CPU a 49× tiempo real (4 hilos).
- Servicios de accesibilidad para hablantes de bretón: transcripción en tiempo real de conversaciones y actos públicos con una ventana de latencia baja gracias a la velocidad de decodificación en CPU.
- Investigación lingüística y corpus de lenguas minoritarias: la salida con ortografía Peurunvan y el equilibrio dialectal declarado facilitan la anotación automática de corpus bretones para estudios fonéticos y léxicos.
- Despliegue en servidores sin GPU: la variante INT8 funciona en CPU con `sherpa-onnx`, lo que permite ofrecer un servicio de transcripción en infraestructura de bajo coste sin depender de aceleradores.
- Procesamiento por lotes de archivos de audio largos en GPU: la variante BF16 en formato NeMo declara 610,2× tiempo real en GPU, adecuada para pipelines de transcripción masiva.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v4 (CPU INT8) | 922,7 MB | 49,0× RT CPU (4 hilos) | 18,15 % / 9,47 % | 46,25 % / 24,36 % | 20,25 % / 8,50 % | 0 |
| Komz Pro v4 (GPU BF16) | NeMo | 610,2× RT GPU | 17,82 % / 9,22 % | 45,49 % / 23,79 % | 19,67 % / 8,13 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Datos adicionales declarados: 10,71 % WER en una prueba de estrés de code-switching francés con 20 clips de radio, y 100 % de éxito en pruebas de silencio y música con Silero VAD (cero alucinaciones). El autor indica que los conjuntos de test están estrictamente separados de entrenamiento (sin solapamiento de hablantes ni episodios).

## Requisitos de hardware

- VRAM estimada para inferencia: la variante INT8 está pensada para CPU y no requiere GPU; el paquete ocupa 922,7 MB en disco y en memoria. La variante BF16 en NeMo requiere memoria de GPU no especificada por el autor.
- GPU recomendadas: el autor no detalla modelos concretos; la variante BF16 declara 610,2× tiempo real en GPU. Para despliegues en GPU se puede usar cualquier acelerador compatible con NeMo.
- Cabe en GPU de consumo: sí, la variante INT8 funciona en CPU sin GPU; la BF16, por el tamaño del modelo (627 M de parámetros), es apta para GPUs de consumo con memoria suficiente, aunque el autor no publica requisitos exactos.
- Opciones de despliegue: `sherpa-onnx` (CPU, móvil, escritorio y servidor), NeMo (GPU, formato `.nemo`), ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: 49,0× tiempo real en CPU con 4 hilos (INT8) y 610,2× tiempo real en GPU (BF16), según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Selaou Gold Radio (WER / CER) | Common Voice 22 (WER / CER) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Komz Pro v4 (INT8) | 627 M | br, fr | 18,15 % / 9,47 % | 20,25 % / 8,50 % | cc-by-4.0 | ONNX, NeMo |
| Komz Pro v4 (BF16) | 627 M | br, fr | 17,82 % / 9,22 % | 19,67 % / 8,13 % | cc-by-4.0 | NeMo |
| `Synapsr/bretagne-whisper-ct2` | no disponible | br (Whisper) | 15,10 % / 8,51 % | 17,14 % / 11,79 % | no disponible | CT2 |
| `nvidia/parakeet-tdt-0.6b-v3` (base) | 627 M | multilingüe (no detallado) | no disponible | no disponible | no disponible | NeMo |

El modelo de referencia `bretagne-whisper-ct2` obtiene mejor WER en Selaou Gold Radio y Common Voice 22, pero peor CER en Common Voice y registra un bucle de repetición; Komz Pro v4 declara cero bucles y mayor velocidad en CPU. No se dispone de datos comparativos del checkpoint base `nvidia/parakeet-tdt-0.6b-v3` en estos conjuntos.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no han sido validados de forma independiente.
- El WER en el conjunto Public Gold Dev es alto (45,49 % BF16 / 46,25 % INT8), lo que indica un rendimiento desigual según el dominio y el dialecto.
- El modelo solo cubre bretón y francés; no es multilingüe general y no debe usarse para otros idiomas.
- Es un modelo exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni agentes.
- La calidad puede degradarse en audio con ruido, música o hablantes no representados en el entrenamiento; el autor recomienda usar Silero VAD para filtrar silencios y música.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero exige citar al autor y mantener el aviso de licencia; conviene revisar las condiciones del checkpoint base `nvidia/parakeet-tdt-0.6b-v3`.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El formato de pesos está atado a `sherpa-onnx` y NeMo; no hay conversión documentada a otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-pro-v4
- Sitio del proyecto Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Checkpoint base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo de referencia: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
