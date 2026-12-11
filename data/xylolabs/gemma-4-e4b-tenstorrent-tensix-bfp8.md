# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8

## Resumen

Esta ficha describe una cuantizacion del modelo google/gemma-4-E4B realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Se trata de una version con pesos cuantizados en formato de coma flotante por bloques (block floating point, BFP), en dos variantes: BFP8 (bfloat8_b en las capas de atencion y MLP) y BFP4 (bfloat4_b en las mismas capas), manteniendo el resto de tensores en bf16. El modelo base es un modelo multimodal any-to-any de la familia Gemma 4, con 8.667.245.130 parametros totales segun los safetensors publicados.

El interes de esta publicacion es doble. Por un lado, demuestra un flujo de cuantizacion BFP orientado a hardware NPU de Tenstorrent, con artefactos empaquetados en tiles Tensix (carpetas `*-packed/`) listos para cargar con tensix-runner. Por otro, publica metricas de divergencia KL respecto a BF16 sobre 8.176 posiciones de texto en ingles y coreano, lo que permite evaluar la perdida de calidad de forma objetiva: KL medio de 0,00186 para BFP8 y 0,05101 para BFP4, ambas por debajo del limite declarado de 1,5 veces la referencia Q4_K_M.

Es relevante para quienes despliegan modelos Gemma sobre hardware Tenstorrent o quieren estudiar el impacto de la cuantizacion BFP en modelos multimodales de ~8,7 mil millones de parametros. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E4B; no se detalla la variante interna en la model card) |
| Parametros totales | 8.667.245.130 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en atencion y MLP; resto en bf16; variantes empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp8/`, `bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B, un modelo multimodal any-to-any de la familia Gemma 4 (informe tecnico arXiv:2607.02770). Esta publicacion no entrena el modelo: cuantiza los pesos de atencion y MLP a formatos de coma flotante por bloques propios del hardware Tensix, dejando el resto de tensores en bf16. La cuantizacion se realiza con la herramienta tensix-bfp-gptq de Xylolabs, que produce tensores compatibles con ttnn (`bfloat4_b`, `bfloat8_b`) y con layout TILE.

Los artefactos se distribuyen en cuatro carpetas: dos con los pesos en formato de rejilla (`bfp4/`, `bfp8/`) y dos empaquetados como bytes de tile Tensix (`bfp4-packed/`, `bfp8-packed/`), que cargan con tensix-runner 1cd8d64 o posterior. Segun la model card, los valores empaquetados son identicos a los de la carpeta de rejilla salvo el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision de la carpeta de rejilla aplican tambien a la empaquetada. Los tamanos empaquetados son 9.365 GB (BFP4), 11.775 GB (BFP4 packed), 11.337 GB (BFP8) y 13.720 GB (BFP8 packed). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y continuacion de texto: la model card indica que se trata del modelo preentrenado, sin plantilla de chat.
- Capacidades multimodales any-to-any heredadas del modelo base (pipeline declarado: any-to-any), aunque la model card no detalla que modalidades concretas cubre esta cuantizacion.
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Carga y ejecucion en transformers con `AutoModelForCausalLM` en bf16 (carpeta `bfp8/`).
- Empaquetado y verificacion de tensores en tiles Tensix mediante `pack_tensix.py` y `verify_grid.py`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la evaluacion KL cubre ingles y coreano.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de Gemma 4 E4B en aceleradores Tenstorrent: cargar la carpeta `bfp8-packed/` con tensix-runner para ejecutar inferencia en Wormhole o Blackhole sin pasar por GPU, aprovechando el formato nativo de tile del hardware.
- Evaluacion de cuantizacion BFP en produccion: comparar la divergencia KL de BFP8 (0,00186) y BFP4 (0,05101) frente a BF16 para decidir que variante usar segun la tolerancia de calidad del caso de uso.
- Investigacion sobre formatos de coma flotante por bloques: usar las cuatro carpetas publicadas como referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b en un modelo multimodal de ~8,7 mil millones de parametros.
- Prototipado en transformers: cargar la carpeta `bfp8/` con `AutoModelForCausalLM` en bf16 y `device_map="auto"` para validar continuaciones de texto antes de portar el modelo a la NPU.
- Pipeline de empaquetado y verificacion: integrar `pack_tensix.py` y `verify_grid.py` en un flujo de CI para comprobar que los tensores empaquetados coinciden con los de la carpeta de rejilla antes de desplegar.
- Benchmarking de hardware NPU frente a GPU: usar las metricas KL publicadas y los tamanos de las cuatro carpetas para comparar coste de memoria y perdida de calidad entre BFP4 y BFP8 en el mismo modelo base.
- Experimentacion con modelos any-to-any en entornos de bajos recursos: la variante BFP4 empaquetada ocupa 9.365 GB, lo que facilita su alojamiento en memorias DRAM de NPU mas ajustadas que las necesarias para bf16.

## Benchmarks y rendimiento

La model card publica unicamente divergencia KL respecto a BF16 sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 9.365 | 0.05101 |
| Xylolabs BFP4 packed (`bfp4-packed/`) | 11.775 | 0.05101 |
| Xylolabs BFP8 (`bfp8/`) | 11.337 | 0.00186 |
| Xylolabs BFP8 packed (`bfp8-packed/`) | 13.720 | 0.00186 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 9.365 GB para BFP4, 11.337 GB para BFP8, 11.775 GB para BFP4 packed y 13.720 GB para BFP8 packed (tamanos de fichero indicados en la model card).
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole, mediante tt-metal y ttnn.
- GPU: no se especifican GPU recomendadas; la carga en transformers se hace en bf16 con `device_map="auto"`, lo que requiere memoria suficiente para los pesos en bf16 (el repo completo ocupa 33,1 GB).
- Cabe en GPU de consumo: no disponible; no se indica que las variantes BFP sean ejecutables en GPU de consumo, ya que estan pensadas para Tensix.
- Opciones de despliegue: tensix-runner 1cd8d64 o posterior para las carpetas empaquetadas; transformers con `AutoModelForCausalLM` para la carpeta `bfp8/`; ttnn para cargar tensores individuales en la NPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8 (esta ficha) | 8.667.245.130 | no disponible | BFP8 / BFP4 para Tensix | Apache 2.0 | Hugging Face, 171 descargas |
| google/gemma-4-E4B (modelo base) | no disponible en la informacion | no disponible | bf16 original | Apache 2.0 segun la model card | Hugging Face |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria; la unica metrica publicada es la divergencia KL frente a BF16.

## Limitaciones y advertencias

- Es el modelo preentrenado: continua texto y no incluye plantilla de chat, por lo que no esta ajustado para dialogos directos sin un post-entrenamiento adicional.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,05101 frente a BF16, muy superior a la de BFP8 (0,00186); para tareas sensibles a la precision conviene usar BFP8.
- La evaluacion KL se limita a 8.176 posiciones de texto en ingles y coreano; no cubre otras modalidades ni otros idiomas, pese a que el pipeline declarado es any-to-any.
- Las variantes empaquetadas requieren tensix-runner 1cd8d64 o posterior y hardware Tensix; no son portables a GPU sin conversion.
- La model card no detalla sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El repo completo ocupa 33,1 GB; conviene descargar solo la carpeta necesaria con `--include` para evitar transferencias innecesarias.
- No se han publicado resultados de benchmarks de tareas, por lo que no es posible evaluar la calidad en codigo, matematicas o razonamiento mas alla de la divergencia KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4 (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/LICENSE
