# Synapsr/komz-pro-v0.4

## Resumen

Komz Pro v0.4 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (con soporte bilingue para frances), desarrollado por Synapsr dentro de la familia Komz. Se construye sobre el checkpoint NVIDIA Parakeet-TDT 0.6B v3, una arquitectura FastConformer con transductor Token-and-Duration (TDT) de 627 millones de parametros, y se distribuye empaquetado para sherpa-onnx en formato ONNX, lo que permite inferencia en CPU, movil y servidor sin dependencias de GPU.

El modelo resuelve un problema concreto: el breton es una lengua de bajos recursos con escasa cobertura en sistemas ASR comerciales y en Whisper. Komz Pro v0.4 se presenta como el modelo ASR de breton no basado en Whisper con mejor rendimiento declarado, con un WER del 17,82 % (BF16) y 18,15 % (INT8) sobre el conjunto Selaou Gold Radio, y sin bucles de repeticion en la decodificacion, un fallo tipico de los transductores mal cuantizados.

La version v0.4 introduce una cuantizacion hibrida sin perdida (encoder QInt8 solo en MatMul con `per_channel`, decoder y joiner en FP32) que evita el colapso de los logits de duracion del TDT, y mejora notablemente el rendimiento en CPU (49,0x tiempo real con 4 hilos). El modelo se publica bajo licencia CC-BY-4.0 y esta pensado para integracion directa en aplicaciones mediante sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; se mencionan etiquetas de 134,7 h de contexto largo en entrenamiento, sin ventana maxima publicada) |
| Tipos de cuantizacion | INT8 (encoder QInt8 `per_channel` solo en MatMul; decoder y joiner en FP32) y BF16 |
| Idiomas soportados | Breton (br) y frances (fr), con cambios de codigo |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner en INT8) para sherpa-onnx; `.nemo` para NeMo en BF16 |
| Tokenizador | BPE dedicado breton (Peurunvan) + frances, 2.048 tokens |
| Entrada de audio | PCM mono 16 kHz, `feature_dim=128` |
| Tamano del paquete INT8 | 922,7 MB |
| Tamano del repo | 3,4 GB |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Parakeet-TDT: un encoder FastConformer combinado con un transductor Token-and-Duration, que predice conjuntamente tokens y duraciones en lugar de depender unicamente de un decodificador CTC o RNN-T clasico. Consta de 627 millones de parametros y procesa audio a 16 kHz con 128 dimensiones de caracteristicas. El tokenizador es un BPE de 2.048 tokens especifico para breton (ortografia Peurunvan) y frances, descrito como cuatro veces mas compacto que el del modelo base v3.

El entrenamiento se realizo sobre 854,2 horas de audio breton equilibrado por dialectos y bilingue, compuesto por 89,3 horas de audio humano "Gold", 586 horas de radio bretona de seis emisoras con consenso entre dos arquitecturas (incluyendo 134,7 horas de etiquetas de contexto largo generadas por Komz Max v0.4) y 14,2 horas de frances. Se aplicaron tecnicas de calentamiento de subpalabras FOCUS, restauracion de TDTLoss, SpeedPerturbation, BPE-dropout (0,1), un pulido Gold de 25 h por emisora en seis dialectos y un SWA Soup entre fases. La innovacion tecnica destacada es la cuantizacion hibrida que preserva los logits de duracion del TDT, evitando el deterioro observado en cuantizaciones ingenuas (+9,64 puntos de WER en CV22 frente a +0,58 con el esquema hibrido).

## Capacidades

