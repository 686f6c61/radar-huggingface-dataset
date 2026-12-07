# trxcc2002/DEAL-RS-Gemma

## Resumen

DEAL-RS-Gemma es el checkpoint final del modelo google/gemma-4-E4B-it tras un proceso de entrenamiento online con Self-Rewarded Exploration (SRE) sobre el flujo de tareas DEAL-RS, un conjunto de 1.800 tareas de investigacion en IA (AI Research) presentadas de forma secuencial durante el despliegue. Lo desarrolla trxcc2002, en el marco del trabajo "Agent Learning from Single-Feedback Deployment Experience" (arXiv:2611.35765), y esta orientado a agentes que aprenden de una unica retroalimentacion externa por tarea.

El modelo parte de la arquitectura Gemma 4 (variante E4B, instruida, multimodal image-text-to-text) y conserva sus 7.518.069.034 parametros totales. La innovacion no esta en la arquitectura base, sino en el procedimiento de aprendizaje: durante el despliegue el agente ejecuta un intento real por tarea, recibe una senal de resultado unica y genera K=7 rollouts adicionales en copias aisladas del estado inicial, puntuados por una rubrica anclada a la retroalimentacion construida con el modelo inicial congelado, sin exponer la senal externa. La actualizacion se hace con GRPO interno.

Es relevante ahora porque aborda el aprendizaje continuo en produccion con retroalimentacion escasa, un escenario comun en agentes desplegados. Segun la model card, el checkpoint mejora la linea base en la particion retenida de DEAL-RS (de 21,30 a 41,22 de media) y en AARRI-Bench fuera de distribucion (de 35,38 a 38,60), con una ganancia online de +10,66. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, variante E4B instruida); detalles internos no disponibles |
| Parametros totales | 7.518.069.034 |
| Parametros activos | no disponible |
| Longitud de contexto | 72K en entrenamiento; 80K en evaluacion retenida |
| Salida maxima | 16K tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos Safetensors completos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (incluye tokenizer, chat template y configs de modelo/procesador; estado del optimizador omitido) |
| Modelo base | google/gemma-4-E4B-it |
| Metodo de entrenamiento | Self-Rewarded Exploration (1 ancla ground-truth + 7 rollouts autoevaluados, GRPO interno) |
| Tamano del repo | 30,1 GB |
| Pipeline declarado | reinforcement-learning |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E4B-it, un transformer multimodal de tipo image-text-to-text. La informacion disponible no detalla la composicion interna de capas, atencion ni el esquema de mezcla de expertos, por lo que esos datos se consideran no disponibles. Los pesos publicados corresponden al checkpoint final tras una unica pasada de despliegue online sobre el flujo DEAL-RS, compuesto por 1.800 tareas de investigacion en IA y 200 tareas retenidas para evaluacion.

El procedimiento SRE funciona asi: el agente ejecuta un intento real por tarea mediante el harness nanobot y recibe una retroalimentacion externa unica F_t = (u_t, c_t). A partir de ahi expande K=7 rollouts adicionales en copias aisladas del snapshot inicial de la tarea, usa el modelo inicial congelado para construir una rubrica anclada a la retroalimentacion y puntuar los candidatos internos sin exponer F_t, y actualiza los parametros con GRPO usando solo senales internas. Esta combinacion de ancla ground-truth mas rollouts autoevaluados busca evitar el colapso de recompensa y permitir aprendizaje continuo con feedback escaso. El estado del optimizador no se incluye en el release; el manifiesto RELEASE-MANIFEST.json registra checksums SHA-256 de los ficheros.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, heredados del modelo base Gemma 4 E4B IT.
- Ejecucion de tareas de agente en entornos con herramientas, orientada a flujos de investigacion en IA.
- Aprendizaje a partir de retroalimentacion externa unica durante el despliegue (single-feedback).
- Razonamiento multi-paso y planificacion de workflows, segun las dimensiones evaluadas (Workflow, Verify, Audit).
- Capacidades de verificacion y auditoria de resultados, medidas en los benchmarks DEAL-RS y AARRI-Bench.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: el pipeline image-text-to-text sugiere entrada de imagen, pero no hay detalle publicado sobre modos especiales.

## Casos de uso

