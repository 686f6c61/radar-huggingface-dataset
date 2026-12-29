# Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4 es una version cuantizada de XHToken/Spark-X2.6-4B-Base, un modelo de lenguaje de 4.000 millones de parametros orientado a generacion de texto, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole con nucleos Tensix). La cuantizacion emplea block floating point (bfloat4_b para las capas de atencion y MLP, bf16 para el resto) dentro del stack tt-metal/ttnn, con lo que el modelo ocupa 2.798 GB empaquetado frente a los 16.4 GB del repositorio completo.

El modelo resuelve la necesidad de desplegar LLMs sobre hardware de inferencia alternativo a las GPU convencionales, comprimiendo el peso hasta formato BFP4 con una perdida media de KL de 0.03158 frente al modelo original en BF16 (medida sobre 8.188 posiciones de texto en ingles y coreano). Es relevante ahora porque el ecosistema Tenstorrent esta madurando con runners dedicados (tensix-runner v0.4.0+) y porque demuestra que modelos de 4B pueden correr en un solo chip Blackhole p300c con 58,2 W de consumo y 1.206 J/token en decodificacion trazada.

La arquitectura subyacente es un transformer decoder-only de 4B parametros con ventana de contexto no especificada en esta ficha; el modelo base es apache-2.0 y soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Spark-X2.6-4B-Base; arquetipo exacto no disponible) |
| Parametros totales | 4B (segun nombre del modelo; dato no verificado en esta ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, bf16 en resto), BFP8 (bfloat8_b), Q4_K_M (llama.cpp), BF16 (modelo base) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout Tenstorrent Tensix; cuantizacion BFP4/BFP8; tambien GGUF Q4_K_M via repo hermano |

## Arquitectura y entrenamiento

El modelo base subyacente (XHToken/Spark-X2.6-4B-Base) es un transformer decoder-only de 4B parametros, aunque esta model card no detalla la arquitectura interna (capas, atencion, cabezas) ni la composicion del dataset de preentrenamiento. Tampoco se documenta si hubo etapas de RLHF o DPO; la model card lo declara explicitamente como un pretrained base model cuyo unico proposito es continuar texto, sin fine-tuning de instrucciones.

La innovacion tecnica de esta variante es la cuantizacion block floating point aplicada mediante el stack tt-metal/ttnn de Tenstorrent, que opera sobre los nucleos Tensix (tiles de bfloat4_b y bfloat8_b). El repo incluye scripts auxiliares `pack_tensix.py` y `verify_grid.py` (Apache 2.0, Xylolabs). Para BFP4, atencion y MLP se cuantizan a bfloat4_b manteniendo el resto en bf16; para BFP8 se aplica bfloat8_b en las mismas capas. La perdida media de KL frente al modelo BF16 es de 0.03158 para BFP4 y 0.00029 para BFP8, evaluadas sobre 8.188 posiciones de texto en ingles y coreano. El weight packing arroja 2.798 GB para BFP4 y 4.685 GB para BFP8.

## Capacidades

- Generacion de texto autoregresiva (modelo base, sin fine-tuning de chat).
- Continuacion de texto en ingles y chino.
- Razonamiento, codigo y matematicas en calidad de modelo base de 4B (sin benchmark publicado en esta ficha).
- Soporte de tool calling / function calling: no disponible de forma nativa (base model).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; depende de frameworks externos sobre el base.
- Multilingue limitado a en y zh; no se declaran otros idiomas.
- Sin capacidades de vision, audio, modo thinking ni decodificacion especulativa documentadas.
- Ejecucion en aceleradores Tenstorrent (Wormhole, Blackhole) via tensix-runner.

## Casos de uso

- Inferencia soberana en hardware Tenstorrent: despliegue del modelo en un chip Blackhole p300c con 58,2 W de potencia y 45,42 tok/s de decode (d0) para entornos que quieren evitar GPU NVIDIA/AMD y operar con TT-Metal.
- Aplicaciones embebidas con presupuesto termico reducido: el formato BFP4 cabe en 2.798 GB y consume 1,206 J/token, apto para dispositivos edge con energia limitada.
- Generacion de texto en chino e ingles en pipelines de extraccion, resumen y continuacion: el modelo mantiene calidad cercana a BF16 (KL 0.03158) y es un base model ligero para tareas de completion.
- Base para fine-tuning ligero: al ser apache-2.0 y de 4B, sirve como punto de partida para adaptaciones LoRA sobre tareas de dominio en ingles o chino, partiendo del repo BF16 oficial y no del empaquetado BFP4.
- Prototipado y evaluacion de la cadena de cuantizacion Xylolabs: util para desarrolladores que quieran medir la degradacion de BFP4 frente a BFP8 y BF16 antes de exportar otros modelos.
- Evaluacion de rendimiento de kernels Tensix: el repo incluye trazas eager vs traced con comparacion greedy exacta (32/32 match) que sirve a investigadores que validan kernels tt-metal/ttnn.
- Inferencia en produccion sobre GGUF Q4_K_M: para hosts x86 sin aceleradores Tenstorrent, el repo hermano Xylolabs/Spark-X2.6-4B-Base-GGUF (2.600 GB, KL 0.02702) permite correr con llama.cpp en CPU o GPU commodity.

