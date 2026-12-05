# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix

## Resumen

Esta ficha describe una distribucion cuantizada de `openai/gpt-oss-20b`, el modelo abierto de OpenAI publicado bajo licencia Apache 2.0. La publicacion corre a cargo de Xylolabs y su proposito no es ofrecer un modelo nuevo, sino adaptar los pesos originales para que se ejecuten de forma eficiente sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante los formatos de coma flotante por bloques `bfloat4_b` y `bfloat8_b` que soporta la pila `tt-metal`/`ttnn`.

El repositorio incluye dos carpetas independientes, `bfp4/` y `bfp8/`, cada una con su propia configuracion de cuantizacion. En la variante BFP4 los expertos enrutados se almacenan en `bfloat4_b`, mientras que la atencion y la cabeza LM quedan en `bfloat8_b`; en la variante BFP8 la atencion, los expertos enrutados y la cabeza LM se almacenan todos en `bfloat8_b`. El resto de tensores permanece en `bfloat16`. El tamano empaquetado es de 13,218 GB para BFP4 y 22,773 GB para BFP8.

La relevancia de esta ficha es doble: por un lado, demuestra que un modelo MoE de 20B puede reducirse a unos 13 GB manteniendo una divergencia KL media frente a BF16 de 0,0636 (BFP4) o 0,0488 (BFP8) sobre 8.188 posiciones de texto en ingles y coreano; por otro, ofrece un camino reproducible para desplegar gpt-oss-20b sobre hardware Tenstorrent, una alternativa a las GPU de NVIDIA que interesa a quienes buscan aceleradores de inferencia con menor consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de openai/gpt-oss-20b |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base se denomina gpt-oss-20b) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (expertos enrutados en bfloat4_b; atencion y LM head en bfloat8_b; resto en bf16) y BFP8 (atencion, expertos enrutados y LM head en bfloat8_b; resto en bf16) |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0, con la politica de uso del modelo base (USAGE_POLICY) |
| Formato de pesos | safetensors, con metadatos auxiliares `quant4.json`, `quant8.json` e indice `model.safetensors.index.json` |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Tamano del repositorio | 81,4 GB (incluye ambas carpetas y utilidades) |
| Tamano empaquetado BFP4 | 13,218 GB |
| Tamano empaquetado BFP8 | 22,773 GB |
| Divergencia KL media a BF16 (BFP4) | 0,0636 |
| Divergencia KL media a BF16 (BFP8) | 0,0488 |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer con mezcla de expertos publicado por OpenAI en agosto de 2025 (paper arXiv:2508.10925). Esta distribucion no reentrena ni modifica la arquitectura: aplica cuantizacion post-entrenamiento sobre los pesos originales. La tecnica empleada es una cuantizacion en coma flotante por bloques (block floating point, BFP), que comparte un exponente por bloque de valores y almacena las mantisas con un numero reducido de bits. Tenstorrent expone estos formatos como `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, y el repositorio incluye scripts (`pack_tensix.py` y `verify_grid.py`) para empaquetar matrices y verificar la fidelidad del round-trip frente a la representacion en `bfloat16`.

La asignacion de precision es selectiva: en BFP4 solo los expertos enrutados (la mayor parte de los parametros) se degradan a 4 bits, mientras que la atencion y la cabeza LM se mantienen en 8 bits para preservar la calidad de las representaciones mas sensibles. En BFP8 se sube todo el bloque a 8 bits. La evaluacion de divergencia se realizo sobre 8.188 posiciones de WikiText-2 (ingles) y Wikipedia en coreano, en modo texto plano, comparando la distribucion de probabilidad del modelo cuantizado contra la del modelo en BF16. No se documenta en la informacion proporcionada si hubo calibracion con datos especificos ni el algoritmo exacto de asignacion de exponentes.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base gpt-oss-20b.
- Razonamiento y matematicas, segun las capacidades declaradas por OpenAI para gpt-oss-20b.
- Generacion de codigo, con soporte para tareas de programacion del modelo base.
- Tool calling y function calling, si el modelo base los soporta (no se detalla en esta model card).
- Modo de razonamiento con etiquetas think, heredado del modelo base.
- Capacidades multilingues del modelo base, con evaluacion KL que cubre ingles y coreano.
- Inferencia sobre aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante `ttnn`.
- Compatibilidad con `transformers` en CPU/GPU mediante `AutoModelForCausalLM` y `dtype="bfloat16"`.
- No se documentan capacidades de vision ni audio en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Un equipo con una tarjeta Wormhole o Blackhole puede cargar la carpeta `bfp4/` (13,2 GB) y ejecutar gpt-oss-20b sin depender de GPU NVIDIA, usando `ttnn` para empaquetar las matrices en `bfloat4_b`/`bfloat8_b`.
- Servicio de generacion de texto en produccion con restricciones de memoria: la variante BFP4 reduce el peso a 13,2 GB, lo que permite alojar el modelo en un solo acelerador o en un nodo con memoria limitada, manteniendo una KL de 0,0636 frente a BF16.
- Evaluacion de calidad de cuantizacion: investigadores que quieran medir el impacto de BFP4 frente a BFP8 en tareas concretas pueden usar ambas carpetas del repositorio y comparar con el modelo base en BF16, reutilizando la metodologia KL del autor.
- Prototipado de asistentes conversacionales: el ejemplo de la model card muestra el uso con `apply_chat_template` y `model.generate`, adecuado para construir un chatbot multi-turno sobre el modelo base.
- Integracion en pipelines de `transformers`: la carpeta `bfp4/` se carga directamente con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16", device_map="auto")`, lo que permite usar el ecosistema estandar de Hugging Face sin cambios de codigo.
- Investigacion en formatos de coma flotante por bloques: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la fidelidad del round-trip, util para estudiar el impacto de BFP en modelos MoE.
- Benchmarking de hardware Tenstorrent: sirve como carga de trabajo de referencia para medir throughput y latencia de `ttnn` en Wormhole y Blackhole con un modelo de 20B.
- Fine-tuning ligero sobre la version cuantizada: no recomendado directamente, pero la existencia de pesos en safetensors con metadatos de cuantizacion permite experimentar con adaptadores sobre la representacion BFP8.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 13,218 | 22,773 |
| KL media a BF16 | 0,0636 | 0,0488 |
| Posiciones evaluadas | 8.188 | 8.188 |
| Corpus de evaluacion | WikiText-2 test + Wikipedia coreano | WikiText-2 test + Wikipedia coreano |

