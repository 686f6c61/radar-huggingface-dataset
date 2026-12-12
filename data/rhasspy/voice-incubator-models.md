# rhasspy/voice-incubator-models

## Resumen

`rhasspy/voice-incubator-models` es un repositorio agregado publicado por el proyecto Rhasspy (Michael Hansen) que empaqueta los modelos que la aplicacion Voice Incubator descarga en su primer arranque y los que su imagen Docker incorpora durante el build. No se trata de un modelo entrenado por el autor, sino de una distribucion curada de modelos de reconocimiento automatico del habla (ASR) de NVIDIA en formato ONNX cuantizado a int8, junto con un modelo de reconocimiento de entidades (GLiNER 2.5 small de Fastino) y artefactos auxiliares (Kaldi y micro-wake-word).

El nucleo del repositorio son los modelos FastConformer Hybrid Transducer-CTC de NVIDIA, en su variante Parakeet TDT-CTC 110M para ingles y en la variante Large (aproximadamente 110M y 115M parametros respectivamente segun la familia) para diez idiomas: aleman, espanol, frances, italiano, neerlandes, polaco, ruso, ucraniano, persa e ingles. Todos se distribuyen con el encoder cuantizado dinamicamente a int8 mediante onnxruntime y con la cabeza CTC separada en un fichero NPZ, de modo que un unico encoder produce tanto las probabilidades CTC usadas para emparejar comandos como las transcripciones del transductor.

La relevancia practica del repositorio es que ofrece un paquete listo para produccion de ASR multilingue de baja latencia, pensado para asistentes de voz locales (Home Assistant, Rhasspy) que corren en hardware modesto sin GPU dedicada. La licencia es doble: CC-BY-4.0 para los pesos de NVIDIA y Apache 2.0 para los artefactos propios del proyecto, con la obligacion de atribucion correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer Hybrid Transducer-CTC (Parakeet TDT-CTC 110M para ingles; FastConformer Hybrid Large para el resto) |
| Parametros totales | 110M (Parakeet EN); no disponible para las variantes Large |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio, no de texto) |
| Tipos de cuantizacion | int8 dinamica (onnxruntime) sobre los pesos MatMul del encoder |
| Idiomas soportados | en, de, es, fr, it, nl, pl, ru, uk, fa |
| Licencia | CC-BY-4.0 (pesos NVIDIA) + Apache 2.0 (artefactos del proyecto) |
| Formato de pesos | ONNX (int8), tokens.txt, cabezas CTC en NPZ; tambien tflite en los tags del repo |

## Arquitectura y entrenamiento

Los modelos ASR son FastConformer, una variante de Conformer con atencion de profundidad y submuestreo agresivo del audio, combinada en modo hibrido con dos decodificadores: un transductor TDT (Token-and-Duration Transducer) y una cabeza CTC que comparte el mismo encoder. Esta dualidad es la clave del diseno del repositorio: la rama CTC produce log-probabilidades por fotograma que el motor de comandos de voz puede comparar directamente contra plantillas, mientras que el transductor genera transcripciones completas. NVIDIA entreno estos modelos con NeMo (version 2.3.3 para los exportados en este repo) sobre corpus multilingues propios; la model card no detalla el numero de horas ni la composicion exacta del dataset.

La innovacion tecnica del empaquetado es la cuantizacion dinamica int8 de los pesos MatMul del encoder, que reduce el tamano y acelera la inferencia en CPU manteniendo la cabeza CTC en NPZ separado para no degradar el emparejamiento de comandos. El repositorio tambien incluye GLiNER 2.5 small en ONNX (modelo de extraccion de entidades zero-shot de Fastino) y artefactos Kaldi y micro-wake-word para la deteccion de palabra de activacion. No se documenta en la informacion disponible si hubo RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla en diez idiomas (en, de, es, fr, it, nl, pl, ru, uk, fa) con un unico formato de integracion.
- Salida dual: transcripcion completa via transductor TDT y log-probabilidades CTC por fotograma para emparejamiento de comandos de voz.
- Deteccion de comandos y frases de activacion mediante la cabeza CTC y los modelos micro-wake-word incluidos.
- Extraccion de entidades zero-shot con GLiNER 2.5 small (nombres, lugares, fechas, entidades personalizadas) sobre el texto transcrito.
- Inferencia en CPU sin GPU gracias a la cuantizacion int8 y al formato ONNX.
- Integracion con Home Assistant y con el ecosistema Rhasspy/Voice Incubator.
- Soporte de audio en streaming por segmentos (propio de los modelos FastConformer).
- No incluye generacion de texto libre, razonamiento, codigo ni vision.

## Casos de uso

