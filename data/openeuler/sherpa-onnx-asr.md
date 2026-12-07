# openEuler/sherpa-onnx-asr

## Resumen

X-ASR es un modelo de reconocimiento automatico del habla (ASR) en streaming basado en una arquitectura zipformer transducer, disenado especificamente para habla con cambio de codigo chino-ingles (code-switching). El modelo procesa audio en bloques de 480 ms, lo que lo hace adecuado para aplicaciones de baja latencia como asistentes de voz y robots. Este repositorio concreto, publicado por openEuler, no contiene los pesos originales en formato tar.bz2, sino un bundle empaquetado en esquema v3 para el framework IB-Robot, con artefactos optimizados para tres backends de ejecucion.

El bundle incluye dos runtimes seleccionables: una version para Ascend 310P (encoder compilado a formato OM para la NPU) y versiones para CPU y CUDA mediante ONNX Runtime con cuantizacion int8. La innovacion principal del empaquetado es el despliegue compuesto en Ascend: solo el encoder se ejecuta en la NPU, mientras que decoder y joiner (unos 13 MB en total) permanecen en la CPU del host, manteniendo el estado cacheado del encoder residente en el dispositivo para minimizar transferencias.

El modelo resuelve el problema de STT dentro de la cadena de voz del robot IB-Robot: la palabra de activacion abre sesion, el VAD de Silero delimita el enunciado y este bundle transcribe el audio a UTF-8. Con un CER de 6,8-6,9% en condiciones limpias y un RTF de 0,098 en la NPU Ascend, es relevante para despliegues edge en hardware aarch64 con aceleracion NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (streaming, chunk de 480 ms) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio en streaming; estado cacheado de 116 tensores) |
| Tipos de cuantizacion | int8 (encoder ONNX); fp16 (encoder OM para Ascend 310P) |
| Idiomas soportados | chino e ingles (con cambio de codigo zh-en) |
| Licencia | Apache-2.0 (empaquetado y pesos upstream) |
| Formato de pesos | ONNX (encoder int8, decoder, joiner) y OM (encoder para Ascend 310P) |

## Arquitectura y entrenamiento

El modelo es un zipformer transducer en modo streaming, una variante de arquitectura transformer eficiente disenada para ASR. Procesa caracteristicas fbank de 80 dimensiones en ventanas de `[1, 61, 80]` y produce salidas de `[1, 12, 512]` por paso, manteniendo 116 tensores de estado cacheado entre bloques de 480 ms. Esta compuesto por encoder, decoder (predictor) y joiner, siguiendo el paradigma transducer con busqueda greedy.

El entrenamiento se realizo sobre habla con cambio de codigo chino-ingles, segun indica la model card, aunque no se detalla el numero de tokens ni la composicion exacta del dataset. No se menciona el uso de RLHF o DPO, algo esperable en un modelo ASR. La innovacion tecnica destacable de este repositorio no esta en el modelo en si, sino en el empaquetado: la compilacion del encoder a formato OM con ATC (precision_mode_v2=fp16) para Ascend 310P, el mantenimiento del estado cacheado en la NPU entre pasos y la reproduccion en host del contrato fbank y la busqueda greedy de sherpa-onnx. El OM se compilo desde el encoder original, no se obtuvo de upstream.

## Capacidades

- Reconocimiento automatico del habla en streaming con latencia de bloque de 480 ms.
- Transcripcion de habla con cambio de codigo chino-ingles (code-switching zh-en).
- Entrada de audio mono a 16 kHz en float32; salida de transcripcion UTF-8.
- Gestion de sesiones de voz: integracion con palabra de activacion y VAD de Silero para delimitar enunciados.
- Ejecucion en tres backends: Ascend 310P (NPU), CPU (ONNX Runtime) y CUDA (ONNX Runtime).
- Capacidad de mantener estado conversacional a nivel de stream mediante el estado cacheado del encoder.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Entrada de voz en robots: el bundle es la etapa STT del framework IB-Robot; la palabra de activacion abre sesion, el VAD delimita el enunciado y el modelo transcribe comandos de robot y habla cotidiana, con CER del 6,8-6,9% en limpio.
- Asistentes de voz en edge con Ascend 310P: el despliegue compuesto descarga el encoder en la NPU y libera la CPU aarch64 de 16 nucleos para navegacion y percepcion, con RTF de 0,098.
- Transcripcion en tiempo real de conversaciones bilingues zh-en: el modelo maneja code-switching de forma nativa, adecuado para entornos donde los hablantes alternan chino e ingles.
- Sistemas de dictado o subtitulado de baja latencia: los bloques de 480 ms permiten transcripcion casi en tiempo real en CPU con ONNX Runtime int8 (RTF 0,408).
- Despliegue en hardware sin GPU dedicada: la version torch_cpu con encoder int8 ONNX funciona como referencia o fallback en cualquier host con CPU, sin requerir acelerador.
- Procesamiento por lotes de audio en servidores con CUDA: la variante torch_cuda reutiliza los mismos artefactos ONNX con el execution provider CUDA para mayor throughput.
- Robótica de servicio con reconocimiento de comandos ruidoso: el modelo mantiene CER del 8,24-8,4% en condiciones de ruido de 10 dB, util en entornos industriales o domesticos con ruido de fondo.