- Agentes de investigacion automatizada: el modelo esta entrenado sobre tareas de AI Research y puede emplearse para explorar hipotesis, consultar fuentes y redactar sintesis tecnicas dentro de un pipeline de agente con herramientas.
- Aprendizaje continuo en produccion: sirve como referencia para implementar bucles de mejora con retroalimentacion escasa, donde cada tarea genera una unica senal de exito o fracaso y el modelo se actualiza con rollouts autoevaluados.
- Auditoria y verificacion de resultados: las dimensiones Audit (41,63) y Verify (55,93) del checkpoint lo hacen adecuado para tareas de comprobacion de consistencia de salidas generadas por otros sistemas.
- Orquestacion de workflows multi-paso: con 80K de contexto en evaluacion puede mantener el estado de tareas largas con multiples subtareas y herramientas intermedias.
- Evaluacion comparativa de metodos de RL: util como checkpoint de referencia para reproducir experimentos de SRE frente a REINFORCE++, CASCADE o EvoSkill sobre el mismo flujo de tareas.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede extraer y razonar sobre contenido visual combinado con texto en tareas de investigacion.
- Despliegue en servidores de inferencia OpenAI-compatibles: la model card incluye instrucciones para servirlo con SGLang y reproducir la evaluacion retenida.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la particion retenida de 200 tareas DEAL-RS (ID), AARRI-Bench (OOD) y 7 benchmarks de capacidad general:

| Metodo | Ganancia online | Comp. | Align. | Verify. | Workflow | Audit | DEAL-RS media (ID) | AARRI-Bench (OOD) | Cap. general |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (Gemma4-E4B-IT) | 0,00 | 16,68 | 27,98 | 33,86 | 14,09 | 18,39 | 21,30 | 35,38 | 52,91 |
| EvoSkill | -1,07 | 26,04 | 29,90 | 34,61 | 19,71 | 24,70 | 26,90 | 30,88 | no disponible |
| CASCADE | +2,49 | 25,52 | 23,93 | 37,30 | 16,38 | 19,59 | 24,93 | 35,25 | no disponible |
| REINFORCE++ | +5,63 | 31,34 | 43,40 | 55,26 | 29,68 | 29,64 | 36,95 | 37,01 | 52,97 |
| DEAL-RS-Gemma (SRE) | +10,66 | 36,91 | 47,89 | 55,93 | 28,65 | 41,63 | 41,22 | 38,60 | 55,16 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 15 GB solo para pesos, mas cache KV y overhead; con contexto de 80K el consumo real puede superar ampliamente esa cifra.
- Cuantizacion: el release no publica versiones GGUF ni cuantizadas, por lo que el despliegue cuantizado requeriria conversion propia.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y evaluacion; en consumer, una RTX 4090 (24 GB) podria alojar los pesos en BF16 sin margen para contexto muy largo, y seria necesaria cuantizacion para contextos grandes.
- Despliegue: la model card documenta SGLang (servidor compatible con la API de OpenAI). Otros motores como vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DEAL-RS media (ID) | AARRI-Bench (OOD) | Licencia |
|---|---|---:|---:|---:|---|
| DEAL-RS-Gemma (SRE) | 7.518 M | 80K (eval) | 41,22 | 38,60 | Apache 2.0 |
| Gemma4-E4B-IT (base) | 7.518 M | no disponible | 21,30 | 35,38 | Apache 2.0 |
| Variante con REINFORCE++ | mismo base | no disponible | 36,95 | 37,01 | no disponible |
| Variante con CASCADE | mismo base | no disponible | 24,93 | 35,25 | no disponible |

La comparacion se limita a variantes entrenadas sobre el mismo flujo DEAL-RS, ya que no se dispone de datos de modelos genericos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en tareas de investigacion en IA del flujo DEAL-RS; su rendimiento en dominios generales puede degradarse respecto al base.
- La evaluacion se realiza con un juez ground-truth externo (gemma-4-31B-it en el ejemplo), por lo que los resultados dependen del servicio de juicio.
- No se publican datos sobre sesgos, idiomas soportados ni comportamiento en contextos fuera de distribucion distintos de AARRI-Bench.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluacion especifica de factualidad en la informacion disponible.
- El estado del optimizador no se incluye, lo que impide reanudar el entrenamiento exactamente desde este checkpoint.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base google/gemma-4-E4B-it antes de uso comercial.
- El contexto de entrenamiento (72K) es inferior al de evaluacion (80K); el comportamiento mas alla de 72K no esta validado en entrenamiento.
- Solo hay 67 descargas y 0 likes en el momento de la consulta, lo que indica validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trxcc2002/DEAL-RS-Gemma
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper: https://arxiv.org/abs/2611.35765
- PDF del paper: https://arxiv.org/pdf/2611.35765
- Codigo: https://github.com/trxcc/SRE
- Coleccion SRE-DEAL: https://huggingface.co/collections/trxcc2002/sre-deal
- Dataset DEAL-RS: https://huggingface.co/datasets/trxcc2002/DEAL-RS
- Dataset DEAL-WS: https://huggingface.co/datasets/trxcc2002/DEAL-WS
- Checkpoint DEAL-WS-Gemma: https://huggingface.co/trxcc2002/DEAL-WS-Gemma
- Checkpoint DEAL-RS-Qwen: https://huggingface.co/trxcc2002/DEAL-RS-Qwen
- Checkpoint DEAL-WS-Qwen: https://huggingface.co/trxcc2002/DEAL-WS-Qwen
- Licencia del codigo: https://github.com/trxcc/SRE/blob/main/LICENSE