## Benchmarks y rendimiento

Rendimiento medido sobre un chip Blackhole p300c (QuietBox 2, `tensix-runner` fuente 2026-12-21, `tensix-kernels` 2026-12-20, decode trazado de un solo usuario, mediana de 3 ejecuciones; 32/32 coincidencia greedy exacta eager-to-traced):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia de placa | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 1 | 3.963,73 | 45,42 | 43,73 | 48,27 | 58,2 W | 1,206 J/tok |

Calidad (perdida media de KL frente a BF16 sobre 8.188 posiciones en ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4/` | MLP y atencion bfloat4_b, resto bf16 | 2,798 | 0,03158 |
| `bfp8/` | MLP y atencion bfloat8_b, resto bf16 | 4,685 | 0,00029 |
| Q4_K_M (llama.cpp) | GGUF Q4_K_M | 2,600 | 0,02702 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Blackhole y Wormhole (nucleos Tensix). El repo no cubre GPU convencionales en los formatos bfp4/bfp8.
- VRAM/espacio: 2.798 GB empaquetado para BFP4; 4.685 GB para BFP8; 16.4 GB para el repo completo (BF16 + variantes).
- Consumo y energia del chip: 58,2 W de placa y 1.206 J/token en Blackhole p300c con `bfp8/`.
- GPU de consumo: no aplica; para hosts sin Tenstorrent se ofrece el repo GGUF Q4_K_M (2.600 GB), que si puede ejecutarse con llama.cpp en CPU o GPU convencionales.
- Opciones de despliegue: `tensix-runner` v0.4.0+ con `tensix-kernels` (clonado con `--branch v0.4.0 --depth 1`); llama.cpp via GGUF Q4_K_M.
- Latencia y throughput: pp512 = 3.963,73 tok/s; tg128 a 0 tokens de contexto = 45,42 tok/s; tg128 a 4096 = 43,73 tok/s; tg512 = 48,27 tok/s en un solo Blackhole p300c.
- La primera ejecucion compila kernels y tarda mas que las posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4 (este) | 4B | no disponible | BFP4 Tensix | Apache 2.0 | Hugging Face + tensix-runner | Foco en Blackhole/Wormhole |
| Spark-X2.6-4B-Base (base) | 4B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face (XHToken) | Modelo de referencia en calidad |
| Spark-X2.6-4B-Base-GGUF (Q4_K_M) | 4B | no disponible | GGUF llama.cpp | Apache 2.0 | Hugging Face (Xylolabs) | 2,600 GB; KL 0,02702; para x86/GPU |
| Modelos 4B de la competencia (Llama 3.2 3B, Qwen2.5-3B, Phi-3.5-mini) | 3-4B | no disponible en esta ficha | varios | varias | varios | No comparados en la model card |

La informacion proporcionada no incluye comparativas con modelos ajenos al linaje Spark-X2.6. No se han publicado benchmarks de tarea en la model card, por lo que la comparativa de rendimiento con alternativas es no disponible.

## Limitaciones y advertencias

- Es un base model sin fine-tuning de instrucciones: no responderá de forma conversacional ni sigue instrucciones de sistema; hay que hacer prompting de continuacion o fine-tuning.
- Idiomas limitados a ingles y chino; no se soporta espanol de forma declarada.
- Cuantizacion BFP4 con perdida KL de 0.03158 frente a BF16: mayor degradacion que BFP8 (0.00029) y que Q4_K_M (0.02702). Para tareas sensibles, preferir BFP8 o BF16.
- La cuantizacion BFP4/BFP8 esta orientada a Tenstorrent Tensix: no es portable directamente a CUDA/ROCm sin reprocesar pesos.
- `tensix-runner` y `tensix-kernels` son proyectos de la comunidad Xylolabs, no afiliados a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Ecosistema joven: la primera ejecucion recompila kernels y la version minima requerida es v0.4.0; los workflows fuera de esa ruta no estan soportados.
- No se han publicado benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.), lo que impide estimar calidad downstream.
- Tamaño y contexto del modelo base no verificados: el nombre indica 4B y el conteo oficial de parametros del base no se aporta en esta ficha.
- Riesgo de alucinacion propio de un modelo de 4B en formato cuantizado; no se documenta filtrado de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE con los cambios introducidos por Xylolabs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repo hermano GGUF Q4_K_M: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-tenstorrent-tensix/
- Repo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
