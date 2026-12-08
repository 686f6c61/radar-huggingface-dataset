# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix es una cuantizacion del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs, especificamente empaquetada para su ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una distribucion de pesos optimizada para hardware NPU de Tenstorrent, con matrices cuantizadas en formato block floating point bfloat4_b (BFP4) y el resto de tensores en bf16 o float32.

El modelo hereda la arquitectura del Ling-3.0-tiny original, que segun las etiquetas de la model card corresponde a un diseno hibrido tipo "bailing_hybrid" con atencion lineal (KDA) y MLA (multi-head latent attention), ademas de capas MLP densas y expertos. La cuantizacion afecta a KDA, MLA, MLP denso, expertos y LM head, manteniendo el resto en precision superior.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Ling en hardware Tenstorrent sin depender de GPUs NVIDIA, con un peso empaquetado de 4.794 GB y una divergencia KL media de 0.0903 respecto a BF16 sobre 16.276 posiciones de texto en ingles y coreano. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (bailing_hybrid) con atencion KDA y MLA, MLP denso y expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en KDA, MLA, MLP denso, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible (evaluado en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para Tensix, con index y quant4.json) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny emplea una arquitectura hibrida etiquetada como "bailing_hybrid", que combina mecanismos de atencion lineal (KDA) con MLA (multi-head latent attention) y capas MLP densas junto con expertos. Esta distribucion busca equilibrar eficiencia computacional y capacidad de representacion en contextos largos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La contribucion de Xylolabs es la cuantizacion a BFP4 mediante su herramienta tensix-bfp-gptq, que empaqueta las matrices en formato block floating point bfloat4_b compatible con ttnn y tt-metal. La validacion se realiza comparando la salida cuantizada con BF16 sobre 16.276 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de KL medio de 1.5 veces la referencia Q4_K_M. El proceso incluye un reordenamiento especifico de las proyecciones q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23 para alinear los pares rotatorios con el empaquetado de Tensix.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation.
- Razonamiento y comprension de lenguaje natural, heredados del modelo base Ling-3.0-tiny.
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno.
- Capacidades multilingues limitadas segun la evaluacion realizada (ingles y coreano), sin listado oficial de idiomas.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Compatibilidad con Transformers 4.57.1 y flash-linear-attention 0.4.2 para ejecucion en CUDA.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Wormhole y Blackhole, lo que permite servir generacion de texto sin GPUs NVIDIA en entornos con aceleradores Tensix.
- Investigacion en cuantizacion BFP4: sirve como referencia para estudiar el impacto de block floating point de 4 bits en modelos hibridos con atencion lineal y MLA, comparando la KL media de 0.0903 frente a BF16.
- Generacion de texto en ingles y coreano: la evaluacion cubre ambos idiomas, por lo que es adecuado para aplicaciones bilingues en esos mercados con el chat template incluido.
- Prototipado de pipelines con Transformers: la model card incluye un ejemplo funcional con AutoModelForCausalLM y trust_remote_code, util para integrar el modelo en flujos de experimentation existentes.
- Benchmarking de hardware: permite medir throughput y latencia de un modelo hibrido cuantizado sobre Tensix frente a alternativas en GPU, usando los scripts pack_tensix.py y verify_grid.py.
- Educacion y divulgacion: al ser MIT y con scripts de empaquetado publicos, facilita demostraciones de inferencia en hardware alternativo y formacion en tecnicas de cuantizacion para NPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio a BF16 | 0.0903 |
| Posiciones evaluadas | 16.276 (WikiText-2 test y Wikipedia en coreano) |
| Limite de KL | 1.5 veces la referencia Q4_K_M |
| Tamano empaquetado | 4.794 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; el peso empaquetado para Tensix ocupa 4.794 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole, con soporte ttnn y tt-metal.
- GPU: la model card menciona ejecucion en CUDA con Transformers 4.57.1 y flash-linear-attention 0.4.2, pero no especifica modelos de GPU ni VRAM requerida.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix; Transformers con trust_remote_code para CUDA; scripts pack_tensix.py y verify_grid.py incluidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix | no disponible | no disponible | MIT | Tenstorrent Tensix |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | MIT | GPU (CUDA) |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0.0903 frente a BF16, lo que puede degradar la calidad en tareas sensibles a precision.
- La evaluacion de calidad se limita a 16.276 posiciones en ingles y coreano; no hay validacion en otros idiomas ni en tareas de razonamiento o codigo.
- El modelo esta empaquetado especificamente para Tensix; su uso en GPU requiere las dependencias CUDA/FLA originales y no aprovecha el empaquetado BFP4.
- El reordenamiento de q_b_proj y kv_a_proj_with_mqa en capas concretas exige que cualquier implementacion alinee los pares rotatorios con el orden de empaquetado; un error aqui rompe la equivalencia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero heredados del modelo base.
- Licencia MIT permite uso comercial, aunque el header Apache-2.0 del archivo de modelado original se mantiene y debe respetarse.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix/blob/main/LICENSE
