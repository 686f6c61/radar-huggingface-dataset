# soulman-inc/capdemon-w2v-pt-onnx

## Resumen

`soulman-inc/capdemon-w2v-pt-onnx` es una conversion a ONNX de `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese`, un modelo de reconocimiento automatico del habla (ASR, automatic speech recognition) basado en la arquitectura wav2vec2 con cabecera CTC. El modelo original fue ajustado por Jonatas Grosman a partir de `facebook/wav2vec2-large-xlsr-53` sobre el corpus Mozilla Common Voice 6.0 en portugues, y el paquete publicado por `soulman-inc` lo empaqueta para ejecucion en tiempo de inferencia con ONNX Runtime.

El artefacto lo utiliza CapDemon, el producto de SOULMAN, inc., para alineamiento forzado (CTC forced alignment) de voz en portugues, es decir, para derivar marcas temporales a nivel de palabra o fonema a partir de una transcripcion conocida y de un audio. El repositorio tiene 0,6 GB e incluye el grafo `w2v_pt.onnx` con longitud de entrada dinamica, la salida `logits` y el vocabulario `vocab_pt.json` (tokenizer sin cambios respecto al original). Los pesos se almacenan en float16 para reducir a la mitad el espacio de descarga y se convierten a float32 durante la ejecucion.

