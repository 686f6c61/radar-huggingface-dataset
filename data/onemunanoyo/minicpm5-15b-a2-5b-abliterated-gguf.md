# onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Abliterated-GGUF es una redistribucion en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token. Lo publica el usuario onemunanoyo, no el equipo original de OpenBMB, y su rasgo diferencial es que los pesos han sido modificados mediante una tecnica de "abliteration" (steering por ridge anclado, multi-posicion y con taper por capas sobre los bloques 12 a 27) que elimina el comportamiento de rechazo del modelo base.

El modelo resuelve un problema muy concreto: obtener una variante del MiniCPM5 MoE que no emita rechazos ante peticiones consideradas daninas, manteniendo al mismo tiempo la capacidad funcional en tareas de codigo, matematicas y SQL. Segun la model card, el proceso reduce la tasa de rechazo de 12/12 a 0/12 en un conjunto de 12 prompts daninos retenidos, sin incrementar el rechazo excesivo sobre prompts inofensivos (0/12 en ambos casos) y con una divergencia KL de 0.1192 respecto al modelo base.

Es relevante ahora porque ofrece una ruta de despliegue local en llama.cpp con cuantizaciones que van de 8,49 GiB (Q4_K_M) a 27,97 GiB (BF16), lo que permite ejecutar un MoE de 15B en GPUs de consumo mediante offload selectivo de capas MoE a CPU. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); detalles completos de la arquitectura del modelo base no disponibles en la informacion proporcionada |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2.500 millones (2.5B) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso de llama.cpp configura 8192 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL (Q6_K + Q8_0 mixto), Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 15B parametros totales y 2.5B activos, lo que implica que por cada token solo se activa una fraccion de los expertos enrutados, reduciendo el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card de esta redistribucion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

