# Synapsr/komz-pro-v2

## Resumen

Komz Pro v0.2 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (br) y frances (fr), desarrollado por Synapsr. Se trata de un ajuste fino del checkpoint NVIDIA Parakeet-TDT de 0,6 mil millones de parametros, empaquetado en formato ONNX INT8 para su despliegue con sherpa-onnx en movil, escritorio y servidor. El modelo resuelve la transcripcion de audio en una lengua de bajos recursos como el breton, un idioma celta con escasa representacion en los sistemas ASR comerciales.

La relevancia del modelo radica en su enfoque practico: un paquete de 670,6 MB INT8 que funciona a 18,8 veces tiempo real en CPU con cuatro hilos, sin bucles de repeticion, lo que lo hace viable para integracion en aplicaciones sin GPU. El autor lo marca explicitamente como version legacy archivada para reproducibilidad, recomendando las versiones v0.3 para produccion.

Arquitectonicamente se basa en Parakeet-TDT, un modelo transducer (RNN-T con decodificacion TDT) de 627M parametros con tokenizador multilingue de 8.192 tokens SentencePiece que cubre 25 lenguas europeas mas breton. La entrada es audio PCM mono a 16 kHz con `feature_dim=128`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (transducer TDT) |
| Parametros totales | 627M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio variable) |
| Tipos de cuantizacion | INT8 (paquete sherpa-onnx), BF16 (NeMo) |
| Idiomas soportados | breton (br), frances (fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (encoder/decoder/joiner INT8), NeMo/BF16 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet-TDT de NVIDIA, un transducer con decodificacion Token-and-Duration Transducer (TDT) que predice simultaneamente tokens y duraciones, lo que reduce el coste computacional frente a RNN-T clasico. El checkpoint base es `nvidia/parakeet-tdt-0.6b-v3`, con 627M parametros y un tokenizador SentencePiece multilingue de 8.192 tokens que cubre 25 lenguas europeas, ampliado para incluir breton.

El corpus de entrenamiento comprende 208 horas de audio en breton y frances: 167 horas de radio bretona de cuatro emisoras, 29,2 horas de breton Gold anotado por humanos y 12 horas de radio francesa. El modelo se evalua con fuga cero entre entrenamiento y test (sin solapamiento de hablantes ni episodios). El paquete INT8 se distribuye con los tres componentes del transducer (encoder, decoder, joiner) mas `tokens.txt` y `config.json` en la raiz del repositorio.

## Capacidades

- Transcripcion de voz a texto en breton y frances con soporte de code-switching (prueba de estres con 20 clips de radio francesa: 11,66% WER).
- Reconocimiento de audio PCM mono a 16 kHz con extraccion de caracteristicas de 128 dimensiones.
- Decodificacion greedy search mediante sherpa-onnx con `model_type="nemo_transducer"`.
- Inferencia en CPU (18,8 veces tiempo real con 4 hilos) y en GPU BF16 (234,6 veces tiempo real).
- Cero bucles de repeticion en las pruebas declaradas.
- Robustez ante silencio y musica con VAD Silero (100% de aprobados, cero alucinaciones).
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Subtitulado de emisiones de radio bretona: el modelo transcribe audio de emisoras a 16 kHz con 18,8 veces tiempo real en CPU, adecuado para procesar archivos de horas en minutos sin GPU.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 670,6 MB se integra directamente en apps mediante los cinco archivos raiz y sherpa-onnx, con descarga via CDN de Hugging Face y verificacion por `sha256sums.txt`.
- Archivado y busqueda de patrimonio oral: transcripcion de grabaciones historicas en breton para indexacion y consulta textual, aprovechando el entrenamiento con 29,2 horas de breton Gold anotado.
- Atencion al ciudadano en oficinas bilingues: transcripcion de interacciones orales en breton y frances con soporte de code-switching, util en administraciones de Bretaña.
- Investigacion linguistica: generacion de transcripciones para corpus de bajos recursos, con puntos de referencia publicados sobre Selaou Gold, Public Gold Dev y Common Voice 22.
- Despliegue en servidores sin GPU: inferencia en CPU con cuatro hilos a velocidad superior al tiempo real, apto para servicios de transcripcion por lotes en infraestructura convencional.
- Filtrado de contenido y moderacion de audio en radio: el paso por VAD Silero sin alucinaciones en silencio y musica permite segmentar y transcribir solo voz de forma fiable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos de test estrictamente separados del entrenamiento:

| Modelo | Tamano | Velocidad | Selaou Gold Radio WER | Public Gold Dev WER | Common Voice 22 WER | Bucles |
|---|---|---:|---:|---:|---:|---:|
| Komz Pro v0.2 (CPU INT8) | 670,6 MB | 18,8x RT CPU (4 hilos) | 29,48% | 56,32% | 45,12% | 0 |
| Komz Pro v0.2 (GPU BF16) | NeMo | 234,6x RT GPU | 26,60% | no disponible | no disponible | 0 |
| Synapsr/bretagne-whisper-ct2 (ref.) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10% | 52,21% | 17,14% | 1 |

Prueba de estres de code-switching frances (20 clips de radio): 11,66% WER. Pruebas de silencio y musica con VAD Silero: 100% de aprobados, cero alucinaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el paquete INT8 (670,6 MB) funciona en CPU. En GPU BF16 el checkpoint NeMo ocupa aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA para la variante BF16 (A100, H100, RTX 4090, etc.); no se especifican requisitos minimos.
- Cabe en cualquier GPU consumer y en CPU convencional; el modelo esta disenado para movil y escritorio.
- Opciones de despliegue: sherpa-onnx (CPU/GPU), ONNX Runtime, NeMo para la variante BF16.
- Latencia y throughput: 18,8 veces tiempo real en CPU con 4 hilos (INT8); 234,6 veces tiempo real en GPU BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Selaou WER | CV22 WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.2 | 627M | audio variable | 29,48% (INT8) / 26,60% (BF16) | 45,12% | cc-by-4.0 | Hugging Face |
| Synapsr/bretagne-whisper-ct2 | no disponible | audio variable | 15,10% | 17,14% | no disponible | Hugging Face |
| Komz Pro v0.3 | 627M | audio variable | -5,49 pts vs v0.2 | -18,79 pts vs v0.2 | cc-by-4.0 | Hugging Face |
| Komz Mini v0.3 | no disponible (136,5 MB INT8) | audio variable | no disponible | no disponible | cc-by-4.0 | Hugging Face |

El propio autor reconoce que `bretagne-whisper-ct2` obtiene mejor WER en Selaou (15,10% frente a 29,48%) y Common Voice 22 (17,14% frente a 45,12%), aunque Komz Pro v0.2 es mas rapido en CPU (18,8x frente a 2,6x) y no presenta bucles de repeticion.

## Limitaciones y advertencias

- Version legacy archivada: el autor recomienda explicitamente usar `Synapsr/komz-pro-v0.3` o `Synapsr/komz-mini-v0.3` para produccion; v0.2 se mantiene solo por reproducibilidad.
- WER elevado en algunos conjuntos: 56,32% en Public Gold Dev y 45,12% en Common Voice 22 indican precision limitada fuera del dominio de radio.
- Rendimiento inferior a `bretagne-whisper-ct2` en calidad de transcripcion (WER), aunque superior en velocidad en CPU.
- Cobertura limitada a breton y frances; no soporta otras lenguas pese al tokenizador multilingue del checkpoint base.
- Los resultados de benchmarks estan declarados por el autor y no verificados (`verified: false`); deben tomarse con cautela.
- Dependencia del ecosistema sherpa-onnx y ONNX Runtime para el despliegue INT8; la variante BF16 requiere NeMo.
- Licencia cc-by-4.0 permite uso comercial con atribucion, pero no se detallan restricciones adicionales sobre los datos de entrenamiento (radio y Common Voice).
- Riesgo de alucinacion mitigado con VAD Silero en las pruebas del autor, pero no garantizado en todos los dominios acusticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v2
- Version recomendada Pro v0.3: https://huggingface.co/Synapsr/komz-pro-v0.3
- Version recomendada Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Catalogo Komz: https://komz.synapsr.io
- Checkpoint base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Sumas de verificacion: https://huggingface.co/Synapsr/komz-pro-v0.2/resolve/main/sha256sums.txt
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
