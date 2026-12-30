# Xylolabs/hydra-1-flash-MLX-4bit

## Resumen

Hydra 1 Flash MLX 4bit es una cuantizacion en 4 bits para MLX del modelo Perplexity Hydra 1 Flash, un modelo MoE de 321.000 millones de parametros (8 de 288 expertos activos por token) desarrollado por Perplexity y postentrenado a partir de GLM-5.3-Flash. La cuantizacion la firma Xylolabs y reduce el checkpoint original en FP8-GPTQ de 328,37 GB a 182,03 GB repartidos en 47 shards safetensors con el formato nativo glm5_next de mlx-vlm.

El modelo base esta disenado para investigacion web en modo agente unico y multiagente: varias copias comparten pesos de politica, ejecutan busquedas web y codigo en un sandbox de JavaScript y coordinan su trabajo de forma asincronica sobre un tablon de mensajes comun. El postentrenamiento se hizo con RL puro a gran escala (LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y modelado de latencia de camino critico y coste de herramientas), sin supervision en los mensajes entre agentes.

La variante MLX-4bit es relevante porque permite ejecutar el modelo en Apple Silicon con memoria unificada de 256 GB o 512 GB, algo impracticable con el checkpoint original en FP8. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision en BF16/F32 junto con normas, conexiones hiper y routers, mientras que los expertos enrutados bajan a 4 bits afines con group_size=64 y embeddings, lm_head, bloques de atencion, expertos compartidos y capas densas 0 a 2 se mantienen en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de vision (layout glm5_next de mlx-vlm) |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine en expertos enrutados (group_size=64), 8-bit en embeddings, lm_head, atencion, expertos compartidos y capas densas 0-2; BF16/F32 en torre de vision, normas, hyper-connections y routers. Variantes MLX-8bit, MLX-6bit y MLX-3bit disponibles |
| Idiomas soportados | no disponible (los benchmarks mencionan texto en ingles y coreano como conjunto retenido) |
| Licencia | MIT |
| Formato de pesos | safetensors, 47 shards, layout MLX (tambien GGUF y NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 321B parametros derivado de GLM-5.3-Flash, con 288 expertos por capa y 8 activos por token. Incorpora elementos estructurales que en la cuantizacion se mantienen en precision completa: torre de vision, normas, hyper-connections y routers, todos en BF16/F32. Los pesos originales se distribuyen en formato FP8-GPTQ fusionado.

El postentrenamiento de Perplexity es RL puro sobre el modelo base, con LoRA de rango 32, objetivo CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto (low, high, max) y shaping de latencia de camino critico y coste de herramientas. Se entrenaron aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 dias. Los agentes comparten pesos de politica, ejecutan busquedas web y codigo en un sandbox JavaScript y se coordinan de manera asincronica mediante un tablon de mensajes compartido; no hay supervision explicita sobre los mensajes entre agentes.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo low, high y max.
- Razonamiento multiagente: instancias K=1, K=4, K=8 y K=16 coordinadas sobre un tablon de mensajes compartido.
- Investigacion web con busqueda y ejecucion de codigo en sandbox JavaScript.
- Entrada image-text-to-text: el pipeline declarado y la torre de vision en BF16/F32 confirman soporte de imagenes.
- Uso de herramientas y harness CLI oficial (github.com/perplexityai/hydra).
- Capacidades multilingues: no disponible en detalle; los conjuntos de evaluacion incluyen texto en ingles y coreano.
- Thinking mode y decodificacion especulativa: no disponible.

## Casos de uso

- Investigacion legal automatizada: el modelo puede encadenar busquedas y lectura de fuentes dentro de un sandbox, tal y como refleja la evaluacion independiente en Legal Research Bench v2 de Vals AI, donde se compara su frontera coste-precision con modelos de la competencia.
- Analisis financiero con agentes: Finance Agent v2.1 de Vals AI evalua al modelo bajo harnesses externos y herramientas de recuperacion; permite pipelines donde varias instancias consultan datos, ejecutan calculos en JavaScript y consolidan resultados.
- Investigacion web multiagente: lanzar K=4 instancias a esfuerzo high aumenta la recompensa media en WANDR del 65,5% al 80,6% y reduce la latencia modelada de 97 a 69,3 minutos.
- Asistencia sobre documentos con imagenes: el pipeline image-text-to-text y la torre de vision sin cuantizar permiten extraer y razonar sobre tablas, capturas y figuras.
- Orquestacion de herramientas en produccion: el modelo usa la CLI y el harness oficiales de Perplexity, por lo que encaja en flujos donde un agente ejecuta codigo y busquedas sobre un tablon de mensajes.
- Prototipado local en Apple Silicon: con 182,03 GB de pesos y mlx-vlm, un Mac con 256 GB o 512 GB de memoria unificada permite pruebas de investigacion sin depender de GPU NVIDIA.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente al checkpoint FP8 upstream descomprimido a BF16 (ventanas de 512 tokens, WikiText-2, transcripciones de chat formateadas y texto retenido en ingles y coreano):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% |
| Xylolabs MLX-3bit (por debajo de 4,5 bpw) | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% |

Resultados del modelo base en agentes:

| Evaluacion | Dato |
|---|---|
| WANDR, agente unico (K=1) | Mejora mas de 35 puntos porcentuales sobre GLM-5.3-Flash a esfuerzo equivalente; supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea |
| WANDR, escalado K=1 a K=4 (high) | Recompensa media de 65,5% a 80,6%; latencia modelada de 97 a 69,3 minutos |
| Generalizacion K=8 y K=16 | Zero-shot, sin entrenamiento adicional |

## Requisitos de hardware

- Memoria unificada: se recomienda un Mac con 256 GB o 512 GB para los pesos de 182,03 GB y el overhead de ejecucion.
- GPU NVIDIA: no aplica a esta variante MLX; para NVIDIA existen las variantes GGUF y NVFP4 publicadas por el mismo autor.
- GPU de consumo: no es viable en RTX 4090 ni GPUs consumer por el tamano del modelo, incluso a 3 bits (143,98 GB).
- Despliegue: mlx-vlm desde main con soporte glm5_next; descarga con hf download. La variante GGUF abre otras opciones de runtime no detalladas en la informacion disponible.
- Latencia y throughput: no disponibles para la variante MLX; la latencia citada en WANDR (69,3 y 97 minutos) es de tarea de investigacion, no de generacion individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash MLX-4bit | 321B MoE (8/288 activos) | no disponible | Mean KL 0,128245; Top-1 Wiki 90,99% | MIT | Hugging Face, 182,03 GB, 306 descargas |
| Hydra 1 Flash original (perplexity-ai) | 321B MoE | no disponible | Referencia FP8 descomprimido a BF16 | MIT | Hugging Face, 328,37 GB |
| Xylolabs MLX-6bit | 321B MoE | no disponible | Mean KL 0,072980 | MIT | Hugging Face, 258,14 GB |
| Xylolabs MLX-3bit | 321B MoE | no disponible | Mean KL 0,226046 | MIT | Hugging Face, 143,98 GB |
| GLM-5.3-Flash | 321B MoE | no disponible | Base de partida; Hydra K=1 lo supera en mas de 35 puntos en WANDR | no disponible | Hugging Face (zai-org) |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce divergencia medible frente al FP8 upstream: KL medio de 0,128245 y Top-1 de 90,99% en WikiText-2, a tener en cuenta en tareas sensibles a la precision.
- El repo ocupa 182,1 GB y exige hardware Apple Silicon con 256 GB o 512 GB de memoria unificada; no hay despliegue practico en GPU consumer.
- La model card no declara longitud de contexto, idiomas soportados ni capacidades de thinking; cualquier planificacion sobre estos puntos requiere consultar la ficha del modelo base.
- La evaluacion publicada por Xylolabs mide fidelidad a la cuantizacion, no calidad integra de tarea; los resultados de WANDR y Vals AI corresponden al modelo base compacto original, no a esta cuantizacion de forma directa.
- Riesgo de alucinacion en tareas de investigacion web: las afirmaciones del modelo deben verificarse contra las fuentes recuperadas.
- Licencia MIT con atribucion en NOTICE; conviene revisar la NOTICE antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-4bit/
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Evaluacion de Vals AI: https://www.vals.ai
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