Su relevancia radica en que permite desplegar un modelo de ASR de 317 millones de parametros en entornos donde no se quiere depender de PyTorch ni de farmacos especializados de Hugging Face: ONNX Runtime cubre CPU, GPU y otros backends con un activo pequeno y portatil. La licencia Apache 2.0 se mantiene identica a la del modelo original, con lo que es apto para uso comercial en condiciones estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder con feature encoder convolucional) + cabecera CTC |
| Parametros totales | aproximadamente 315 M (heredados de wav2vec2-large-xlsr-53; cifra no declarada en la model card) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible; entrada de audio de longitud dinamica, modelos wav2vec2-large procesan ventanas de hasta 2^14 muestras (16 s aprox.) por forward |
| Tipos de cuantizacion | pesos almacenados en float16; inferencia en float32; no se documentan configuraciones INT8 ni GGUF |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`w2v_pt.onnx`), con vocabulario en JSON (`vocab_pt.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-large de Facebook AI: un extractor de caracteristicas convolucional de 7 capas que reduce el audio de 16 kHz a una secuencia de representaciones latentes con un factor de salto de 320 muestras, seguido de un encoder transformer con 24 capas, dimension de modelo 1024 y 16 cabezas de atencion (configuracion XLSR-53). Sobre el encoder se aplica una cabecera lineal de proyeccion a vocabulario con funcion de perdida CTC para el decodificado.

El preentrenamiento de base (`facebook/wav2vec2-large-xlsr-53`) se realizo con aprendizaje autosupervisado sobre unos 53 idiomas, y un ajuste fino posterior sobre Common Voice 6.0 en portugues, realizado por Jonatas Grosman, produjo el checkpoint de partida. Los datos de este ajuste fino consisten en audios y transcripciones del corpus Mozilla Common Voice 6.0, que se distribuye con licencia CC0; no se documento en la model card el numero exacto de tokens, horas de audio o si se aplico alguna fase de recompensas (RLHF/DPO) —en todo caso, en este tipo de ASR no se emplea habitualmente.

La contribucion de este repositorio no es el entrenamiento sino la conversion: se congelan los pesos, se exporta el grafo a ONNX con entrada `input_values` (float32, 16 kHz mono, normalizado a media cero y varianza unitaria) y salida `logits`, con longitud de entrada dinamica. Los pesos se guardan en float16 para reducir el tamano del artefacto y se convierten a float32 en tiempo de ejecucion. No se ha reentrenado ni modificado el modelo original.

## Capacidades

- Reconocimiento automatico del habla en portugues con transcripciones a nivel de caracter mediante decodificacion CTC.
- Alineamiento forzado (CTA forced alignment) entre una transcripcion conocida y un audio, que es el uso previsto por el autor del paquete en CapDemon.
- Manejo de audios de duracion variable en un unico grafo gracias a las dimensiones dinamicas del modelo exportado.
- Entrada de audio a 16 kHz, mono, normalizada a media cero y varianza unitaria.
- Ejecucion sin dependencias de PyTorch: la salida `logits` se puede consumir desde cualquier runtime compatible con ONNX (ONNX Runtime, tract, TVM, etc.).
- No soporta vision, tool calling, function calling, razonamiento multi-paso ni modos de pensamiento; es exclusivamente un modelo de ASR.
- Multilingue limitado al portugues: el backbone XLSR-53 es multilingue en origen, pero el ajuste fino se hizo solo en portugues y no se ha validado el comportamiento en otras lenguas.

## Casos de uso

- Alineamiento de subtitulos en produccion (CapDemon): dada una transcripcion y un audio en portugues, se extraen los logits CTC y se aplica programacion dinamica para obtener marcas temporales por palabra, lo que permite generar subtitulos SRT/VTT sincronizados sin montar un pipeline PyTorch completo.
- Transcripcion de llamadas y atencion al cliente en portugues: el modelo transforma el audio a texto para analitica de contact center; el formato ONNX se integra en servicios de inferencia de baja dependencia y se puede cuantizar adicionalmente si el despliegue lo requiere.
- Subtitulado en tiempo casi real para medios en portugues: con inferencia por ventanas de audio de hasta unos 16 s por forward, se puede procesar grabaciones o streams con un pipeline en streaming y postprocesado de logits.
- Generacion de dataset etiquetado temporalmente para entrenar modelos de reconocimiento de voz o de text-to-speech: el alineamiento forzado de este modelo permite derivar etiquetas de duracion por fonema o palabra a partir de corpus existentes.
- Procesamiento por lotes en servidores sin GPU: el grafo ONNX puede ejecutarse en CPU con ONNX Runtime, lo que facilita reprocesar grandes archivos de audio historicos en portugues a un coste de infraestructura minimo.
- Integracion embebida o en edge: el grafo de 0,6 GB en float16 permite incrustar el ASR en aplicaciones de escritorio o servidores ligeros mediante ONNX Runtime, sin necesidad de instalar torch ni transformers.
- Evaluacion comparativa de calidad de transcripciones: su salida `logits` permite calcular puntuaciones de confianza o perplejidad por segmento para auditoria de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas WER ni comparaciones cuantitativas; el autor solo describe el uso de alineamiento forzado en su producto CapDemon.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint float16 de aproximadamente 315 M de parametros pesa ~0,6 GB; en ejecucion en float32 el consumo de pesos sube a ~1,2–1,3 GB, mas el estado de atencion para audio. Con ventanas de 16 s, el pico total se estima en 2–4 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050/4060 en adelante) puede ejecutar el modelo; en servidor, A100, H100, L4 o T4 son opciones sobradas para procesar lotes.
- Cabe en GPU consumer (por ejemplo, RTX 3060, RTX 4070, GTX 1660 Ti) y en CPU, con la salvedad de que la latencia en CPU sera significativamente mayor que en GPU.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), Triton Inference Server con backend ONNX, tract o TVM. No se documentan flujos de despliegue con vLLM, llama.cpp ni Ollama, ya que el modelo no es un LLM ni esta en formato GGUF.
- Latencia y throughput estimados: no disponible; el repositorio no publica mediciones. Como referencia estructural, wav2vec2-large en una GPU consumer suele procesar audio en tiempo real con holgura, pero esta cifra no esta confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `soulman-inc/capdemon-w2v-pt-onnx` | ~315 M (float16) | audio 16 kHz, longitud dinamica (ventana wav2vec2 de 2^14 muestras) | sin benchmarks publicados | Apache 2.0 | ONNX en Hugging Face |
| `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese` | ~315 M | audio 16 kHz, longitud dinamica | sin benchmarks declarados en la model card | Apache 2.0 | safetensors / PyTorch en Hugging Face |
| `facebook/wav2vec2-large-xlsr-53` | ~317 M | audio 16 kHz, longitud dinamica | WER multilingue reportado en el paper de XLSR | Apache 2.0 | PyTorch en Hugging Face |
| Whisper large-v3 (OpenAI) | ~1 550 M | audio 30 s, 99 idiomas | WER publicado por OpenAI | MIT | safetensors / PyTorch, community GGUF |

La ventaja de este paquete frente al original de Jonatas Grosman es unicamente de formato y tamano (ONNX + float16), sin cambios en calidad; frente a modelos tipo Whisper, su tamano es mucho menor y permite alineamiento CTC nativo, aunque su cobertura idiomatica es solo portugues y no se publican metricas comparables.

## Limitaciones y advertencias

- Es una conversion, no un reentrenamiento: cualquier sesgo, error o limitacion del checkpoint original `jonatasgrosman/wav2vec2-large-xlsr-53-portuguese` se hereda intacto.
- Riesgo de alucinacion en transcripciones: los modelos CTC pueden producir secuencias plausibles en fragmentos de audio con ruido, musica o silencios prolongados; conviene aplicar umbrales de confianza y reglas de postprocesado.
- Cobertura limitada al portugues: el ajuste fino es solo para portugues y no se ha validado en otras variantes linguisticas; en audio con acentos muy marcados o cambios de idioma el WER puede degradarse.
- La normalizacion de entrada es estricta: audio a 16 kHz mono, media cero y varianza unitaria. Un preprocesado incorrecto degrada mucho la salida.
- Ventanas de audio limitadas: el modelo wav2vec2-large no procesa audios arbitrariamente largos en un solo forward; hay que trocearlos y reconstruir la alineacion, con cuidado en las fronteras.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no incluye tests, script de inferencia ni metricas de evaluacion, por lo que la verificacion de la conversion recae en quien lo adopte.
- No se documenta la maquina o condiciones nuevas de cuantizacion adicional (INT8) y no se han publicado pruebas de latencia.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia; conservar los avisos del modelo original y de Common Voice (CC0) al redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/soulman-inc/capdemon-w2v-pt-onnx
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-portuguese
- Modelo de preentrenamiento: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Dataset: https://commonvoice.mozilla.org/
- Paper wav2vec 2.0: https://arxiv.org/abs/2006.11477
- Paper XLSR-53: https://arxiv.org/abs/2006.13979
- Repositorio de referencia de Jonatas Grosman (fine-tuning ASR): https://github.com/jonatasgrosman/fine-tune-wav2vec2-
