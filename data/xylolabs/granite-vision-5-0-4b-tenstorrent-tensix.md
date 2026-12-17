# Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix

## Resumen

Este repositorio contiene una versión cuantizada de `ibm-granite/granite-vision-5.0-4b` (commit `3f336654`) preparada por Xylolabs para hardware Tenstorrent Tensix. No es un modelo nuevo: es una redistribución de pesos en formato block-floating-point (BFP) alineados bit a bit con las rejillas nativas `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, de modo que puedan cargarse directamente en aceleradores Tenstorrent (Wormhole, Blackhole) sin recuantización en tiempo de ejecución.

Se ofrecen dos variantes: BFP4 (matrices MLP/expertos en `bfloat4_b`, atención en `bfloat8_b`, normas y embeddings en BF16) con 3,789 GB empaquetados, y BFP8 (capas lineales del decoder en `bfloat8_b`, resto en BF16) con 5,047 GB. La cuantización se realizó con OBS/GPTQ según el autor, y se reportan métricas de degradación frente al BF16 original: KL media de 0,054906 y Top-1 del 88,72 % para BFP4, y KL media de 0,002104 y Top-1 del 97,59 % para BFP8.

Su relevancia es acotada pero práctica: permite ejecutar un modelo de visión-lenguaje de 4B parámetros sobre silicio Tenstorrent con herramientas de la comunidad (`tensix-bfp-gptq`, `tensix-runner`), algo que no cubren los formatos GGUF o AWQ estándar. El proyecto es independiente y no está afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `ibm-granite/granite-vision-5.0-4b`; no se detalla en la model card) |
| Parametros totales | 4B (según el nombre del modelo base; no se desglosa en la card) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`ttnn.bfloat4_b` en MLP/expertos, `bfloat8_b` en atención, BF16 en normas/embeddings) y BFP8 (`bfloat8_b` en capas lineales del decoder, BF16 en normas/embeddings); block-floating-point |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 en disco con matrices cuantizadas alineadas a la rejilla BFP de TT-NN) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base; únicamente indica que se trata de una cuantización de `ibm-granite/granite-vision-5.0-4b` (commit `3f336654`) y que el pipeline declarado es `text-generation`, pese a que el nombre del modelo base sugiere capacidades de visión. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica de este repositorio es el método de cuantización: pesos block-floating-point obtenidos con OBS/GPTQ de forma que las matrices lineales cuantizadas caen exactamente (bit-exact) sobre la rejilla de `ttnn.bfloat4_b` o `ttnn.bfloat8_b`. Esto evita conversiones en carga y permite usar las unidades de cómputo BFP nativas de los núcleos Tensix. La variante BFP4 aplica 4 bits a las matrices de mayor coste (MLP/expertos) y mantiene 8 bits en atención para preservar calidad; la variante BFP8 cuantiza todas las capas lineales del decoder a 8 bits. El autor reporta métricas de fidelidad frente al BF16: KL media 0,054906 y Top-1 88,72 % en BFP4; KL media 0,002104 y Top-1 97,59 % en BFP8.

## Capacidades

- Generación de texto en el pipeline declarado (`text-generation`).
- Capacidades de visión heredadas del modelo base `granite-vision-5.0-4b`, aunque la model card de esta cuantización no las detalla ni documenta el preprocesador de imagen.
- Ejecución nativa en hardware Tenstorrent Tensix mediante TT-NN (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`).
- Carga también con `transformers` según la card, además de las herramientas `tensix-bfp-gptq` y `tensix-runner`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: cargar directamente `bfp4/` o `bfp8/` en Wormhole o Blackhole con TT-NN para evitar recuantización en runtime y aprovechar las unidades BFP de los núcleos Tensix.
- Evaluación de degradación por cuantización: usar las métricas KL y Top-1 reportadas (0,054906 / 88,72 % en BFP4; 0,002104 / 97,59 % en BFP8) para decidir qué variante desplegar según tolerancia a pérdida de calidad.
- Despliegue con presupuesto de memoria reducido: la variante BFP4 ocupa 3,789 GB empaquetados frente a 5,047 GB de BFP8, adecuada para entornos donde la huella de pesos es el factor limitante.
- Integración en pipelines de `transformers`: la card indica que las carpetas pueden cargarse con `transformers`, lo que permite prototipar en GPU/CPU antes de portar a Tenstorrent.
- Base para experimentos de cuantización BFP: el repositorio sirve como referencia reproducible del flujo OBS/GPTQ hacia rejillas `bfloat4_b`/`bfloat8_b` mediante `tensix-bfp-gptq`.
- Tareas de visión-lenguaje: al derivar de `granite-vision-5.0-4b`, puede emplearse en descripción de imágenes o VQA, siempre que se valide el pipeline de imagen, no documentado en esta card.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente al BF16 del modelo base, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formatos | Tamano empaquetado (GB) | KL media vs BF16 | Top-1 |
|---|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4/`) | MLP/expertos `bfloat4_b`, atención `bfloat8_b`, normas/embeddings `bf16` | 3,789 | 0,054906 | 88,72 % |
| Xylolabs BFP8 (`bfp8/`) | Capas lineales del decoder `bfloat8_b`, normas/embeddings `bf16` | 5,047 | 0,002104 | 97,59 % |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 3,789 GB de pesos empaquetados en BFP4 y 5,047 GB en BFP8; el repositorio completo ocupa 16,0 GB. La memoria efectiva de inferencia (KV cache, activaciones) no se detalla.
- GPU recomendadas: no disponible; el destino principal es hardware Tenstorrent Tensix (Wormhole, Blackhole), no GPU convencional.
- Cabe en consumer GPU: no hay datos específicos; por tamaño de pesos (≈3,8–5,0 GB) sería viable en GPUs de 8 GB o más si se carga con `transformers`, pero no está documentado ni validado por el autor.
- Opciones de despliegue: TT-NN (`ttnn.bfloat4_b` / `ttnn.bfloat8_b`) con `tensix-bfp-gptq` y `tensix-runner`; también `transformers` según la card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-vision-5.0-4b BFP4/BFP8 (este) | 4B (base) | no disponible | safetensors BFP para Tenstorrent Tensix | apache-2.0 | Hugging Face (0 descargas, 1 like) |
| ibm-granite/granite-vision-5.0-4b (base) | 4B | no disponible | safetensors BF16 | no disponible en esta ficha | Hugging Face |
| Cuantizaciones GGUF/AWQ/GPTQ del mismo base | 4B | no disponible | GGUF, AWQ, GPTQ | según derivado | no disponible |

No se dispone de datos de rendimiento de alternativas en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- La variante BFP4 pierde calidad de forma apreciable: Top-1 del 88,72 % y KL media 0,054906 frente al BF16; para tareas sensibles conviene BFP8 (Top-1 97,59 %, KL 0,002104).
- Los pesos están alineados a rejillas BFP específicas de TT-NN; fuera de Tenstorrent o de `transformers` el soporte puede ser limitado y no está documentado.
- La model card no documenta arquitectura, contexto, idiomas, ni el pipeline de visión, pese a derivar de un modelo `granite-vision`; el pipeline declarado es `text-generation`.
- Riesgo de alucinación y sesgos: no evaluados en esta card; deben asumirse los del modelo base, no caracterizados aquí.
- Licencia apache-2.0 en este repositorio; deben verificarse las condiciones del modelo base `ibm-granite/granite-vision-5.0-4b` para uso comercial.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 1 like: madurez y soporte limitados; la release inicial es del 2026-12-03.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
