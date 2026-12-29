# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4 es la version cuantizada en NVFP4 del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs el 18 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos, disenado para recibir texto e imagenes y generar texto, con una ventana de contexto de 1 millon de tokens.

La relevancia de esta version concreta reside en la cuantizacion: los pesos de los expertos enrutados se almacenan en FP4 E2M1 con escalas de bloque FP8 E4M3 (group_size=16), lo que reduce el peso total del repositorio a 65,62 GB distribuidos en 4 shards safetensors, frente al checkpoint nativo MXFP4 + BF16. El modelo base fue entrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition y pertenece a la familia Mistral 5 Preview.

Esta publicacion de Xylolabs esta pensada para despliegue eficiente en hardware NVIDIA Blackwell y Hopper: segun la model card, una sola GPU H200, B200 o DGX Spark de 128 GB puede servir el modelo con vLLM y el backend `Mistral5-NemoChonk-Preview`. El modelo conserva las capacidades del original: razonamiento con esfuerzo configurable, codigo, vision y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal; 28 capas MoE en el tronco, 1 capa MTP con 512 expertos por capa y 4 bloques FFN densos; atencion GDP y DSA |
| Parametros totales | 95,2B (95.2B) |
| Parametros activos | 6,7B (6.7B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 W4A4 y W4A16 (`compressed-tensors` `nvfp4-pack-quantized`, group_size=16); tambien disponibles GGUF, MLX-4bit, MLX-3bit, MLX-2bit y Strata |
| Idiomas soportados | Aproximadamente 50 segun la model card upstream; lista explicita no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | safetensors (4 shards, 65,62 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 95,2B parametros totales y 6,7B activos, lo que mantiene el coste de inferencia bajo pese al tamano total. La arquitectura concreta combina 28 capas MoE en el tronco con una capa MTP (multi-token prediction) que contiene 512 expertos, mas 4 bloques FFN densos. Incluye bloques de atencion GDP y DSA, routers de expertos, expertos compartidos y proyecciones latentes. Fue pretrainado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition y usa el tokenizador `n4-v6` con un vocabulario de aproximadamente 262.000 tokens.

La cuantizacion de Xylolabs sustituye los pesos de los expertos enrutados (las 28 capas MoE del tronco, la capa MTP y los 4 bloques FFN densos) por FP4 E2M1 con escalas de bloque FP8 E4M3 de tamano 16 y escalas globales de calibracion. Quedan en BF16 la torre de vision, los embeddings de tokens, la cabeza de salida, los bloques de atencion, los routers, las proyecciones latentes, las layer norms, los expertos compartidos y los pesos no-experto de MTP. El checkpoint tiene 65,62 GB y la cache de contexto para 32K consume unos 0,3 GB. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la informacion sobre metodo de alineacion del modelo base no disponible.

## Capacidades

- Generacion de texto con razonamiento con esfuerzo configurable (low, high, max; por defecto high).
- Entrada multimodal: texto e imagen en entrada, texto en salida.
- Generacion de codigo y resolucion de tareas logisticas en pipelines de desarrollo.
- Matematicas y razonamiento de multiples pasos, con modo extendido de pensamiento.
- Ventana de 1M tokens para documentos largos y sesiones agenticas extensas.
- Soporte de tool calling y function calling fitness para agentes.
- Multilingue: aproximadamente 50 idiomas segun la model card upstream (lista no disponible).
- Encaje en despliegues de produccion de alto volumen gracias a solo 6,7B parametros activos.

## Casos de uso

- Asistente de documentacion multimodal: ingesta de PDFs con graficos y tablas combinando entrada de imagen y los 1M tokens de contexto para responder preguntas sobre documentos completos.
- Agentes de codigo: integracion en pipelines de CI/CD con tool calling para ejecutar tareas de reparacion, refactorizacion y revision de parches usando el modo de razonamiento alto o max.
- Copilotos de atencion al cliente: sesiones multi-turno con contexto de 1M tokens que permiten recuperar el historial completo sin necesidad de truncar ni resumir.
- Analisis de imagenes en produccion: clasificacion, extraccion de informacion y descripcion de imagenes dentro de flujos de procesamiento documental.
- Traduccion y localizacion a gran escala: cobertura de un entorno de ~50 idiomas, aprovechando el tokenizador de ~262k tokens para reducir el coste por caracter.
- Razonamiento con coste controlado: modo low para tareas simples y high/max para tareas que requieren precision, permitiendo ajustar latencia por peticion.
- Investigacion local sobre frontier models: el checkpoint NVFP4 cabe en una H200/B200/DGX Spark y permite experimentar y afinar sin cluster.

## Benchmarks y rendimiento

La model card de Xylolabs presenta metricas de fidelidad de la cuantizacion medida en una NVIDIA H200 frente al checkpoint nativo MXFP4 + BF16, sobre WikiText-2, Mistral v15 chat y texto held-out en ingles/coreano con ventanas de 512 tokens.

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Media KL | Wiki Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 65,62 GB | 0,003309 | 0,002268 | 0,003373 | 0,002984 | 97,20% | 97,66% |
| Xylolabs W4A4_NVFP4 | 65,62 GB | 0,026479 | 0,017560 | 0,033938 | 0,025992 | 92,34% | 92,86% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso en disco del checkpoint NVFP4: 65,62 GB en 4 shards safetensors.
- Cache de contexto: aproximadamente 0,3 GB para una ventana de 32K tokens.
- GPU recomendadas por la model card: una NVIDIA H200, una B200 o una DGX Spark de 128 GB, ejecutando vLLM con el backend Mistral5-NemoChonk-Preview.
- El modelo base upstream indica que puede servirse en una sola H100 o H200 en FP8, por lo que el adaptador NVFP4 amplia la opcion a Blackwell con FP4 nativo.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) ni similares de 24-48 GB; el perfil minimo realista es un acelerador profesional o DGX Spark de 128 GB.
- Opciones de despliegue disponibles: vLLM (comando documentado en la model card con `--tokenizer-mode mistral --gpu-memory-utilization 0.8 --moe-backend humming`), GGUF y las variantes MLX para Apple Silicon.
- Latencia y throughput estimados no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face (NVFP4, GGUF, MLX, Strata) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Xylolabs NemoChonk-Nano-95B-A7B-Preview-GGUF | no disponible | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Xylolabs NemoChonk-Nano-95B-A7B-Preview-MLX-4bit | no disponible | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

No se dispone de datos sobre modelos comparables de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- Restricciones de uso: la licencia Mistral 5 Ecosystem Open-Weight License exige atribucion en NOTICE y puede imponer condiciones adicionales para uso comercial; consultar LICENSE.md antes de desplegar en produccion.
- La cuantizacion W4A4 introduce mayor desviacion que W4A16 (KL medio 0,026 frente a 0,003): conviene validar la variante adecuada segun la sensibilidad de la tarea.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se indican mitigaciones especificas en la model card.
- Uso no recomendado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- El modelo base es una version "Preview", lo que implica potenciales cambios en la version final.
- Los benchmarks publicados son solo de fidelidad de cuantizacion, no de capacidades de tarea; no hay comparativa publicada con otros modelos abiertos.
- El repo indica "Idiomas: no disponibles"; el numero exacto de idiomas soportados (~50) proviene solo de la model card upstream.
- El contenido de la ficha se basa en informacion del autor en Hugging Face y puede haber cambiado; el repositorio fue actualizado el 28 de diciembre de 2026.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-nvfp4/
- Repo de despliegue Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Variantes GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Repositorio del framework de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
