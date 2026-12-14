# Unluckkie/Inkling-2-Mini-GSQ-RCO-ik_llama.cpp

## Resumen

Inkling-2-Mini-GSQ-RCO-ik_llama.cpp es una familia de cuantizaciones experimentales del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Unluckkie en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una reempaquetación de los pesos del modelo original en formatos de cuantización propios de ik_llama.cpp, una bifurcación de llama.cpp mantenida por ikawrakow. La propuesta técnica consiste en reconstruir el esquema GSQ-RCO de ISTA-DASLab sobre los tipos i-quant de ik_llama.cpp, incorporando cuantización trellis (sufijos `_KT`) y repacking de filas con cuantización ponderada por importancia (`_KS`, `_KL`, `Q8_0_R8`).

El modelo base cuenta con aproximadamente 26.070 millones de parámetros según los metadatos del Hub, lo que lo sitúa en la franja de modelos densos de tamaño medio-grande. El repositorio ocupa 42,4 GB y ofrece cuatro variantes cuantizadas que van de los 9,9 GB a los 11 GB, lo que permite desplegar el modelo en hardware de consumo con suficiente memoria. La licencia declarada es Apache 2.0, heredada del modelo base.

La relevancia de esta publicación es doble: por un lado, demuestra hasta dónde se puede comprimir un modelo de 26B manteniendo una Inferencia funcional; por otro, sirve como banco de pruebas para técnicas de cuantización agresiva (2 y 3 bits) aplicadas con herramientas específicas. El autor advierte explícitamente de que no hay garantías de calidad y de que no se realizaron pruebas previas sobre el modelo base antes de cuantizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_KS, IQ3_KT, mezcla 2-bit XL (Q2_K_XL), IQ2_KL; mapeo interno con trellis (`_KT`), repacking (`_KS`, `_KL`) y `Q8_0_R8` |
| Idiomas soportados | en (ingles) segun la model card; el Hub no declara idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variantes i-quant de ik_llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini en la documentacion proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. El unico dato estructural disponible es el recuento de parametros (26.070.385.152) y la etiqueta `conversational` del Hub, que sugiere un ajuste orientado a dialogo.

La innovacion tecnica de esta publicacion reside en la capa de cuantizacion, no en el entrenamiento. El autor parte del esquema GSQ-RCO de ISTA-DASLab y remapea cada tensor a un tipo i-quant de ik_llama.cpp: BF16 y F32 se conservan, Q8_0 pasa a Q8_0_R8, Q6_K a IQ6_K, Q5_K a IQ5_K, Q4_K a IQ4_K, y los niveles bajos se redistribuyen entre IQ4_KT, IQ4_KS, IQ3_KS, IQ3_KT, IQ2_KL, IQ2_K, IQ2_KT e IQ2_KS. La cuantizacion trellis (`_KT`) aplica un modelado de codebook mas preciso en bits bajos, mientras que el repacking de filas y la ponderacion por importancia (`_KS`, `_KL`, `Q8_0_R8`) buscan un layout de memoria mas compacto y proteger los pesos sensibles. El resultado son cuatro ficheros GGUF de entre 9,9 y 11 GB que solo son compatibles con builds de ikawrakow/ik_llama.cpp.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del Hub y el ajuste del modelo base apuntan a un uso principal en dialogos multi-turno.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible; depende de las capacidades heredadas del modelo base, que no se documentan.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente `en` (ingles); no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia local en hardware de consumo: gracias a las variantes de 2 y 3 bits (9,9-11 GB), el modelo puede ejecutarse en GPUs con 12-16 GB de VRAM o en configuraciones CPU+GPU con ik_llama.cpp.

## Casos de uso