- Asistente de voz local para Home Assistant: el paquete se descarga en el primer arranque de Voice Incubator y proporciona ASR en el idioma del usuario sin enviar audio a la nube; la rama CTC empareja comandos como "enciende la luz" con plantillas predefinidas y el transductor genera la transcripcion para el resto de la conversacion.
- Domotica multilingue en el hogar: un mismo despliegue cubre espanol, aleman, frances, italiano, neerlandes, polaco, ruso y ucraniano, util en hogares bilingues o en instalaciones comerciales con personal de varios paises.
- Transcripcion de reuniones y notas de voz en CPU: al ser ONNX int8, se puede ejecutar en un mini-PC o Raspberry Pi para transcribir audio de forma privada, sin GPU ni servicios externos.
- Subtitulado y dictado en aplicaciones de escritorio: la salida del transductor se integra en editores de texto o herramientas de accesibilidad para dictado por voz en tiempo real.
- Extraccion de entidades en pipelines de voz: tras la transcripcion, GLiNER 2.5 small identifica nombres, lugares y fechas para poblar formularios o bases de datos en aplicaciones de toma de notas o atencion al cliente.
- Prototipado rapido de interfaces de voz: al estar todo empaquetado en un solo repositorio con licencia permisiva, un equipo puede montar un prototipo de asistente por voz en horas sin entrenar modelos propios.
- Investigacion en ASR comparativo: los modelos NVIDIA originales y sus exportaciones ONNX permiten medir el impacto de la cuantizacion int8 en WER frente a los pesos originales en FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de WER, latencia ni throughput para las variantes cuantizadas de este repositorio.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el modelo Parakeet 110M int8 ocupa aproximadamente 110 MB de pesos mas activaciones, por lo que cabria en cualquier GPU con 2 GB o mas.
- Las variantes FastConformer Large int8 son mayores (orden de cientos de MB), pero siguen siendo aptas para GPU de gama baja y para CPU.
- GPU recomendadas: no se especifican; el diseno esta orientado a CPU. Cualquier GPU NVIDIA con soporte CUDA y onnxruntime-gpu acelera la inferencia.
- Cabe en GPU de consumo: si, en cualquier RTX (incluso GTX 1050 o superior) y en Apple Silicon via CoreML/onnxruntime.
- Opciones de despliegue: onnxruntime (CPU/GPU), sherpa-onnx (los exportadores originales de csukuangfj), Voice Incubator, integracion con Home Assistant; no se mencionan vLLM, llama.cpp ni TGI, que no aplican a ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| voice-incubator-models (este repo) | 110M (EN) / Large (resto) | 10 | ONNX int8 | CC-BY-4.0 + Apache 2.0 | Empaquetado para asistentes de voz locales |
| nvidia/parakeet-tdt_ctc-110m | 110M | en | NeMo .nemo | CC-BY-4.0 | Modelo original sin cuantizar |
| whisper-large-v3 (OpenAI) | 1550M | ~99 | safetensors, GGUF | MIT | Mayor cobertura idiomatica, mas pesado en CPU |
| sherpa-onnx (k2-fsa) | variable | variable | ONNX | Apache 2.0 | Runtime y coleccion de modelos comparable |

## Limitaciones y advertencias

- El repositorio es un agregador, no un modelo unico: la calidad depende de los modelos NVIDIA subyacentes y de su exportacion a ONNX.
- La cuantizacion int8 puede degradar el WER respecto a los pesos FP32 originales; no se publican mediciones en la model card.
- La etiqueta `language` del repo solo declara `en`, aunque la model card lista diez idiomas; conviene verificar el idioma real de cada subcarpeta antes de desplegar.
- No es un modelo generativo: no responde preguntas, no razona y no genera codigo.
- Riesgo de alucinacion en la transcripcion: los modelos ASR pueden producir texto plausible en audio ruidoso o con acentos no representados en el entrenamiento.
- La licencia CC-BY-4.0 exige atribucion a NVIDIA Corporation en cualquier uso redistribuido; Apache 2.0 cubre los artefactos propios del proyecto.
- El rendimiento en persa y ucraniano depende de las variantes Large especificas, con menos validacion comunitaria que el ingles.
- Para produccion conviene fijar la revision del repositorio (commit hash) y monitorizar actualizaciones, dado que el contenido se reemplaza al reconstruir la imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rhasspy/voice-incubator-models
- Voice Incubator (GitHub): https://github.com/OHF-Voice/voice-incubator
- NVIDIA Parakeet TDT-CTC 110M: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Exportacion sherpa-onnx del transductor: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet_tdt_transducer_110m-en-36000
- Exportacion sherpa-onnx de la cabeza CTC: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet_tdt_ctc_110m-en-36000
- FastConformer aleman: https://huggingface.co/nvidia/stt_de_fastconformer_hybrid_large_pc
- FastConformer espanol: https://huggingface.co/nvidia/stt_es_fastconformer_hybrid_large_pc
- FastConformer frances: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- FastConformer italiano: https://huggingface.co/nvidia/stt_it_fastconformer_hybrid_large_pc
- FastConformer neerlandes: https://huggingface.co/nvidia/stt_nl_fastconformer_hybrid_large_pc
- FastConformer polaco: https://huggingface.co/nvidia/stt_pl_fastconformer_hybrid_large_pc
- FastConformer ruso: https://huggingface.co/nvidia/stt_ru_fastconformer_hybrid_large_pc
- FastConformer ucraniano: https://huggingface.co/nvidia/stt_ua_fastconformer_hybrid_large_pc
- FastConformer persa: https://huggingface.co/nvidia/stt_fa_fastconformer_hybrid_large
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
