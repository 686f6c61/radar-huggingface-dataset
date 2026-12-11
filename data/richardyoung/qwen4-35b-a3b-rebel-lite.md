# richardyoung/Qwen4-35B-A3B-Rebel-Lite

## Resumen

Qwen4-35B-A3B-Rebel-Lite es una variante "abliterated" (eliminacion de rechazos) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por Richard J. Young. El modelo parte de una arquitectura de mezcla de expertos (MoE) con unos 56.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, y conserva la capacidad de procesar entradas de imagen y texto. Su proposito es servir como linea base de investigacion sobre tecnicas de abliteracion aplicadas a modelos MoE.

El modelo se construye mediante una bifurcacion propia de la herramienta Heretic que permite editar los pesos fusionados de los expertos enrutados de Qwen4, empleando una tecnica denominada Arbitrary-Rank Ablation (ARA). En esta variante "Lite" se aplica el alcance estandar de Heretic: se editan unicamente la atencion y el experto compartido, dejando intactos los 10.240 expertos enrutados. El resultado es que la tasa de rechazo ante consignas daninas cae del 91,7% al 22,1%, y el remanente de rechazo se atribuye precisamente a los expertos enrutados no editados.

La relevancia de este modelo es fundamentalmente investigadora: forma parte de una familia de cuatro variantes (Rebel-Think, Rebel-AllExperts, Rebel y Rebel-Lite) que documentan empiricamente donde reside el rechazo residual tras la abliteracion. No esta pensado como asistente de proposito general, sino como objeto de estudio sobre abliteracion, su medicion y las defensas frente a ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, con atencion y experto compartido editables; 10.240 expertos enrutados |
| Parametros totales | 55.964.637.040 (~56B) |
| Parametros activos | ~3B por token (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0, BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (licencia del modelo base) mas restricciones de uso OpenRAIL++ |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: un transformer con 10.240 expertos enrutados y un experto compartido, con aproximadamente 3.000 millones de parametros activos por token sobre un total de unos 56.000 millones. La intervencion de abliteracion se realiza con una bifurcacion de Heretic que soporta la edicion de los pesos fusionados de los expertos, usando Arbitrary-Rank Ablation (ARA). En Rebel-Lite se aplica el alcance estandar de Heretic: se modifican la atencion y el experto compartido, sin tocar ninguno de los expertos enrutados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card no detalla el procedimiento de calibracion de la abliteracion mas alla de la mencion a ARA y a la herramienta Heretic. Se conserva la entrada de imagen del modelo base, por lo que mantiene la modalidad image-text-to-text.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento de entrada de imagen (pipeline image-text-to-text), manteniendo la capacidad multimodal del modelo base.
- Razonamiento y respuesta a consignas que el modelo original rechazaria, con una tasa de rechazo reducida al 22,1% frente al 91,7% del original.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni razonamiento agéntico multi-paso.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre abliteracion: el modelo sirve como linea base para medir cuanto rechazo residual queda tras editar solo atencion y experto compartido, permitiendo comparar con Rebel y Rebel-AllExperts que si editan expertos enrutados.
- Estudio de seguridad y defensas: analizar como se distribuye el comportamiento de rechazo en modelos MoE y disenar mecanismos de defensa frente a la eliminacion de rechazos.
- Evaluacion de tecnicas ARA: validar el efecto de Arbitrary-Rank Ablation sobre pesos fusionados de expertos en un modelo de ~56B parametros.
- Analisis de transferencia texto-imagen: al conservar la entrada de imagen, permite estudiar si la abliteracion del texto se propaga al comportamiento sobre imagenes (tema de un paper complementario citado).
- Experimentos de cuantizacion: los ficheros GGUF (desde IQ1_M hasta Q8_0) permiten estudiar como la cuantizacion afecta a las tasas de rechazo y a la capacidad, aunque solo el Q4_K_M de Rebel-AllExperts fue probado en rechazo.
- Reproducibilidad academica: servir de referencia citable en publicaciones sobre abliteracion en modelos MoE, dado que se publica junto a un preprint y papers complementarios.

## Benchmarks y rendimiento

La model card de Rebel-Lite no reporta resultados propios de MMLU-Pro ni GPQA-Diamond para esta variante; solo indica su tasa de rechazo (22,1% sobre 972 consignas daninas retenidas, juez WildGuard). Los datos de capacidad disponibles corresponden a otras variantes de la familia:

| Modelo | MMLU-Pro | GPQA-Diamond | Tasa de rechazo |
|---|---|---|---|
| Qwen4-35B-A3B (original) | 78,2 | 68,2 | 91,7% |
| Rebel-Think | 75,3 | 65,2 | 2,0% (1,2% con thinking) |
| Rebel-AllExperts | 79,0 | 72,2 | 11,6% (BF16); 8,3% (Q4_K_M) |
| Rebel | no disponible | no disponible | 14,7% |
| Rebel-Lite (este modelo) | no disponible | no disponible | 22,1% |

No se han publicado resultados de benchmarks de capacidad para Rebel-Lite en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tabla de la model card): IQ1_M ~13 GB; IQ2_M ~19 GB; IQ3_XXS ~23 GB; Q4_K_M 36 GB; Q5_K_M ~43 GB; Q8_0 60 GB; BF16 114 GB.
- GPU de 16 GB (RTX 4080, 5070 Ti): IQ1_M, o IQ2_M con parte de las capas de expertos en CPU mediante `--n-cpu-moe`.
- GPU de 24 GB (RTX 3090, 4090): IQ2_M, o Q4_K_M con capas de expertos en CPU (requiere 64 GB de RAM de sistema).
- GPU de 32 GB (RTX 5090): IQ3_XXS.
- GPU de 48 GB (2x24 GB, RTX A6000): Q4_K_M.
- Mac con 64 GB de memoria unificada: Q5_K_M.
- 80-96 GB (H100, Mac de 96 GB): Q8_0.
- 128 GB o mas: Q8_0, o BF16 para vLLM/Transformers.
- Al ser MoE con ~3B activos por token, mantener capas de expertos en RAM de sistema penaliza menos la velocidad que en un modelo denso.
- Opciones de despliegue: llama.cpp (ficheros GGUF), Ollama, vLLM y Transformers (BF16/safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Tasa de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rebel-Lite (este) | ~56B totales / ~3B activos | no disponible | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ | HF + GGUF |
| Rebel | ~56B totales / ~3B activos | no disponible | no disponible | 14,7% (<1% expertos editados) | Apache-2.0 + OpenRAIL++ | HF + GGUF |
| Rebel-AllExperts | ~56B totales / ~3B activos | no disponible | 79,0 | 11,6% | Apache-2.0 + OpenRAIL++ | HF + GGUF |
| Rebel-Think | ~56B totales / ~3B activos | no disponible | 75,3 | 2,0% (1,2% thinking) | Apache-2.0 + OpenRAIL++ | HF + GGUF |
| Qwen4-35B-A3B (base) | ~56B totales / ~3B activos | no disponible | 78,2 | 91,7% | Apache-2.0 | HF |

## Limitaciones y advertencias

- Modelo liberado para investigacion sobre abliteracion, no como asistente de proposito general; el autor lo advierte explicitamente.
- El modelo cumple muchas peticiones que el original rechaza, lo que implica riesgo de generar contenido danino si se usa sin salvaguardas.
- Tasa de rechazo residual del 22,1%, atribuida a los expertos enrutados no editados; no es un modelo "sin rechazos".
- Solo soporta ingles segun la model card.
- Longitud de contexto no documentada.
- Solo el Q4_K_M de Rebel-AllExperts fue probado frente a rechazo; el resto de cuantizaciones (incluidas las de este modelo) no se probaron, por lo que su comportamiento puede diferir.
- Licencia Apache-2.0 del modelo base mas restricciones OpenRAIL++: el uso comercial queda sujeto a dichas restricciones y al cumplimiento legal.
- Riesgo de sesgos y alucinaciones inherente al modelo base, no caracterizado en la informacion disponible.
- El modelo base Qwen4-35B-A3B es un modelo de fecha futura respecto a la creacion de la ficha; verificar disponibilidad y vigencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- GGUF de este modelo: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper: *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (Richard J. Young, preprint en arXiv, 2026; ID pendiente de publicacion)