## Benchmarks y rendimiento

Evaluacion sobre 43 frases (comandos de robot, habla cotidiana y mixto zh-en) por 8 voces (incluyendo acentos dialectales y habla rapida), en condiciones limpias y con ruido de 10 dB, totalizando 684 enunciados, con `recognize_file` a nivel de modulo:

| Despliegue | CER limpio | CER con ruido | RTF |
|---|---|---|---|
| `ascend_310p` (encoder OM en NPU) | 6,92% | 8,24% | 0,098 |
| `torch_cpu` (int8 ONNX en host) | 6,8% | 8,4% | 0,408 |

La precision entre NPU y CPU es equivalente (dentro de ±0,2 pp), mientras que el RTF cae de 0,41 a 0,10 con la NPU.

## Requisitos de hardware

- Ascend 310P: el encoder OM requiere una NPU Ascend310P1 con runtime CANN 8.3.RC1; decoder y joiner (~13 MB) se ejecutan en la CPU del host.
- CPU: la version int8 ONNX funciona en cualquier CPU; en el benchmark se uso un aarch64 de 16 nucleos con RTF 0,408.
- CUDA: la variante torch_cuda usa los mismos artefactos ONNX con el execution provider CUDA de ONNX Runtime; no se especifican GPU concretas.
- VRAM estimada: no disponible (el modelo es pequeno; el encoder int8 y los ~13 MB de decoder/joiner sugieren un consumo bajo, pero no se publica cifra).
- Cabe en GPU consumer: probablemente si, dado el tamano reducido, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: sherpa-onnx (pipeline nativo con roles tokens, encoder, decoder, joiner), ONNX Runtime (CPU y CUDA) y runtime ACL de IB-Robot para Ascend.
- Latencia: bloques de 480 ms; se requiere al menos 1,5 s de padding de cola antes de finalizar un stream para no perder silabas finales.
- Throughput: RTF 0,098 en Ascend 310P y 0,408 en CPU aarch64 de 16 nucleos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo upstream pertenece a la familia de modelos streaming zipformer transducer distribuidos por k2-fsa/sherpa-onnx, que incluyen variantes zh-en con cuantizacion int8; sin embargo, no se aportan cifras comparativas de CER o RTF frente a esas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-ASR 480 ms (este bundle) | no disponible | streaming 480 ms | CER 6,8-6,9% limpio; RTF 0,098-0,408 | Apache-2.0 | Hugging Face (openEuler) |
| Alternativas sherpa-onnx zipformer zh-en | no disponible | no disponible | no disponible | Apache-2.0 | GitHub k2-fsa/sherpa-onnx |
| Otros ASR zh-en comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta chino e ingles; no se documentan otros idiomas.
- Requiere al menos 1,5 s de padding de cola antes de finalizar un stream; de lo contrario se pierden silabas finales de frase.
- El modelo emite espacios separadores entre caracteres Han que el nodo de IB-Robot elimina; otros consumidores deben replicar ese postprocesado.
- El despliegue en Ascend 310P es compuesto: solo el encoder corre en la NPU; no existe backend Ascend nativo para transductores streaming en sherpa-onnx.
- El OM de Ascend se compilo con `--precision_mode_v2=fp16`; el modo `origin` falla en 310P porque Conv2D rechaza entrada FP32.
- El despliegue fija `soc: Ascend310P1` y `runtime_abi: cann-8.3.RC1`, lo que limita la portabilidad a otras versiones de CANN o modelos de NPU.
- No se detallan sesgos conocidos ni tasas de alucinacion; al ser un modelo ASR, los errores se manifiestan como sustituciones, inserciones o borrados en la transcripcion, con mayor incidencia en ruido (CER 8,24-8,4% a 10 dB).
- La licencia Apache-2.0 permite uso comercial tanto del empaquetado como de los pesos upstream, pero conviene verificar los terminos del repositorio upstream X-ASR y de la release de sherpa-onnx.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/openEuler/sherpa-onnx-asr
- Repositorio upstream X-ASR: https://github.com/Gilgamesh-J/X-ASR
- Framework IB-Robot: https://atomgit.com/openeuler/IB_Robot
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
