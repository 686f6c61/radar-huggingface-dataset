# Xylolabs/gpt-oss-20b-MLX-3bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-3bit` es una version cuantizada a 3 bits, en formato MLX, del modelo `openai/gpt-oss-20b` publicado por OpenAI. La cuantizacion la ha realizado Xylolabs mediante OBS/GPTQ con un mapa de precision mixta: expertos del bloque MoE a 3 bits, proyecciones de atencion y `lm_head` a 6 bits, embeddings y router a 8 bits, y normas, sesgos y attention sinks en BF16 sin perdida.

El modelo base es un transformer MoE de 21B parametros totales y 3,6B activos, con licencia Apache 2.0, pensado por OpenAI para razonamiento, tareas agenticas y ejecucion local con baja latencia. La relevancia de esta variante es que comprime el modelo a 9,981 GB (frente a los 12,076 GB de la variante de 8 bits del mismo autor), lo que permite ejecutarlo en equipos Apple Silicon mediante `mlx-lm` reduciendo la huella de memoria.

La ficha cubre las especificaciones de la variante cuantizada, su mapa de precision, la evaluacion de degradacion publicada por Xylolabs y las capacidades heredadas del modelo original, del que no hay datos de idiomas ni benchmarks estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantizacion mixta OBS/GPTQ sobre MLX |
| Parametros totales | 21B (modelo base); tamano del repo de la variante: 10,0 GB |
| Parametros activos | 3,6B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (gs=64) en expertos MoE; 6-bit affine (gs=64) en atencion y `lm_head`; 8-bit affine (gs=64) en embeddings y router; BF16 en normas, sesgos y attention sinks |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Safetensors (formato MLX) |

Mapa de precision detallado:

| Grupo de capas | Precision |
|---|---|
| `model.layers.*.mlp.experts.{gate_proj,up_proj,down_proj}` | 3-bit affine (gs=64), OBS/GPTQ |
| `model.layers.*.self_attn.{q_proj,k_proj,v_proj,o_proj}` | 6-bit affine (gs=64), OBS/GPTQ |
| `lm_head` | 6-bit affine (gs=64), OBS/GPTQ |
| `model.embed_tokens` | 8-bit affine (gs=64) |
| `model.layers.*.mlp.router` | 8-bit affine (gs=64) |
| RMSNorms, attention sinks y sesgos | BF16 (sin perdida) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE): 21B parametros totales con 3,6B activos por token, segun la model card de OpenAI. OpenAI indica que el modelo se post-entreno con cuantizacion MXFP4 de los pesos MoE y que todas sus evaluaciones se hicieron con esa misma cuantizacion. El entrenamiento usa el formato de respuesta `harmony` propio de OpenAI; la model card advierte de que el modelo debe utilizarse solo con ese formato para funcionar correctamente.

Sobre esa base, Xylolabs ha aplicado una cuantizacion MLX con precision mixta mediante OBS/GPTQ (quantization-aware con correccion de error de segundo orden), asignando 3 bits a los expertos MoE —que concentran la mayoria del parametraje— y dejando 6 bits en atencion y `lm_head`, y 8 bits en embeddings y router. El objetivo es minimizar el tamano de fichero (9,981 GB) manteniendo la fidelidad respecto a la referencia original con expertos MXFP4 y capas no expertas en BF16. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional segun el modelo base `gpt-oss-20b`.
- Razonamiento configurable en esfuerzo bajo, medio y alto, herencia de `gpt-oss-20b`; la model card del base indica que la cadena de pensamiento completa es accesible y no debe mostrarse al usuario final.
- Capacidades agenticas nativas del base: function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas.
- Entrenado con el formato `harmony`, obligatorio para un funcionamiento correcto.
- Capacidad de ajuste fino (fine-tuning) del modelo base, segun su model card.
- Compatible con `mlx-lm` para generacion en equipos Apple Silicon.
- Multiidioma declarado: no disponible.

## Casos de uso

- Ejecucion local en Mac Apple Silicon: cargar los pesos safetensors MLX de 9,981 GB con `mlx_lm.generate` permite inferencia offline en un portatil con memoria unificada suficiente, sin GPU dedicada y con latencia baja propia del modelo de 3,6B parametros activos.
- Agentes de codigo en local: el modelo base soporta function calling y ejecucion de Python; con el formato `harmony` se puede integrar en un agente que edite ficheros o lance scripts en un portatil de desarrollo Apple Silicon sin enviar codigo a terceros.
- Prototipado de chatbots con razonamiento: las capacidades de razonamiento configurable del base permiten ajustar esfuerzo bajo/medio/alto segun el coste en latencia, usando la variante 3 bits para iterar en local antes de pasar a la variante 6 u 8 bits.
- Salidas estructuradas y extraccion de datos: el soporte de structured outputs del base permite generar JSON validado en tareas de extraccion de informacion en entornos de desarrollo con recursos limitados.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados por Xylolabs entre las variantes 3, 4, 6 y 8 bits permiten decidir el compromiso tamano-calidad para un despliegue concreto.
- Investigacion en inferencia eficiente: sirve como referencia practica de cuantizacion mixta OBS/GPTQ sobre MoE, comparando el fichero de 9,981 GB con la referencia de 12,076 GB (8 bits) en tareas de WikiText-2 y chat.

