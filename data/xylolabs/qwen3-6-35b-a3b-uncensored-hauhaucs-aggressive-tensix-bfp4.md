# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 es una cuantizacion en formato de coma flotante por bloques (BFP4, `bfloat4_b`) de un fine-tune sin censura de Qwen3.6-35B-A3B, orientada a la ejecucion en aceleradores Tenstorrent Tensix (NPU) mediante la pila `tt-metal`/`ttnn`. El modelo parte de HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, que a su vez deriva de Qwen/Qwen3.6-35B-A3B; el autor ha de-cuantizado el GGUF Q8_K_P de HauhauCS, lo ha remapeado a los nombres y layout de tensores del modelo base y lo ha vuelto a cuantizar con GPTQ y una busqueda de exponente por bloque.

La arquitectura es `qwen3_5_moe` (MoE), con 35B de parametros totales y unos 3B activos por token segun la nomenclatura A3B del nombre. El checkpoint es solo texto: no incluye torre de vision ni capa MTP, y debe cargarse con `AutoModelForCausalLM`. La relevancia actual radica en que es una de las pocas publicaciones que ofrece pesos BFP4 listos para hardware Tenstorrent con metricas de fidelidad frente al modelo de referencia (KL media de 0,0497 y top-1 del 89,90 % sobre 8.188 posiciones de texto en ingles y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (`qwen3_5_moe`), transformer con mezcla de expertos |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun sufijo A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en proyecciones de atencion y expertos; bf16 en embedding, LM head, normas y gate del experto compartido |
| Idiomas soportados | no disponible (la evaluacion cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 69,3 GB |
| Metodo de cuantizacion | GPTQ con busqueda de exponente por bloque |
| Hardware objetivo | Tenstorrent Tensix (Blackhole/Wormhole) via tt-metal/ttnn |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de la familia Qwen3.5, con atencion clasica en 10 capas y capas Gated DeltaNet (atencion lineal con estado recurrente) en 30 capas. Los tensores cuantizados a `bfloat4_b` incluyen las proyecciones q, k, v y o de las capas de atencion, las proyecciones q, k, v, z, a, b y output de las capas Gated DeltaNet, y las proyecciones gate, up y down de los expertos enrutados y del experto compartido en 40 capas. El gate del experto compartido, el embedding, el LM head y las normas permanecen en bf16.

No hay informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO. El fine-tune sin censura se atribuye a HauhauCS, que segun la model card elimina los rechazos del modelo base; el autor de esta cuantizacion no aporta detalles adicionales del proceso de ajuste. La innovacion tecnica destacable es el propio esquema BFP4 con exponente por bloque, pensado para las unidades de coma flotante por bloques de los NPU Tensix, junto con el pipeline de conversion desde GGUF Q8_K_P a safetensors con nombres de tensor del modelo base.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles y coreano como minimo.
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen3.6, sin evaluacion especifica publicada en esta ficha.
- Generacion de codigo: no documentada en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles como lista; la evaluacion de fidelidad usa texto en ingles y coreano.
- Sin censura: el fine-tune elimina los rechazos del modelo base, por lo que no aplica filtrado de contenido.
- Sin vision: el checkpoint es solo texto; no hay torre de vision.
- Sin MTP: no incluye capa de prediccion multi-token.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el modelo esta disenado para ejecutarse en NPU Tensix (Blackhole/Wormhole) con `tt-metal`/`ttnn`, aprovechando el formato BFP4 para reducir el ancho de banda de memoria frente a bf16.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de fidelidad de BFP4 frente a Q4_K_M (KL media 0,0497 frente a 0,0421) en pipelines de investigacion sobre compresion de pesos.
- Generacion de texto sin filtrado para investigacion: util en estudios sobre comportamiento de modelos sin tuning de rechazo, siempre que se anadan salvaguardas propias.
- Prototipado de MoE en hardware no NVIDIA: permite validar cargas de trabajo MoE de 35B con ~3B activos en entornos Tenstorrent, donde no hay soporte nativo de GGUF.
- Experimentos de atencion lineal: las 30 capas Gated DeltaNet permiten estudiar el comportamiento de modelos hibridos atencion/estado recurrente en contextos largos, aunque la longitud de contexto no esta documentada.
- Pipeline de conversion GGUF a safetensors: el flujo de-cuantizacion, remapeo y recuantizacion documentado puede reutilizarse para portar otros fine-tunes publicados solo en GGUF a formatos compatibles con transformers.

## Benchmarks y rendimiento

| Cuantizacion | Tamano (GB) | KL media a referencia | Top-1 (%) |
|---|---:|---:|---:|
| hletrd BFP4 (este modelo) | 20,991 | 0,04970 | 89,90 |
| llama.cpp Q4_K_M (propio) | no disponible | 0,0421 | no disponible |
| HauhauCS Q4_K_M | no disponible | 0,0269 (inferido: 0,0497/1,84) | no disponible |

La evaluacion de KL y top-1 cubre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano) como texto plano. El Q4_K_M propio se genero con llama.cpp v0.9.0 sin importance matrix. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 69,3 GB en safetensors; el autor reporta un tamano de 20,991 GB para la cuantizacion BFP4, aunque el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no aplica de forma nativa; el hardware objetivo son NPU Tenstorrent Tensix (Blackhole/Wormhole). Para GPU convencionales no hay guia de despliegue publicada.
- Cabe en GPU consumer: no disponible; el formato BFP4 no es soportado por CUDA sin conversion previa a otro esquema de cuantizacion.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `dtype="bfloat16"` (segun el quickstart); pila `tt-metal`/`ttnn` para Tenstorrent. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4 Tensix) | 35B totales / ~3B activos | no disponible | KL 0,0497; top-1 89,90 % | Apache 2.0 | Hugging Face (safetensors) |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / ~3B activos | no disponible | KL 0,0269 (Q4_K_M, inferido) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | referencia bf16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura: no tiene tuning de rechazo y no rechaza prompts; es responsabilidad del despliegue anadir salvaguardas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un fine-tune sin censura, la probabilidad de respuestas inventadas en dominios sensibles puede aumentar.
- Perdida de fidelidad por cuantizacion: KL media de 0,0497 frente a la referencia, 1,18 veces la de Q4_K_M propio y 1,84 veces la de Q4_K_M de HauhauCS.
- Solo texto: no hay torre de vision, por lo que no se puede usar para tareas image-text-to-text pese al tag del repo.
- Sin capa MTP: no se puede usar decodificacion especulativa multi-token con este checkpoint.
- Sin BF16 de referencia: el checkpoint de-cuantizado del que se parte no tiene publicacion oficial en BF16.
- Hardware restringido: el formato BFP4 esta pensado para Tenstorrent Tensix; en GPU convencionales requiere conversion y no hay guia publicada.
- Longitud de contexto e idiomas soportados no documentados.
- Recuento de parametros no verificado: no se debe inferir tamano de pesos ni VRAM a partir de el.
- Marcas registradas: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4
- Modelo base (fine-tune sin censura): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de referencia del quickstart: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
