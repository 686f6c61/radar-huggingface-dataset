# Nitral-AI/Gemma-4-22B-A4.20B-it

## Resumen

Gemma-4-22B-A4.20B-it es una variante podada del modelo Gemma 4 26B A4B de Google, publicada por Nitral-AI. Se trata de un transformer de mezcla de expertos (MoE) al que se le han eliminado 24 de los 128 expertos enrutados de cada una de las 30 capas del modelo de lenguaje, aplicando la tecnica REAP (Router-weighted Expert Activation Pruning) con calibracion por capas. El resultado conserva 104 expertos enrutados por capa y eleva el top-k de enrutamiento de 8 a 10 expertos por token, lo que reduce el tamano en disco de aproximadamente 51,6 GB a 43,05 GB en BF16 mientras mantiene un numero de parametros activos por token de unos 4,18B.

El modelo es multimodal (image-text-to-text), incluye el codificador de vision y las proyecciones del modelo original, y esta pensado para inferencia conversacional. Su interes practico radica en ofrecer un checkpoint mas ligero que el original con un coste computacional por token ligeramente superior (4,18B frente a 3,8B activos), lo que permite desplegarlo en hardware con menos memoria sin renunciar al pipeline multimodal ni al contexto de 262.144 tokens heredado del modelo base.

La ficha corresponde a un lanzamiento muy reciente (diciembre de 2026) con adopcion incipiente: 26 descargas y 1 like en el momento de la consulta. El autor no ha publicado resultados de evaluacion comparativa, de modo que las cifras de calidad, precision en contexto largo y throughput estan pendientes de validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con codificador de vision; derivado por poda REAP de google/gemma-4-26B-A4B-it |
| Parametros totales | 21.521.785.726 (21,52B, incluyendo vision) |
| Parametros activos | 4,177B por token de texto generado (estimacion tensorial; excluye vision) |
| Longitud de contexto | 262.144 tokens (limite de configuracion heredado del modelo base) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16; no se documentan otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), 10 shards indexados |

Detalles adicionales de la arquitectura MoE: 30 capas en el modelo de lenguaje, 104 expertos enrutados por capa (frente a 128 del original), 10 expertos enrutados seleccionados por token (frente a 8) y 1 experto compartido por capa. El modelo de lenguaje suma aproximadamente 20,95B de parametros; el total de 21,52B incluye codificador de vision y proyecciones.

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con enrutamiento top-k y un experto compartido por capa, sobre el que se aplica una poda estructurada de expertos. El proceso, segun la model card, emplea la implementacion REAP de Unsloth con modificaciones locales: se puntuan los expertos enrutados mediante calibracion capa por capa y se eliminan 24 expertos por capa antes de fijar el top-k en 10. El paso de top-8 a top-10 anade aproximadamente 357M de pesos de expertos enrutados seleccionados por token, lo que explica que los parametros activos suban de unos 3,8B a 4,18B pese a la reduccion del total.

No se documenta en la informacion disponible un reentrenamiento posterior a la poda ni fases adicionales de RLHF o DPO especificas de esta variante; el checkpoint hereda el comportamiento del modelo base Gemma 4 26B A4B-it de Google. Tampoco se detallan el volumen de tokens de entrenamiento ni la composicion del dataset, que corresponden al modelo original y no se reproducen en la model card de esta poda. La innovacion tecnica destacable es precisamente el metodo de poda con calibracion y el ajuste del top-k de enrutamiento para compensar la perdida de expertos.

## Capacidades

