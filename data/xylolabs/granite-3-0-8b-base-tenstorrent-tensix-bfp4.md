# Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4

## Resumen

Granite 3.0 8B Base para Tenstorrent Tensix es una version cuantizada del modelo base `ibm-granite/granite-3.0-8b-base` de IBM, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (Wormhole y Blackhole). El modelo emplea formatos de coma flotante por bloques (block floating point) propietarios de la arquitectura Tensix, concretamente `bfloat4_b` y `bfloat8_b`, y los pesos se almacenan como tiles Tensix empaquetados en lugar de safetensors convencionales.

La relevancia de esta publicacion radica en que ofrece una via de despliegue de un LLM de 8.000 millones de parametros en hardware no-GPU de Tenstorrent, con dos niveles de cuantizacion (BFP4 y BFP8) que reducen el tamano empaquetado a 5,694 GB y 9,679 GB respectivamente. El repo incluye tambien una variante GGUF Q4_K_M para llama.cpp, lo que permite comparar el impacto de la cuantizacion Tensix frente a una cuantizacion estandar. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0 8B; detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento del repo no esta verificado y no debe inferirse) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y MLP), BFP8 (`bfloat8_b` en atencion y MLP), Q4_K_M (variante GGUF para llama.cpp) |
| Idiomas soportados | Ingles (segun metadatos); la evaluacion KL incluye texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) para TT-NN; GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base Granite 3.0 8B de IBM. No se ha reentrenado: los pesos originales en BF16 se transforman a formatos block floating point de Tensix, donde atencion y MLP usan `bfloat4_b` o `bfloat8_b` mientras el resto de capas permanecen en BF16/FP32. Los pesos resultantes se almacenan como tiles Tensix empaquetados, no como tensores safetensors estandar, y requieren `tensix-runner` (version `e4361257` o superior) para su ejecucion o `tensix-bfp-gptq` para desempaquetar a BF16.

La calidad de la cuantizacion se mide mediante divergencia KL respecto al modelo BF16 sobre 8.184 posiciones de texto en ingles y coreano: 0,05162 para BFP4, 0,00090 para BFP8 y 0,04580 para la variante Q4_K_M de llama.cpp. Estos valores indican que BFP8 es practicamente indistinguible del BF16 original, mientras que BFP4 y Q4_K_M introducen una degradacion moderada y comparable entre si. No se dispone de informacion sobre datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Granite 3.0 8B.
- Ejecucion nativa sobre aceleradores Tenstorrent Wormhole y Blackhole mediante TT-NN y `tensix-runner`.
- Dos niveles de precision seleccionables (BFP4 y BFP8) para ajustar memoria y fidelidad.
- Desempaquetado a BF16 para inspeccion o reutilizacion con `tensix-bfp-gptq`.
- Compatibilidad con llama.cpp a traves de la variante GGUF Q4_K_M publicada en un repo separado.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada (el modelo base es de texto y la model card no las menciona).

## Casos de uso

- Inferencia en hardware Tenstorrent Wormhole: el modelo esta empaquetado como tiles Tensix y se ejecuta directamente con `tensix-runner`, lo que permite desplegar un LLM de 8B en aceleradores no-GPU con un consumo de memoria empaquetada de 5,694 GB en BFP4.
- Evaluacion de cuantizacion block floating point: los datos de KL frente a BF16 (0,05162 en BFP4, 0,00090 en BFP8) permiten comparar el impacto de la cuantizacion Tensix frente a esquemas como Q4_K_M (0,04580) en tareas de generacion de texto en ingles.
- Prototipado en Blackhole (TT-QuietBox 2): aunque no hay resultados headline publicados para Blackhole, los pesos estan dirigidos a esa arquitectura y sirven para validar el stack TT-NN en esa plataforma.
- Generacion de texto base en ingles: al tratarse de un modelo base (no instruct), es adecuado para tareas de continuacion de texto, few-shot prompting y fine-tuning posterior en dominios especificos.
- Pipeline hibrido con llama.cpp: la disponibilidad de una variante GGUF Q4_K_M en un repo separado permite usar el mismo modelo base en CPU/GPU con llama.cpp y comparar resultados con la ejecucion Tensix.
- Investigacion sobre formatos Tensix: el repo incluye `tensix_pack.json` y `quant4.json`, utiles para estudiar el empaquetado de tiles y el desempaquetado a BF16 con `tensix-bfp-gptq`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son de divergencia KL respecto a BF16 sobre 8.184 posiciones de texto en ingles y coreano:

| Variante | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4-packed/`) | 5,694 | 0,05162 |
| Xylolabs BFP8 (`bfp8-packed/`) | 9,679 | 0,00090 |
| Xylolabs Q4_K_M (llama.cpp) | 4,943 | 0,04580 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el tamano empaquetado es de 5,694 GB (BFP4) y 9,679 GB (BFP8), y el repo completo ocupa 14,2 GB.
- GPU recomendadas: no aplica; el modelo esta dirigido a aceleradores Tenstorrent Wormhole y Blackhole, no a GPU NVIDIA/AMD.
- Cabe en consumer GPU: no es el objetivo del repo; para ejecucion en GPU/CPU se ofrece la variante GGUF Q4_K_M (4,943 GB) en un repositorio separado.
- Opciones de despliegue: `tensix-runner` (version `e4361257` o superior) para ejecucion nativa en Tensix; `tensix-bfp-gptq` para desempaquetar a BF16; llama.cpp mediante el repo GGUF Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs BFP4 (este repo) | No disponible (base Granite 3.0 8B) | No disponible | Tiles Tensix empaquetados | Apache 2.0 | Hugging Face, 47 descargas |
| Xylolabs BFP8 (este repo) | No disponible (base Granite 3.0 8B) | No disponible | Tiles Tensix empaquetados | Apache 2.0 | Hugging Face |
| Xylolabs Q4_K_M (llama.cpp) | No disponible (base Granite 3.0 8B) | No disponible | GGUF | Apache 2.0 | Repo separado en Hugging Face |
| `ibm-granite/granite-3.0-8b-base` | 8B (segun nombre del modelo) | No disponible | Safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- Modelo base (no instruct): no esta alineado para seguir instrucciones ni para conversacion; requiere prompting few-shot o fine-tuning.
- Idioma: los metadatos declaran solo ingles; la evaluacion KL incluye coreano, pero no se garantiza un rendimiento multilingue solido.
- Hardware especifico: los pesos empaquetados solo se ejecutan en Tenstorrent Wormhole/Blackhole con `tensix-runner` `e4361257`+; no son cargables directamente con transformers pese a la libreria declarada en el repo.
- Sin resultados headline en Blackhole: la model card indica explicitamente que ningun folder del repo tiene resultados headline en Blackhole (TT-QuietBox 2).
- Divergencia de cuantizacion: BFP4 y Q4_K_M introducen una KL media de ~0,05 frente a BF16, lo que puede degradar tareas sensibles a precision; BFP8 reduce esa divergencia a 0,00090.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Recuento de parametros no verificado: el propio repo advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
