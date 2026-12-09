# Synapsr/komz-pro-v3

## Resumen

Komz Pro v0.3 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton, desarrollado por Synapsr a partir del checkpoint `nvidia/parakeet-tdt-0.6b-v3`. Se trata de un sistema de transcripcion de audio a texto orientado a un idioma de bajos recursos como el breton, con soporte adicional para frances (code-switching). El modelo se distribuye empaquetado para `sherpa-onnx`, lo que permite su despliegue en movil, escritorio y servidor sin dependencias de GPU.

La arquitectura subyacente es Parakeet-TDT (FastConformer con Token-and-Duration Transducer) de 627 millones de parametros, con un tokenizador multilingue de 8.192 tokens SentencePiece que cubre 25 idiomas europeos mas breton. El modelo fue entrenado sobre 544,7 horas de audio curado en breton y bilingue, combinando radio bretona, corpus Gold humano y radio francesa, mediante un entrenamiento en dos etapas.

Es relevante porque aborda un idioma con escasisimos recursos ASR de calidad y porque el autor publica resultados comparativos frente a alternativas Whisper, con metricas declaradas de WER y CER en tres conjuntos de test estrictamente reservados. La version v0.3 esta marcada como legacy: el autor recomienda las versiones v0.4 para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NVIDIA Parakeet-TDT (FastConformer + Token-and-Duration Transducer) |
| Parametros totales | 627 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono PCM, `feature_dim=128`) |
| Tipos de cuantizacion | INT8 (paquete sherpa-onnx) y BF16 (checkpoint NeMo) |
| Idiomas soportados | Breton (br) y frances (fr), con tokenizador multilingue de 25 idiomas europeos |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder/decoder/joiner INT8) y NeMo (`.nemo` BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Token-and-Duration Transducer (TDT) sobre un encoder FastConformer, con 627 millones de parametros. El tokenizador es un SentencePiece multilingue de 8.192 tokens que cubre 25 idiomas europeos mas breton. La entrada de audio es PCM mono a 16 kHz con `feature_dim=128`. El decoder TDT predice conjuntamente tokens y duraciones, lo que reduce el numero de pasos de decodificacion frente a un transducer clasico.

El entrenamiento se realizo sobre 544,7 horas de audio curado en breton y bilingue: 452 horas de radio bretona de seis emisoras mediante consenso de doble arquitectura, 29,2 horas de Gold Breton humano y 14,2 horas de radio francesa, en un esquema de dos etapas. El autor reporta cero bucles de repeticion en BF16 y pruebas de estres de silencio y musica con Silero VAD con resultado 100% PASS (cero alucinaciones). No se detalla en la informacion disponible si se aplico RLHF o DPO.

## Capacidades

- Transcripcion de audio a texto en breton con soporte de code-switching a frances.
- Reconocimiento de habla en audio de radio y dominios conversacionales.
- Manejo de audio a 16 kHz mono PCM.
- Ejecucion en CPU via `sherpa-onnx` (INT8) y en GPU via NeMo (BF16).
- Robustez frente a silencio y musica cuando se combina con Silero VAD (cero alucinaciones reportadas).
- Cero bucles de repeticion en BF16 segun el autor.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de archivos de radio bretona: el modelo esta entrenado especificamente sobre seis emisoras de radio bretonas, por lo que es adecuado para digitalizar y transcribir archivos de emisoras regionales con vocabulario y acentos propios.
- Subtitulado de contenido audiovisual en breton: permite generar subtitulos automaticos para videos, programas y materiales divulgativos en un idioma con pocos recursos ASR.
- Aplicaciones moviles de dictado en breton: el paquete INT8 de 670,6 MB y la integracion con `sherpa-onnx` permiten desplegar dictado offline en dispositivos moviles sin conexion.
- Documentacion de patrimonio oral: transcripcion de entrevistas, grabaciones etnograficas y archivos sonoros en breton para su conservacion y consulta.
- Asistentes de voz en entornos bilingues breton-frances: el modelo maneja code-switching con un WER declarado del 13,00% en una prueba de estres de 20 clips de radio.
- Investigacion linguistica y corpus: generacion de transcripciones a escala para estudios de linguistica del breton, con la advertencia de revisar el WER en dominios no vistos.
- Integracion en pipelines de servidor con CPU: gracias a las 25,2x de velocidad en tiempo real en CPU INT8, puede procesarse lotes de audio en infraestructura sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados). Evaluacion sobre tres conjuntos de test estrictamente reservados, sin solapamiento de hablantes ni episodios con el entrenamiento.