## Benchmarks y rendimiento

Datos publicados por Xylolabs para la variante 3 bits frente a otras cuantizaciones del mismo autor (referencia: `gpt-oss-20b` original con expertos MXFP4 y capas no expertas BF16, evaluado en `mlx-lm`):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58% | 0,173936 | 74,75% | 0,102711 | 80,40% | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58% | 0,140215 | 77,64% | 0,098732 | 82,03% | 7/7 |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55% | 0,086693 | 84,29% | 0,065725 | 86,83% | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03% | 0,070100 | 85,93% | 0,051645 | 88,58% | 7/7 |

La variante 3 bits conserva el 7/7 en la comprobacion de chat greedy de 7 preguntas; su coste es un mayor KL en la distribucion de salida y un mayor acuerdo top-1 respecto a la referencia que las variantes de 4, 6 y 8 bits. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia con `mlx-lm` en Apple Silicon; el repo ocupa 10,0 GB en safetensors MLX, por lo que se necesita memoria unificada suficiente para el modelo y sus activaciones.
- La variante 3 bits (9,981 GB) es la mas pequena del conjunto publicado por Xylolabs, pensada para equipos con menos memoria que la referencia original.
- GPU recomendadas: no disponibles para este formato; MLX se ejecuta sobre Apple Silicon. La model card del base `gpt-oss-20b` indica que el original corre en menos de 16 GB de memoria (escenario CUDA con MXFP4), pero esta variante MLX-3bit no es directamente ejecutable con vLLM, TGI ni llama.cpp (safetensors MLX).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y el Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato y runtime |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-3bit | 21B base / 3,6B activos | no disponible | 9,981 GB | Apache 2.0 | Safetensors MLX / `mlx-lm` |
| Xylolabs/gpt-oss-20b-MLX-4bit | 21B base / 3,6B activos | no disponible | 11,468 GB | Apache 2.0 | Safetensors MLX / `mlx-lm` |
| Xylolabs/gpt-oss-20b-MLX-6bit | 21B base / 3,6B activos | no disponible | 11,772 GB | Apache 2.0 | Safetensors MLX / `mlx-lm` |
| Xylolabs/gpt-oss-20b-MLX-8bit | 21B base / 3,6B activos | no disponible | 12,076 GB | Apache 2.0 | Safetensors MLX / `mlx-lm` |

Comparativa de fidelidad (menor KL y mayor top-1 son mejores): la variante 3 bits reduce el tamano un 17,3% respecto a la de 8 bits (9,981 frente a 12,076 GB) a cambio de un top-1 medio inferior (77,58% en WikiText-2 frente a 86,03%) y mayor divergencia en chat (KL 0,173936 frente a 0,070100). Modelos comparables en formato MLX de otros autores: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits de los expertos MoE introduce una divergencia medible frente a la referencia: KL 0,096789 en WikiText-2, 0,173936 en chat y top-1 de 74,75% en chat. No se recomienda para tareas sensibles a la exactitud sin validar con la variante 6 u 8 bits.
- Solo funciona correctamente con el formato de respuesta `harmony`; usar otro formato de prompt degrada las respuestas.
- La cadena de pensamiento completa es accesible en la salida; OpenAI advierte de que no debe mostrarse al usuario final.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas para esta variante 3 bits.
- El contexto maximo, los idiomas soportados y los sesgos conocidos no estan documentados en la informacion disponible.
- Licencia Apache 2.0 heredada del base: permite uso comercial y modificacion; no obstante, la model card del base incluye responsabilidades de uso y conviene revisar el LICENSE del repo.
- Los pesos estan en formato MLX y no son directamente compatibles con ecosistemas CUDA (vLLM, TGI, llama.cpp); para despliegue en GPU dedicada habria que recurrir al modelo base original u otra cuantizacion.
- Los datos de accuracy publicados son relativos a la referencia en `mlx-lm` y no equivalen a benchmarks estandarizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (assets y tooling): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper `gpt-oss` (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI sobre gpt-oss: https://openai.com/index/introducing-gpt-oss/
- Recursos gpt-oss: https://gpt-oss.com
- Guias OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Formato `harmony`: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Modelo `gpt-oss-120b`: https://huggingface.co/openai/gpt-oss-120b
