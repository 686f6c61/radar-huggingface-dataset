# Xylolabs/hydra-1-flash-Uncensored-NVFP4

## Resumen
Xylolabs/hydra-1-flash-Uncensored-NVFP4 es una cuantizacion NVFP4 (ModelOpt, tamano de grupo 16) de perplexity-ai/hydra-1-flash, un modelo MoE de 321B parametros totales con 8 de 288 expertos activos por token, derivado de zai-org/GLM-5.3-Flash mediante RL puro asincrono para investigacion web monoagente y multiagente. La variante elimina los rechazos (uncensored/abliterated) con una proyeccion sin entrenamiento en las capas 16 a 44; la torre de vision, los embeddings, `lm_head` y las capas 0 a 15 coinciden bit a bit con la version NVFP4 no censurada.

Se distribuye en 48 shards safetensors con un total de 204,43 GB, formato W4A16 (pesos NVFP4, activaciones en BF16). La licencia es MIT y el pipeline declarado es image-text-to-text (entrada de imagen y texto). Existe un aviso explicito del autor: esta build puede perder precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; mientras llega una build corregida, recomienda usar el modelo original.

Es relevante ahora porque el modelo base destaca en investigacion legal y financiera con agentes (Vals AI) y por ser una de las primeras cuantizaciones NVFP4 publicas de un MoE de 321B orientado a agentes, aunque la variante uncensored tiene solo 74 descargas y ninguna validacion independiente publicada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base GLM-5.3-Flash), 288 expertos por capa, 8 activos por token |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token (numero exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt, group size 16); upstream FP8-GPTQ |
| Idiomas soportados | no disponible (evaluado en ingles y coreano) |
| Licencia | MIT (upstream), atribucion en NOTICE |
| Formato de pesos | safetensors (48 shards, 204,43 GB), transformers |

## Arquitectura y entrenamiento
El modelo base es un MoE de 321B parametros con 288 expertos por capa y 8 activos por token, postentrenado desde GLM-5.3-Flash con RL puro (LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento de esfuerzo mixto y shaping de latencia de camino critico y coste de herramientas). No se supervisan los mensajes entre agentes: los peers comparten pesos politicos, ejecutan busquedas web y codigo en una sandbox JavaScript, y coordinan de forma asincrona mediante un tablon de mensajes compartido. El entrenamiento movio unos 212B tokens en 12.000 sandboxes sobre 1.000 GB300 durante unos 5 dias.

Esta build concreta es una cuantizacion NVFP4 (ModelOpt, grupo de 16) de una version previamente descensurada (abliterated) mediante proyeccion sin entrenamiento aplicada a las capas 16 a 44. La torre de vision, los embeddings, `lm_head` y las capas 0 a 15 son identicos bit a bit a Xylolabs/hydra-1-flash-NVFP4. Incluye los ficheros BENCHMARKS.md, accuracy-by-size.csv y NOTICE con los datos de evaluacion y la atribucion.

## Capacidades
- Generacion de texto conversacional multi-turno y razonamiento en modo agente.
- Entrada de imagen y texto (pipeline image-text-to-text).
- Busqueda web y ejecucion de codigo en sandbox JavaScript mediante el harness oficial (hydra-harness).
- Razonamiento multiagente con peers asincronos sobre un tablon de mensajes compartido (escalado de K=1 a K=4, con generalizacion zero-shot a K=8 y K=16).
- Esfuerzo de razonamiento configurable (low, high, max en el modelo base).
- API compatible con OpenAI Chat Completions en el harness.
- Capacidades multilingues declaradas como no disponibles; la evaluacion de cuantizacion cubre ingles y coreano.
- Variante uncensored: se han eliminado los rechazos en las capas 16 a 44 (efectividad medida en BENCHMARKS.md, no verificada de forma independiente).

## Casos de uso
- Investigacion web automatizada: ejecutar el CLI con `--peers 4` para lanzar sesiones de investigacion multiagente que buscan, programan y coordinan resultados sobre el tablon compartido.
- Investigacion legal asistida: el modelo base lidera en Vals AI Legal Research Bench v2 (55,77% a 0,09 USD por tarea); util para recuperacion y sintesis de jurisprudencia en pipelines con herramientas externas.
- Automatizacion financiera: agentes que consultan datos, ejecutan calculos en sandbox y redactan informes (Finance Agent v2.1: 63,52% a 0,06 USD en el modelo base).
- Despliegue local de un MoE grande en hardware H200/GB300: inferencia W4A16 con vLLM o SGLang una vez corregida la build, para entornos sin acceso a nube.
- Evaluacion de tecnicas de abliteracion y cuantizacion NVFP4: el repo aporta KL frente a BF16, Top-1 y withholding rates para comparar metodos de compresion en MoEs.
- Agente de codigo con acceso a shell y sandbox JS: mediante `hydra chat --allow-shell` para tareas de automatizacion que requieren ejecutar scripts y leer imagenes de entrada.
- Entrada multimodal para analisis de capturas, diagramas o documentos con imagen junto a contexto textual largo.