| Modelo | Tamano | Velocidad | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) | Bucles |
|---|---:|---:|---:|---:|---:|---:|
| Komz Pro v0.3 (CPU INT8) | 670,6 MB | 25,2x RT CPU (4 hilos) | 23,69% / 12,02% | 54,26% / 29,78% | 35,97% / 17,11% | 0 |
| Komz Pro v0.3 (GPU BF16) | NeMo | 539,8x RT GPU | 21,11% / 10,47% | 47,14% / 24,14% | 26,33% / 10,74% | 0 |
| `Synapsr/bretagne-whisper-ct2` (ref.) | 1.620 MB | 2,6x CPU / 54,9x GPU | 15,10% / 8,51% | 52,21% / 29,79% | 17,14% / 11,79% | 1 |

Datos adicionales reportados por el autor:
- Prueba de estres de code-switching frances (20 clips de radio): 13,00% WER.
- Pruebas de estres de silencio y musica con Silero VAD: 100% PASS (cero alucinaciones).
- Mejor CER en Public Gold entre los modelos v3 (24,14% BF16), frente a `Synapsr/bretagne-whisper-ct2` (29,79%).
- Mejora de -5,49 puntos en Selaou y -18,79 puntos en CV22 respecto a Komz Pro v0.2.
- Nota del autor: el joiner TDT de vocabulario 8.192 pierde precision con INT8 (21,11% a 23,69% en Selaou).

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete INT8 esta pensado para CPU; el checkpoint BF16 NeMo requiere GPU con memoria suficiente para 627 M de parametros (no se especifica cifra exacta en la informacion disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; el autor reporta 539,8x de velocidad en tiempo real en GPU BF16.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el modelo es de 627 M de parametros y el paquete INT8 ocupa 670,6 MB en disco, por lo que es viable en hardware modesto.
- Opciones de despliegue: `sherpa-onnx` (CPU, movil y escritorio, INT8) y NeMo (GPU, BF16). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 25,2x tiempo real en CPU INT8 con 4 hilos; 539,8x tiempo real en GPU BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Selaou Gold WER | CV22 WER | Disponibilidad |
|---|---|---|---|---|---|---|
| Komz Pro v0.3 | 627 M | br, fr | CC-BY-4.0 | 21,11% (BF16) / 23,69% (INT8) | 26,33% | Hugging Face |
| `Synapsr/bretagne-whisper-ct2` | no disponible (1.620 MB) | br, fr | no disponible | 15,10% | 17,14% | Hugging Face |
| `Synapsr/komz-pro-v0.4` | 627 M | br, fr | no disponible | no disponible | no disponible | Hugging Face |
| `Synapsr/komz-mini-v0.3` | no disponible | br, fr | no disponible | no disponible | no disponible | Hugging Face |

El autor posiciona Komz Pro v0.3 como el mejor CER en Public Gold entre los modelos v3, pero el modelo Whisper de referencia obtiene mejor WER en Selaou Gold y en Common Voice 22. La comparativa completa con alternativas externas a Synapsr no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Version legacy: el autor marca explicitamente v0.3 como no-latest y recomienda v0.4 para produccion e integracion en aplicaciones.
- Perdida de precision con INT8: el joiner TDT de 8.192 tokens degrada el WER de 21,11% a 23,69% en Selaou; para CPU y movil el autor sugiere `komz-mini-v0.3`.
- WER elevado en dominios fuera de radio: 54,26% en Public Gold Dev (INT8) y 47,14% (BF16), lo que indica baja generalizacion a ese conjunto.
- Cobertura limitada a breton y frances; el resto de idiomas del tokenizador no se declaran como soportados de forma fiable.
- Riesgo de alucinacion: aunque el autor reporta cero alucinaciones con Silero VAD en silencio y musica, no se documenta comportamiento sin VAD.
- Metricas no verificadas: todos los resultados de benchmarks figuran como no verificados (`verified: false`).
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos de los datos de entrenamiento subyacentes, no detallados en la informacion disponible.
- No se documentan sesgos especificos ni composicion demografica del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-pro-v3
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Version recomendada Pro: https://huggingface.co/Synapsr/komz-pro-v0.4
- Version recomendada Mini: https://huggingface.co/Synapsr/komz-mini-v0.4
- Version recomendada Max: https://huggingface.co/Synapsr/komz-max-v0.4
- Version Mini v0.3: https://huggingface.co/Synapsr/komz-mini-v0.3
- Modelo de referencia Whisper: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Catalogo Komz: https://komz.synapsr.io
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