- Reconocimiento automatico del habla en breton con salida de texto y marcas de tiempo a nivel de token.
- Transcripcion bilingue breton-frances, incluyendo cambios de codigo dentro de una misma locucion.
- Manejo de seis dialectos del breton gracias al corpus equilibrado por dialectos.
- Decodificacion sin bucles de repeticion (0 loops declarados en los conjuntos de prueba).
- Inferencia en CPU, movil y servidor mediante sherpa-onnx, y en GPU mediante NeMo.
- Robustez frente a silencios y musica cuando se combina con VAD Silero (100 % de aprobados en las pruebas declaradas).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Subtitulado de radio y television en breton: el modelo transcribe audio de emisoras con un WER del 17,82 % en BF16 sobre el conjunto Selaou Gold Radio, adecuado para generar subtitulos automaticos con revision humana posterior.
- Archivado y busqueda de fondos audiovisuales: permite transcribir horas de grabaciones en dialectos diversos y hacerlas consultables por texto, aprovechando el equilibrio dialectal del entrenamiento.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 922,7 MB y la velocidad de 49,0x tiempo real en CPU con 4 hilos permiten ejecucion local en dispositivos sin conexion.
- Atencion al cliente bilingue en Bretaña: la transcripcion de llamadas con cambios de codigo breton-frances (10,71 % de WER en la prueba de estres) facilita el enrutamiento y el analisis de conversaciones.
- Investigacion linguistica y preservacion del idioma: la transcripcion de corpus orales permite construir bases de datos textuales anotadas para estudios dialectologicos.
- Integracion en pipelines de accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en eventos y medios locales, con despliegue en servidor CPU mediante sherpa-onnx.
- Preprocesado para sintesis de voz y traduccion: las transcripciones sirven como entrada para sistemas TTS o traduccion automatica breton-frances.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre tres conjuntos de prueba estrictamente reservados:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.4 (CPU INT8) | 922,7 MB | 49,0x RT CPU (4 hilos) | 18,15 % / 9,47 % | 46,25 % / 24,36 % | 20,25 % / 8,50 % | 0 |
| Komz Pro v0.4 (GPU BF16) | NeMo | 610,2x RT GPU | 17,82 % / 9,22 % | 45,49 % / 23,79 % | 19,67 % / 8,13 % | 0 |
| Synapsr/bretagne-whisper-ct2 (referencia) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10 % / 8,51 % | 52,21 % / 29,79 % | 17,14 % / 11,79 % | 1 |

Prueba de estres de cambio de codigo frances (20 clips de radio): 10,71 % de WER. Pruebas de silencio y musica con VAD Silero: 100 % de aprobados sin alucinaciones.

## Requisitos de hardware

- VRAM estimada: el paquete INT8 de 922,7 MB cabe en menos de 1 GB de RAM en CPU; la version BF16 en NeMo requiere aproximadamente 1,3 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16 (RTX 3060, RTX 4090, A100, H100); el modelo es lo bastante pequeno para no necesitar GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU integrada.
- Opciones de despliegue: sherpa-onnx (CPU, movil, escritorio y servidor), NeMo (GPU con BF16) y ONNX Runtime.
- Latencia y throughput: 49,0x tiempo real en CPU con 4 hilos (INT8) y 610,2x tiempo real en GPU (BF16), segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER Selaou | WER CV22 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.4 | 627 M | Audio 16 kHz | 17,82 % (BF16) | 19,67 % | CC-BY-4.0 | Hugging Face (ONNX + NeMo) |
| Synapsr/bretagne-whisper-ct2 | no disponible | Audio 16 kHz | 15,10 % | 17,14 % | no disponible | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M | Audio 16 kHz | no disponible | no disponible | no disponible | Hugging Face |

Frente a bretagne-whisper-ct2, Komz Pro v0.4 es peor en Selaou (17,82 % frente a 15,10 %) y en CV22 (19,67 % frente a 17,14 %), pero mejor en Public Gold Dev (45,49 % frente a 52,21 %) y sin bucles de repeticion. Frente a su modelo base Parakeet-TDT v3, el autor declara mejoras sustanciales en breton, aunque no se aportan cifras del base en los mismos conjuntos.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El WER en Public Gold Dev es alto (45,49 %), lo que indica un rendimiento desigual segun el dominio y la calidad del audio.
- La cobertura linguistica se limita a breton y frances; no se ha evaluado en otras lenguas.
- Es un modelo puramente ASR: no soporta generacion de texto, razonamiento, codigo ni tool calling.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero exige citar al autor y mantener la licencia en obras derivadas.
- La cuantizacion INT8 solo se ha validado con el esquema hibrido del autor; otras cuantizaciones pueden degradar los logits de duracion del TDT.
- Riesgo de alucinacion en audio con ruido o musica no mitigado por VAD; el autor recomienda usar VAD Silero.
- El rendimiento en dialectos concretos puede variar pese al equilibrio del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v0.4
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Proyecto Komz: https://komz.synapsr.io
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Conjunto Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
- Modelo de referencia bretagne-whisper-ct2: https://huggingface.co/Synapsr/bretagne-whisper-ct2
