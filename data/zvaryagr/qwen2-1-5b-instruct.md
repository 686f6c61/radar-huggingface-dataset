# ZVaryagR/Qwen2-1.5B-Instruct

## Resumen

Qwen2-1.5B-Instruct es la variante instruction-tuned de 1.500 millones de parametros de la familia Qwen2, desarrollada por el equipo Qwen (Alibaba Cloud). El modelo resuelve tareas de generacion de texto conversacional y sigue instrucciones, y se distribuye como un checkpoint de tipo chat con plantilla de conversacion integrada. Esta ficha corresponde a la republicacion del checkpoint oficial `Qwen/Qwen2-1.5B-Instruct` en el espacio `ZVaryagR/Qwen2-1.5B-Instruct`.

Arquitectonicamente es un transformer decoder-only con activacion SwiGLU, sesgo en las proyecciones QKV y atencion de consulta agrupada (GQA), junto con un tokenizador mejorado adaptado a multiples lenguajes naturales y codigo. El modelo cuenta con 1.543.714.304 parametros y un tamano de repositorio de 3,1 GB en formato safetensors.

Su relevancia radica en que ofrece un rendimiento competitivo en un rango de parametros muy reducido, lo que permite ejecutarlo en GPU de consumo y en entornos con recursos limitados. El propio autor marca como nueva version recomendada `Qwen/Qwen2.5-1.5B-Instruct`, por lo que este checkpoint debe considerarse una generacion anterior dentro de la saga Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU, sesgo QKV y group query attention (GQA) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Ingles (segun metadatos y model card); el tokenizador esta adaptado a multiples lenguajes, pero la ficha declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Transformer decoder-only descrita en la model card: activacion SwiGLU, atencion con sesgo en las proyecciones Q, K y V, y atencion de consulta agrupada (GQA) para reducir el coste de memoria de la cache KV. Incorpora un tokenizador mejorado disenado para adaptarse a multiples lenguajes naturales y codigo, aunque la ficha del repositorio declara unicamente ingles como idioma soportado.

El entrenamiento se realizo en dos fases: preentrenamiento con una gran cantidad de datos (el numero exacto de tokens no se detalla en la informacion disponible) y post-entrenamiento con supervised fine-tuning (SFT) seguido de direct preference optimization (DPO). No se mencionan innovaciones adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El codigo de soporte esta integrado en `transformers>=4.37.0`, que incluye el tipo de modelo `qwen2`.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Seguimiento de instrucciones, evaluado con IFEval (Prompt Strict-Acc. 29,0).
- Razonamiento y conocimiento general, evaluado con MMLU (52,4).
- Generacion de codigo, evaluado con HumanEval (37,8).
- Razonamiento matematico, evaluado con GSM8K (61,6).
- Capacidad multilingue parcial en chino, evaluada con C-Eval (63,8), aunque la ficha declara solo ingles.
- Soporte de system prompt y roles de conversacion (system, user, assistant).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar conversaciones multi-turno con system prompt y roles mediante `apply_chat_template`, y su tamano de 1,5B permite ejecutarlo en una GPU de consumo o incluso en CPU con cuantizacion.
- Clasificacion y resumen de texto en pipelines de bajo coste: con 1,5B parametros y licencia Apache 2.0, es adecuado para tareas de extraccion y resumen donde no se requiere un modelo de mayor escala.
- Generacion de codigo asistida en entornos con recursos limitados: su HumanEval de 37,8 lo hace util para autocompletado y generacion de fragmentos en editores o scripts, aunque no para tareas de codigo complejo.
- Resolucion de problemas matematicos de nivel escolar: el GSM8K de 61,6 lo situa como una opcion razonable para tutoria o generacion de ejercicios resueltos.
- Prototipado rapido de aplicaciones de chat: al estar integrado en `transformers>=4.37.0` y ser compatible con `apply_chat_template`, permite montar demos en pocas lineas de codigo.
- Fine-tuning ligero en dominios especificos: con 1,5B parametros y licencia Apache 2.0, es viable aplicar LoRA o QLoRA sobre el checkpoint para adaptarlo a tareas concretas sin infraestructura de gran escala.
- Evaluacion comparativa de modelos pequenos: sirve como linea base en experimentos de destilacion o comparativas frente a modelos de tamano similar.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando Qwen2-1.5B-Instruct con Qwen1.5-1.8B-Chat y las variantes de 0,5B:

