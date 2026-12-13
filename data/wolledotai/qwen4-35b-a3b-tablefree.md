# wolledotai/Qwen4-35B-A3B-TableFree

## Resumen

Qwen4-35B-A3B-TableFree es un ajuste fino (post-training) del modelo multimodal Qwen/Qwen4-35B-A3B publicado por wolledotai (WolleAI), una variante que elimina quirúrgicamente la tabla de búsqueda N-gram PLE de capa 2 (20.500 millones de parametros, 41 GB) del modelo original y la destila en el backbone para conservar el comportamiento. El resultado es un checkpoint BF16 de 72,67 GB, un 41 GB mas pequeno que el original, con una reduccion del 97,5% en RAM de CPU dedicada a la tabla PLE y un 47% mas de velocidad de decodificacion MTP-2 (161,7 frente a 110,1 tok/s en la misma GPU), manteniendo intactas las capacidades de vision (333 tensores ViT) y el modulo MTP.

El modelo resuelve un problema de despliegue muy concreto: la tabla PLE del Qwen4 original obliga a reservar decenas de gigabytes de RAM de CPU y complica el despliegue en una sola GPU. TableFree conserva razonamiento, matematicas, codigo y vision casi sin perdida, a costa de degradar el conocimiento de trivia cerrada sobre nombres propios (TriviaQA cae del 80,2% al 57,3%). Es relevante para quien necesite servir Qwen4-35B-A3B en hardware ajustado o como base limpia para fine-tuning y RL.

Se distribuye con licencia Apache 2.0, en formato safetensors (pipeline image-text-to-text) y con una release GGUF cuantizada de forma personalizada (QAD) que cabe en GPUs de 16 GB. El proyecto completo se ejecuto con menos de 150 USD de computo en RunPod.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con vision encoder ViT y modulo MTP; sin tabla PLE N-gram de capa 2 |
| Parametros totales | 36.321.774.192 (36,3 B) |
| Parametros activos | 3 B (denominacion A3B del modelo base) |
| Longitud de contexto | 65.536 tokens en las evaluaciones del autor (limite nativo del modelo base no disponible) |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF Q3_K_XL, Q4_K_XL y Q8_K_XL en el repo TableFree-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en el repo secundario |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 36,3 B de parametros totales y 3 B activos, equipado con encoder de vision ViT y un modulo MTP (multi-token prediction) para decodificacion especulativa. La innovacion del modelo base que aqui se elimina es una tabla de búsqueda N-gram PLE de capa 2 con 20,5 B de parametros (41 GB) que se consulta en CPU durante la inferencia. El autor la retira fijando `text_config.ple_layer_ids = []` y aplica una destilacion quirurgica en dos etapas para absorber su funcion en el backbone sin perturbar los 333 tensores de vision ni el MTP. Sin ese proceso, la eliminacion zero-shot colapsa el modelo (perplejidad de 4,6 a 30,8); tras la destilacion, la perplejidad queda en 4,76.

Los pesos GGUF del repo secundario no son un PTQ estandar: Q4_K_XL y Q3_K_XL se cuantizan desde este checkpoint mediante QAD (quantization-aware distillation) progresiva con profesor intacto y optimizacion quirurgica de tensores, sin ningun tensor de 2 bits (perplejidad 4,82 en Q4 y 4,92 en Q3). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset de destilacion.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento configurable (`--reasoning-effort high` en las evaluaciones).
- Razonamiento matematico de competicion: 93,3% en AIME 2025 con el modelo original y 90,0% con la cuantizacion Q3_K_XL.
- Razonamiento cientifico de nivel doctoral: 86,4% en GPQA-Diamond con Q3_K_XL.
- Comprension de imagen y texto (pipeline image-text-to-text): 93,0% en ChartQA con BF16 y 94,0% con Q3_K_XL, con recuperacion del 100% de la vision del modelo original.
- Razonamiento sobre graficos y documentos visuales (ChartQA como referencia).
- Trabajo agentico con herramientas: el autor indica que las tareas agenticas con soporte de herramientas se mantienen casi sin perdida.
- Decodificacion especulativa mediante MTP (MTP-2), que acelera la generacion.
- Compatibilidad drop-in con vLLM, transformers y llama.cpp estandar, sin parches.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en una sola GPU: al eliminar la tabla PLE de 41 GB, el checkpoint BF16 cabe en una GPU unica de 80 GB con margen y sin necesidad de reservar 39 GB de RAM de CPU, lo que simplifica la infraestructura de serving.
- Fine-tuning y RL como base limpia: el autor lo presenta explicitamente como base para post-entrenamiento; la ausencia de la tabla reduce el footprint de disco y RAM durante el entrenamiento.
- Serving de alto rendimiento con vLLM: la compatibilidad drop-in y el 47% extra de velocidad MTP-2 (161,7 tok/s) permiten mayor throughput por GPU en cargas de chat y generacion.
- Inferencia en GPU de consumo con GGUF Q3_K_XL: el archivo de 15,52 GB (13,69 GiB de VRAM) cabe en GPUs de 16 GB y en Macs de 24 GB o mas, con 232 tok/s de mediana y 274 tok/s de pico en una RTX 4090.
- Analisis de documentos y graficos: con el 93-94% de recuperacion en ChartQA, es adecuado para extraccion y razonamiento sobre tablas, charts e imagenes en pipelines de document understanding.
- Asistentes tecnicos y de razonamiento cientifico: el 86,4% en GPQA-Diamond y el 90,0% en AIME 2025 con la cuantizacion de 3 bits lo hacen viable para tutoria STEM y resolucion de problemas en produccion con hardware modesto.
- Tareas agenticas con herramientas: el autor reporta que el trabajo agentico con soporte de herramientas se mantiene casi sin perdida, lo que permite usarlo en flujos de automatizacion con function calling.

