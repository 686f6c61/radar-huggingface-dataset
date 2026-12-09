# smSquirrel/AnyS1-4B

## Resumen

AnyS1-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por smSquirrel (autoria del paper: Rui Li, Liyang He, Zheng Zhang, Zhenya Huang y Qi Liu) y presentado en el articulo "Thinking Fast, Anywhere: One System-1 for the Decision Points of Any Agent Workflow" (arXiv:2611.23751). No es un modelo generativo al uso: es un modelo "pointer" o de puntuacion de opciones que, dado un estado de agente y un conjunto enumerable de alternativas (los denominados nodos E), devuelve una probabilidad calibrada por cada opcion en un unico forward pass. Resuelve el problema de latencia y coste en flujos de agentes que dependen de un modelo grande de tipo System-2 para cada decision intermedia.

La relevancia actual reside en su planteamiento de sistema dual: un modelo pequeno y rapido (System-1) decide localmente cuando la confianza es alta y delega en el modelo grande (System-2) cuando no lo es. Segun los resultados del paper, esto reduce el coste por episodio entre un 75 y un 91 % y el tiempo de llamada al modelo entre un 63 y un 92 %, con una variacion de exito de tarea de +0,5 puntos (con DeepSeek-V4.1-Flash como System-2) y -0,2 puntos (con GPT-6 Sol) frente a un agente compilado totalmente System-2.

El modelo tiene aproximadamente 4 mil millones de parametros (heredados del base), se distribuye como adaptador PEFT en safetensors junto con una cabeza de puntuacion propia (`head.pt`) y esta bajo licencia Apache 2.0. Su uso esta restringido a decisiones con opciones explicitas; la generacion abierta queda en manos del System-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen/Qwen3.5-4B-Base) con adaptador LoRA y cabeza de puntuacion `OptionInteractionHead` (permutation-equivariant, head dim 256) |
| Parametros totales | ~4B (heredados del modelo base; el adaptador LoRA anade rank 16 sobre todas las capas lineales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), `adapter_config.json`, `head.pt` (cabeza de puntuacion), ficheros de tokenizer |

## Arquitectura y entrenamiento

AnyS1-4B parte de Qwen/Qwen3.5-4B-Base (revision `1001bb4d826a52d1f399e183466143f4da7b741b`) y se adapta mediante LoRA de rango 16, alpha 32, dropout 0,05, aplicado a todas las capas lineales. Sobre la representacion del modelo se anade una cabeza especifica, `OptionInteractionHead`, con dimension 256 y diseno permutation-equivariant respecto al orden de las opciones, almacenada en `head.pt`. El objetivo de entrenamiento es entropia cruzada con label smoothing epsilon = 0,1 sobre el conjunto de opciones candidatas. La precision de entrenamiento es bf16.

Los datos de entrenamiento provienen del split de entrenamiento de Any-DP: 25.986 estados ejecutados en contenedor, procedentes de 1.072 skills publicas, y cada estado se presenta bajo tres ordenes distintos de opciones. Esta composicion busca que el modelo aprenda a puntuar alternativas independientemente de su posicion en la lista. El modelo no genera texto libre: su salida es un vector de probabilidades sobre las opciones propuestas. La innovacion principal es el uso de una compuerta de confianza que, a partir de estas probabilidades, decide si responder localmente o derivar al System-2, permitiendo integrar el modelo en cualquier workflow de agente cuyas decisiones sean enumerables.

## Capacidades

- Puntuacion de opciones: asigna una probabilidad calibrada a cada alternativa de un nodo de decision enumerable (nodo E) en un unico forward pass.
- Clasificacion de decisiones: el pipeline declarado es `text-classification`, orientado a seleccionar la mejor opcion entre las propuestas.
- Compuerta de confianza: sus probabilidades alimentan un umbral que decide entre respuesta local (System-1) o delegacion al modelo grande (System-2).
- Integracion con agentes: pensado para insertarse en flujos multi-paso de agentes que ya enumeran sus opciones (herramientas, acciones, respuestas).
- Independencia del orden de opciones: la cabeza es permutation-equivariant, de modo que la puntuacion no depende de como se listen las alternativas.
- Servicio HTTP: el codigo de AnyS1 expone un endpoint `/decide` que recibe estado, pregunta y lista de opciones y devuelve una probabilidad por opcion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No soporta generacion abierta, tool calling generativo ni vision: esas funciones corresponden al System-2.

## Casos de uso

