# penguinfish1688/D2-Omni-mix-v2-step3000

## Resumen

D2-Omni-mix-v2-step3000 es un checkpoint de ajuste fino (fine-tuning) del modelo D2-Omni, un sistema audiovisual orientado a la generacion automatica de habla y a la conversacion multimodal (dialogo a duplex). Lo desarrolla el usuario penguinfish1688 en el contexto de un proyecto academico (repositorio 6.4610-group-project), y se distribuye como un conjunto de tensores exportados que deben combinarse con los activos base del modelo original para poder ejecutarse.

El checkpoint corresponde al paso 3.000 de optimizacion de una ejecucion con el componente Talker congelado, realizada sobre una sola GPU H100 de 80 GB. Se entrenó con fragmentos de audio de 90 segundos, 90 segundos de memoria desconectada (detached memory) y cuatro conversaciones por actualizacion. El modelo parte del bundle base_1030 con pesos D2 de 80 ms.

La relevancia de esta ficha es limitada: se trata de un checkpoint experimental de un proyecto de investigacion, sin licencia declarada, sin benchmarks publicados y con cero descargas. No es un modelo listo para produccion, sino un artefacto intermedio de entrenamiento cuyo interes es documental para quien siga el desarrollo de D2-Omni.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema audiovisual D2-Omni con componente Talker; detalles del backbone no especificados) |
| Parametros totales | no disponible (el export contiene 1.347 tensores FP32; no se indica numero de parametros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenado con fragmentos de audio de 90 s y 90 s de memoria) |
| Tipos de cuantizacion | no disponible (pesos exportados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del bundle base_1030 de D2-Omni, que trabaja con pesos D2 de 80 ms de resolucion temporal. La ejecucion congela el componente Talker: los 464 tensores exportados de Talker conservan sus valores iniciales, de modo que el entrenamiento afecta unicamente a los demas componentes del sistema. El entrenamiento se realizo en una H100 de 80 GB durante 3.000 actualizaciones del optimizador, con fragmentos de 90 segundos, 90 segundos de memoria desconectada y cuatro conversaciones por actualizacion.

Los datos de entrenamiento provienen de dos conjuntos: azduncan/D2-Omni-mix-v2-training-data y penguinfish1688/D2-Omni-step9000-training-data. La model card desglosa el entrenamiento por fuente de desarrollo (instructs2s_dynamic, avqa_shuffled, av_match) con 288 conversaciones de entrenamiento y 12 de desarrollo en total. Las perdidas reportadas son teacher-forced sobre los dos primeros fragmentos de cada conversacion de desarrollo. No se especifica el numero total de tokens, la composicion detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion automatica de habla (tag automatic-speech-generation).
- Procesamiento audiovisual (tag audiovisual), con entradas de audio y video.
- Conversacion multimodal de dialogo a duplex (base dialogue-to-duplex).
- Entrenamiento sobre tareas de instruccion speech-to-speech (instructs2s_dynamic), QA audiovisual (avqa_shuffled) y emparejamiento audiovisual (av_match).
- No se documentan capacidades de tool calling, agentes, modo thinking ni multilingues.

## Casos de uso

- Investigacion en dialogo duplex: el checkpoint sirve para reproducir y continuar la ejecucion del PR #2 del proyecto 6.4610, cargando el bundle con los activos base y los dos ficheros del checkpoint.
- Evaluacion de perdidas teacher-forced: util para comparar la evolucion del entrenamiento frente al bundle base_1030 en las tres fuentes de desarrollo.
- Experimentos de QA audiovisual: el ajuste sobre avqa_shuffled permite estudiar el comportamiento del modelo en preguntas sobre contenido de video y audio.
- Emparejamiento audiovisual: el ajuste sobre av_match sirve para tareas de correspondencia entre modalidades en entornos de laboratorio.
- Reproducibilidad de entrenamiento: el log metrics-rank0.jsonl permite auditar la curva de perdida y las condiciones de la ejecucion (H100, 3.000 pasos, chunks de 90 s).
- Base para futuros fine-tunings: al conservar Talker congelado, el checkpoint puede servir como punto de partida para experimentos que ajusten otros componentes sin tocar el generador de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta perdidas teacher-forced de entrenamiento y desarrollo:

| Fuente de desarrollo | Conversaciones train | Conversaciones dev | Perdida texto (inicio → final) | Perdida codec (inicio → final) |
|---|---:|---:|---|---|
| instructs2s_dynamic | 63 | 4 | 1,77809 → 0,34872 | 0,77983 → 0,78021 |
| avqa_shuffled | 117 | 4 | 1,93467 → 0,00715 | 0,08019 → 0,08015 |
| av_match | 108 | 4 | 1,81356 → 0,00015 | 0,06059 → 0,06059 |
| Todas las fuentes | 288 | 12 | 1,82882 → 0,16406 | 0,30668 → 0,30679 |

La comparacion de 128 clips con entradas correctas, sonido silenciado y video rellenado (padding) esta pendiente segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 1,1 GB y el export contiene 1.347 tensores FP32, pero requiere ademas los activos base (base_model, base_d2, vision_encoder) descargados por separado.
- GPU de entrenamiento: una H100 de 80 GB (segun la model card).
- GPU recomendadas para inferencia: no disponibles; por el uso de vision encoder y audio, se requiere una GPU con memoria suficiente para los activos base mas el checkpoint, aunque no se especifica la cifra.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el runner de evaluacion del repositorio D2-Omni acepta el directorio del bundle mediante el flag --bundle; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (dialogo audiovisual duplex con generacion de habla) con parametros, contexto o licencia verificables.

## Limitaciones y advertencias

- Checkpoint experimental de un proyecto academico, no un modelo final ni validado para produccion.
- Sin licencia declarada: no se puede asumir permiso para uso comercial.
- Sin benchmarks publicados; las perdidas reportadas son teacher-forced y no miden calidad generativa real.
- La comparacion con entradas correctas, sonido silenciado y video con padding esta pendiente, por lo que no se conoce la robustez del modelo.
- El componente Talker esta congelado: el checkpoint no mejora la generacion de habla respecto al bundle base.
- Requiere descargar los activos base de otro repositorio (D2-Omni-base_1030-experimental, revision 4b05d5d23bc53e070c6a1b0c15a5a8a7ceaffc08) para poder cargarse; no es autocontenido.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados, pero propios de un modelo en fase temprana de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/penguinfish1688/D2-Omni-mix-v2-step3000
- Modelo base (dialogue-to-duplex): https://huggingface.co/penguinfish1688/dialogue-to-duplex
- Bundle base de activos: https://huggingface.co/penguinfish1688/D2-Omni-base_1030-experimental
- Dataset de entrenamiento (mix-v2): https://huggingface.co/datasets/azduncan/D2-Omni-mix-v2-training-data
- Dataset de entrenamiento (step9000): https://huggingface.co/datasets/penguinfish1688/D2-Omni-step9000-training-data
- Pull request del proyecto: https://github.com/penguinfish1688/6.4610-group-project/pull/2
- Log de entrenamiento: https://huggingface.co/penguinfish1688/D2-Omni-mix-v2-step3000/blob/main/metrics-rank0.jsonl
