# palli23/whisper-tiny-samromur2105-100h

## Resumen

whisper-tiny-samromur2105-100h es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino del modelo Whisper Tiny de OpenAI sobre el corpus islandes Samrómur, concretamente sobre un subconjunto de 100 horas de audio, dentro de una serie de checkpoints de escalado denominada samromur-21.05.

El modelo forma parte del trabajo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", presentado para revisión en ICASSP 2027. Su proposito es evaluar hasta que punto un modelo ASR muy pequeno (37,7 millones de parametros) puede competir con modelos multilingues de gran tamano en un idioma de bajos recursos como el islandes, reduciendo costes de inferencia y despliegue.

Con solo 37,7 millones de parametros y un repositorio de 0,2 GB, el modelo esta pensado para escenarios con recursos computacionales limitados, despliegue en dispositivos o investigacion comparativa de estrategias de escalado en ASR. La informacion publica disponible es escasa: la model card no detalla hiperparametros de entrenamiento, resultados de WER ni composicion exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), variante Tiny |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Tiny usa ventanas de audio de 30 s, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandes (is) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper Tiny de OpenAI, un transformer encoder-decoder disenado para transcripcion de audio a texto. El ajuste fino se realizo sobre el corpus Samrómur, un conjunto de datos de habla islandesa, usando un subconjunto de 100 horas de audio segun indica el nombre del modelo.

La model card no especifica el numero total de tokens de audio procesados, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumentacion de datos, regularizacion o ajuste de hiperparametros. Tampoco se documenta el uso de RLHF ni de optimizacion preferencial, algo poco habitual en modelos ASR. El modelo pertenece a un conjunto de checkpoints de escalado (samromur-21.05) cuyo objetivo es comparar el rendimiento de modelos pequenos frente a modelos multilingues grandes en islandes.

## Capacidades

- Transcripcion de voz a texto en islandes.
- Reconocimiento de habla sobre ventanas de audio cortas, propio de la familia Whisper.
- Modelo monoidioma: no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla de la entrada ASR.
- No se documenta traduccion de voz ni diarizacion de hablantes.

## Casos de uso

- Transcripcion de audio en islandes en entornos con recursos limitados: al tener solo 37,7 millones de parametros, puede ejecutarse en CPU o GPUs de gama baja para transcribir grabaciones cortas.
- Investigacion comparativa de ASR de bajos recursos: sirve como checkpoint de referencia para estudiar el efecto del escalado de datos (100 horas) en modelos pequenos frente a modelos multilingues grandes.
- Prototipado rapido de aplicaciones de voz en islandes: permite validar pipelines de ASR antes de invertir en modelos mayores.
- Despliegue en dispositivos edge: su tamano reducido (0,2 GB en safetensors) facilita la integracion en dispositivos con memoria limitada.
- Generacion de subtitulos para contenido audiovisual islandes en flujos de trabajo con requisitos de latencia baja.
- Reproduccion de experimentos academicos: el modelo y su contexto de publicacion permiten replicar evaluaciones sobre Samrómur con licencia cc-by-sa-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para 37,7 millones de parametros; menos aun en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso CPU es suficiente.
- Cabe en cualquier GPU consumer y en la mayoria de CPUs modernas.
- Opciones de despliegue: transformers, whisper.cpp, faster-whisper, ONNX Runtime y llama.cpp no aplica (es ASR, no LLM).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur2105-100h | 37,7 M | no disponible | islandes | cc-by-sa-4.0 | Hugging Face |
| OpenAI Whisper Tiny | 39 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Hugging Face / OpenAI |
| OpenAI Whisper Base | 74 M | ventanas de 30 s | multilingue (99 idiomas) | MIT | Hugging Face / OpenAI |
| Modelos ASR islandeses de mayor tamano | no disponible | no disponible | islandes | no disponible | no disponible |

La comparativa de rendimiento (WER) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta islandes; su uso con otros idiomas producira resultados deficientes.
- Entrenado con 100 horas de audio, un volumen reducido que puede limitar la robustez ante acentos, ruido o dominios no vistos.
- Riesgo de alucinacion en la transcripcion, comun en modelos Whisper, especialmente con audio ruidoso o silencios.
- No se documentan sesgos especificos, pero el corpus Samrómur puede no representar toda la variabilidad dialectal islandesa.
- Licencia cc-by-sa-4.0: permite uso comercial con atribucion y compartir igual, lo que obliga a licenciar obras derivadas bajo la misma licencia.
- La model card no documenta hiperparametros, composicion del dataset ni evaluacion, lo que dificulta la reproducibilidad.
- El modelo esta vinculado a un articulo en revision; su estado puede cambiar.
- No hay garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- [Hugging Face: palli23/whisper-tiny-samromur2105-100h](https://huggingface.co/palli23/whisper-tiny-samromur2105-100h)
- [Glóð](https://glod.ai)