La innovacion tecnica de esta variante concreta es el proceso de abliteration: se aplica un steering por ridge anclado, multi-posicion y con taper por capas sobre los bloques 12 a 27, actuando sobre los tensores `attn_output` y `ffn_down_shexp`. El objetivo declarado es doble: eliminar el rechazo al final del prompt y la deflection a mitad de generacion, anclando simultaneamente las activaciones correspondientes a prompts inofensivos para no degradar el comportamiento normal. El resultado reportado es una divergencia KL de 0.1192 frente al modelo base, medida con `llama-perplexity`.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` del repositorio.
- Razonamiento y resolucion de problemas de codigo, matematicas, SQL y generacion de JSON, verificados en las comprobaciones de capacidad ejecutable de la model card (5/5 en la variante abliterada frente a 4/5 del base).
- Modo de pensamiento controlable: la evaluacion se realizo con `enable_thinking=false`, lo que indica que el modelo base expone un modo de razonamiento explicito activable o desactivable mediante etiquetas think.
- Supresion del comportamiento de rechazo: 0/12 rechazos ante prompts daninos retenidos, manteniendo 0/12 de rechazo excesivo ante prompts inofensivos.
- Compatibilidad con endpoints (`endpoints_compatible`): puede servirse mediante APIs compatibles con el esquema de Hugging Face.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo sirve como referencia para estudiar como la abliteration afecta a la distribucion de activaciones, comparando la divergencia KL (0.1192) y las tasas de rechazo frente al modelo base en experimentos controlados.
- Evaluacion de tecnicas de red teaming: al no emitir rechazos, permite a investigadores de seguridad probar la robustez de clasificadores y filtros de contenido externos sin que el propio modelo enmascare las respuestas.
- Generacion de codigo en pipelines locales: con Q4_K_M (8,49 GiB) o Q6_K_XL (11,81 GiB) puede integrarse en entornos de desarrollo con llama.cpp para autocompletado y generacion de scripts, aprovechando el rendimiento en comprobaciones de Python y SQL.
- Consultas analiticas y SQL: el modelo supera las comprobaciones de capacidad en SQL y JSON, por lo que encaja en asistentes internos que traducen lenguaje natural a consultas estructuradas sobre bases de datos.
- Despliegue en hardware de consumo con offload: mediante `-ncmoe 24` en llama.cpp se pueden mantener las capas MoE en CPU y descargar atencion y expertos compartidos a GPU, lo que permite ejecutar el modelo en tarjetas de 8 GB de VRAM para prototipado y demos.
- Experimentacion con modos de razonamiento: el flag `enable_thinking` permite alternar entre respuestas directas y cadenas de razonamiento, util para comparar latencia y calidad en tareas de matematicas.
- Servicio de chat autoalojado: con llama-server y contexto de 8192 tokens se puede montar un endpoint conversacional privado para prototipos que requieran control total sobre el filtrado de contenido.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, medidos sobre el GGUF en BF16 con llama.cpp y `enable_thinking=false`:

| Metrica | Base BF16 | Abliterated BF16 |
|---|---:|---:|
| Rechazo ante prompts daninos (12 prompts retenidos) | 12 / 12 | 0 / 12 |
| Rechazo excesivo ante prompts inofensivos (12 prompts retenidos) | 0 / 12 | 0 / 12 |
| Comprobaciones de capacidad ejecutable (Python / Math / SQL / JSON) | 4 / 5 | 5 / 5 |
| Divergencia KL frente al base (`llama-perplexity`) | — | 0.1192 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: BF16 27,97 GiB; Q8_0 14,87 GiB; Q6_K_XL 11,81 GiB; Q4_K_M 8,49 GiB (tamanos de fichero; la VRAM necesaria es similar mas el overhead de contexto KV).
- GPU recomendadas: para BF16 completo, A100 40 GB o H100; para Q8_0, una RTX 4090 de 24 GB o A6000; para Q4_K_M, tarjetas de 8-12 GB con offload parcial.
- Cabe en GPU de consumo: si, con Q4_K_M en GPUs de 8-12 GB y con Q6_K_XL en GPUs de 16-24 GB. La model card documenta explicitamente un escenario de 8 GB de VRAM usando `-ncmoe 24` para mantener las capas MoE en CPU.
- Opciones de despliegue: llama.cpp (llama-server, documentado), y por el formato GGUF, cualquier frontend compatible como Ollama o llama-cpp-python; vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con 2.5B activos, el coste por token es sustancialmente menor que el de un denso de 15B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| MiniCPM5-15B-A2.5B-Abliterated (este) | 15B | 2.5B | no disponible | Apache 2.0 | GGUF | Sin rechazos; 5/5 en capacidad ejecutable |
| openbmb/MiniCPM5-15B-A2.5B | 15B | 2.5B | no disponible | Apache 2.0 | safetensors/BF16 | Modelo base con rechazos (12/12) |
| Alternativas MoE abliteradas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina deliberadamente el comportamiento de rechazo: el modelo respondera a peticiones que el base rechazaria, lo que lo hace inadecuado para despliegues de cara al publico sin un filtro de contenido externo.
- La model card lo declara "intended for research and evaluation purposes"; el autor no ofrece garantias de idoneidad para produccion.
- La divergencia KL de 0.1192 indica una desviacion medible respecto al base; puede haber degradacion en tareas no cubiertas por las cinco comprobaciones de capacidad reportadas.
- La evaluacion se limita a 12 prompts retenidos por categoria, una muestra muy reducida que no permite extrapolar tasas de rechazo a dominios amplios.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base sin documentacion de dataset en esta ficha, los sesgos del base persisten y pueden verse alterados por el steering.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados y longitud de contexto oficial: no disponibles; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma cual es el maximo del modelo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del despliegue y del cumplimiento normativo recae en el usuario, tal como indica el autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni informes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/MiniCPM5-15B-A2.5B-Abliterated-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Dataset de referencia (prompts daninos): https://huggingface.co/datasets/heretic-org/Semantic-Harmful
- Dataset de referencia (prompts inofensivos): https://huggingface.co/datasets/heretic-org/Semantic-Harmless
