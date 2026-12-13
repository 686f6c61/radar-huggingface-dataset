# Rekody/rekody-streaming-en-0.6b-int8

## Resumen

rekody-streaming-en-0.6b-int8 es una conversion a ONNX con cuantizacion int8 del modelo de reconocimiento automatico del habla (ASR) en streaming Nemotron Speech Streaming 0.6B de NVIDIA, en su checkpoint de marzo de 2026. La conversion la firma Tony Kipkemboi (Rekody) y esta empaquetada especificamente para dictado en streaming sobre dispositivo, sin enviar audio a la nube. Es el modelo que alimenta Rekody, una herramienta de dictado por voz local-first para macOS.

El modelo resuelve un problema concreto: transcribir voz en tiempo real con una latencia de chunk de 560 ms manteniendo una calidad competitiva frente a modelos batch mucho mayores. Emplea una arquitectura ASR cache-aware, en la que el estado del encoder se conserva entre chunks de audio, de modo que la transcripcion avanza mientras el usuario habla. Con 0,6 mil millones de parametros, es lo bastante pequeno para ejecutarse en CPU mediante el execution provider de ONNX Runtime.

Su relevancia actual radica en que demuestra que un modelo de 0,6B cuantizado a int8 puede igualar en promedio (6,57 % WER frente a 6,64 %) a whisper-large-v3-turbo, un modelo batch de referencia, bajo la restriccion adicional de operar en streaming. El repositorio ocupa 0,9 GB y se distribuye en cuatro ficheros listos para cargar con onnxruntime o parakeet-rs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR cache-aware en streaming (encoder + decoder_joint, exportado desde NeMo) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en chunks de 560 ms con cache de encoder) |
| Tipos de cuantizacion | int8 dinamica (QInt8 sobre operaciones MatMul y LSTM) |
| Idiomas soportados | ingles (en) |
| Licencia | PolyForm Shield 1.0.0 (conversion) + NVIDIA Open Model License (pesos base) |
| Formato de pesos | ONNX (encoder.onnx, decoder_joint.onnx), tokenizer SentencePiece, config.json |

## Arquitectura y entrenamiento

El modelo base es Nemotron Speech Streaming 0.6B de NVIDIA, un sistema ASR de tipo encoder-decoder con decoder joint y atencion cache-aware. La innovacion central es el streaming real: el encoder mantiene una cache de estado que se transporta entre chunks de audio de 560 ms, permitiendo emitir texto de forma incremental sin reprocesar el audio completo. La conversion publicada exporta el modelo desde NeMo 2.7.3 a ONNX y aplica cuantizacion dinamica QInt8 sobre las operaciones MatMul y LSTM mediante `quantize_dynamic` de onnxruntime.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base, ya que la model card de esta conversion no los recoge. La validacion de la conversion se hizo bit a bit contra una conversion int8 publica anterior de la misma arquitectura, y el coste de la cuantizacion se midio como estadisticamente nulo: sobre LibriSpeech test-clean (n = 2620), la diferencia entre int8 y el export fp32 es de +0,072 pp de WER, con un intervalo de confianza bootstrap del 95 % de [-0,004, +0,150], que incluye el cero.

## Capacidades

- Reconocimiento automatico del habla en streaming: transcribe audio en tiempo real en chunks de 560 ms con cache de encoder entre fragmentos.
- Transcripcion en ingles exclusivamente; no soporta otros idiomas.
- Ejecucion local en CPU mediante el execution provider de ONNX Runtime, sin dependencia de GPU ni de servicios en la nube.
- Integracion directa con onnxruntime y con la libreria parakeet-rs (Rust).
- Salida con tokenizer SentencePiece.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Dictado por voz en escritorio: es el caso de uso original (herramienta Rekody en macOS); el modelo transcribe mientras el usuario habla con latencia de chunk de 560 ms, adecuado para escribir correos, notas o documentos sin interrumpir el flujo.
- Subtitulado en directo de reuniones o videollamadas: al operar en streaming y en local, permite generar subtitulos en tiempo real sin enviar audio confidencial a terceros.
- Asistentes de voz on-device: integrado en aplicaciones de escritorio o moviles mediante onnxruntime, habilita comandos de voz sin conexion.
- Transcripcion de audio en entornos con requisitos de privacidad: al no salir el audio de la maquina, encaja en sectores regulados (salud, legal, defensa) donde la nube no es aceptable.
- Procesamiento por lotes de audio corto en CPU: con 0,9 GB de repositorio y ejecucion en CPU, es viable para pipelines de transcripcion masiva en servidores sin GPU.
- Prototipado rapido de aplicaciones de voz en Rust: la integracion con parakeet-rs facilita incorporar ASR en proyectos Rust sin infraestructura adicional.
- Herramientas de accesibilidad: dictado continuo para usuarios con movilidad reducida, con funcionamiento local y baja latencia.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %), menor es mejor. Medido con la metodologia de Open ASR Leaderboard (`hf-audio/open-asr-leaderboard` @ `b6bdcd0b`, `EnglishTextNormalizer`), sobre audio identico y con el mismo normalizador para ambos modelos.