## Benchmarks y rendimiento

| Metrica | Stock Qwen4 BF16 (+41 GB PLE) | TableFree BF16 | TableFree Q3_K_XL |
|---|---:|---:|---:|
| Disco total | 112,81 GB | 71,81 GB | 15,52 GB |
| RAM de CPU para PLE | 39,1 GiB | 0,97 GiB | 0,40 GiB |
| Velocidad MTP-2 en la misma GPU | 110,1 tok/s | 161,7 tok/s (+47%) | 201,1 tok/s (1,83x) |
| ChartQA Vision (100) | 93,0% | 93,0% | 94,0% |
| AIME 2025 (30, high, 64K) | 93,3% | 76,7% a 32K | 90,0% |
| GPQA-Diamond | 86,9% (oficial) | 74,0% a 32K | 86,4% (159/184) |
| TriviaQA | 80,2% | 57,3% | no disponible |
| Perplejidad | 4,6 | 4,76 | 4,92 (Q3) / 4,82 (Q4) |

Las evaluaciones se midieron back-to-back en la misma GPU con llama.cpp estandar (`9aeaa88`), `--reasoning-effort high`, limite de 65.536 tokens y `seed=101`. En la evaluacion equiparable de 488 items a 32K en vLLM, el BF16 TableFree retuvo el 81,8% frente al 86,8% del original en 296 items no triviales, con un 4,9% menos de tokens generados.

## Requisitos de hardware

- BF16: 72,67 GB de pesos; requiere una GPU de 80 GB (A100 80GB, H100) para inferencia comoda, con solo 0,97 GiB de RAM de CPU para el residuo PLE.
- GGUF Q3_K_XL: 15,52 GB en disco y 13,69 GiB de VRAM; cabe en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB, RTX 5070 Ti) y en Macs de 24 GB o mas.
- GGUF Q4_K_XL y Q8_K_XL: incluidos en el repo secundario; el Q8 requiere mas VRAM que el Q3 pero no se detalla su footprint exacto.
- Velocidad medida en una RTX 4090 con Q3_K_XL: 232 tok/s de mediana y 274 tok/s de pico; 201,1 tok/s en la prueba comparativa MTP-2.
- Opciones de despliegue: vLLM, transformers y llama.cpp estandar, compatibles sin modificaciones; tambien Ollama a traves de los GGUF.
- No se dispone de datos de latencia o throughput para el BF16 en A100/H100 mas alla de la comparativa MTP-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ChartQA | AIME 2025 | GPQA-D | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-TableFree (BF16) | 36,3 B (3 B activos) | 65.536 en evals | 93,0% | 76,7% a 32K | 74,0% a 32K | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-TableFree Q3_K_XL | 36,3 B (3 B activos) | 65.536 en evals | 94,0% | 90,0% | 86,4% | Apache 2.0 | Hugging Face (GGUF) |
| Qwen4-35B-A3B original (BF16) | 36,3 B (3 B activos) | 65.536 en evals | 93,0% | 93,3% | 86,9% | Apache 2.0 | Hugging Face |
| Unsloth UD-Q3_K_XL (sobre Qwen4) | 36,3 B (3 B activos) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema del propio Qwen4-35B-A3B porque no se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada. Frente al original, TableFree sacrifica trivia de nombres propios y algo de rendimiento en modo razonamiento a 32K, pero gana un 47% de velocidad y reduce el footprint en 41 GB. Frente al cuantizado Unsloth UD-Q3_K_XL, el Q3_K_XL de TableFree es 2,0x mas pequeno (15,52 GB).

## Limitaciones y advertencias

- Perdida de conocimiento de trivia cerrada: TriviaQA cae del 80,2% al 57,3% al eliminar la tabla N-gram; preguntas sobre nombres propios sin contexto empeoran de forma notable.
- Caida en razonamiento con contexto limitado: en la evaluacion a 32K, AIME 2025 baja al 76,7% y GPQA-Diamond al 74,0% en BF16, frente al 93,3% y 86,9% del original a 64K.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o tasa de alucinacion en la informacion disponible; la degradacion en trivia sugiere cautela en dominios factuales.
- Idiomas soportados no documentados; no hay garantia de rendimiento multilingue mas alla del modelo base.
- La cuantizacion Q3_K_XL, aunque con recuperacion del 98,75%, introduce una perplejidad ligeramente superior (4,92 frente a 4,76 del BF16).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los pesos derivados.
- El modelo depende de la compatibilidad con la arquitectura qwen4_moe; versiones antiguas de vLLM, transformers o llama.cpp pueden no reconocer la configuracion sin tabla PLE.
- No hay informacion sobre sesgos demograficos o de otro tipo en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree
- GGUF cuantizado: https://huggingface.co/wolledotai/Qwen4-35B-A3B-TableFree-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- WolleAI: https://wolle.ai
- Autor (gr.bio): https://gr.bio
- Hilo en X: https://x.com/grdotbio/status/2131421996013490547
