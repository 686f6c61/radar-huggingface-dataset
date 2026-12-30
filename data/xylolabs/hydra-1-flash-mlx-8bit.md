# Xylolabs/hydra-1-flash-MLX-8bit

## Resumen

hydra-1-flash-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo multimodal perplexity-ai/hydra-1-flash, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-vlm. El modelo base es un MoE de 321B parametros (8 de 288 expertos activos por token) post-entrenado a partir de zai-org/GLM-5.3-Flash con aprendizaje por refuerzo asincrono a gran escala orientado a investigacion web con agentes simples y multiples. Esta variante reduce el checkpoint FP8 original de 328,37 GB a 334,24 GB repartidos en 47 shards safetensors en el layout nativo glm5_next de mlx-vlm.

El interes de esta publicacion es doble: por un lado ofrece un formato directamente ejecutable en hardware Apple con memoria unificada, y por otro documenta una evaluacion de degradacion por cuantizacion frente al checkpoint FP8 en BF16 (divergencia KL en WikiText-2, transcripciones de chat y texto en ingles y coreano). El modelo conserva la torre de vision en BF16/F32 y cuantiza solo las proyecciones lineales del lenguaje y los expertos enrutados del MoE a pesos afines de 8 bits con group_size=64. La licencia es MIT, igual que el modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto), layout glm5_next |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64, escalas float16); torre de vision, normas, hyper-connections y routers en BF16/F32 |
| Idiomas soportados | no disponible (evaluacion upstream en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (47 shards, layout mlx-vlm glm5_next) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 321B parametros con 288 expertos por capa y 8 activos por token, derivado de GLM-5.3-Flash y post-entrenado con RL puro: LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta critica junto con coste de herramientas. No hubo supervision sobre los mensajes entre agentes. El entrenamiento se realizo sobre unos 212B tokens en 12.000 sandboxes con 1.000 GPU NVIDIA GB300 durante aproximadamente 5 dias.

En esta variante de Xylolabs, todas las proyecciones lineales de lenguaje y los expertos enrutados usan cuantizacion afin de 8 bits con group_size=64 y escalas float16, mientras que la torre de vision, las normas, las hyper-connections y los routers permanecen en BF16/F32 del upstream. Se incluyen el tokenizer, la plantilla de chat y el procesador de vision originales.

## Capacidades

- Generacion de texto e inferencia multimodal extremo a extremo (imagen y texto como entrada, texto como salida) mediante pipeline image-text-to-text.
- Razonamiento en modo agente para investigacion web: busquedas, ejecucion de codigo en sandbox de JavaScript y coordinacion asincrona entre pares sobre un tablero de mensajes compartido.
- Escalado multi-agente zero-shot hasta K=4, K=8 y K=16 agentes con los mismos pesos de politica.
- Modos de esfuerzo de razonamiento configurables (low, high, max en WANDR).
- Soporte de tool calling y ejecucion de codigo via harness propio (repositorio perplexityai/hydra).
- Multi-turn conversacional (plantilla de chat incluida).
- Capacidades multilingues no documentadas de forma explicita; las evaluaciones publicadas cubren ingles y coreano.

## Casos de uso

- Investigacion web automatizada: el modelo ejecuta busquedas y analiza resultados dentro de un sandbox, con coordinacion multi-agente sobre un tablero compartido, lo que permite lanzar equipos de agentes que paralelizan subtareas de investigacion.
- Analisis de documentos con imagenes: entrada imagen-texto permite extraer y razonar sobre contenido visual (facturas, graficos, capturas) junto con texto adicional.
- Agentes de codigo en sandbox JavaScript: integrable en pipelines donde el modelo escribe y ejecuta codigo para validar hipotesis o transformar datos.
- Investigacion legal o financiera asistida: las evaluaciones independientes de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) muestran el modelo en la frontera coste-precision.
- Escritorio Apple Silicon con cargas de investigacion local: al estar en formato MLX 8-bit, se puede ejecutar en un Mac con 512 GB de memoria unificada sin salir del ecosistema Apple.
- Evaluacion de degradacion por cuantizacion: util como referencia para medir el impacto de 8-bit frente a 6/4/3-bit en tareas de texto y chat usando los CSV y graficos publicados.

