# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs, especificamente empaquetada para su ejecucion sobre las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una conversion de pesos orientada al hardware: los tensores se almacenan como tiles Tensix en formatos de bloque en punto flotante (block floating point, BFP), con bfloat4_b y bfloat8_b para distintas partes de la red, y se cargan mediante la herramienta tensix-runner.

El modelo base, Qwen2.5-7B-Instruct-1M, es un transformer decoder-only de 7.000 millones de parametros desarrollado por el equipo Qwen (Alibaba), afinado con instrucciones y extendido a una ventana de contexto de hasta 1 millon de tokens. Esta version hereda esas capacidades, pero su interes practico esta en el despliegue sobre aceleradores Tenstorrent, no en GPU convencionales: los pesos van en formato tile-packed y no son directamente cargables con Transformers sin un paso previo de desempaquetado a bf16.

La relevancia de esta ficha es doble: por un lado, documenta una ruta de despliegue alternativa (silicio Tenstorrent) para un modelo de contexto largo; por otro, permite evaluar el coste de la cuantizacion BFP4/BFP8 en terminos de divergencia KL respecto a bf16, dato que el autor publica de forma explicita y que es poco habitual en repositorios de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (denso), base Qwen2.5; pesos empaquetados como tiles Tensix (BFP) |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1.000.000 de tokens (modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto bf16; BFP8: atencion y MLP en bfloat8_b, resto bf16 |
| Idiomas soportados | en (declarado en la model card); el modelo base Qwen2.5 es multilingue, pero esta ficha solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados (tensix_pack.json, quant4.json); desempaquetables a bf16 para Transformers |

Datos adicionales de tamano y fidelidad:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4-packed | 6,269 | 0,03451 |
| bfp8-packed | 9,121 | 0,00154 |

La KL se mide sobre 16.184 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano).

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Qwen2.5 con 7.000 millones de parametros, afinado con instrucciones y con extension de contexto hasta 1 millon de tokens, segun el informe tecnico Qwen2.5-1M (arXiv:2501.15383). No hay informacion en la model card sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base; esos datos corresponden a la documentacion de Qwen y no se reproducen aqui.

La innovacion de esta publicacion no esta en el entrenamiento, sino en el formato de pesos. Xylolabs aplica cuantizacion de bloque en punto flotante (BFP) con un esquema GPTQ, segun se deduce de la referencia al repositorio tensix-bfp-gptq, y almacena los tensores como tiles Tensix compatibles con TT-NN y tt-metal. La atencion y las capas MLP se cuantizan por separado: en BFP4 la MLP baja a bfloat4_b mientras la atencion se mantiene en bfloat8_b; en BFP8 ambas bajan a bfloat8_b. El resto de tensores permanece en bf16. Los pesos empaquetados son identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas del afinado de Qwen2.5-7B-Instruct.
- Razonamiento de multiples pasos y respuesta a instrucciones complejas, con contexto de hasta 1M de tokens en el modelo base.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen2.5-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no documentado especificamente en esta model card).
- Capacidades multilingues del modelo base; la model card solo declara ingles para esta conversion.
- Ejecucion sobre NPU Tensix mediante tensix-runner; no esta pensado para inferencia directa en GPU sin desempaquetado.
- Desempaquetado a bf16 para su uso con Transformers mediante tensix_bfp.packed.

## Casos de uso

- Despliegue en hardware Tenstorrent: usar tensix-runner para ejecutar el modelo sobre NPU Tensix en entornos donde no se dispone de GPU NVIDIA, aprovechando el formato tile-packed nativo.
- Evaluacion de cuantizacion BFP: comparar la divergencia KL de BFP4 (0,03451) y BFP8 (0,00154) frente a bf16 para decidir que variante usar en produccion segun la tolerancia a la perdida de calidad.
- Procesamiento de documentos largos en ingles: el contexto de 1M tokens del modelo base permite resumir o consultar corpus extensos, aunque la cuantizacion BFP4 puede degradar la fidelidad en tareas de recuperacion precisa.
- Prototipado en entornos de bajo consumo: la variante BFP4 ocupa 6,269 GB empaquetados, lo que reduce los requisitos de memoria frente a los 9,121 GB de BFP8 y los ~14 GB de bf16.
- Investigacion en aceleradores alternativos: servir como caso de estudio de portabilidad de modelos LLM a silicio no NVIDIA mediante tt-metal y TT-NN.
- Generacion de codigo asistida en pipelines internos: usando la variante BFP8 para preservar mayor fidelidad, con el modelo base como referencia de calidad.
- Desempaquetado y uso en Transformers: convertir a bf16 con tensix_bfp.packed para integrar el modelo en frameworks estandar cuando no se dispone de hardware Tensix.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL respecto a BF16; no se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Variante | KL media a BF16 | Posiciones evaluadas | Corpus |
|---|---|---|---|
| bfp4-packed | 0,03451 | 16.184 | WikiText-2 test (ingles) + Wikipedia en coreano |
| bfp8-packed | 0,00154 | 16.184 | WikiText-2 test (ingles) + Wikipedia en coreano |

## Requisitos de hardware

- VRAM equivalente: la variante BFP4 ocupa 6,269 GB empaquetados y la BFP8 9,121 GB; a esto hay que sumar el espacio de activaciones y cache KV, que crece con la longitud de contexto.
- Hardware objetivo: NPU Tensix de Tenstorrent; requiere tensix-runner e4361257 o posterior.
- GPU convencionales: no es el destino de esta conversion; para usar en GPU hay que desempaquetar a bf16 (unos 14 GB de pesos) y cargar con Transformers.
- Despliegue: tensix-runner para Tensix; tensix_bfp.packed para desempaquetar; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (BFP4/BFP8) | 7B | 1M (base) | Tensix tiles BFP | Apache 2.0 | Hugging Face, requiere tensix-runner |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7B | 1M | safetensors bf16 | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF/AWQ de Qwen2.5-7B-Instruct | 7B | 32K-1M segun variante | GGUF, AWQ, GPTQ | Apache 2.0 | Hugging Face, llama.cpp/vLLM |

La comparativa de rendimiento en tareas no esta disponible en la informacion proporcionada; solo se dispone de la KL frente a bf16 para las dos variantes de este repositorio.

## Limitaciones y advertencias

- Los pesos no son cargables directamente con Transformers: estan en formato tile-packed y requieren tensix-runner o un desempaquetado previo a bf16.
- La variante BFP4 presenta una KL media de 0,03451 frente a bf16, lo que implica una degradacion medible; no se recomienda para tareas que exijan alta fidelidad sin evaluacion previa.
- La model card solo declara soporte de ingles, aunque el modelo base es multilingue; el comportamiento en otros idiomas no esta verificado para esta conversion.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en contextos largos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base Qwen2.5.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial.
- Dependencia de una version concreta de tensix-runner (e4361257 o posterior); versiones anteriores pueden no cargar los pesos.
- El repositorio elimino las carpetas desempaquetadas (bfp4/, bfp8/) el 2026-12-12; solo quedan las tile-packed.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
