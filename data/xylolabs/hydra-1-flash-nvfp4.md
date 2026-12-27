# Xylolabs/hydra-1-flash-NVFP4

## Resumen

Hydra 1 Flash NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo Perplexity Hydra 1 Flash, un modelo MoE de 321.000 millones de parametros (8 de 288 expertos activos por token) postentrenado por Perplexity a partir de GLM-5.3-Flash mediante aprendizaje por refuerzo asincrono a gran escala para investigacion web con agentes unicos y multiples. El checkpoint cuantizado lo publica Xylolabs y reduce el release original en FP8 de 328,37 GB a 204,43 GB repartidos en 48 shards de safetensors.

La cuantizacion afecta a los bloques MLP densos (capas 0 a 2) y a todos los expertos MoE enrutados de las capas 3 a 44 (288 expertos por capa), que pasan a pesos de 4 bits E2M1 con escalas de bloque FP8 E4M3 y escalas de entrada calibradas. Quedan en BF16 de origen la torre de vision, los embeddings de token, el `lm_head`, los bloques de atencion, los expertos compartidos, los routers, las layer norms y los pesos MTP de la capa 45.

Su relevancia radica en que mantiene el pipeline image-text-to-text y la licencia MIT del modelo original al tiempo que rebaja el requisito de memoria en aproximadamente un 38 %. Ahora bien, el autor advierte de que esta build concreta puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona, y recomienda esperar una build corregida o usar el checkpoint original o los ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base GLM-5.3-Flash), con torre de vision y pesos MTP en la capa 45 |
| Parametros totales | 321.000 millones (modelo base) |
| Parametros activos | 8 de 288 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt `group_size=16`), pesos W4A16_NVFP4 y W4A4_NVFP4; FP8 E4M3 en escalas de bloque; BF16 en capas no cuantizadas |
| Idiomas soportados | No disponible (en la evaluacion se mencionan textos en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 204,43 GB); tambien disponibles GGUF y MLX en 8/6/4/3 bits |

## Arquitectura y entrenamiento

El modelo original es un MoE derivado de GLM-5.3-Flash con 321.000 millones de parametros totales, 288 expertos por capa y 8 activos por token. El postentrenamiento de Perplexity es puramente de aprendizaje por refuerzo: LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento con esfuerzo mixto y modelado de coste de herramientas y de latencia en la ruta critica, sin supervision sobre los mensajes entre agentes. El entrenamiento escala a unos 212.000 millones de tokens procesados en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 dias. Los pesos originales se publican como FP8-GPTQ fusionado.

En esta version de Xylolabs, los bloques MLP densos de las capas 0 a 2 y los expertos enrutados de las capas 3 a 44 se cuantizan a 4 bits E2M1 con escalas de bloque FP8 E4M3 y escalas de entrada calibradas mediante ModelOpt con `group_size=16`. El resto de componentes (torre de vision, embeddings, `lm_head`, atencion, expertos compartidos, routers, layer norms y pesos MTP) se conservan en BF16. El modelo esta disenado para compartir los mismos pesos de politica entre varios agentes que ejecutan busquedas web y codigo en un sandbox de JavaScript y se coordinan de forma asincrona mediante un tablon de mensajes compartido.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Investigacion web con agentes: busqueda web y ejecucion de codigo en sandbox JavaScript.
- Coordinacion multi-agente asincrona mediante un tablon de mensajes compartido, con generalizacion zero-shot a equipos de hasta K=16 pares.
- Niveles de esfuerzo de razonamiento configurables (`low`, `high`, `max`).
- Soporte de tool calling y de ejecucion de herramientas con modelado de coste y latencia.
- Capacidades multilingues: no disponible como lista oficial; la evaluacion menciona ingles y coreano.
- Pesos MTP (multi-token prediction) en la capa 45.
- Licencia MIT con atribucion mediante fichero NOTICE.

## Casos de uso

