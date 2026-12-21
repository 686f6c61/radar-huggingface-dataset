# Synapsr/komz-pro-v4

## Resumen

Komz Pro v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (br) y francés (fr), desarrollado por Synapsr y publicado bajo licencia CC-BY-4.0. Se construye sobre el checkpoint NVIDIA Parakeet-TDT-0.6b-v3 (arquitectura FastConformer con transductor Token-and-Duration, 627M parámetros) y se distribuye en formato ONNX para su uso con sherpa-onnx, con un paquete INT8 de 922,7 MB.

El modelo aborda un nicho con poca cobertura: la transcripción de voz en bretón, con seis dialectos y audio de radio real. Su relevancia técnica radica en dos elementos: una cuantización híbrida sin pérdida (encoder QInt8 per-channel solo en MatMul, decoder y joiner en FP32) que evita el colapso de los logits de duración del TDT, y un tokenizador BPE dedicado de 2.048 tokens para bretón (Peurunvan) y francés, cuatro veces más compacto que el del modelo base.

El autor marca esta versión como legacy: recomienda `Synapsr/komz-pro-v1` (o `v0.5`) para proyectos nuevos, y el repositorio se mantiene sin cambios por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627M (0,627B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, feature_dim=128; el autor menciona etiquetas de 134,7 h de contexto largo en el corpus de entrenamiento) |
| Tipos de cuantizacion | INT8 (encoder QInt8 per-channel en MatMul + decoder/joiner FP32) y BF16 |
| Idiomas soportados | bretón (br) y francés (fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (sherpa-onnx) y NeMo (.nemo) |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Tamano del paquete INT8 | 922,7 MB |
| Tamano del repositorio | 3,4 GB |
| Tokenizador | BPE dedicado bretón (Peurunvan) + francés, 2.048 tokens |
| Entrada de audio | PCM mono 16 kHz, feature_dim=128 |
| Libreria | sherpa-onnx |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT de NVIDIA: un encoder FastConformer acoplado a un transductor Token-and-Duration (TDT), que predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y reducir la latencia frente a un transductor clásico. El checkpoint base es `nvidia/parakeet-tdt-0.6b-v3`, adaptado con un tokenizador BPE propio de 2.048 tokens para bretón y francés.

El corpus de entrenamiento suma 854,2 h de audio dialectalmente equilibrado: 89,3 h de Gold humano puro, 586 h de radio bretona de seis emisoras con consenso entre dos arquitecturas (incluidas 134,7 h de etiquetas de contexto largo de Komz Max v0.4) y 14,2 h de francés. El proceso incluye warm-start de subpalabras FOCUS, restauración de TDTLoss, SpeedPerturbation, BPE-dropout con tasa 0,1, un pulido Gold de 25 h por emisora en seis dialectos y un SWA Soup entre fases.

La innovación destacada es la cuantización híbrida: aplicar QInt8 per-channel únicamente a las MatMul del encoder y mantener decoder y joiner en FP32 elimina el colapso de los logits de duración del TDT (el autor reporta que el error en CV22 pasa de +9,64 a +0,58 puntos) manteniendo compatibilidad directa con sherpa-onnx.

## Capacidades

- Transcripción de voz a texto (ASR) en bretón y francés, con salida de tokens y duraciones mediante TDT.
- Reconocimiento de seis dialectos del bretón, con entrenamiento equilibrado por emisora de radio.
- Transcripción bilingüe br/fr en el mismo modelo (el autor reporta 10,71 % WER y 4,83 % CER en francés).
- Ejecución en CPU, GPU y móvil mediante sherpa-onnx, con paquete INT8 de 922,7 MB.
- Inferencia de alta velocidad: 49,0× tiempo real en CPU con 4 hilos y 610,2× tiempo real en GPU BF16.
- Sin bucles de repetición en las pruebas reportadas (0 loops en los tres conjuntos de test).
- No dispone de tool calling, capacidades de agente, visión, audio de salida ni modo de razonamiento: es un modelo ASR puro.

## Casos de uso

- Transcripción de archivo de radio bretona: el modelo está entrenado con 586 h de radio de seis emisoras y consenso entre arquitecturas, por lo que es adecuado para digitalizar y buscar en archivos de emisoras bretonas con 49× tiempo real en CPU.
- Subtitulado de contenido audiovisual en bretón: la salida TDT con duraciones permite alinear tokens con marcas temporales para generar subtítulos en vídeo de producción regional.
- Asistentes de voz en dispositivos móviles: el paquete INT8 de 922,7 MB y la ejecución en sherpa-onnx permiten desplegar ASR local en Android/iOS sin conexión, con latencia baja en CPU.
- Atención al cliente bilingüe br/fr: el modelo transcribe consultas en ambos idiomas con un único modelo, útil en servicios públicos y empresas de Bretaña que atienden en las dos lenguas.
- Investigación lingüística y documentación del bretón: la evaluación por dialectos y el tokenizador Peurunvan facilitan corpus anotados para estudios de variación dialectal.
- Pipeline de accesibilidad para administraciones: transcripción automática de sesiones y actas en bretón para servicios públicos, con licencia CC-BY-4.0 que permite uso comercial con atribución.
- Evaluación comparativa de ASR de bajos recursos: el modelo sirve como referencia reproducible para medir avances en lenguas minoritarias frente a Whisper y otros sistemas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre tres conjuntos de test bretón estrictamente separados del entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.4 (CPU INT8) | 922,7 MB | 49,0× RT CPU (4 hilos) | 18,15 % / 9,47 % | 46,25 % / 24,36 % | 20,25 % / 8,50 % | 0 |
| Komz Pro v0.4 (GPU BF16) | NeMo | 610,2× RT GPU | 17,82 % / 9,22 % | 45,49 % / 23,79 % | 19,67 % / 8,13 % | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6× CPU / 54,9× GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

El model-index del repositorio declara además WER de 45,49 % en Public Gold Breton Dev (600 segundos) y 19,67 % en Mozilla Common Voice 22.0 Breton Test (1.000 segundos), coherentes con la tabla anterior. El autor indica que v0.4 supera a `Synapsr/bretagne-whisper-ct2` en Public Gold por 6,72 puntos de WER y 6,00 de CER, aunque este último obtiene mejor WER en Selaou y CV22.

## Requisitos de hardware

- VRAM estimada: el paquete INT8 ocupa 922,7 MB en disco; en GPU BF16 el checkpoint NeMo requiere aproximadamente 2,5 GB de VRAM (estimación a partir de 627M parámetros en BF16).
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM para BF16; el autor reporta 610,2× tiempo real en GPU, sin especificar modelo de tarjeta.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; en CPU funciona con 4 hilos a 49,0× tiempo real.
- Despliegue: sherpa-onnx (formato ONNX, plug-and-play) y NeMo (archivo `.nemo` incluido para BF16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: 49,0× tiempo real en CPU con 4 hilos (INT8) y 610,2× tiempo real en GPU (BF16), según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Selaou WER | Public Gold WER | CV22 WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Komz Pro v0.4 | 627M | no disponible | 18,15 % (INT8) / 17,82 % (BF16) | 46,25 % / 45,49 % | 20,25 % / 19,67 % | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| Synapsr/bretagne-whisper-ct2 | no disponible | no disponible | 15,10 % | 52,21 % | 17,14 % | no disponible | Hugging Face |
| Synapsr/komz-pro-v1 (recomendado por el autor) | no disponible | no disponible | 16,11 % | 40,41 % | no disponible (Vannetais 12,73 %) | no disponible | Hugging Face |
| Synapsr/komz-pro-v0.5 | no disponible | no disponible | no disponible | 42,50 % (Full) | 15,87 % (clean) | no disponible | Hugging Face |

El autor indica que v1 y v0.5 superan a v0.4 en todos los benchmarks comparados (v0.5: -15,52 puntos en Vannetais ciego, -3,64 en Public Gold Full, -2,57 en CV22 limpio, 9,75 % en francés y -13 puntos en HardNegs-100). No se dispone de datos de parámetros ni contexto de esas versiones en la información proporcionada.

## Limitaciones y advertencias

- Versión legacy: el autor recomienda `Synapsr/komz-pro-v1` para proyectos nuevos; v0.4 se conserva solo por reproducibilidad.
- Rendimiento desigual: el WER en Public Gold Dev (45,49-46,25 %) es muy superior al de Selaou (17,82-18,15 %) y CV22 (19,67-20,25 %), lo que indica sensibilidad a la calidad y dominio del audio.
- Sesgos dialectales: el entrenamiento está equilibrado por emisoras y dialectos, pero no hay evaluación independiente por dialecto en v0.4 (sí en versiones posteriores), por lo que el rendimiento en dialectos concretos no está cuantificado.
- Riesgo de alucinación: no se reportan bucles de repetición (0 loops), pero no hay datos sobre inserciones o sustituciones en audio ruidoso o con música.
- Cobertura lingüística limitada: solo bretón y francés; no soporta otras lenguas ni cambio de idioma fuera de ese par.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que conservar el aviso de copyright y la indicación de cambios.
- Dependencia de sherpa-onnx o NeMo: no hay soporte documentado en otros runtimes (vLLM, llama.cpp, TGI).
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v4
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Versión recomendada: https://huggingface.co/Synapsr/komz-pro-v1
- Versión v0.5: https://huggingface.co/Synapsr/komz-pro-v0.5
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Referencia Whisper: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Sitio del proyecto: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
