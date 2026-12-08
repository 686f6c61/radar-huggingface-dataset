# Xylolabs/gemma-4-E4B-Tensix-BFP8

## Resumen

Gemma-4-E4B-Tensix-BFP8 es una cuantizacion del modelo base google/gemma-4-E4B realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo emplea block floating point (BFP) en lugar de los formatos de punto flotante convencionales, con pesos cuantizados a bfloat8_b (BFP8) en las capas de atencion y MLP mientras el resto de tensores permanece en bf16. Se distribuye en un repositorio que tambien incluye una variante BFP4 mas agresiva.

El modelo conserva la arquitectura del Gemma 4 E4B original, un transformer multimodal con pipeline any-to-any y 8.667.245.130 parametros totales segun los metadatos de safetensors. La cuantizacion se valida mediante divergencia KL frente a BF16 sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que empaqueta pesos especificamente para el backend tt-metal/ttnn de Tenstorrent, un ecosistema de aceleradores alternativo a GPU. El repositorio pesa 25,3 GB y esta licenciado bajo Apache 2.0, lo que facilita su adopcion en entornos de investigacion y produccion sobre hardware Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-E4B); pesos empaquetados para Tensix (ttnn TILE_LAYOUT) |
| Parametros totales | 8.667.245.130 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16); BFP4 (bfloat4_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (la validacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json y pack_tensix.py); compatible con transformers y ttnn |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B es un transformer multimodal con pipeline any-to-any, segun los tags del repositorio. Los pesos aqui publicados no son un reentrenamiento: son una cuantizacion post-entrenamiento (PTQ) del modelo original, realizada con la herramienta tensix-bfp-gptq de Xylolabs. La innovacion tecnica es el uso de block floating point (BFP), un formato en el que un bloque de valores comparte un exponente comun, lo que reduce el coste de almacenamiento y computo en las NPU Tensix sin abandonar del todo la representacion de punto flotante.

La cuantizacion afecta a las capas de atencion y MLP (bfloat8_b o bfloat4_b) y deja el resto de tensores en bf16. La calidad se mide con divergencia KL media frente a BF16 sobre 8.176 posiciones de texto en ingles y coreano: 0,00186 para BFP8 y 0,05101 para BFP4. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO, ya que la model card no lo detalla.

## Capacidades

- Generacion de texto autoregresiva (modelo preentrenado, sin plantilla de chat).
- Capacidades multimodales heredadas del modelo base (pipeline any-to-any), aunque la model card no detalla que modalidades concretas cubre.
- Compatibilidad con el ecosistema transformers mediante AutoModelForCausalLM y AutoTokenizer.
- Ejecucion nativa en NPU Tensix mediante ttnn, con conversion de tensores a TILE_LAYOUT y memoria DRAM.
- Soporte de dos niveles de compresion (BFP8 y BFP4) con scripts de empaquetado y verificacion incluidos.
- No se documentan tool calling, function calling, modo thinking ni soporte de agentes en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para Wormhole y Blackhole, por lo que permite ejecutar Gemma 4 E4B en aceleradores Tensix sin recompilar pesos.
- Investigacion en cuantizacion BFP: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la fidelidad numerica frente a BF16.
- Generacion de texto en entornos con restricciones de memoria: la variante BFP8 ocupa 11,337 GB empaquetados y BFP4 9,365 GB, frente a los 25,3 GB del repositorio completo.
- Evaluacion comparativa de formatos: la tabla de KL permite decidir entre BFP8 (mayor fidelidad) y BFP4 (menor huella) segun el caso.
- Prototipado multimodal: al conservar el pipeline any-to-any del modelo base, sirve para experimentar con tareas que combinan modalidades, sujeto a verificacion empirica.
- Pipelines de inferencia con transformers: el snippet de la model card permite cargar la variante BFP8 con dtype bfloat16 y device_map auto en GPU convencional, util para comparar contra la ejecucion en Tensix.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP; resto bf16 | 9,365 | 0,05101 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP; resto bf16 | 11,337 | 0,00186 |

La validacion KL cubre 8.176 posiciones de WikiText-2 (test) y Wikipedia en coreano, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo pesa 25,3 GB, la carpeta BFP8 11,337 GB y la BFP4 9,365 GB.
- GPU recomendadas: no especificadas; el snippet de la model card usa device_map auto con dtype bfloat16, lo que sugiere que puede cargarse en GPU con memoria suficiente para los pesos en bf16.
- Cabe en GPU de consumo: no confirmado; la variante BFP8 empaquetada (11,337 GB) es compatible en tamano con GPU de 16 GB o mas, pero la model card no lo garantiza.
- Despliegue: transformers (AutoModelForCausalLM), ttnn/tt-metal para Tensix, scripts pack_tensix.py y verify_grid.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tensix-BFP8 | 8.667.245.130 | no disponible | Apache 2.0 | Hugging Face | Cuantizacion BFP8/BFP4 para Tensix |
| google/gemma-4-E4B (base) | no disponible en la informacion | no disponible | Apache 2.0 (segun la model card) | Hugging Face | Modelo original en BF16 |
| Referencia Q4_K_M | no disponible | no disponible | no disponible | no disponible | Usada como umbral de KL en la validacion |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo preentrenado: no tiene plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional.
- La cuantizacion introduce divergencia numerica frente a BF16; la variante BFP4 tiene un KL medio de 0,05101, muy superior al 0,00186 de BFP8.
- La validacion KL solo cubre ingles y coreano; el comportamiento en otros idiomas no esta documentado.
- No se detallan sesgos conocidos ni tasas de alucinacion en la model card.
- El uso esta limitado a Apache 2.0; los cambios respecto al modelo base se listan en NOTICE.
- La ejecucion en Tensix requiere el stack tt-metal/ttnn y seguir los scripts de empaquetado; no es un despliegue plug-and-play en GPU convencional.
- No se documentan requisitos minimos de hardware ni latencias, lo que dificulta planificar produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE en el repositorio de Hugging Face