## Benchmarks y rendimiento
Evaluacion de la cuantizacion NVFP4 frente al checkpoint FP8 sin censurar dequantizado a BF16, en H200, W4A16 con activaciones BF16 (WikiText-2 80x512, transcripciones chat Hydra 40x512, texto ingles/coreano retenido 40x512):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 204,43 GB | 0,069590 | 0,166085 | 0,050597 | 0,095424 | 91,36% | 91,83% | 6/7 |

Benchmarks del modelo base (upstream):
- WANDR: con K=1 y esfuerzo equivalente, supera a GLM-5.3-Flash en mas de 35 puntos porcentuales y alcanza a Claude Opus 5.5 con menor coste por tarea; pasar de K=1 a K=4 en esfuerzo alto sube la recompensa media de 65,5% a 80,6% y baja la latencia modelada de 97 a 69,3 minutos.
- Vals AI Legal Research Bench v2: 55,77% a 0,09 USD (GLM-5.3-Flash: 47,60% a 0,23 USD); #1 entre modelos open-weight a 16 de diciembre de 2026.
- Vals AI Finance Agent v2.1: 63,52% a 0,06 USD (base: 60,59% a 0,07 USD).

No hay resultados de benchmarks en la informacion disponible para esta variante uncensored (tasas de rechazo y perplejidad antes/despues estan en BENCHMARKS.md, sin cifras en la model card).

## Requisitos de hardware
- VRAM estimada: los pesos NVFP4 ocupan 204,43 GB; con activaciones BF16 y KV cache hacen falta al menos 2x H200 (141 GB cada una) o 1x GB300/B200 de alta capacidad; no cabe en una GPU consumer.
- GPU recomendadas: NVIDIA H200, GB300, B200; descartado en RTX 4090 (24 GB) y A100 80 GB.
- Opciones de despliegue: vLLM o SGLang (integracion oficial del base); el harness Rust perplexityai/hydra apunta a endpoints OpenAI-compatibles. El autor advierte de perdida de precision en vLLM en esta build.
- Latencia y throughput: no disponible (el base reporta latencias modeladas por tarea, no tok/s).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/hydra-1-flash-Uncensored-NVFP4 | 321B MoE (8/288 expertos) | no disponible | MIT | HF, 74 descargas | Mean KL 0,095 frente a BF16; 6/7 Question Check |
| perplexity-ai/hydra-1-flash | 321B MoE (8/288) | no disponible | MIT | HF, upstream oficial | Lider open-weight en Legal Research Bench v2; recomendado por el autor frente a esta build |
| zai-org/GLM-5.3-Flash | 321B MoE | no disponible | no disponible en la informacion | HF | Inferior al Hydra base (>35 pp en WANDR a esfuerzo igualado) |
| Xylolabs/hydra-1-flash-NVFP4 | 321B MoE | no disponible | MIT | HF | Mismas capas 0-15 y vision; version no uncensored |

## Limitaciones y advertencias
- Aviso del autor: esta build puede perder bastante precision en vLLM por escalas guardadas por separado; usar la original hasta que llegue la correccion.
- Es una cuantizacion NVFP4: Mean KL de 0,095 y 6/7 en Question Check indican degradacion frente a BF16, especialmente en chat (KL 0,166).
- La abliteracion elimina rechazos de forma deliberada: riesgo alto de contenido sensible, legalmente arriesgado o inapropiado; no apta para productos expuestos a usuarios sin filtros adicionales.
- Entrenamiento de RL multiagente sin supervisacion de mensajes entre agentes: comportamiento de coordinacion dificil de predecir en produccion.
- Longitud de contexto e idiomas soportados no disponibles en la informacion; evaluacion de la cuantizacion solo en ingles y coreano.
- Licencia MIT permite uso comercial, pero el NOTICE exige atribucion; comprobar terminos del modelo base y de GLM-5.3-Flash.
- Sin validacion independiente publicada de la variante uncensored (0 likes, 74 descargas).

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Uncensored-NVFP4
- Upstream: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base de pesos: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4 sin uncensoring: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe tecnico Hydra: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de evaluacion: BENCHMARKS.md, accuracy-by-size.csv, NOTICE en la raiz del repo
