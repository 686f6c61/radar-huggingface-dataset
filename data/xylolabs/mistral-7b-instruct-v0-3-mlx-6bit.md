# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo instruct de Mistral AI, `mistralai/Mistral-7B-Instruct-v0.3` (commit `c170c708c41d`), publicada por Xylolabs para ejecucion en Apple Silicon. Emplea cuantizacion afin de 6 bits con un promedio de 6,57 bits por peso y un tamano de repositorio de 6,0 GB, distribuido en dos ficheros safetensors.

El proposito de esta publicacion es ofrecer una alternativa de pesos reducidos que conserve fidelidad respecto al modelo BF16 original: los pesos de atencion y MLP se cuantizan a 6 bits con tamano de grupo 64 mediante OBS/GPTQ, mientras que embeddings y LM head mantienen 8 bits y las RMSNorm siguen en BF16.

Es relevante para desarrolladores que despliegan modelos de 7B en Macs con Apple Silicon sin acceso a GPU dedicada, donde MLX aprovecha la memoria unificada y la cuantizacion de 6 bits reduce el peso de 14,5 GB (BF16) a unos 5,96 GB, con una divergencia KL de 0,001894 frente al original en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-v0.3) |
| Parametros totales | 7B (no verificado en esta publicacion) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin de 6 bits (grupo 64) en proyecciones de atencion y MLP; 8 bits en embeddings y LM head; BF16 en RMSNorm |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `mistralai/Mistral-7B-Instruct-v0.3`, un transformer decoder-only derivado de Mistral-7B-v0.3 con ajuste instruct. Frente a v0.2, la version v0.3 amplia el vocabulario a 32.768 tokens, adopta el tokenizador v3 y anade soporte de function calling.

Esta publicacion no entrena el modelo desde cero, sino que cuantiza los pesos del original BF16 con cuantizacion afin por grupos de 64 elementos usando OBS/GPTQ. Segun la tabla de precision, las proyecciones de atencion (`q/k/v/o_proj`) y de MLP (`gate/up/down_proj`) se almacenan en 6 bits, los embeddings y la LM head en 8 bits y las capas RMSNorm permanecen en BF16. El author no documenta el regimen de entrenamiento del modelo base (tokens, composicion de datos ni metodos de alineamiento como RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion en modo instruct.
- Soporte de function calling y tool calling heredado de Mistral-7B-Instruct-v0.3.
- Razonamiento multi-paso y uso como base para agentes en pipelines.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Ejecucion especifica sobre Apple Silicon mediante la libreria MLX y `mlx-lm`.

## Casos de uso

- Asistentes locales en Mac con Apple Silicon: el modelo puede ejecutarse con `mlx-lm` aprovechando la memoria unificada, lo que permite conversaciones generativas sin GPU dedicada.
- Automatizacion de flujos de codigo en escritorio: al soportar function calling, puede integrarse en agentes locales que invoquen herramientas o scripts de desarrollo.
- Prototipado de chatbots internos: la version 6 bits mantiene una fidelidad de tokens top-1 del 97,90 por ciento en WikiText-2, adecuada para validar conversaciones antes de desplegar.
- Generacion aumentada por recuperacion (RAG) en entornos personales o equipos pequenos: el tamano de 6,0 GB permite mantener el contexto junto a un indice vectorial en memoria.
- Analisis y resumen de documentos tecnicos en local, sin enviar datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: sirve como punto intermedio entre 8 bits y 4 bits para estudiar el compromiso entre calidad (KL de 0,001894) y tamano (5,957 GB).
- Investigacion en tecnicas de cuantizacion OBS/GPTQ sobre MLX: disponible como referencia reproducible con los pesos safetensors publicados.

## Benchmarks y rendimiento

La model card incluye metricas de divergencia KL y acuerdo top-1 frente a Mistral-7B-Instruct-v0.3 BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,701 | 0,000540 | 98,60 | 0,000732 | 98,65 | 6/7 |
| Xylolabs MLX 6-bit | 5,957 | 0,001894 | 97,90 | 0,002579 | 97,77 | 6/7 |
| Xylolabs MLX 4-bit | 4,203 | 0,021049 | 93,50 | 0,025143 | 93,57 | 6/7 |
| Xylolabs MLX 3-bit | 3,390 | 0,102687 | 86,45 | 0,133357 | 84,07 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 6,0 GB solo para los pesos en 6 bits; con cache KV y overhead de ejecucion conviene disponer de 8 GB o mas.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA u otros aceleradores.
- Cabe en equipos consumer Apple con 8-16 GB de memoria unificada, siempre que el resto del sistema deje margen.
- Despliegue: `mlx-lm` (`pip install -U mlx-lm` y `mlx_lm.generate`). No aplica vLLM, TGI ni llama.cpp con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit | 7B | no disponible | apache-2.0 | safetensors MLX 6 bits | HF, 876 descargas |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit | 7B | no disponible | apache-2.0 | safetensors MLX 4 bits | HF |
| Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit | 7B | no disponible | apache-2.0 | safetensors MLX 8 bits | HF |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | no disponible | apache-2.0 | safetensors BF16 | HF |

La version 6 bits ocupa 5,957 GB frente a 7,701 GB de la 8 bits y 4,203 GB de la 4 bits, con una KL de 0,001894 que se sitúa entre ambos extremos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; conviene asumir los del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de 7B; la cuantizacion introduce divergencia adicional (KL de 0,001894 en WikiText-2 y 0,002579 en held-out).
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados en esta ficha.
- Licencia: apache-2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base.
- Restriccion de plataforma: los pesos estan en formato MLX y solo son practicos en Apple Silicon; no son directamente cargables por llama.cpp, vLLM o TGI.
- Caveat de produccion: el `Answer check` de esta version es 6/7, igual que el resto de cuantizaciones publicadas; conviene validar tareas sensibles con la version 8 bits o BF16.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variantes: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit , https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit , https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-6bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