No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria del acelerador: 13,2 GB para la variante BFP4 y 22,8 GB para BFP8, solo para los pesos empaquetados. Hay que sumar memoria para el contexto, las activaciones y el estado del runtime de `ttnn`.
- GPU: la model card no documenta requisitos de GPU; el modelo esta pensado para Tenstorrent Tensix (Wormhole, Blackhole).
- En GPU de consumo: la variante BFP4 (13,2 GB) podria caber en tarjetas con 16 GB o mas (por ejemplo, RTX 4080/4090 o RTX 5070 Ti), aunque no se confirma en la informacion proporcionada. La variante BFP8 (22,8 GB) requeriria 24 GB o mas.
- Despliegue en Tenstorrent: mediante `ttnn` (parte de `tt-metal`), con los scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repositorio.
- Despliegue en ecosistema Hugging Face: `transformers` con `AutoModelForCausalLM` y `dtype="bfloat16"`, `device_map="auto"`.
- Otras opciones (vLLM, llama.cpp, Ollama, TGI): no documentadas en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix (BFP4) | no disponible (base 20B) | no disponible | BFP4/BFP8 | Apache 2.0 | Tenstorrent Tensix |
| openai/gpt-oss-20b | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | BF16 nativo | Apache 2.0 | GPU/CPU genericas |
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix (BFP8) | no disponible (base 20B) | no disponible | BFP8 | Apache 2.0 | Tenstorrent Tensix |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas como Llama, Qwen o Mistral.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible: KL media de 0,0636 frente a BF16, mas del doble que la de BFP8 (0,0488). En tareas sensibles a la precision (matematicas, codigo, razonamiento largo) conviene validar la variante BFP4 antes de usarla en produccion.
- La evaluacion KL se limita a texto plano en ingles y coreano sobre 8.188 posiciones; no cubre instrucciones, codigo, matematicas ni conversacion multi-turno, por lo que la calidad en esos dominios no esta caracterizada.
- El modelo esta disenado para Tenstorrent Tensix; usarlo en GPU requiere cargarlo como BF16 (perdiendo el beneficio de tamano) o convertir los pesos, lo que no se documenta en la model card.
- Hereda los sesgos y riesgos de alucinacion del modelo base `openai/gpt-oss-20b`; no se anaden mitigaciones especificas en esta distribucion.
- La licencia es Apache 2.0, pero se mantiene la politica de uso (`USAGE_POLICY`) del modelo base; es responsabilidad del usuario revisarla antes de un despliegue comercial.
- El repositorio pesa 81,4 GB porque incluye ambas carpetas y utilidades; conviene descargar solo la variante necesaria con `--include`.
- No se documentan idiomas soportados oficialmente ni longitud de contexto en la informacion proporcionada; hay que consultar la model card de `openai/gpt-oss-20b` para esos datos.
- El modelo base se publico en 2025 y esta distribucion en noviembre de 2026; verificar si existen versiones mas recientes de `tt-metal`/`ttnn` compatibles con los formatos `bfloat4_b` y `bfloat8_b`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix/blob/main/LICENSE
