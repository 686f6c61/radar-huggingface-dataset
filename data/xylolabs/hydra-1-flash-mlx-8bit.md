# Xylolabs/hydra-1-flash-MLX-8bit

## Resumen
hydra-1-flash-MLX-8bit es una cuantizacion de 8 bits en formato MLX de perplexity-ai/hydra-1-flash, un modelo MoE multimodal de 321.000 millones de parametros totales (8 de 288 expertos activos por token) con capacidad de entrada imagen-texto y salida de texto. El modelo original fue entrenado por Perplexity a partir de GLM-5.3-Flash mediante RL puro a gran escala para investigacion web en modalidades de un solo agente y multiagente.
Esta version para Apple Silicon la publica Xylolabs, que convierte el checkpoint FP8 upstream (328,37 GB) en 334,24 GB distribuidos en 47 shards safetensors con la libreria nativa mlx-vlm (disposicion glm5_next). Las proyecciones lineales del modelo de lenguaje y los expertos MoE enrutados usan pesos afines de 8 bits (group_size=64, escalas float16), mientras que la vision tower, normalizaciones, hiperconexiones y routers se mantienen en BF16/F32 del upstream.
Su relevancia radica en que es el unico camino publicado para ejecutar Hydra 1 Flash en hardware Apple Silicon: given el tamano, exige Macs con 512 GB de memoria unificada o dos nodos Apple Silicon, por lo que la cuantizacion a 8 bits es la variante de mayor fidelidad publicada frente a las variantes de 6, 4 y 3 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base GLM-5.3-Flash, disposicion mlx-vlm glm5_next) |
| Parametros totales | 321.000 millones (upstream; 288 expertos por capa) |
| Parametros activos | 8 de 288 expertos activos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (group_size=64, escalas float16); variantes MLX 6, 4 y 3 bits, GGUF y NVFP4 publicadas por Xylolabs |
| Idiomas soportados | no disponible en la ficha; la evaluacion del cuantizado incluye ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors en layout MLX (47 shards, 334,24 GB) |
| Libreria | mlx (mlx-vlm, soporte glm5_next) |
| Pipeline | image-text-to-text |
| Repo | Xylolabs/hydra-1-flash-MLX-8bit (187 descargas, 0 likes, creado 17-12-2026) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de 321.000 millones de parametros con 288 expertos por capa y 8 activos por token, post-entrenado a partir de zai-org/GLM-5.3-Flash. La version upstream se distribuye en pesos FP8-GPTQ fusionados. Ademas del backbone de lenguaje, incluye un modulo de vision que permite el pipeline image-text-to-text, con tokenizer, chat template y procesador de vision incluidos en este repo.

El entrenamiento post-previo de Perplexity Hydra 1 Flash es RL puro, con LoRA de rango 32 y CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y conformacion de latencia de ruta critica junto con coste de herramientas. No hubo supervision en los mensajes entre agentes: los peers comparten pesos de politica, ejecutan busquedas web y codigo en un sandbox JavaScript y se coordinan de forma asincrona mediante un tablero de mensajes compartido. La escala declarada es de unos 212.000 millones de tokens entrenados en 12.000 sandboxes sobre 1.000 GPUs NVIDIA GB300 durante unos 5 dias.

La contribucion tecnica especifica de esta publicacion de Xylolabs es la cuantizacion MLX: todas las proyecciones lineales del modelo de lenguaje y los expertos MoE enrutados pasan a 8 bits afines con escalas float16, mientras que la vision tower, las normalizaciones, las hiperconexiones y los routers permanecen en sus precisiones originales, preservando el enrutamiento de expertos sin cuantizar.

## Capacidades
- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text): acepta imagenes y texto como entrada.
- Investigacion web: capacidad entrenada especificamente mediante RL para buscar en la web y ejecutar codigo en sandbox JavaScript.
- Razonamiento multiagente: varios peers con los mismos pesos se coordinan de forma asincrona mediante un tablero de mensajes compartido, y generalizan de forma zero-shot a equipos de K=8 y K=16 peers.
- Modos de esfuerzo de razonamiento (low, high y max), con datos de evaluacion en el informe tecnico para los tres niveles.
- Capacidad de codigo via ejecucion en sandbox JavaScript dentro del harness de investigacion.
- Capacidades multilingues: la evaluacion del cuantizado incluye textoss en ingles y coreano; el listado completo de idiomas soportados no esta disponible.
- Soporte de agentes: el harness y la CLI estan publicados en github.com/perplexityai/hydra.

## Casos de uso
- Investigacion web automatizada de un solo agente: Hydra esta entrenado por RL para buscar en la web, leer fuentes y ejecutar codigo en un sandbox JavaScript, por lo que puede sustituir a un analista en tareas de recopilacion de informacion.
- Investigacion multiagente de alto coste por tarea: segun el informe tecnico, escalar de K=1 a K=4 en esfuerzo alto eleva la recompensa media de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos, lo que encaja en tareas de research complejas donde el coste por tarea importa.
- Agente de investigacion legal o financiera: las evaluaciones independientes de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) usan harnesses externos y herramientas de recuperacion; el modelo puede integrarse como motor de razonamiento en ese tipo de pipelines con RAG.
- Analisis de documentos con imagenes: al soportar entrada imagen-texto, puede procesar capturas, graficos o paginas escaneadas dentro de un flujo de extraccion de datos.
- Despliegue local en infraestructura Apple Silicon: con mlx-vlm y una Mac de 512 GB de memoria unificada o dos nodos Apple Silicon se puede servir el modelo sin depender de Nvidia, util para equipos que ya trabajan en macOS.
- Evaluacion académica de cuantizacion: los resultados KL y top-1 publicados frente a las variantes de 6, 4 y 3 bits permiten estudiar la degradacion por cuantizacion en modelos MoE muy grandes.
- Generacion de codigo asistida en agentes: el harness ejecuta JavaScript en sandbox, por lo que es adecuado para prototipado de scripts y validacion de soluciones dentro de un bucle agente.

