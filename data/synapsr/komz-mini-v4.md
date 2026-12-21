# Synapsr/komz-mini-v4

## Resumen

Komz Mini v0.4 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (br) con soporte adicional de frances (fr), desarrollado por Synapsr dentro de la familia Komz. Se trata de un modelo de 115 millones de parametros basado en la arquitectura NVIDIA FastConformer Hybrid (cabezales CTC y RNN-T) y derivado del checkpoint base `nvidia/stt_fr_fastconformer_hybrid_large_pc`, adaptado mediante un tokenizer BPE especifico de breton (Peurunvan) y frances de 1.024 tokens.

El modelo se distribuye como paquete `sherpa-onnx` en formato ONNX con cuantizacion INT8 de 177,8 MB, pensado para inferencia en CPU y dispositivos moviles. Segun el autor, alcanza 125,5x tiempo real en 4 hilos de CPU y 1.376x en GPU BF16, con 0 bucles de alucinacion en los conjuntos Selaou y Common Voice 22. Es relevante porque cubre una lengua de bajos recursos como el breton con un modelo ligero y desplegable localmente, y porque el autor declara que iguala o supera a la version BF16 tras la cuantizacion.

Es importante senalar que la model card marca esta version como archivada y superada por versiones posteriores de la familia (`Synapsr/komz-mini-v0.5` y `Synapsr/komz-mini-v1`), que el autor recomienda para proyectos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA FastConformer Hybrid (CTC + RNN-T) |
| Parametros totales | 115 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz mono PCM, feature_dim=80) |
| Tipos de cuantizacion | INT8 (QInt8, per_channel=True, solo MatMul) y BF16 |
| Idiomas soportados | Breton (br) y frances (fr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (paquete sherpa-onnx); checkpoint base en NeMo |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer Hybrid de NVIDIA, que combina un codificador Conformer con dos cabezales de decodificacion: CTC y RNN-T (transducer). El checkpoint de partida es `nvidia/stt_fr_fastconformer_hybrid_large_pc`, sobre el que Synapsr ha realizado ajuste fino con un tokenizer BPE dedicado para breton (Peurunvan) y frances de 1.024 tokens. La entrada de audio es PCM mono a 16 kHz con `feature_dim=80`.

El corpus de entrenamiento declarado asciende a 854,2 horas de audio dialectalmente equilibrado en breton y bilingue, que incluyen 89,3 horas de audio humano "Gold" puro (Komzou, Treuz, BSDB, CV22 y ABC), 586 horas de radio bretona de 6 emisoras etiquetadas por consenso entre dos arquitecturas (incluyendo 134,7 horas de etiquetas de contexto largo de Komz Max v0.4) y 14,2 horas de frances. El entrenamiento incorpora SpeedPerturbation, BPE-dropout con tasa 0,1, un pulido Gold de 25 horas por emisora en 6 dialectos y un SWA Soup entre fases. La exportacion INT8 se realizo con cuantizacion `per_channel=True` restringida a operaciones MatMul, lo que segun el autor permite que INT8 iguale o supere a BF16 en los benchmarks.

## Capacidades

- Transcripcion de voz a texto (ASR) en breton y frances.
- Soporte de los 6 dialectos bretones, con refuerzo declarado del Gwenedeg (Vannetais) mediante Radio Bro Gwened, Komzou y Treuzskrivyarduriou.
- Decodificacion hibrida CTC + RNN-T en un unico modelo.
- Ejecucion en CPU y movil mediante `sherpa-onnx` con cuantizacion INT8.
- Inferencia en GPU con BF16 a traves del checkpoint NeMo.
- Reconocimiento de audio de radio de contexto largo (se declaran etiquetas de hasta contexto largo en el corpus de entrenamiento).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de archivos de radio bretona: el modelo esta entrenado con 586 horas de radio de 6 emisoras y etiquetas de contexto largo, por lo que es adecuado para volcar emisiones completas a texto en servidores sin GPU usando el paquete INT8.
- Subtitulado y transcripcion de medios en breton: con 18,26 % de WER y 9,84 % de CER en Selaou Gold Radio, sirve para generar subtitulos y transcripciones de archivo con revision humana posterior.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 177,8 MB y 125,5x tiempo real en 4 hilos de CPU permite integracion en dispositivos de gama media mediante `sherpa-onnx`.
- Atencion al ciudadano bilingue breton-frances: el modelo reconoce ambos idiomas, lo que permite transcribir llamadas o mensajes de voz en servicios publicos de Bretaña.
- Archivado y preservacion de patrimonio oral: la cobertura de 6 dialectos y el equilibrio dialectal del corpus lo hacen util para digitalizar grabaciones dialectales diversas.
- Investigacion en ASR de bajos recursos: como modelo abierto CC-BY-4.0 con checkpoint base identificado, sirve de linea base reproducible para experimentos de adaptacion de lenguas minoritarias.
- Evaluacion comparativa de cuantizacion: la exportacion INT8 sin perdida declarada lo convierte en un caso de estudio para medir el impacto de la cuantizacion en ASR.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el model-index de la model card:

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Mini v0.4 (CPU INT8) | 177,8 MB | 125,5x RT CPU (4 hilos) | 18,26 % / 9,84 % | 44,48 % / 24,49 % | 18,47 % / 7,79 % | 0 |
| Komz Mini v0.4 (GPU BF16) | NeMo | 1.376,5x RT GPU | 18,03 % / 9,57 % | 44,66 % / 24,36 % | 18,51 % / 7,82 % | 0 |
| `Synapsr/bretagne-whisper-ct2` (referencia) | 1.620 MB | 2,6x (dato parcial en la model card) | no disponible | 52,21 % | no disponible | no disponible |

El autor declara que el modelo supera a `Synapsr/bretagne-whisper-ct2` en -7,73 puntos de WER en Public Gold (44,48 % frente a 52,21 %) y -4,00 puntos de CER en Common Voice 22 (7,79 % frente a 11,79 %), con un tamano 9 veces menor. Tambien declara mejoras respecto a Komz Mini v0.3 de -0,76 en Selaou WER, -1,52 en Public Gold y -4,05 en CV22 WER. El WER de 44,48 % en Public Gold Dev indica un rendimiento notablemente peor en ese conjunto que en Selaou o Common Voice.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 115 M de parametros, el paquete INT8 de 177,8 MB cabe holgadamente en cualquier GPU consumer y en memoria de CPU.
- GPU recomendadas: el autor reporta 1.376,5x tiempo real en GPU con BF16 (modelo concreto de GPU no disponible); para INT8 no se especifica GPU.
- Cabe en GPU consumer: si, por el tamano del modelo; tambien funciona solo en CPU.
- Opciones de despliegue: `sherpa-onnx` (runtime principal, CPU y movil), ONNX Runtime, y NeMo para el checkpoint BF16.
- Latencia y throughput: 125,5x tiempo real en 4 hilos de CPU (INT8) y 1.376,5x en GPU BF16, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Mini v0.4 | 115 M | no disponible | Selaou 18,26 % WER; Public Gold 44,48 %; CV22 18,47 % | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| `Synapsr/bretagne-whisper-ct2` | no disponible (1.620 MB) | no disponible | Public Gold 52,21 % WER; CV22 11,79 % CER | no disponible en la informacion | Hugging Face |
| Komz Mini v0.5 | no disponible (194 MB INT8) | no disponible | Vannetais 20,78 %; Public Gold 41,49 %; CV22 16,23 % | no disponible en la informacion | Hugging Face |
| Komz Mini v1 | no disponible (194 MB) | no disponible | Vannetais 14,05 %; Public Gold 40,04 %; Selaou 16,67 % | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Version archivada: la model card indica que v0.4 esta superada por v0.5 y v1, y recomienda v1 para proyectos nuevos.
- El WER de 44,48 % en Public Gold Dev es alto y sugiere degradacion en audio fuera de dominio o de menor calidad.
- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- Solo cubre breton y frances; no hay soporte multilingue general.
- Riesgo de alucinacion: el autor declara 0 bucles en Selaou y CV22, pero no se reportan datos para otros dominios.
- Sesgos: el equilibrio entre los 6 dialectos depende del corpus; el refuerzo del Vannetais puede favorecer ese dialecto frente a otros.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no se indican restricciones adicionales.
- El rendimiento en produccion depende del runtime `sherpa-onnx` y de la exportacion INT8; el checkpoint BF16 requiere NeMo.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-mini-v4
- Checkpoint base: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Version recomendada v1: https://huggingface.co/Synapsr/komz-mini-v1
- Version v0.5: https://huggingface.co/Synapsr/komz-mini-v0.5
- Coleccion Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
