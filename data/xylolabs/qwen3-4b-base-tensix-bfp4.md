# Xylolabs/Qwen3-4B-Base-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tensix-BFP4 es una cuantizacion del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que emplea block floating point (BFP) en lugar de los formatos habituales de cuantizacion de enteros, aprovechando las capacidades nativas de hardware de Tensix para bfloat4_b y bfloat8_b. El modelo resuelve el problema de desplegar un LLM denso de 4.400 millones de parametros en aceleradores Tensix con un coste de memoria reducido y una degradacion controlada de la calidad.

La relevancia de esta ficha es doble. Por un lado, demuestra un flujo de cuantizacion orientado a hardware especifico (tt-metal, ttnn, tt-forge) que no sigue el camino convencional de GGUF o GPTQ de enteros. Por otro, cuantifica el impacto en calidad con una metrica objetiva: divergencia KL frente al modelo en BF16 sobre 8.184 posiciones de texto en ingles y coreano. La version BFP4 ocupa 2,822 GB empaquetados con una KL media de 0,04765, mientras que la BFP8 ocupa 4,639 GB con una KL de 0,00126.

Es importante subrayar que se trata del modelo base, no de la variante instruct. Continua texto y conserva la plantilla de chat del tokenizer, pero no ha sido ajustado por instrucciones. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con qk layernorm |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (entrenamiento en etapa 3 del modelo base); contexto nativo ampliable segun el modelo original |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible en la model card de la cuantizacion; el modelo base Qwen3 cubre 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con ficheros de indice y metadatos JSON de cuantizacion (quant4.json, model.safetensors.index.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Base: un transformer denso con qk layernorm, preentrenado por Alibaba Qwen sobre 36 billones de tokens en 119 idiomas mediante un pipeline de tres etapas (lenguaje general, razonamiento STEM y codigo, y extension de contexto hasta 32.000 tokens). No se trata de un modelo MoE. Sobre esa base, Xylolabs aplica cuantizacion de block floating point: las matrices de atencion y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de pesos permanece en bf16. Este esquema explota el soporte nativo de Tensix para formatos BFP, que comparten un exponente por bloque y reducen el coste de memoria sin recurrir a escalas por canal de enteros.

El repositorio incluye utilidades propias (pack_tensix.py y verify_grid.py) para empaquetar las matrices en el formato ttnn y verificar la ida y vuelta de los valores empaquetados contra torch. La evaluacion de calidad se realiza mediante divergencia KL frente al modelo BF16 sobre WikiText-2 y Wikipedia en coreano. No se documenta en la informacion disponible si hubo RLHF, DPO ni ajuste fino adicional; al ser el modelo base, se asume que no.

## Capacidades

- Generacion de texto por continuacion (modelo base, no instruct).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3.
- Generacion de codigo y matematicas, reforzadas en la etapa 2 del preentrenamiento del modelo base.
- Capacidades multilingues del modelo original (119 idiomas), aunque la evaluacion KL solo cubre ingles y coreano.
- No incluye tool calling ni function calling de forma nativa, al no estar ajustado por instrucciones.
- No soporta modos de razonamiento explicito ni etiquetas think, propias de las variantes instruct de Qwen3.
- Sin capacidades de vision ni audio.
- Ejecucion optimizada sobre NPU Tensix mediante ttnn y tt-metal.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para cargarse directamente en NPU Tensix con ttnn, lo que permite ejecutar inferencia en aceleradores de Tenstorrent sin conversion adicional.
- Continuacion de texto y generacion libre en ingles y coreano: util para tareas de autocompletado, redaccion asistida o generacion de borradores donde no se requiere seguir instrucciones.
- Evaluacion de tecnicas de cuantizacion BFP: sirve como referencia para investigar el compromiso entre tamano (2,8 GB en BFP4 frente a 4,6 GB en BFP8) y calidad (KL de 0,04765 frente a 0,00126).
- Fine-tuning sobre base cuantizada: al ser un modelo base con licencia Apache 2.0, puede servir de punto de partida para ajuste supervisado en dominios concretos antes de desplegar en Tensix.
- Prototipado de pipelines de generacion en entornos con memoria limitada: la variante BFP4 reduce el peso a menos de 3 GB empaquetados, lo que facilita pruebas en equipos con recursos restringidos.
- Investigacion en eficiencia de hardware: permite medir el impacto real de bfloat4_b y bfloat8_b en la perplejidad y la divergencia KL sobre un modelo denso de 4B.
- Generacion de datos sinteticos en ingles y coreano: el modelo base puede producir texto de dominio general para aumentar datasets, con la cautela de que no sigue instrucciones.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente al modelo en BF16, no resultados de benchmarks estandar como MMLU o HumanEval.

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfloat4_b en atencion y MLP) | 2,822 | 0,04765 |
| BFP8 (bfloat8_b en atencion y MLP) | 4,639 | 0,00126 |

La KL se calcula sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante BFP4 ocupa 2,822 GB empaquetados y la BFP8 4,639 GB; en memoria del dispositivo Tensix el consumo dependera del empaquetado ttnn y de los buffers de activaciones.
- Hardware objetivo: NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge), no GPU convencionales.
- Cabe en GPU de consumo: no esta disenado para ello; el flujo documentado usa ttnn.open_device y memoria DRAM del dispositivo Tensix.
- Opciones de despliegue: transformers con device_map para la carga en bf16, y el stack ttnn/tt-metal para ejecucion en Tensix; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tensix-BFP4 | 4,41B | 32k (base) | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4,41B | 32k | bf16 original | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4,41B | 32k | bf16 y cuantizaciones de la comunidad | Apache 2.0 | Hugging Face |

La comparativa con otras cuantizaciones (GPTQ, AWQ, GGUF) no esta disponible en la informacion proporcionada; la model card remite a BENCHMARKS.md para una comparacion completa con rivales, pero ese contenido no se incluye aqui.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no soporta tool calling y no debe usarse como asistente conversacional sin ajuste previo.
- La cuantizacion BFP4 introduce una divergencia KL de 0,04765 frente a BF16, notablemente superior a la de BFP8 (0,00126); para tareas sensibles a la calidad conviene usar BFP8.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en otros idiomas del modelo base no esta medido.
- El modelo esta empaquetado para Tensix; fuera de ese hardware el flujo de ejecucion no esta garantizado y puede requerir conversion.
- Riesgo de alucinacion y sesgos heredados del preentrenamiento de Qwen3, no evaluados en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados.
- No se documentan limitaciones especificas de contexto mas alla de los 32k tokens del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- README upstream de Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