- Generacion de texto conversacional en ingles con modo instruct (sufijo -it).
- Procesamiento multimodal image-text-to-text: el checkpoint incluye codificador de vision y pesos de proyeccion.
- Razonamiento multi-paso y conversacion multi-turno gracias al contexto de 262.144 tokens.
- Capacidades de codigo y matematicas heredadas del modelo base (no cuantificadas en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card de esta variante; debe validarse contra el modelo base.
- Uso en agentes: no documentado especificamente para esta poda.
- Capacidades multilingues: limitadas al ingles segun la metadata (language: en).
- Etiquetas think: la model card no las menciona; no se confirma modo de razonamiento explicito.

## Casos de uso

- Despliegue multimodal en memoria limitada: al ocupar 43,05 GB en BF16 frente a los 51,6 GB del original, permite servir un modelo vision-lenguaje en una unica GPU de 80 GB con margen para cache KV, algo mas ajustado con el checkpoint original.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios combinando vision y contexto largo de 262.144 tokens para documentos extensos.
- Asistentes conversacionales de contexto largo: la ventana de 262.144 tokens posibilita mantener historiales de conversacion muy extensos o ingerir grandes volumenes de texto en una sola sesion.
- Investigacion sobre poda de MoE: sirve como caso de estudio reproducible de REAP con top-k ajustado, util para comparar la relacion entre expertos podados, parametros activos y calidad resultante.
- Prototipado de pipelines multimodales con transformers: al publicarse en safetensors y con library_name transformers, se integra directamente en flujos de Hugging Face sin conversion previa.
- Fine-tuning o adaptacion sobre un MoE mas ligero: el menor tamano total reduce los requisitos de memoria para ajuste respecto al modelo base, aunque el autor no documenta recetas de entrenamiento.
- Evaluacion comparativa de variantes podadas: util para equipos que quieran medir el impacto de reducir expertos y aumentar top-k antes de decidir que checkpoint desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de calidad comparativa, precision en contexto largo, precision en vision y throughput de esta release estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 43 GB solo para pesos, mas cache KV y overhead del runtime; en la practica requiere una GPU de 80 GB (A100 80GB, H100 80GB) para contexto largo.
- Cuantizacion: no se documentan variantes cuantizadas (GGUF, AWQ, GPTQ); el checkpoint publicado es BF16. Cualquier despliegue en GPU de consumo exigiria cuantizar por cuenta propia, con el riesgo de degradacion no evaluado por el autor.
- GPU de consumo: no cabe en BF16 en RTX 4090 (24 GB) ni en RTX 3090 (24 GB); seria necesario cuantizar a 4 bits o inferior, opcion no soportada oficialmente en esta release.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta variante y requeririan validacion por la arquitectura MoE podada con top-k modificado.
- Latencia y throughput: no disponibles; dependen del runtime y de la memoria disponible, como advierte la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-22B-A4.20B-it (este) | 21,52B | 4,177B | 262.144 | apache-2.0 | Poda REAP, 104 expertos/capa, top-10, multimodal |
| Gemma 4 26B A4B-it (base) | ~25,2B (LM) | ~3,8B | 262.144 | apache-2.0 (segun metadata del base) | 128 expertos/capa, top-8, multimodal, ~51,6 GB BF16 |
| Otras variantes podadas de Gemma 4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparacion directa con el modelo base es la mas relevante: esta variante reduce el total de parametros en torno a un 17% y el tamano en disco unos 8,5 GB, a cambio de un incremento de parametros activos por token de aproximadamente el 10% (de ~3,8B a 4,177B). No hay datos publicados que permitan afirmar si esa compensacion preserva la calidad del original.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks de calidad, contexto largo, vision ni throughput; el autor los declara pendientes.
- La poda y el cambio de top-8 a top-10 pueden alterar el comportamiento de generacion respecto al modelo base, sin garantia de equivalencia.
- Solo soporta ingles segun la metadata; no se declaran otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, no mitigado ni evaluado en esta variante.
- Sesgos: no documentados por el autor; se heredan los del modelo base Gemma 4, no caracterizados en la informacion disponible.
- La longitud efectiva de contexto depende del runtime y de la memoria disponible; los 262.144 tokens son el limite de configuracion, no una garantia practica.
- No se ofrecen pesos cuantizados oficiales, lo que limita el despliegue en hardware de consumo.
- Compatibilidad con motores de inferencia de alto rendimiento (vLLM, TGI) no confirmada para esta configuracion MoE podada.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y de los datos de calibracion empleados en la poda.
- Adopcion muy baja (26 descargas, 1 like): no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nitral-AI/Gemma-4-22B-A4.20B-it
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Ficheros del checkpoint base: https://huggingface.co/google/gemma-4-26B-A4B-it/tree/main
- Implementacion REAP de Unsloth: no disponible como enlace en la informacion proporcionada
- Paper de REAP: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponibles en la informacion proporcionada