## Benchmarks y rendimiento

Evaluacion de cuantizacion frente al checkpoint FP8 upstream des-cuantizado a BF16 (ventanas de 512 tokens):

| Quant | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334.24 GB | 0.016711 | 0.155292 | 0.024539 | 0.065514 | 95.59% | 94.27% |
| Xylolabs MLX-6bit | 258.14 GB | 0.021682 | 0.170458 | 0.026800 | 0.072980 | 94.86% | 94.46% |
| Xylolabs MLX-4bit | 182.03 GB | 0.075158 | 0.251295 | 0.058282 | 0.128245 | 90.99% | 91.46% |
| Xylolabs MLX-3bit | 143.98 GB | 0.185194 | 0.377262 | 0.115682 | 0.226046 | 85.68% | 87.54% |

Evaluaciones del modelo base (no del checkpoint cuantizado; cifras parciales en la informacion disponible):
- WANDR: Hydra K=1 supera a GLM-5.3-Flash en mas de 35 puntos porcentuales a esfuerzo equivalente, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste. Escalar de K=1 a K=4 sube la recompensa media de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos.
- Vals AI Legal Research Bench v2 y Finance Agent v2.1: el modelo aparece en la frontera coste-precision junto a GPT-6.2 Sol y otros modelos de referencia (cifras numericas no disponibles en el extracto).

## Requisitos de hardware

- VRAM/memoria unificada: 334,24 GB solo para pesos en 8-bit; con overhead de activaciones y contextos largos se recomienda al menos 512 GB de memoria unificada.
- Hardware objetivo: Mac con 512 GB de memoria unificada o cluster de dos nodos Apple silicon.
- GPU NVIDIA: no es el objetivo de este checkpoint MLX; para NVIDIA existen los formatos GGUF y NVFP4 publicados por Xylolabs.
- No cabe en consumer GPU (RTX 4090, etc.); requiere hardware de gama alta con >300 GB de memoria.
- Despliegue: mlx-vlm desde main con soporte glm5_next; alternativas para otros entornos via GGUF o NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| hydra-1-flash-MLX-8bit (esta) | 321B MoE (8/288 activos) | no disponible | MIT | MLX safetensors, 334,24 GB |
| hydra-1-flash MLX-6bit | 321B MoE | no disponible | MIT | MLX safetensors, 258,14 GB |
| hydra-1-flash MLX-4bit | 321B MoE | no disponible | MIT | MLX safetensors, 182,03 GB |
| hydra-1-flash original (perplexity-ai) | 321B MoE | no disponible | MIT | FP8-GPTQ, 328,37 GB |
| GLM-5.3-Flash (modelo base) | 321B MoE | no disponible | no disponible en el extracto | safetensors upstream |

## Limitaciones y advertencias

- Al ser una cuantizacion, presenta degradacion medible: la KL media sube de cero a 0,065 frente al FP8 en BF16, con mayor divergencia en chat (Chat KL 0,155) que en WikiText-2 (0,0167).
- La cuantizacion solo cubre proyecciones de lenguaje y expertos; la torre de vision permanece en BF16/F32, por lo que no se reduce su huella.
- El checkpoint original es FP8-GPTQ, no FP16/BF16; cualquier cuantizacion adicional acumula error sobre una base ya cuantizada.
- El modelo base fue post-entrenado con RL puro y sin supervision en mensajes inter-agente: el comportamiento multi-agente puede ser menos predecible que el de un modelo con SFT multi-turno.
- Licencia MIT con atribucion (NOTICE); no hay restricciones comerciales mas alla del cumplimiento de atribucion.
- Idiomas soportados no documentados oficialmente; las evaluaciones se limitan a ingles y coreano.
- Requiere version main de mlx-vlm con soporte glm5_next; versiones publicadas anteriores no cargaran el modelo.
- Longitud de contexto y throughput no publicados, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base upstream (GLM-5.3-Flash): https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit/accuracy-by-size.csv
- mlx-vlm (fork con soporte glm5_next): https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Technical Report: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-8bit/
- Vals AI Legal Research Bench: https://www.vals.ai/benchmarks/legal_research
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