- Investigacion web autonoma: el modelo ejecuta busquedas y sintetiza resultados con un bucle de herramientas propio, apoyado en el entrenamiento RL sobre 12.000 sandboxes para tareas de research.
- Agentes multi-agente para analisis legal o financiero: puede coordinar varios pares con los mismos pesos y un tablon compartido; Vals AI lo evalua en Legal Research Bench v2 y Finance Agent v2.1 con harness y herramientas de recuperacion externas.
- Automatizacion de tareas de codigo en sandbox: ejecuta JavaScript en un entorno aislado, lo que permite pipelines de analisis de datos o verificacion de hipotesis sin acceso directo al sistema anfitrion.
- Duplicacion de documentacion multimodal: al aceptar image-text-to-text, puede procesar capturas, graficos o paginas escaneadas junto a texto, siempre que la torre de vision en BF16 este desplegada integra.
- Prototipado de agentes de investigacion en equipos con pocos recursos: la reduccion de 328,37 GB a 204,43 GB facilita desplegar el modelo en nodos con memoria limitada frente al FP8 original.
- Evaluacion comparativa de tecnicas de cuantizacion: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten reproducir la KL media frente al checkpoint FP8 deconvertido a BF16.

## Benchmarks y rendimiento

La model card incluye una evaluacion de fidelidad de cuantizacion frente al checkpoint FP8 de origen deconvertido a BF16, medida en una NVIDIA DGX Spark sobre WikiText-2, transcripciones de chat formateadas y texto en ingles y coreano con ventanas de 512 tokens:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 204,43 GB | 0,071948 | 0,270599 | 0,055372 | 0,132640 | 91,39 % | 91,50 % | 6/7 |
| Xylolabs W4A4_NVFP4 | 204,43 GB | 0,123862 | 0,376254 | 0,087802 | 0,195973 | 88,47 % | 89,27 % | 7/7 |

Del modelo base, la model card cita resultados de WANDR (recompensa media en `low`, `high` y `max`): Hydra con K=1 supera a GLM-5.3-Flash en mas de 35 puntos porcentuales a esfuerzo equivalente, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea; escalar de K=1 a K=4 en esfuerzo `high` eleva la recompensa media del 65,5 % al 80,6 % y reduce la latencia modelada de 97 a 69,3 minutos. No se proporcionan tablas numericas de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint NVFP4 ocupa 204,43 GB en disco, por lo que la inferencia requiere del orden de 210-230 GB de memoria de GPU una vez anadidos el contexto KV y los buffers de ejecucion (estimacion no publicada por el autor).
- La evaluacion se realizo en una NVIDIA DGX Spark.
- No cabe en GPU consumer como RTX 4090 (24 GB); requeriria multiples GPU o el uso de las variantes GGUF/MLX en 3 o 4 bits para reducir el requisito.
- El autor recomienda ejecutar Hydra en llama.cpp con los ficheros GGUF; la ejecucion en vLLM no se recomienda con esta build por la fusion de escalas.
- Formatos alternativos publicados por el mismo autor: GGUF, MLX-8bit, MLX-6bit, MLX-4bit y MLX-3bit.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash NVFP4 (este checkpoint) | 321.000 millones totales (MoE, 8/288 activos) | No disponible | Mean KL 0,1326 (W4A16) y 0,1960 (W4A4) frente al FP8; 91,39 % / 88,47 % de Top-1 en Wiki | MIT | Hugging Face, 204,43 GB, 48 shards |
| perplexity-ai/hydra-1-flash (FP8 original) | 321.000 millones totales | No disponible | Referencia de la evaluacion | MIT | Hugging Face, 328,37 GB |
| zai-org/GLM-5.3-Flash (base) | 321.000 millones totales | No disponible | Base del postentrenamiento; queda mas de 35 puntos porcentuales por debajo de Hydra en WANDR a esfuerzo equivalente | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Aviso explicito del autor: esta build puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; hasta que se publique una build corregida se recomienda usar el checkpoint original o los GGUF.
- La cuantizacion W4A4 presenta mayor divergencia en KL (0,1970 de media) que W4A16 (0,1326), especialmente en transcripciones de chat (0,3763 frente a 0,2706).
- La longitud de contexto no se publica en la informacion disponible, por lo que no se puede garantizar soporte de ventanas largas.
- No hay listado oficial de idiomas soportados; la evaluacion de fidelidad solo cubre ingles y coreano.
- La torre de vision, los routers y los expertos compartidos permanecen en BF16, de modo que su memoria no se beneficia de la cuantizacion.
- El modelo es de tipo agente y puede ejecutar codigo en sandbox; en produccion conviene aislar el entorno y controlar las llamadas a herramientas.
- La licencia es MIT, compatible con uso comercial, pero requiere mantener la atribucion indicada en el fichero NOTICE.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base de GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Repositorio del harness y CLI: https://github.com/perplexityai/hydra
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmarks externos de Vals AI (Legal Research Bench v2): https://www.vals.ai/benchmarks/legal_research
