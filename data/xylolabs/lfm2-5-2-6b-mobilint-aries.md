# Xylolabs/LFM2.5-2.6B-Mobilint-ARIES

## Resumen

LFM2.5-2.6B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo LiquidAI/LFM2.5-2.6B, preparado por Xylolabs para ejecutarse sobre la NPU Mobilint ARIES (MLA100). El modelo subyacente es un transformer hibrido de 2,69B parametros disenado por Liquid AI para despliegue en dispositivo, con una ventana de contexto de 131.072 tokens y entrenamiento sobre 34 billones de tokens. Esta variante concreta aplica cuantizacion W8A16/O16 con un esquema denominado Global8 y empaqueta los pesos para el runtime `aries-open-runtime`.

La relevancia de esta ficha radica en que muestra el patron habitual de publicacion de modelos para aceleradores especializados: el modelo base es abierto y bien documentado, pero la distribucion para hardware concreto (aqui, la NPU MLA100) introduce su propio formato de pesos, su propio runtime y sus propias metricas de rendimiento medidas en placa. El paquete ocupa 3,28 GB en disco y 2,54 GiB de DRAM en la NPU, y reporta 20,20 tok/s en generacion y 207,3 ms de tiempo hasta el primer token con prefill de 128 tokens.

Se trata de un proyecto comunitario independiente, sin afiliacion con Mobilint, Inc., y hereda la licencia LFM Open License v1.0 del modelo base, que restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares sin licencia adicional de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 22 bloques de convolucion corta con doble compuerta (shortconv) + 8 bloques de atencion GQA, 30 capas en total |
| Parametros totales | 2,69B (2.6B nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | W8A16/O16 (Global8) empaquetado en `.mxqpack`; el checkpoint base original esta en BF16 |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano y espanol (la model card del modelo base lista ademas italiano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint ARIES); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-2.6B emplea una arquitectura hibrida que alterna 22 bloques de convolucion corta con doble compuerta (shortconv) y 8 bloques de atencion con query grouping (GQA), sumando 30 capas. Este diseno busca reducir el coste computacional y de memoria frente a un transformer puramente atencional, algo coherente con su objetivo de despliegue en dispositivo. El vocabulario es de 128.000 tokens y el presupuesto de entrenamiento asciende a 34 billones de tokens. La model card del modelo base menciona post-entrenamiento con aprendizaje por refuerzo en entornos agénticos (agentic reinforcement learning) para mejorar la compatibilidad con harnesses de agentes populares.

La variante ARIES no modifica la arquitectura, sino que cuantiza el checkpoint BF16 original a W8A16/O16 y lo empaqueta en el formato `.mxqpack` mediante el compilador `aries-open-compiler`. La cuantizacion se evaluo frente a la referencia FP32 de Hugging Face sobre WikiText-2 (256 tokens) y prompts de chat en ingles y coreano: la divergencia KL es de 0,0067 en WikiText-2 (95,31% de coincidencia top-1) y de 0,0033 en chat (98,05% top-1). No se documenta en la informacion disponible si el modelo base uso RLHF o DPO mas alla de la mencion al post-entrenamiento agéntico.

## Capacidades

- Generacion de texto en ocho idiomas declarados en el repo (ingles, arabe, chino, frances, aleman, japones, coreano y espanol), con cobertura adicional en el modelo base.
- Razonamiento multi-paso y tareas agénticas: la model card del modelo base afirma que compite con modelos cuatro veces mayores en uso de herramientas, seguimiento de instrucciones y tareas agénticas multi-paso.
- Soporte de tool calling y function calling, entrenado dentro de harnesses de agentes populares segun la documentacion de Liquid AI.
- Ventana de contexto de 131.072 tokens, adecuada para conversaciones largas y documentos extensos.
- Generacion de codigo y matematicas: no se detallan capacidades especificas en la informacion disponible, pero el modelo base se presenta como de proposito general.
- Modo texto unicamente: no se declaran capacidades de vision, audio ni thinking mode en la informacion disponible.
- Ejecucion en NPU Mobilint ARIES mediante el runtime `aries-rt`, con soporte de chat y prefill batcheado (`Global8`, 8 nucleos, `M=64`).

## Casos de uso

- Asistente conversacional en dispositivo: el modelo cabe en 2,54 GiB de DRAM de la NPU MLA100 y sostiene 131.072 tokens de contexto, lo que permite mantener historiales largos en equipos con recursos limitados sin depender de la nube.
- Agente con uso de herramientas en local: el post-entrenamiento agéntico y el soporte de tool calling lo hacen adecuado para flujos de automatizacion que invocan APIs o funciones del sistema, ejecutandose integramente en la NPU.
- Procesamiento de documentos largos en espanol: con 131K de contexto y soporte declarado de espanol, puede resumir o extraer informacion de contratos, informes o expedientes sin trocear el texto.
- Generacion de codigo asistida en entornos de desarrollo con hardware restringido: el modelo puede integrarse en un flujo local de autocompletado o explicacion de codigo, con la ventaja de no enviar codigo propietario a servicios externos.
- Atencion al cliente multilingue: la cobertura de ocho idiomas y el contexto largo permiten gestionar conversaciones multi-turno con clientes de distintas regiones desde un unico despliegue.
- Clasificacion y extraccion de informacion en pipelines de datos: el bajo coste por token (1,217 J/tok medido en la MLA100) lo hace viable para procesar volumenes grandes de texto en tareas de etiquetado o extraccion estructurada.
- Evaluacion de hardware especializado: como paquete de referencia para validar el compilador y runtime de ARIES, con metricas publicadas de calidad (KL) y rendimiento (tok/s, TTFT, vatios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del paquete ARIES si reporta metricas de fidelidad de cuantizacion y rendimiento en la NPU MLA100:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 3,28 GB |
| DRAM en NPU | 2,54 GiB |
| WikiText-2 KL (256 tokens) | 0,0067 |
| WikiText-2 top-1 | 95,31% |
| Chat EN+KO KL | 0,0033 |
| Chat EN+KO top-1 | 98,05% |
| Throughput (`tg128`) | 20,20 tok/s |
| TTFT @ 128 tokens | 207,3 ms |
| Consumo activo | 24,58 W (media completa 21,43 W) |
| Energia por token | 1,217 J/tok |

La model card del modelo base cita ademas 220 tok/s en un Apple M5 Max y 113 tok/s en una CPU AMD Ryzen, con menos de 2,5 GB de memoria, aunque esas cifras corresponden al modelo sin cuantizar en otro hardware y no son directamente comparables con las de la MLA100.

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) con 2,54 GiB de DRAM dedicada; el paquete esta pensado exclusivamente para este acelerador.
- Interfaz PCIe 4.0 x8 segun la configuracion de medida (firmware 1.2.8).
- Entorno de prueba: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- Requiere `aries-open-driver` y `aries-rt` (version >= ac6bfd3) con el dispositivo en `/dev/aries0`.
- No se documenta soporte para GPU consumer (RTX 4090, etc.) ni para vLLM, llama.cpp, Ollama o TGI en esta variante; el formato `.mxqpack` es especifico de ARIES.
- Para ejecutar el modelo base sin cuantizar en GPU o CPU habria que usar el checkpoint original LiquidAI/LFM2.5-2.6B, no este paquete.
- Latencia y throughput medidos: 20,20 tok/s en generacion y 207,3 ms de TTFT con prefill de 128 tokens en la MLA100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-Mobilint-ARIES (este) | 2,69B | 131.072 | `.mxqpack` / NPU MLA100 | LFM Open License v1.0 | Hugging Face, repo Xylolabs |
| LiquidAI/LFM2.5-2.6B | 2,69B | 131.072 | safetensors BF16 / GPU, CPU, Apple Silicon | LFM Open License v1.0 | Hugging Face, repo oficial |
| LiquidAI/LFM2.5-2.6B-Base | 2,69B | 131.072 | safetensors BF16 / fine-tuning | LFM Open License v1.0 | Hugging Face, repo oficial |

La diferencia principal entre las tres variantes es el formato y el hardware objetivo: el paquete ARIES anade cuantizacion W8A16 y empaquetado para NPU, mientras que los checkpoints de Liquid AI son la referencia sin cuantizar. No se dispone de datos de benchmarks comparativos frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona en la NPU Mobilint ARIES (MLA100) con el driver y runtime correspondientes; no es portable a GPU ni a otros aceleradores.
- La cuantizacion W8A16 introduce una divergencia medible frente a FP32 (KL 0,0067 en WikiText-2, 0,0033 en chat), lo que puede afectar a tareas sensibles a la precision.
- La licencia LFM Open License v1.0 exige una licencia separada de Liquid AI, Inc. para entidades con 10 millones de dolares o mas de ingresos anuales.
- Es un proyecto comunitario independiente, sin respaldo de Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de esa empresa.
- La model card del modelo base no documenta sesgos conocidos ni tasas de alucinacion; al ser un modelo de 2,69B parametros, cabe esperar limitaciones de razonamiento frente a modelos mayores, aunque no hay datos publicados en la informacion disponible.
- La generacion recomendada usa `temperature: 0.1` y `top_k` (valor no disponible en la informacion), lo que sugiere un uso orientado a respuestas deterministas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion comunitaria.
- Los idiomas declarados en el repo (8) son un subconjunto de los 16 que lista el modelo base; la cobertura real en los idiomas no listados no esta verificada en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base pre-entrenado: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Blog de Liquid AI sobre LFM2.5-2.6B: https://www.liquid.ai/blog/lfm2-5-2-6b
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Demo WebGPU: https://huggingface.co/spaces/LiquidAI/LFM2.5-2.6B-WebGPU
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arxiv:2511.23404): https://arxiv.org/abs/2511.23404
