# Xylolabs/hydra-1-flash-MLX-6bit

## Resumen

Hydra 1 Flash MLX 6bit es una cuantizacion de 6 bits en formato MLX del modelo multimodal Hydra 1 Flash de Perplexity AI, publicada por Xylolabs. El modelo original es un MoE de 321 000 millones de parametros totales con 288 expertos por capa y 8 activos por token, postentrenado mediante aprendizaje por refuerzo asincrono a gran escala a partir de GLM-5.3-Flash para tareas de investigacion web en modo agente unico y multiagente.

La version cuantizada reduce el checkpoint FP8 original de 328,37 GB a 258,14 GB repartidos en 47 shards de safetensors en el formato nativo de `mlx-vlm` (`glm5_next`), pensado para ejecutarse en Apple Silicon con memoria unificada. Los expertos MoE enrutados usan pesos afines de 6 bits con `group_size=64` y escalas en float16, mientras que embeddings, `lm_head`, bloques de atencion, expertos compartidos y las capas densas 0 a 2 permanecen en 8 bits; la torre de vision, las normalizaciones, las hiperconexiones y los routers se mantienen en BF16/F32.

Su relevancia actual reside en que permite ejecutar localmente un modelo de razonamiento multimodal de gran escala orientado a agentes de investigacion, con una perdida de fidelidad medida (KL medio de 0,072980 frente al FP8 de referencia) muy contenida respecto a cuantizaciones mas agresivas de 4 y 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto), formato `glm5_next` |
| Parametros totales | 321 000 millones (modelo base) |
| Parametros activos | 8 de 288 expertos por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines (expertos enrutados, `group_size=64`), 8 bits (embeddings, `lm_head`, atencion, expertos compartidos, capas densas 0-2), BF16/F32 (torre de vision, normas, hiperconexiones, routers) |
| Idiomas soportados | no disponible (la evaluacion menciona texto en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 47 shards, 258,14 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal derivado de `zai-org/GLM-5.3-Flash`, con 321 000 millones de parametros totales y 288 expertos por capa de los cuales 8 se activan por token. El postentrenamiento se realizo exclusivamente con aprendizaje por refuerzo puro sobre una LoRA de rango 32, empleando CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta critica y coste de herramientas. No hubo supervision sobre los mensajes entre agentes. El entrenamiento abarco aproximadamente 212 000 millones de tokens en 12 000 sandboxes sobre 1 000 GPU NVIDIA GB300 durante unos 5 dias.

La innovacion principal es el entrenamiento multiagente: varios peers comparten los mismos pesos de politica, ejecutan busquedas web y codigo en un sandbox de JavaScript y se coordinan de forma asincrona mediante un tablero de mensajes compartido. El escalado de equipo de K=1 a K=4 en esfuerzo alto eleva la recompensa media de 65,5 % a 80,6 % y reduce la latencia modelada de 97 a 69,3 minutos, con generalizacion zero-shot a K=8 y K=16.

La cuantizacion de Xylolabs aplica 6 bits solo a los expertos enrutados y preserva en 8 bits las capas mas sensibles, lo que explica la baja degradacion observada.

## Capacidades

- Generacion de texto y razonamiento en modo agente, con niveles de esfuerzo de razonamiento (`low`, `high`, `max`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con torre de vision incluida en BF16.
- Ejecucion de busquedas web y codigo en sandbox JavaScript mediante el harness y CLI de Perplexity.
- Coordinacion multiagente asincrona sobre un tablero de mensajes compartido.
- Razonamiento multi-paso y tareas de investigacion prolongadas (legal, financiera).
- Capacidades multilingues: la evaluacion cubre ingles y coreano; el resto no disponible.
- Compatibilidad con `mlx-vlm` (rama `main` con soporte `glm5_next`) y tokenizer, plantilla de chat y procesador de vision del modelo original.

## Casos de uso

- Investigacion legal automatizada: el modelo alcanza el 55,77 % en Legal Research Bench v2 de Vals AI con un coste de 0,09 USD por tarea, por encima del 47,60 % a 0,23 USD del modelo base, lo que lo hace adecuado para pipelines de analisis documental con presupuesto controlado.
- Agentes financieros: en Finance Agent v2.1 mejora al base (63,52 % a 0,06 USD frente a 60,59 % a 0,07 USD), util para consultas de datos financieros con recuperacion externa.
- Investigacion web multiagente: desplegando K=4 peers coordinados se obtiene 80,6 % de recompensa media en WANDR con menor latencia que un agente unico, aplicable a tareas de sintesis de informacion compleja.
- Ejecucion de codigo en sandbox: el modelo puede escribir y ejecutar JavaScript para validar hipotesis o procesar datos dentro de un entorno aislado.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, graficos o PDFs escaneados junto con texto.
- Despliegue local en Apple Silicon: con 258,14 GB cabe en un Mac Studio de 512 GB de memoria unificada, lo que permite uso privado de un modelo de 321B sin infraestructura cloud.
- Evaluacion de cuantizaciones: util como referencia para comparar fidelidad entre formatos MLX de 3, 4, 6 y 8 bits con metricas KL y Top-1.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente al checkpoint FP8 original dequantizado a BF16, en ventanas de 512 tokens sobre WikiText-2, transcripciones de chat formateadas y texto retenido en ingles y coreano:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59 % | 94,27 % | 7/7 |
| **MLX-6bit** | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86 % | 94,46 % | 6/7 |
| MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99 % | 91,46 % | 7/7 |
| MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68 % | 87,54 % | 6/7 |

Resultados del modelo base (Hydra 1 Flash) en evaluaciones externas:

| Benchmark | Hydra 1 Flash | GLM-5.3-Flash | Nota |
|---|---|---|---|
| Legal Research Bench v2 (Vals AI) | 55,77 % a 0,09 USD | 47,60 % a 0,23 USD | #1 open-weight a 16-12-2026 |
| Finance Agent v2.1 (Vals AI) | 63,52 % a 0,06 USD | 60,59 % a 0,07 USD | Cerca de la frontera Pareto |
| WANDR (K=1, esfuerzo alto) | 65,5 % | mas de 35 puntos porcentuales por debajo | Escala a 80,6 % con K=4 |

## Requisitos de hardware

- VRAM/memoria unificada: 258,14 GB de pesos en 6 bits; se recomienda al menos 300 GB de memoria disponible para margen de KV cache y buffers.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon; el autor indica que cabe en un Mac Studio de 512 GB de memoria unificada o en un cluster de 2x 192 GB / 256 GB.
- GPU consumer: no cabe en ninguna GPU consumer (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: `mlx-vlm` (rama `main` con soporte `glm5_next`), junto con el harness y CLI en Rust de Perplexity (`github.com/perplexityai/hydra`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI en esta cuantizacion.
- Latencia y throughput: no disponibles. El modelo base reporta latencias modeladas de 97 minutos (K=1) y 69,3 minutos (K=4) en tareas WANDR de esfuerzo alto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash MLX 6bit | 321B MoE (8/288 activos) | no disponible | Mean KL 0,072980; Legal Research 55,77 % | MIT | Hugging Face (MLX) |
| Hydra 1 Flash MLX 8bit | 321B MoE | no disponible | Mean KL 0,065514; 334,24 GB | MIT | Hugging Face (MLX) |
| Hydra 1 Flash MLX 4bit | 321B MoE | no disponible | Mean KL 0,128245; 182,03 GB | MIT | Hugging Face (MLX) |
| GLM-5.3-Flash (base) | 321B MoE | no disponible | Legal Research 47,60 % a 0,23 USD | MIT | Hugging Face |
| Hydra 1 Flash NVFP4 | 321B MoE | no disponible | no disponible | MIT | Hugging Face (NVFP4) |

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce una degradacion medible: el Mean KL pasa de 0,065514 (8 bits) a 0,072980, y el Question Check baja de 7/7 a 6/7. Conviene validar en prompts propios antes de produccion.
- Las cuantizaciones por debajo de 4,5 bits por peso (3 y 4 bits) muestran degradaciones notables (Mean KL de 0,128245 y 0,226046); el autor recomienda verificar antes de uso en produccion.
- El modelo esta disenado para ejecutarse con el harness y CLI de Perplexity; su uso fuera de ese ecosistema puede requerir adaptacion.
- La evaluacion de la cuantizacion solo cubre ingles y coreano; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta especificada en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de investigacion web: las respuestas dependen de las herramientas de recuperacion conectadas.
- El repo tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del artefacto.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.
- La licencia MIT permite uso comercial, pero se exige atribucion segun el archivo NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
