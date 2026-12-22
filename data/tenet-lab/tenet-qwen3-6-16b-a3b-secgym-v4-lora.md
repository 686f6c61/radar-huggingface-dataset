# tenet-lab/Tenet-Qwen3.6-16B-A3B-SecGym-v4-LoRA

## Resumen

Tenet-Qwen3.6-16B-A3B-SecGym-v4-LoRA es un adaptador LoRA (PEFT) publicado por tenet-lab sobre el modelo base Qwen/Qwen3.6-35B-A3B, orientado a generacion de parches de codigo de seguridad, razonamiento sobre vulnerabilidades y salidas concisas con etiquetas think. El adaptador se distribuye bajo licencia Apache-2.0 y esta pensado para usarse junto con los pesos cuantizados GGUF del proyecto (Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF), que el autor comercializa como variante compacta de 16B activos 3B (MoE) para entornos con presupuesto de VRAM reducido.

El modelo resuelve un nicho concreto: asistencia a desarrolladores y equipos de AppSec en la revision y reparacion de codigo vulnerable, con un esquema de evaluacion propio (SecGym-Eval, metrica Paired-SAFE) que mide tanto la correccion del parche como la ausencia de regresiones de seguridad. Su relevancia actual radica en que es un adaptador abierto, ligero y compatible con llama.cpp, lo que permite desplegarlo en estaciones de trabajo con 16-32 GB de VRAM o incluso en Mac, sin depender de APIs propietarias.

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni sobre el proceso de entrenamiento del adaptador mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.6-35B-A3B (MoE, segun nomenclatura A3B del modelo base) |
| Parametros totales | No disponible (el identificador del repo indica 16B-A3B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | No disponible en la model card; los perfiles de despliegue sugieren 4K-32K segun VRAM |
| Tipos de cuantizacion | Adaptador en f16 GGUF para llama.cpp; pesos base en Q4_K_M y otras variantes GGUF del repo companero |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (safetensors) y GGUF (adaptador f16 para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (PEFT) acoplado al modelo base Qwen/Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) cuya nomenclatura indica aproximadamente 35B parametros totales con ~3B activos. El adaptador no modifica la arquitectura del base: se aplica sobre las capas existentes y se sirve junto a los pesos cuantizados del proyecto Tenet v4, que el autor distribuye como variante compacta de 16B.

El entrenamiento del adaptador se enmarca en el proyecto SecGym, orientado a tareas de seguridad de codigo (generacion de parches, razonamiento sobre vulnerabilidades) y a la produccion de respuestas concisas con etiquetas think. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Se mencionan dos publicaciones asociadas (Tenet v4 Paper y Systems Report) con DOI en Zenodo, que probablemente contienen esos detalles, pero no se han podido consultar en la informacion disponible.

Como innovacion tecnica destacable, el proyecto incluye kernels CUDA y Metal para MoE (compact-moe, quant-snap-lancet), recetas de compresion REAP y un benchmark propio (SecGym-Eval) con metrica Paired-SAFE que evalua pares de parche vulnerable/parche seguro.

## Capacidades

- Generacion de parches de codigo de seguridad y correccion de vulnerabilidades.
- Razonamiento sobre vulnerabilidades (analisis estatico asistido, explicacion de fallos).
- Salidas concisas con etiquetas think (modo de razonamiento terse).
- Generacion de texto general heredada del modelo base Qwen3.6.
- Compatibilidad con llama.cpp mediante adaptador GGUF f16 y con PEFT/Transformers.
- Soporte de despliegue en configuraciones con offload de capas a GPU (-ngl 99) y cache KV cuantizada (q8_0, f16).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatizada de pull requests de seguridad: el adaptador se integra en un gate de PR (el proyecto menciona "Edere PR Gate") para detectar vulnerabilidades y proponer parches antes de fusionar codigo, aprovechando su entrenamiento especifico en tareas SecGym.
- Generacion de parches en pipelines de CI/CD: con llama-server y el adaptador GGUF, se puede exponer un endpoint local que reciba un diff vulnerable y devuelva un parche candidato, sin enviar codigo sensible a APIs externas.
- Analisis de vulnerabilidades en entornos air-gapped: el proyecto enfatiza despliegues aislados; el adaptador y los GGUF permiten ejecutar el modelo en redes sin salida a Internet, adecuado para auditorias de codigo propietario.
- Asistente de AppSec para desarrolladores: integrado en el IDE o en un chat interno, el modelo explica por que un fragmento de codigo es vulnerable y sugiere la correccion, con respuestas concisas gracias al modo terse.
- Evaluacion comparativa de parches: usando la metrica Paired-SAFE del benchmark SecGym-Eval, los equipos pueden medir si un parche generado elimina la vulnerabilidad sin introducir regresiones, como paso previo a la revision humana.
- Despliegue en estaciones de trabajo con VRAM limitada: los perfiles Strata (16, 24, 32 y 64 GB) permiten ajustar ctx_size, batch y tipo de cache KV para ejecutar el modelo en GPUs consumer o en Mac con Metal.
- Formacion y concienciacion en seguridad: el modelo puede generar ejemplos de codigo vulnerable y su version segura para materiales de formacion interna.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| SecGym pass@4 | 87.5% |
| SecGym vuln_pass@4 | 83.3% |
| Paired-SAFE | 100.0% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de referencia. Los datos anteriores proceden de la evaluacion propia del autor (SecGym-Eval) y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repo companero de pesos cuantizados indica 9.7 GiB para la variante Qwen3.6-16B Compact, y los perfiles Strata cubren presupuestos de 16, 24, 32 y 64 GB.
- GPU recomendadas: no especificadas por el autor; los perfiles de 16-64 GB sugieren GPUs consumer de gama alta (RTX 4090 24 GB, RTX 5090) y profesionales (A100 40/80 GB, H100) segun el contexto deseado.
- Cabe en GPU consumer: si, segun los perfiles Strata (16 GB con ctx 4096 y cache q8_0; 24 GB con ctx 8192).
- Opciones de despliegue: llama.cpp (llama-server con --lora), PEFT + Transformers, y el CLI tenet-lab (tenet fit, tenet inspect, tenet compact) para dimensionar VRAM.
- Latencia y throughput: no disponibles. El proyecto menciona kernels CUDA y Metal para MoE, pero no publica cifras de rendimiento en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-16B-A3B-SecGym-v4-LoRA | Adaptador sobre base 35B-A3B (16B segun nombre, no verificado) | No disponible (4K-32K segun perfil) | SecGym pass@4 87.5%; Paired-SAFE 100% | Apache-2.0 | Hugging Face (12 descargas) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos (segun nomenclatura) | No disponible | No disponible | No disponible | Hugging Face |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B-A3B (segun nombre) | No disponible | No disponible | No disponible | Hugging Face (9.7 GiB) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (adaptadores LoRA de seguridad de codigo) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; en tareas de generacion de parches, cualquier salida debe revisarse antes de aplicarse a produccion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto maximo depende del perfil de despliegue (4K en 16 GB, 32K en 64 GB).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.6-35B-A3B tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- El recuento de parametros no esta verificado y el tamano del repo es 0.0 GB, lo que sugiere que los pesos del adaptador no estan materializados en el repositorio o se distribuyen por otra via; conviene comprobar la integridad de los ficheros antes de desplegar.
- Los benchmarks proceden del propio autor (SecGym-Eval) y no han sido replicados de forma independiente.
- El modelo tiene muy baja adopcion (12 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la comunidad y el soporte son limitados.
- El adaptador requiere emparejarse con los pesos base correctos; usar una cuantizacion distinta a la prevista puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-SecGym-v4-LoRA
- Repo companero GGUF: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Coleccion Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- GitHub SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