| Dataset | Qwen1.5-0.5B-Chat | Qwen2-0.5B-Instruct | Qwen1.5-1.8B-Chat | Qwen2-1.5B-Instruct |
|---|---|---|---|---|
| MMLU | 35,0 | 37,9 | 43,7 | 52,4 |
| HumanEval | 9,1 | 17,1 | 25,0 | 37,8 |
| GSM8K | 11,3 | 40,1 | 35,3 | 61,6 |
| C-Eval | 37,2 | 45,2 | 55,3 | 63,8 |
| IFEval (Prompt Strict-Acc.) | 14,6 | 20,0 | 16,8 | 29,0 |

No se han publicado en la informacion disponible resultados frente a modelos de otros fabricantes.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, mas cache KV y overhead; en la practica se recomienda al menos 4-6 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: en torno a 1,5-2 GB; con cuantizacion de 4 bits: en torno a 1 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer con 4-8 GB de VRAM, y en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo desde la version 4.37.0), vLLM, llama.cpp, Ollama y TGI, siempre que la version soporte el tipo de modelo `qwen2`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen2-1.5B-Instruct | 1,54B | no disponible | Apache 2.0 | Hugging Face | MMLU 52,4; HumanEval 37,8; GSM8K 61,6 |
| Qwen1.5-1.8B-Chat | 1,8B (aprox.) | no disponible | Apache 2.0 | Hugging Face | MMLU 43,7; HumanEval 25,0; GSM8K 35,3 |
| Qwen2-0.5B-Instruct | 0,5B (aprox.) | no disponible | Apache 2.0 | Hugging Face | MMLU 37,9; HumanEval 17,1; GSM8K 40,1 |
| Qwen2.5-1.5B-Instruct | 1,5B (aprox.) | no disponible | Apache 2.0 (segun autor) | Hugging Face | no disponible en esta ficha |

La model card senala explicitamente `Qwen/Qwen2.5-1.5B-Instruct` como nueva version recomendada, por lo que para nuevos despliegues conviene evaluar ese checkpoint en lugar de Qwen2-1.5B-Instruct.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como modelo entrenado con datos web, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion: presente, como en cualquier modelo de 1,5B parametros; su MMLU de 52,4 indica un conocimiento factual limitado.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la informacion disponible; la ficha declara solo ingles, aunque se publican resultados en C-Eval (chino).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveat para produccion: el repositorio `ZVaryagR/Qwen2-1.5B-Instruct` es una republicacion con 0 descargas y 0 likes; para produccion se recomienda usar el checkpoint oficial `Qwen/Qwen2-1.5B-Instruct` o directamente `Qwen/Qwen2.5-1.5B-Instruct`.
- Requiere `transformers>=4.37.0`; versiones anteriores fallan con `KeyError: 'qwen2'`.
- No se documenta soporte de tool calling, agentes ni vision, por lo que no es adecuado para flujos que dependan de esas capacidades.

## Enlaces

- Repositorio en Hugging Face (republicacion): https://huggingface.co/ZVaryagR/Qwen2-1.5B-Instruct
- Checkpoint oficial: https://huggingface.co/Qwen/Qwen2-1.5B-Instruct
- Nueva version recomendada: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Blog de Qwen2: https://qwenlm.github.io/blog/qwen2/
- GitHub de Qwen2: https://github.com/QwenLM/Qwen2
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
