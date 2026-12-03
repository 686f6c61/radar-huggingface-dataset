# SonoJot/sonojot-micro-en-v2

## Resumen

SonoJot Formatted Micro EN v2 es un paquete de reconocimiento automatico del habla (ASR) en ingles, ultraligero, disenado para despliegue en el borde (edge). Lo desarrolla SonoJot y se construye sobre el backbone FastConformer-TDT de NVIDIA (`nvidia/parakeet-tdt_ctc-110m`), concretamente sobre una variante "Micro" denominada `b128_pe1250` de 68,48 MB, a la que se anade un formateador de texto basado en Byte-CNN (`FHv2-T`) de 2,90 MB. El resultado es un bundle ONNX de 71,37 MB que transcribe audio en ingles y aplica puntuacion, mayusculas e inverse text normalization (ITN) en el mismo pipeline.

El modelo resuelve el problema de obtener transcripcion con formato legible (puntuacion y normalizacion de numeros) en dispositivos con recursos muy limitados, sin depender de un modelo de lenguaje externo. Emplea pesos cuantizados a INT8 de 4 bits para el backbone y un formateador dinamico INT8, lo que permite velocidades superiores a 90x en tiempo real sobre CPU de 4 hilos.

Es relevante por su tamano reducido (menos de 75 MB) combinado con metricas de error declaradas competitivas para su categoria (WER de 2,41 % en LS-Clean y 7,89 % en Fast-5 Macro), lo que lo situa como opcion para dictado y transcripcion de reuniones en entornos sin GPU. La informacion disponible procede exclusivamente de la model card del autor; no se han publicado detalles sobre el proceso de entrenamiento ni resultados de benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (backbone ASR) + Byte-CNN (formateador de texto) |
| Parametros totales | no disponible (backbone derivado de un modelo de 110M; el bundle pesa 71,37 MB en INT8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio no especificada) |
| Tipos de cuantizacion | INT8 (backbone, 4-bit declarado en tags), INT8 dinamico (formateador) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 (backbone) / Apache-2.0 (formateador FHv2-T) |
| Formato de pesos | ONNX (`encoder.b128_pe1250.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`, `fhv2_text_dyn_int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

El backbone es una variante FastConformer con decodificacion TDT (Token-and-Duration Transducer), derivada de `nvidia/parakeet-tdt_ctc-110m`. La configuracion `b128_pe1250` corresponde a un modelo "Micro" de 68,48 MB en INT8. La decodificacion TDT predice conjuntamente tokens y duraciones, lo que reduce el numero de pasos del decodificador frente a un transducer clasico y mejora la eficiencia en CPU. El paquete incluye encoder, decoder y joiner como grafos ONNX separados.

Sobre la salida del ASR se aplica `FHv2-T`, un formateador Byte-CNN de vocabulario abierto y 2,90 MB, cuantizado a INT8 dinamico, que anade puntuacion, mayusculas e ITN. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. La innovacion principal es la separacion en dos etapas (transcripcion + formateo ligero) que evita un modelo de lenguaje corrector y mantiene el coste de latencia del formateador por debajo de 2,4 ms para 120 palabras.

## Capacidades

- Transcripcion de audio en ingles a texto (ASR) con salida en streaming por bloques.
- Formateo integrado: puntuacion, mayusculas e inverse text normalization (numeros, fechas, unidades) mediante `FHv2-T`.
- Ejecucion en CPU con aceleracion de 4 hilos (127,9x en audio de 10 s, 91,2x en audio de 60 s).
- Inferencia en el borde mediante ONNX Runtime, sin dependencia de GPU.
- Control de estilo de formateo mediante `style_id` (solo `style_id = 0`, modo READ, permitido).
- Umbrales de residuales conservadores configurables para puntuacion, ITN y mayusculas.
- No soporta tool calling, function calling, agentes ni vision; es un modelo exclusivamente ASR.
- Multilingue: no; unicamente ingles.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo transcribe voz a texto con puntuacion y numeros normalizados en tiempo real sobre CPU, adecuado para editores de texto o notas que necesitan baja latencia y no pueden asumir el coste de un LLM corrector.
- Transcripcion de reuniones en local: con drift agregado de 0,000 pp en dictado y -0,012 pp en reuniones, el bundle mantiene la calidad del backbone al anadir formato, lo que permite generar actas legibles en portatiles sin GPU.
- Subtitulado en dispositivos empotrados: el payload de 71,37 MB cabe en memoria flash reducida y el throughput superior a 90x permite procesar audio en tiempo real en Raspberry Pi o similares.
- Asistentes de voz offline: la transcripcion con ITN (fechas, cantidades) alimenta directamente comandos o busquedas sin postprocesado adicional.
- Cumplimiento y privacidad: al ejecutarse integramente en el dispositivo, el audio no sale del equipo, lo que encaja en entornos sanitarios o legales con requisitos de confidencialidad.
- Preprocesado en pipelines de analitica de audio: la salida formateada y con mayusculas facilita el indexado y la busqueda posterior en grandes volumenes de grabaciones en ingles.
- Pruebas de accesibilidad: generacion de transcripciones en tiempo real para personas con dificultades auditivas en aplicaciones de bajo consumo.

## Benchmarks y rendimiento

Datos declarados en la model card del autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---:|
| ASR Fast-5 Macro WER | 7,890 % |
| ASR LS-Clean WER | 2,410 % |
| Velocidad CPU 4T (audio 10 s / 60 s) | 127,9x / 91,2x |
| FormatBench FE PC-WER | 19,252 % |
| FormatBench True3 PC-WER | 16,554 % |
| ITN Real FE Accuracy | 56,2 % |
| Drift WER dictado / reunion | 0,000 pp / -0,012 pp |
| Borrados erroneos agregados (por 1000 palabras) | 0,000 |
| Latencia `FHv2-T` CPU 4T (20 / 60 / 120 palabras) | 0,614 / 1,270 / 2,339 ms |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. En memoria RAM, el bundle ocupa aproximadamente 71,37 MB en disco y una cantidad similar en memoria al cargar los grafos ONNX.
- GPU recomendadas: no requeridas; puede ejecutarse en cualquier CPU x86 o ARM con soporte ONNX Runtime.
- Cabe en GPU consumer: si, aunque no es su objetivo; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero el diseno prioriza CPU.
- Despliegue: ONNX Runtime (CPU, 4 hilos recomendados); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo ASR ONNX.
- Latencia y throughput: 127,9x en tiempo real para clips de 10 s y 91,2x para 60 s en CPU de 4 hilos; el formateador anade entre 0,6 y 2,3 ms por utterance.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Micro EN v2 | 71,37 MB (INT8) | no disponible | 2,41 % LS-Clean / 7,89 % Fast-5 Macro | CC-BY-4.0 + Apache-2.0 | ONNX, HF |
| nvidia/parakeet-tdt_ctc-110m (base) | 110M | no disponible | no disponible en esta ficha | CC-BY-4.0 | HF |
| Whisper tiny / base (referencia) | ~39M / ~74M | 30 s de audio | no disponible en esta ficha | MIT | multiples formatos |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; solo se conoce el modelo base del que deriva.

## Limitaciones y advertencias

- Solo soporta ingles; no es multilingue.
- El WER en dominios diversos (Fast-5 Macro, 7,89 %) es notablemente superior al de LS-Clean (2,41 %), lo que indica degradacion en audio no limpio o con acentos.
- La precision de ITN real es del 56,2 %, por debajo de lo deseable para normalizacion de numeros y fechas en produccion.
- El formateador introduce un PC-WER de 19,252 % (FE) y 16,554 % (True3), lo que implica que el formato puede alterar el texto respecto a la transcripcion cruda.
- Restricciones de inferencia obligatorias: usar `style_id = 0`, no usar `style_id = 2` y sobrescribir siempre `delete_ids = [0] * L`; ignorarlas puede producir borrados de prosa no deseados.
- Licencia dual: el backbone es CC-BY-4.0 (requiere atribucion) y el formateador Apache-2.0; verificar el cumplimiento en uso comercial.
- Riesgo de alusion: no se han publicado evaluaciones independientes; las metricas proceden del autor.
- Sin soporte de tool calling, agentes ni vision; no apto para tareas fuera de ASR.
- No se detalla el proceso de entrenamiento ni los sesgos del modelo; esa informacion no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-micro-en-v2
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