| Dataset | rekody-streaming-en-0.6b-int8 | openai/whisper-large-v3-turbo |
|---|---|---|
| AMI | 12,36 | 13,86 |
| Earnings22 | 12,27 | 10,81 |
| Gigaspeech | 8,64 | 8,34 |
| LibriSpeech test-clean | 2,09 | 1,60 |
| LibriSpeech test-other | 4,92 | 3,75 |
| SPGISpeech | 2,99 | 2,78 |
| Voxpopuli | 2,74 | 5,31 |
| **Promedio** | **6,57** | **6,64** |

La comparacion debe leerse con cautela: el modelo de Rekody opera en streaming (emite texto conforme llega el audio en chunks de 560 ms), mientras que whisper-large-v3-turbo es un modelo batch que procesa la grabacion completa antes de emitir. Igualar el WER promedio de un modelo batch fuerte bajo la restriccion de streaming es el objetivo declarado del modelo.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo de despliegue documentado; el modelo esta pensado para CPU. El encoder int8 ocupa 880 MB y el decoder_joint int8 11 MB.
- GPU recomendadas: no se documentan; el execution provider de referencia es CPU (ONNX Runtime CPU EP).
- Cabe en cualquier equipo de escritorio moderno: el repositorio completo es de 0,9 GB y se ejecuta en CPU, por lo que no requiere GPU de consumo.
- Opciones de despliegue: onnxruntime (CPU EP) o parakeet-rs (Rust). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: latencia de chunk de 560 ms en streaming; no se publican cifras de throughput ni de latencia extremo a extremo adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | WER promedio (Open ASR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rekody-streaming-en-0.6b-int8 | 0,6B | Streaming, chunks de 560 ms | 6,57 | PolyForm Shield + NVIDIA Open Model | Hugging Face (ONNX) |
| openai/whisper-large-v3-turbo | no disponible en la informacion | Batch | 6,64 | no disponible en la informacion | Hugging Face |
| Nemotron Speech Streaming 0.6B (base) | 0,6B | Streaming | no disponible en la informacion | NVIDIA Open Model License | Hugging Face |

La comparativa con otros modelos ASR en streaming de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe otros idiomas.
- Licencia doble: la conversion esta bajo PolyForm Shield 1.0.0, una licencia de no competencia que prohibe ofrecer un producto que compita con el software del licenciante o con sus productos construidos sobre el; los pesos base siguen bajo NVIDIA Open Model License. El uso comercial requiere revisar ambas.
- Al ser un modelo ASR, puede producir errores de transcripcion (WER medio del 6,57 %), con mayor incidencia en audio ruidoso o con acentos no representados en el dataset de evaluacion (AMI y Earnings22 muestran los WER mas altos).
- No se documentan sesgos especificos, pero al entrenarse solo en ingles puede tener peor rendimiento con hablantes no nativos o variedades dialectales.
- La cuantizacion int8 introduce una degradacion minima medida como estadisticamente nula en LibriSpeech test-clean, pero no se han publicado evaluaciones de ese efecto en el resto de datasets.
- No hay datos publicados sobre throughput, consumo de memoria en produccion ni comportamiento en GPU.
- El numero de descargas (1) y likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rekody/rekody-streaming-en-0.6b-int8
- Modelo base: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Herramienta Rekody: https://rekody.com
- ONNX Runtime: https://onnxruntime.ai
- parakeet-rs (Rust): https://crates.io/crates/parakeet-rs
- Licencia PolyForm Shield 1.0.0: https://polyformproject.org/licenses/shield/1.0.0
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
