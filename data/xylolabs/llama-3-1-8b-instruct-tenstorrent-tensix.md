# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y especificamente empaquetada para ejecutarse sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo conserva la arquitectura transformer densa del original de Meta (8.030 millones de parametros, contexto de 128.000 tokens) pero sustituye parte de los pesos por formatos de bloque en coma flotante (block floating point, BFP) que el hardware Tensix procesa de forma nativa a traves de la libreria tt-metal y la API ttnn.

La relevancia de esta publicacion es que no se trata de una cuantizacion generica para GPU, sino de un empaquetado orientado al stack de Tenstorrent (tt-metal v0.81.1, tt-forge, tt-transformers), con dos variantes de precision: BFP4 y BFP8. Ambas incluyen ficheros auxiliares (quant4.json, pack_tensix.py, verify_grid.py) que permiten reconstruir y verificar la asignacion de formatos por capa antes de cargar los pesos en la NPU.

El modelo esta pensado para desarrolladores que despliegan inferencia de texto en hardware Tenstorrent y necesitan un checkpoint listo para produccion con perdida de calidad medida y documentada frente a BF16. La model card reporta divergencia KL media frente a la referencia BF16, lo que permite evaluar el compromiso entre tamano y fidelidad antes de elegir una de las dos variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), derivado de Llama 3.1 8B Instruct |
| Parametros totales | 8.030 millones (8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP gate/up, bfloat8_b en attention, MLP down y LM head, resto bf16); BFP8 (bfloat8_b en attention y MLP, resto bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (empaquetado para Tensix; incluye quant4.json e index de safetensors) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only denso con 32 capas, atencion multi-cabeza con grouped-query attention, RoPE y una ventana de contexto de 128.000 tokens. Meta lo entreno sobre un corpus multilingue de mas de 15 billones de tokens y lo afino con SFT y RLHF (DPO) para alineamiento conversacional e instrucciones. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP) con asignacion de formatos por capa.

La innovacion tecnica de esta distribucion es el esquema de precision mixta orientado al hardware Tensix. En la variante BFP4, las proyecciones gate/up del MLP usan bfloat4_b, mientras que atencion, down_proj y la cabeza LM usan bfloat8_b, dejando el resto en bf16. En BFP8, atencion y MLP completos pasan a bfloat8_b. La model card documenta la divergencia KL media frente a BF16 sobre 16.056 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat: 0,02282 para BFP4 y 0,00085 para BFP8, con un limite de referencia de 1,5 veces la KL del Q4_K_M. El repo incluye scripts (pack_tensix.py, verify_grid.py) para empaquetar matrices y verificar el round-trip de valores en la NPU.

## Capacidades

- Generacion de texto conversacional e instrucciones en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento multi-paso y respuesta a preguntas, heredado del modelo Instruct de Meta.
- Generacion de codigo y matematicas a nivel del Llama 3.1 8B Instruct original.
- Soporte de tool calling y function calling segun el formato de chat de Llama 3.1.
- Capacidad de seguir plantillas de chat con roles system/user/assistant.
- Ejecucion nativa en NPU Tenstorrent Tensix mediante ttnn (bfloat4_b y bfloat8_b) y en CPU/GPU via transformers con dtype bfloat16.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Inferencia de texto en servidores con NPU Tenstorrent: el checkpoint esta empaquetado para tt-metal v0.81.1 y tt-transformers, de modo que un equipo con aceleradores Tensix puede cargar los pesos directamente y ejecutar generacion por lotes sin conversion adicional.
- Despliegue con restricciones de memoria en acelerador: la variante BFP4 ocupa 7,146 GB empaquetados frente a los 9,517 GB de BFP8, lo que permite alojar el modelo en configuraciones de NPU con DRAM limitada manteniendo una KL media de 0,02282.
- Asistentes conversacionales multilingues: el modelo cubre espanol, aleman, frances, italiano, portugues, hindi y tailandes, adecuado para atencion al cliente en mercados europeos y asiaticos con una unica instancia.
- Generacion de codigo en pipelines internos: al conservar el comportamiento del Llama 3.1 Instruct, puede integrarse en herramientas de autocompletado o revision de codigo que ya usen el formato de chat de Llama.
- Prototipado de agentes con tool calling: el soporte de function calling del modelo base permite construir flujos de agente que invoquen APIs externas, ejecutandose sobre Tensix para reducir coste energetico.
- Evaluacion comparativa de cuantizacion en hardware: los scripts pack_tensix.py y verify_grid.py permiten validar la fidelidad de cada capa antes de desplegar, util para equipos que calibran precision mixta en NPU.
- Investigacion en eficiencia de inferencia: la documentacion de KL por variante sirve como referencia para estudiar el impacto de BFP4 frente a BFP8 en tareas de generacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | Formatos | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | 7,146 | MLP gate/up bfloat4_b; attention, MLP down y LM head bfloat8_b; resto bf16 | 0,02282 |
| Xylolabs BFP8 | 9,517 | Attention y MLP bfloat8_b; resto bf16 | 0,00085 |

La KL se calcula sobre 16.056 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con limite de 1,5 veces la KL del Q4_K_M como referencia. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Tensix con tt-metal v0.81.1 y soporte de bfloat4_b/bfloat8_b; requisito de `--use_hf_rope` en tt-transformers.
- VRAM/DRAM estimada: BFP4 requiere aproximadamente 7,1 GB empaquetados; BFP8 aproximadamente 9,5 GB. El resto de pesos en bf16 anade overhead segun la configuracion.
- GPU consumer: no es el objetivo del empaquetado; la carga via transformers con dtype bfloat16 requiere alrededor de 16 GB, por lo que cabe en RTX 4090 (24 GB) y A100/H100 en configuracion estandar.
- Despliegue en NPU: tt-metal, ttnn, tt-forge y tt-transformers (demo simple_text_demo.py con precision_cfg y fidelity_cfg).
- Despliegue en GPU/CPU: transformers con AutoModelForCausalLM y device_map="auto"; no se documentan integraciones con vLLM, llama.cpp u Ollama para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix | 8B | 128.000 | BFP4 / BFP8 para Tensix | Llama 3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | bf16 / fp16 | Llama 3.1 | Hugging Face |
| Llama-3.1-8B-Instruct cuantizado GGUF (Q4_K_M) | 8B | 128.000 | GGUF Q4_K_M | Llama 3.1 | Hugging Face / llama.cpp |

La diferencia principal frente al original y a los GGUF es el destino hardware: este checkpoint solo aprovecha los formatos BFP nativos de Tensix, mientras que el original y los GGUF estan pensados para GPU y CPU respectivamente. No se dispone de comparativas de rendimiento en tareas frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,02282 frente a BF16, superior a la de BFP8 (0,00085); puede degradar tareas sensibles a precision como matematicas o codigo.
- El empaquetado esta atado a tt-metal v0.81.1 y a la API ttnn; cambios de version pueden romper la carga de pesos.
- No se documentan benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que la calidad real en produccion debe validarse por el usuario.
- Hereda los sesgos y el riesgo de alucinacion del Llama 3.1 8B Instruct original.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse la Acceptable Use Policy antes de desplegar.
- Los scripts pack_tensix.py y verify_grid.py tienen licencia Apache-2.0, distinta de la de los pesos.
- El soporte de idiomas listado no incluye coreano, aunque la evaluacion KL usa texto en coreano; la cobertura real de ese idioma no esta garantizada.
- No hay soporte de vision, audio ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks del autor: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Politica de uso: USE_POLICY.md (en el repositorio de Hugging Face)
