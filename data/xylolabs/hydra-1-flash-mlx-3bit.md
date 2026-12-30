# Xylolabs/hydra-1-flash-MLX-3bit

## Resumen

Hydra 1 Flash es un modelo MoE de 321.000 millones de parametros (288 expertos por capa, 8 activos por token) desarrollado por Perplexity AI y postentrenado mediante RL puro a partir de GLM-5.3-Flash para investigacion web en modo agente unico y multiagente. La variante aqui documentada, `Xylolabs/hydra-1-flash-MLX-3bit`, es una cuantizacion de 3 bits en formato MLX que reduce el checkpoint FP8 original de 328,37 GB a 143,98 GB repartidos en 47 shards de safetensors en el layout nativo `glm5_next` de `mlx-vlm`.

El elemento diferencial del modelo es su entrenamiento para coordinacion multiagente: varios pares comparten los mismos pesos de politica, ejecutan busquedas web y codigo en un sandbox de JavaScript y se comunican de forma asincrona mediante un tablon de mensajes comun. Segun la model card, escalar de K=1 a K=4 agentes en esfuerzo alto eleva la recompensa media en WANDR del 65,5% al 80,6% y reduce la latencia modelada de 97 a 69,3 minutos.

Esta cuantizacion concreta es relevante para quienes necesitan ejecutar un modelo de este tamano en Mac con memoria unificada de 192 GB o 256 GB, a costa de una degradacion de calidad medible frente a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.3-Flash, layout `glm5_next`) con torre de vision |
| Parametros totales | 321B segun el modelo base; recuento sin verificar en este repo |
| Parametros activos | 8 de 288 expertos por token (parametros activos no disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits afines (`group_size=64`) en expertos enrutados; 8 bits (`group_size=64`) en embeddings, `lm_head`, atencion, expertos compartidos y capas densas 0-2; BF16/F32 en torre de vision, normas, hyper-connections y routers |
| Idiomas soportados | No disponible (evaluacion con texto en ingles y coreano) |
| Licencia | MIT (con atribucion en NOTICE), coincidente con el modelo base |
| Formato de pesos | Safetensors en formato MLX, 47 shards, 143,98 GB; libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es Perplexity Hydra 1 Flash, una mezcla de expertos de 321B de parametros derivada de `zai-org/GLM-5.3-Flash`, con 288 expertos por capa y 8 activos por token. El postentrenamiento es RL puro con rang-32 LoRA, CISPO con top-k score centering, entrenamiento de esfuerzo mixto y shaping de latencia critica y coste de herramientas; no se supervisan los mensajes entre agentes. El entrenamiento cubrio unos 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 en aproximadamente cinco dias. El checkpoint publicado por Perplexity usa pesos FP8-GPTQ fusionados.

La cuantizacion de Xylolabs aplica 3 bits afines con `group_size=64` exclusivamente a los expertos MoE enrutados, manteniendo en 8 bits los modulos sensibles (embeddings, `lm_head`, bloques de atencion, expertos compartidos y capas densas 0 a 2) y en BF16/F32 la torre de vision, normas, hyper-connections y routers. El resultado baja de 328,37 GB (FP8) a 143,98 GB. Xylolabs publica tambien variantes equivalentes en otros formatos: GGUF y NVFP4.

## Capacidades

- Generacion de texto conversacional y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Entrada imagen-texto: el pipeline declarado es `image-text-to-text` e incluye torre de vision, procesador de vision y plantilla de chat.
- Investigacion web autonoma: busqueda web y ejecucion de codigo en sandbox JavaScript.
- Coordinacion multiagente: varios pares con pesos compartidos cooperan de forma asincrona sobre un tablon de mensajes comun; generaliza zero-shot a K=8 y K=16.
- Capacidad de evaluacion legal y financiera en harness externos (Vals AI Legal Research Bench v2 y Finance Agent v2.1).
- Multilingue: la evaluacion de cuantizacion usa ingles y coreano, pero la lista oficial de idiomas no esta disponible.

## Casos de uso

- Investigacion web automatizada: el modelo esta entrenado especificamente para lanzar busquedas y ejecutar codigo en sandbox, por lo que encaja como agente de investigacion que recopila, verifica y sintetiza informacion de la web sin supervision humana en cada paso.
- Investigacion multiagente a escala: con peso compartido y comunicacion por tablon de mensajes, se pueden desplegar K=4 o mas pares que dividan subtareas (busqueda, verificacion, redaccion) y obtengan la mejora de recompensa y latencia reportada en WANDR.
- Asistentes de analisis legal: los resultados en Vals AI Legal Research Bench v2 dentro de harnesses externos con herramientas de recuperacion lo hacen adecuado para flujos de recuperacion documental y analisis de jurisprudencia.
- Agentes financieros con coste controlado: el shaping de coste de herramientas durante el RL y la comparativa de Pareto de Vals AI permiten construir agentes que priorizan relacion coste-precisión en tareas de analisis financiero.
- Prototipado en Apple Silicon sin conexion a la nube: esta variante MLX de 3 bits permite ejecutar inferencia local en Mac de 192 o 256 GB de memoria unificada, util para entornos con requisitos de confidencialidad o sin GPU de datacenter.
- Evaluacion de degradacion por cuantizacion: los datos de KL y top-1 publicados por Xylolabs sirven como referencia para decidir entre 3, 4, 6 y 8 bits en funcion del presupuesto de memoria y la tolerancia de calidad del proyecto.
- Sandbox de ejecucion de codigo asistida: la integracion nativa con ejecucion JavaScript permite agentes que escriben y ejecutan codigo para validar hipotesis dentro de la misma trayectoria de investigacion.

## Benchmarks y rendimiento

Xylolabs mide la cuantizacion contra el checkpoint FP8 upstream descomprimido a BF16 en WikiText-2, transcripciones de chat formateadas y texto retenido en ingles y coreano (ventanas de 512 tokens). Son metricas de fidelidad frente al modelo base, no benchmarks de tarea:

| Variante | Tamano | Wiki KL | Chat KL | Held KL | KL medio | Wiki Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% |

El autor senala que la variante de 3 bits esta por debajo de 4,5 bpw y se orienta a entornos con memoria limitada. Para el modelo base, la model card reporta recompensa media en WANDR del 65,5% (K=1, esfuerzo alto) y 80,6% (K=4, esfuerzo alto), mas de 35 puntos porcentuales por encima de GLM-5.3-Flash a esfuerzo equivalente; no se publican cifras numericas detalladas de Legal Research Bench v2 ni de Finance Agent v2.1 en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 143,98 GB, por lo que se necesita un Mac con 192 GB o 256 GB de memoria unificada, segun indica el autor. No cabe en equipos Apple Silicon de 64 o 128 GB.
- GPU: orientado a Apple Silicon con MLX; no hay datos de ejecucion en GPU NVIDIA o AMD en la informacion disponible.
- Despliegue: `mlx-vlm` desde la rama `main` con soporte `glm5_next`. Descarga con `hf download Xylolabs/hydra-1-flash-MLX-3bit --local-dir ./model`. Existen variantes GGUF y NVFP4 del mismo autor para otros entornos.
- Latencia y throughput: no disponibles. El unico dato de latencia es la latencia modelada del entrenamiento multiagente (97 a 69,3 minutos por tarea con K=1 a K=4), que no es una medida de inferencia local.
- El checkpoint upstream FP8 original ocupa 328,37 GB, dato a tener en cuenta si se prefiere la version sin cuantizar en lugar de esta de 3 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs/hydra-1-flash-MLX-3bit | 321B totales (MoE, 8/288 activos) | No disponible | MIT | MLX safetensors 3 bits, 143,98 GB |
| Xylolabs/hydra-1-flash-MLX-4bit | 321B totales (MoE) | No disponible | MIT | MLX safetensors 4 bits, 182,03 GB |
| Xylolabs/hydra-1-flash-MLX-8bit | 321B totales (MoE) | No disponible | MIT | MLX safetensors 8 bits, 334,24 GB |
| perplexity-ai/hydra-1-flash | 321B totales (MoE) | No disponible | MIT | FP8-GPTQ fusionado, 328,37 GB |
| zai-org/GLM-5.3-Flash | 321B totales (MoE, 8/288 activos) | No disponible | No disponible | Modelo base, disponible en Hugging Face |

Frente a las variantes de mayor precision del mismo autor, esta version sacrifica fidelidad (KL medio 0,226 frente a 0,066 en 8 bits) a cambio de una reduccion del 57% en tamano. Frente a GLM-5.3-Flash, el modelo añade el postentrenamiento RL para investigacion web y coordinacion multiagente.

## Limitaciones y advertencias

- Degradacion de calidad apreciable: con un KL medio de 0,226 y top-1 del 85,68% en WikiText-2, la variante de 3 bits se aleja claramente del checkpoint FP8; el propio autor la recomienda solo para entornos con memoria limitada.
- Riesgo de alucinacion: al ser un modelo de investigacion web postentrenado con RL, la calidad final depende criticamente de la calidad de las busquedas y del sandbox; no se han publicado tasas de alucinacion.
- Alcance de hardware muy restringido: exige Mac con 192 o 256 GB de memoria unificada; no hay soporte documentado para GPU de datacenter en esta variante concreta.
- Dependencia de la rama `main` de `mlx-vlm` con soporte `glm5_next`, lo que implica riesgo de cambios rompedores en la libreria.
- Idiomas: no se publica la lista oficial de idiomas soportados; la evaluacion de cuantizacion solo cubre ingles y coreano.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar cargas con ventanas largas.
- Licencia MIT: permisiva para uso comercial, pero requiere mantener la atribucion indicada en NOTICE, heredada del modelo base.
- El recuento de parametros del repositorio no esta verificado; las cifras de 321B proceden de la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base del upstream: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-3bit/
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Evaluaciones independientes de Vals AI: https://www.vals.ai
- Benchmark WANDR dentro del repo upstream: https://huggingface.co/perplexity-ai/hydra-1-flash/blob/main/assets/wandr_scaling.png