- Despliegue local de un modelo de ~26B en una unica GPU de consumo: con la variante IQ3_S (11 GB) o IQ2_S (9,9 GB) se puede servir el modelo en una RTX 4090 (24 GB) o incluso en una RTX 4080 (16 GB) usando ik_llama.cpp, algo inviable con los pesos en BF16.
- Experimentacion con tecnicas de cuantizacion: el repositorio sirve como banco de pruebas para comparar trellis (`_KT`), repacking (`_KS`, `_KL`) y mezclas 2-bit XL sobre un mismo modelo base, midiendo la degradacion de calidad con prompts propios.
- Prototipado de asistentes conversacionales en ingles: el ajuste conversacional del modelo base y la licencia Apache 2.0 permiten integrar el modelo en demos y productos internos sin restricciones de uso comercial.
- Evaluacion de pipelines de inferencia con ik_llama.cpp: util para equipos que quieran validar el rendimiento de esta bifurcacion frente a llama.cpp estandar en tareas de generacion de texto.
- Investigacion sobre cuantizacion de pesos sensibles: el mapeo `Q8_0_R8` y los tipos `_KS`/`_KL` permiten estudiar como afecta la proteccion de capas criticas a la perplejidad y a la coherencia en modelos de 26B.
- Entornos con memoria muy limitada: la variante IQ2_S (9,9 GB) posibilita ejecutar el modelo en estaciones de trabajo con 12 GB de VRAM o en configuraciones offload parcial a CPU, a costa de una calidad inferior y sin garantias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no realizo pruebas de calidad sobre el modelo base antes de cuantizarlo y que "los benchmarks reales son tus propios prompts".

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10 y 12 GB para las variantes de 2-3 bits (IQ2_S 9,9 GB, Q2_K_XL 10 GB, IQ3_S e IQ3_XXS 11 GB), mas overhead de contexto y cache KV.
- GPU recomendadas: RTX 4090 (24 GB) para las variantes de 3 bits con contexto amplio; RTX 4080 / 4070 Ti Super (16 GB) para las variantes de 2-3 bits con contexto moderado; A100 o H100 no son necesarias para estos tamanos, pero permitirian mayor contexto y throughput.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas de VRAM para las variantes de 2 bits, y con 16 GB o mas para las de 3 bits con margen.
- Opciones de despliegue: exclusivamente ik_llama.cpp (build de ikawrakow/ik_llama.cpp). No es compatible con llama.cpp estandar, Ollama ni LM Studio, segun advierte el autor.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GSQ-RCO-ik (esta ficha) | ~26,07B | no disponible | GGUF i-quant (2-3 bits) | Apache 2.0 | Solo ik_llama.cpp |
| thinkingmachines/Inkling-2-Mini (base) | ~26,07B | no disponible | BF16 y otras | Apache 2.0 | Ecosistema estandar |
| Cuantizaciones GGUF de llama.cpp para modelos ~27B | ~27B | variable | Q4_K_M, Q5_K_M, etc. | segun modelo | llama.cpp, Ollama, LM Studio |

No se dispone de datos de rendimiento para comparar numericamente con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y compatibilidad.

## Limitaciones y advertencias

- Calidad no garantizada: el autor declara explicitamente que no hay garantias de calidad y que no probo el modelo base antes de cuantizarlo; la ficha debe tratarse como un experimento.
- Compatibilidad restringida: los tipos i-quant (`IQ3_KS`, `IQ3_KT`, `IQ2_KL`, `Q8_0_R8`, etc.) no funcionan en llama.cpp estandar, Ollama ni LM Studio; solo con builds de ikawrakow/ik_llama.cpp.
- Cuantizacion agresiva: las variantes de 2 bits (IQ2_S, Q2_K_XL) y 3 bits bajos (IQ3_XXS) pueden producir degradacion notable en coherencia, razonamiento y fidelidad factual.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad para este modelo ni para su base.
- Idioma: solo se declara ingles; el uso en castellano u otros idiomas no esta validado.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide garantizar dialogos largos o tareas de documento extenso.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de idoneidad; conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Unluckkie/Inkling-2-Mini-GSQ-RCO-ik_llama.cpp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- ik_llama.cpp (repositorio de ikawrakow): https://github.com/ikawrakow/ik_llama.cpp
- ISTA-DASLab (origen del esquema GSQ-RCO): https://huggingface.co/ISTA-DASLab
