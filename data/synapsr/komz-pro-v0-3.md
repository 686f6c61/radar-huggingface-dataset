# Synapsr/komz-pro-v0.3

## Resumen

Komz Pro v0.3 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (`br`) y francés (`fr`), desarrollado por Synapsr. Se construye mediante ajuste fino del checkpoint `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA, una arquitectura FastConformer con transductor Token-and-Duration (TDT) de 627 millones de parámetros. El modelo resuelve el problema de la transcripción de voz en una lengua de bajos recursos como el bretón, donde los sistemas ASR generalistas rinden de forma deficiente.

La versión v0.3 se distribuye principalmente como paquete `sherpa-onnx` (formato ONNX, cuantización INT8 de 670,6 MB) para despliegue en CPU, móvil y servidor, e incluye además un checkpoint NeMo en BF16 para inferencia en GPU. Según la model card, esta versión está marcada como "legacy" y el autor recomienda migrar a la familia v0.4 para producción.

Su relevancia radica en que aborda un idioma escasamente cubierto con métricas verificables sobre conjuntos de test estrictamente separados, y en que demuestra que un transductor no-Whisper puede superar a alternativas basadas en Whisper en bretón con un tamaño mucho menor (670 MB frente a 1.620 MB del modelo de referencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio a 16 kHz mono PCM, `feature_dim=128`) |
| Tipos de cuantizacion | INT8 (ONNX) y BF16 (checkpoint NeMo) |
| Idiomas soportados | Bretón (`br`) y francés (`fr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`), `tokens.txt`, `config.json` y checkpoint `.nemo` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT de NVIDIA: un encoder FastConformer acoplado a un transductor Token-and-Duration (TDT) que predice conjuntamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a un transductor clásico. El tokenizador es un SentencePiece multilingüe de 8.192 tokens que cubre 25 lenguas europeas más el bretón. La entrada de audio es PCM mono a 16 kHz con `feature_dim=128`.

El entrenamiento se realizó sobre un corpus curado de 544,7 horas de audio bretón y bilingüe: 452 horas de radio bretona de seis emisoras procesadas mediante consenso entre dos arquitecturas, 29,2 horas de audio bretón "Gold" anotado por humanos y 14,2 horas de radio francesa. El proceso fue de dos etapas. La model card destaca que el modelo presenta cero bucles de repetición en BF16 y que la cuantización INT8 degrada la precisión del joiner TDT de vocabulario 8.192 (el WER en Selaou pasa de 21,11 % a 23,69 %), por lo que se recomienda BF16 en GPU e INT8 solo cuando el objetivo sea CPU o móvil.

## Capacidades

- Transcripción de voz a texto en bretón y francés, incluido cambio de código (code-switching) entre ambas lenguas.
- Reconocimiento sobre audio de radio, con ruido de fondo y música, con VAD Silero integrado en las pruebas de estrés.
- Manejo de audio a 16 kHz mono PCM como formato de entrada canónico.
- Inferencia en CPU (INT8, 25,2× tiempo real con 4 hilos) y en GPU (BF16, 539,8× tiempo real).
- Integración directa con `sherpa-onnx` para móvil, escritorio y servidor, y con NeMo para GPU.
- Sin bucles de repetición en BF16 (0 loops declarados en benchmarks).
- No soporta tool calling, agentes, visión ni audio más allá de ASR; es un modelo puramente de transcripción.

## Casos de uso

- Subtitulado y transcripción de emisiones de radio bretona: el modelo se entrenó sobre 452 horas de radio de seis emisoras, por lo que está adaptado al dominio y puede transcribir programas completos con VAD para segmentar.
- Archivística y preservación lingüística: digitalización de grabaciones en bretón con 29,2 horas de audio Gold humano como referencia de calidad, adecuado para proyectos de corpus de lenguas minoritarias.
- Aplicaciones móviles de dictado en bretón: el paquete INT8 de 670,6 MB y la integración con `sherpa-onnx` permiten desplegar en dispositivos sin GPU.
- Transcripción de entrevistas bilingües bretón-francés: el modelo maneja code-switching con un WER del 13,00 % en la prueba de estrés de 20 clips de radio en francés.
- Servicios de accesibilidad para hablantes de bretón: subtitulado en directo o diferido de contenido audiovisual en esta lengua, donde los ASR generalistas fallan.
- Investigación en ASR de bajos recursos: como checkpoint de referencia no-Whisper para comparar arquitecturas TDT frente a Whisper en lenguas minoritarias.
- Moderación y análisis de contenido radiofónico: transcripción masiva con VAD para detectar silencios y música (100 % PASS en las pruebas de estrés declaradas).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente) sobre tres conjuntos de test estrictamente separados:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.3 (CPU INT8) | 670,6 MB | 25,2× RT CPU (4 hilos) | 23,69 % / 12,02 % | 54,26 % / 29,78 % | 35,97 % / 17,11 % | 0 |
| Komz Pro v0.3 (GPU BF16) | NeMo | 539,8× RT GPU | 21,11 % / 10,47 % | 47,14 % / 24,14 % | 26,33 % / 10,74 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (ref.) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Pruebas adicionales declaradas: WER del 13,00 % en la prueba de estrés de code-switching francés (20 clips de radio) y 100 % PASS en las pruebas de estrés de silencio y música con VAD Silero (cero alucinaciones).

## Requisitos de hardware

- VRAM estimada para inferencia en GPU (BF16): el checkpoint NeMo de 627 M parámetros ocupa aproximadamente 1,3 GB en BF16, más overhead de activaciones; una GPU con 4-8 GB es suficiente.
- GPU recomendadas: cualquier GPU moderna con soporte BF16 (A100, H100, RTX 4090, RTX 3090, L4). El autor reporta 539,8× tiempo real en GPU.
- En CPU: el paquete INT8 de 670,6 MB funciona con 4 hilos a 25,2× tiempo real; cabe en cualquier portátil o dispositivo móvil.
- Cabe en GPU de consumo: sí, en RTX 3060 o superior para BF16; en CPU sin GPU para INT8.
- Opciones de despliegue: `sherpa-onnx` (móvil, escritorio, servidor CPU), NeMo (GPU BF16), y el ecosistema ONNX Runtime. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 25,2× RT en CPU INT8 con 4 hilos y 539,8× RT en GPU BF16, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER Selaou | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.3 (BF16) | 627 M | Audio 16 kHz mono | 21,11 % | 26,33 % | CC-BY-4.0 | Hugging Face |
| `Synapsr/bretagne-whisper-ct2` | no disponible (1.620 MB) | Audio Whisper | 15,10 % | 17,14 % | no disponible | Hugging Face |
| `Synapsr/komz-pro-v0.4` | 627 M (Parakeet-TDT BPE-2048) | Audio 16 kHz mono | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| `Synapsr/komz-mini-v0.4` | no disponible | Audio 16 kHz mono | no disponible | no disponible | no disponible | Hugging Face (177,8 MB INT8) |

El modelo de referencia basado en Whisper obtiene mejor WER en Selaou (15,10 % frente a 21,11 %) y en Common Voice 22 (17,14 % frente a 26,33 %), pero es 2,4 veces más grande y mucho más lento en CPU (2,6× frente a 25,2× RT). Komz Pro v0.3 gana en eficiencia y en ausencia de bucles de repetición, y el autor lo posiciona como el mejor modelo no-Whisper de su familia v3.

## Limitaciones y advertencias

- Versión marcada como "legacy": el autor recomienda usar la familia v0.4 (`komz-mini-v0.4`, `komz-pro-v0.4`, `komz-max-v0.4`) para producción.
- La cuantización INT8 degrada el WER en Selaou de 21,11 % a 23,69 % y el CER de 10,47 % a 12,02 %; para GPU se debe usar el checkpoint BF16.
- El WER en Public Gold Dev es alto en BF16 (47,14 %), lo que indica dificultad en ese conjunto; no es un modelo fiable para transcripción de alta precisión en todos los dominios.
- Solo cubre bretón y francés; no es multilingüe más allá de esas dos lenguas.
- Riesgo de alucinación en silencios y música mitigado con VAD Silero, pero no eliminado de forma absoluta; requiere VAD en producción.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos y la atribución al modelo base de NVIDIA.
- Los benchmarks son declarados por el autor y no están verificados externamente (`verified: false` en el model-index).
- No dispone de tool calling, agentes ni capacidades multimodales; su único uso es ASR.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Catálogo Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo de referencia: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Komz Mini v0.4: https://huggingface.co/Synapsr/komz-mini-v0.4
- Komz Pro v0.4: https://huggingface.co/Synapsr/komz-pro-v0.4
- Komz Max v0.4: https://huggingface.co/Synapsr/komz-max-v0.4
- Komz Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