- Enrutado de herramientas en agentes: dado un estado de conversacion y una lista de herramientas disponibles, AnyS1-4B puntua cual es la mas adecuada; al ser una decision enumerable, el modelo la resuelve en decenas de milisegundos y solo delega al System-2 cuando la confianza es baja.
- Atencion al cliente automatizada: para elegir entre respuestas candidatas o intents predefinidos, el modelo clasifica la opcion correcta con contexto de estado y umbral calibrado, reduciendo el coste de llamadas al modelo grande.
- Agentes web (WebShop, ALFWorld): seleccion de la siguiente accion entre las opciones validas del entorno; el paper reporta su uso en linea con estos benchmarks y una reduccion de coste de episodio del 75-91 %.
- Orquestacion de pipelines multi-paso: como "portero" en cada nodo de decision de un workflow, decidiendo localmente y reservando el System-2 para casos ambiguos; util en produccion donde la latencia importa.
- Clasificacion de intenciones en asistentes: puntuar entre un conjunto cerrado de intents o skills (por ejemplo, las 1.072 skills del dataset de entrenamiento) con probabilidades calibradas para umbralizar.
- Evaluacion y seleccion de respuestas en sistemas RAG: dado un conjunto de respuestas candidatas generadas por otro modelo, puntuar cual es la mas probable segun el estado, como paso de reranking de bajo coste.
- Simulacion y evaluacion de agentes: usar el modelo como politica rapida en entornos con acciones discretas para generar trayectorias a bajo coste antes de validar con el System-2.

## Benchmarks y rendimiento

Resultados reportados en el paper (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Precision offline en Dev retenido | 83,8 % |
| Precision en nodos E de SOPBench | 93,5 % |
| Cambio medio de exito de tarea (System-2 = DeepSeek-V4.1-Flash) | +0,5 puntos |
| Cambio medio de exito de tarea (System-2 = GPT-6 Sol) | -0,2 puntos |
| Reduccion de coste por episodio | 75-91 % |
| Reduccion de tiempo de llamada al modelo | 63-92 % |
| Latencia mediana de un solo pase (1x H100) | 21,8-31,7 ms |
| Latencia por llamada al System-2 (referencia) | 1,51-1,78 s |

Las cifras en linea corresponden a SOPBench, ALFWorld y WebShop con la compuerta de confianza calibrada sobre 50 episodios de desarrollo (configuracion "warm").

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB de pesos; en fp16 similar; no se publican variantes cuantizadas, por lo que no hay cifras oficiales para 4-bit u 8-bit.
- GPU recomendadas: H100 (la latencia reportada de 21,8-31,7 ms se mide en una H100); A100 40/80 GB como alternativa de centro de datos.
- GPU de consumo: un modelo de 4B en bf16 cabe en GPUs con 12-16 GB de VRAM (RTX 4090, RTX 4080, RTX 3090), aunque no se han publicado mediciones en estas tarjetas.
- Despliegue: el modelo requiere el codigo de AnyS1 (`python -m anys1.model.serve_s1 --checkpoint ...`), que expone el endpoint `/decide`; no es compatible directamente con vLLM, llama.cpp u Ollama al necesitar la cabeza `head.pt` y el codigo de puntuacion.
- Latencia y throughput: latencia mediana de 21,8-31,7 ms por pase en H100; no se publica throughput agregado ni latencia en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyS1-4B | ~4B (LoRA sobre Qwen3.5-4B-Base) | no disponible | Puntuacion de opciones (System-1) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-4B-Base | ~4B | no disponible | Generacion de texto | no disponible en la informacion | Hugging Face |
| Modelos System-2 de referencia (DeepSeek-V4.1-Flash, GPT-6 Sol) | no disponible | no disponible | Generacion y razonamiento de proposito general | no disponible | APIs propietarias |

No se dispone de datos publicados que comparen AnyS1-4B con otros modelos "pointer" o clasificadores de decisiones de agente de la misma categoria; la comparativa directa mas relevante del paper es frente al agente compilado totalmente System-2, con las cifras de coste y exito recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- Solo puntua decisiones enumerables con opciones listadas explicitamente; no realiza generacion abierta, que queda en manos del System-2.
- La calibracion se valido unicamente en los benchmarks del paper (SOPBench, ALFWorld, WebShop); un flujo nuevo requiere calibrar el umbral de delegacion en unos pocos episodios de desarrollo o usar el umbral transferido conservador.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni robustez fuera de distribucion.
- Requiere el codigo propietario de AnyS1 y la cabeza `head.pt` para funcionar; no es un modelo desplegable con herramientas estandar como vLLM u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B-Base tiene su propia licencia que debe verificarse por separado.
- Las cifras de rendimiento provienen del paper del autor; no hay evaluaciones independientes publicadas.
- Riesgo de deriva si el estado del agente incluye informacion fuera del formato esperado por el entrenamiento (estados ejecutados en contenedor sobre 1.072 skills).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smSquirrel/AnyS1-4B
- Paper (arXiv): https://arxiv.org/abs/2611.23751
- Pagina del paper en HF: https://huggingface.co/papers/2611.23751
- Pagina del proyecto: https://middle-chunjie.github.io/AnyS1/
- Codigo: https://github.com/middle-chunjie/AnyS1
- Dataset de entrenamiento (Any-DP): https://huggingface.co/datasets/smSquirrel/SkillDP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