## Benchmarks y rendimiento
El autor publica una evaluacion de fidelidad de la cuantizacion frente al checkpoint FP8 upstream dequantizado a BF16, sobre WikiText-2, transcripciones de chat formateadas y texto held-out en ingles y coreano (ventanas de 512 tokens). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

En evaluacion downstream del modelo base (no de la cuantizacion), el informe tecnico reporta en WANDR: Hydra en K=1 supera a GLM-5.3-Flash en mas de 35 puntos porcentuales con esfuerzo equivalente, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea. Con K=4 y esfuerzo alto, la recompensa media sube de 65,5% a 80,6% y la latencia modelada baja de 97 a 69,3 minutos; generaliza zero-shot a K=8 y K=16.

## Requisitos de hardware
- El repo ocupa 334,24 GB en 47 shards safetensors; la model card pide una Mac con 512 GB de memoria unificada o dos nodos Apple Silicon para cargarlo en mlx-vlm.
- No cabe en ninguna GPU de consumo (RTX 4090, RTX 5090) ni en GPUs de centro de datos habituales (A100 80 GB, H100 80 GB, GB200 192 GB) de forma holgada: el tamano de pesos supera el de cualquier acelerador individual por amplio margen.
- Opciones de despliegue: mlx-vlm desde main con soporte glm5_next en macOS/Apple Silicon. Existen variantes de otros formatos publicadas por el mismo autor (GGUF, NVFP4) y variantes MLX de 6, 4 y 3 bits para entornos con limite de memoria.
- La variante de 3 bits ocupa 143,98 GB y la de 4 bits 182,03 GB, lo que reduce el requisito de memoria unificada, pero con perdida de fidelidad apreciable (Mean KL de 0,226 y 0,128 frente a 0,0655 en 8 bits).
- Latencia y throughput en esta cuantizacion: no disponible. En el modelo base, el informe tecnico reporta latencias modeladas de 97 minutos (K=1) y 69,3 minutos (K=4) por tarea en WANDR a esfuerzo alto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/hydra-1-flash-MLX-8bit | 321B (MoE, 8/288 activos) | no disponible | MIT | MLX safetensors, 334,24 GB | Requiere Apple Silicon con 512 GB de memoria unificada |
| Xylolabs/hydra-1-flash-MLX-6bit | 321B | no disponible | MIT | MLX safetensors, 258,14 GB | Mean KL 0,072980 |
| Xylolabs/hydra-1-flash-MLX-4bit | 321B | no disponible | MIT | MLX safetensors, 182,03 GB | Mean KL 0,128245; mayor degradacion |
| perplexity-ai/hydra-1-flash (upstream) | 321B (MoE) | no disponible | MIT | FP8-GPTQ fusionado, 328,37 GB | Modelo base sin cuantizar a 8 bits MLX |
| zai-org/GLM-5.3-Flash | 321B (MoE) | no disponible | no disponible | no disponible | Modelo base de partida previo al RL de Hydra |

La model card menciona comparaciones en evaluacion downstream con Claude Sonnet 5.5, Claude Opus 5.5, GPT-6.2 Sol y modelos de la frontera de Pareto coste-precision de Vals AI, pero sin detallar sus especificaciones tecnicas en la informacion disponible.

## Limitaciones y advertencias
- Requisitos de hardware extraordinarios: pese a ser una cuantizacion de 8 bits, pesa 334,24 GB y la model card exige 512 GB de memoria unificada o dos nodos Apple Silicon; no es usable en equipos convencionales ni en GPUs de consumo.
- Fidelidad imperfecta: frente al checkpoint FP8 dequantizado, el KL medio es 0,065514 (Wiki KL 0,016711, Chat KL 0,155292), con un 4,41% de desacuerdo top-1 en WikiText-2 y un 5,73% en texto held-out.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo entrenado con RL para investigacion web, el uso en entornos sin acceso a fuentes verificables aumenta el riesgo de respuestas no fundamentadas.
- Sesgos conocidos: no disponibles.
- Idiomas: el listado de idiomas soportados no esta disponible; la evaluacion de fidelidad del cuantizado solo cubre ingles y coreano.
- Contexto: la longitud de contexto de esta variante no aparece en la informacion disponible, por lo que no debe asumirse para planificacion de aplicaciones.
- Licencia MIT con atribucion obligatoria en el fichero NOTICE del repo; verificar el contenido de NOTICE antes de redistribuir.
- Dependencia de software: requiere mlx-vlm desde main con soporte glm5_next, lo que implica riesgo de fragmentacion de versiones y cambios incompatibles en la libreria.
- La cuantizacion de 8 bits no es la variante mas pequena del autor: para memoria limitada hay 6, 4 y 3 bits, aunque las variantes por debajo de 4,5 bpw (3 bits) muestran degradacion notable (Mean KL 0,226046).

## Enlaces
- Hugging Face (esta variante): https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Modelo base upstream: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base de partida: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX 6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX 4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX 3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Benchmarks detallados del autor: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit/blob/main/accuracy-by-size.csv
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-8bit/
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
