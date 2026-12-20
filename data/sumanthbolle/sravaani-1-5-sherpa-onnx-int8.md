# SumanthBolle/SraVaani-1.5-sherpa-onnx-int8

## Resumen

SraVaani-1.5-sherpa-onnx-int8 es una conversion de formato del modelo de reconocimiento automatico del habla (ASR) ARTPARK-IISc/SraVaani-1.5, publicada por el usuario SumanthBolle. El modelo original, desarrollado por ARTPARK-IISc, es un transductor NeMo TDT (Token-and-Duration Transducer) orientado a transcripcion de voz, y esta version concreta lo empaqueta en el formato ONNX que consume la libreria sherpa-onnx para inferencia en local.

La conversion no introduce reentrenamiento ni ajuste fino: los pesos son identicos a los del modelo base salvo por una cuantizacion dinamica a int8 aplicada a los tres componentes del transductor (encoder, decoder y joiner). El repositorio ocupa aproximadamente 0,5 GB e incluye ademas el vocabulario SentencePiece en formato `bpe.vocab`, necesario para funcionalidades de hotwords.

Su relevancia practica radica en que permite desplegar un modelo ASR de arquitectura transductor en entornos con recursos limitados mediante sherpa-onnx, sin depender de frameworks de inferencia pesados. La licencia MIT del modelo original se mantiene en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo TDT (Token-and-Duration Transducer): encoder + decoder + joiner |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (encoder, decoder y joiner en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt + bpe.vocab |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NeMo TDT, un transductor que combina un encoder, un decoder y un joiner para predecir simultaneamente tokens y su duracion, lo que permite emisiones no monotonas por paso. En esta conversion, el encoder lleva el metadato `is_tdt=1` y una entrada `url` que contiene `tdt`, requisito que sherpa-onnx exige para tratar el modelo como TDT. Las caracteristicas de entrada son de dimension 128 y la frecuencia de muestreo es de 16 kHz, con decodificacion mediante busqueda greedy por defecto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo tecnicas de RLHF o DPO; la model card de esta conversion no los detalla y solo remite al modelo base ARTPARK-IISc/SraVaani-1.5. La unica transformacion aplicada aqui es la cuantizacion dinamica a int8 y la exportacion a ONNX; no hubo ajuste fino. Se incluye `bpe.vocab` con los pares (piece, score) del `tokenizer.model` original para habilitar hotwords con `modeling_unit = bpe`, `bpe_vocab = bpe.vocab` y `decoding_method = modified_beam_search`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en audio de 16 kHz con caracteristicas de 128 dimensiones.
- Decodificacion greedy por defecto y soporte de `modified_beam_search` para mejorar la precision.
- Soporte de hotwords mediante vocabulario BPE (`bpe.vocab`), util para sesgar el reconocimiento hacia terminos concretos.
- Ejecucion en local con sherpa-onnx, sin necesidad de GPU dedicada ni de frameworks de inferencia pesados.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- El soporte multilingue no esta especificado en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo puede procesar audio de 16 kHz en un portatil o dispositivo embebido mediante sherpa-onnx, con la ventaja de no enviar datos a la nube y de mantener un peso de repositorio de unos 0,5 GB.
- Subtitulado y transcripcion de contenido audiovisual: integrable en pipelines de procesamiento por lotes que convierten audio a texto con decodificacion greedy o modified beam search segun el equilibrio precision/latencia deseado.
- Asistentes de voz en dispositivos con recursos limitados: al estar cuantizado a int8 y en ONNX, puede ejecutarse en Raspberry Pi, moviles o mini-PC sin GPU, lo que lo hace adecuado para interfaces de voz embebidas.
- Dictado y entrada de texto por voz en aplicaciones de escritorio: su integracion con sherpa-onnx permite construir aplicaciones nativas que transcriben en tiempo real sin dependencias de servicios externos.
- Sesgo de vocabulario en dominios especificos: mediante hotwords con `bpe.vocab` y `modified_beam_search` se puede mejorar el reconocimiento de nombres propios, jerga tecnica o terminos de un dominio concreto sin reentrenar el modelo.
- Investigacion y evaluacion de ASR: sirve como punto de partida reproducible para comparar arquitecturas TDT frente a CTC o attention-based encoder-decoder en condiciones de cuantizacion int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,5 GB, por lo que la huella en memoria es reducida y compatible con ejecucion en CPU.
- GPU recomendadas: no se especifican; sherpa-onnx puede ejecutar en CPU y, segun la build, en GPU, pero la model card no detalla requisitos.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: sherpa-onnx (libreria principal), con soporte de decodificacion greedy y `modified_beam_search`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SraVaani-1.5-sherpa-onnx-int8 | no disponible | no disponible | MIT | ONNX int8 | Conversion de ARTPARK-IISc/SraVaani-1.5 para sherpa-onnx |
| ARTPARK-IISc/SraVaani-1.5 | no disponible | no disponible | MIT | no disponible | Modelo base original, sin cuantizar |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Al ser una conversion sin ajuste fino, hereda todas las limitaciones del modelo base ARTPARK-IISc/SraVaani-1.5, cuyas caracteristicas no se detallan en la informacion disponible.
- La cuantizacion dinamica a int8 puede degradar ligeramente la precision respecto al modelo original en dominios ruidosos o con acentos marcados; no se han publicado metricas que cuantifiquen esa perdida.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas sin evaluacion previa.
- La decodificacion greedy por defecto puede ser menos precisa que `modified_beam_search`; para produccion conviene evaluar ambas configuraciones.
- El modelo esta pensado para audio de 16 kHz con caracteristicas de 128 dimensiones; audio con otra frecuencia o formato requerira remuestreo previo.
- Riesgo de alucinacion en transcripciones con audio de baja calidad, solapamiento de hablantes o ruido de fondo; no se documentan mecanismos de mitigacion.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base original por si hubiera restricciones adicionales no reflejadas en esta conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SumanthBolle/SraVaani-1.5-sherpa-onnx-int8
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
