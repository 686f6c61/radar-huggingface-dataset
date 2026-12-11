# RheinIndustries/Qwen4-35B-A3B-Ch5-MemoryCitation-LoRA

## Resumen

Qwen4-35B-A3B-Ch5-MemoryCitation-LoRA es un adaptador LoRA publicado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token (de ahi el sufijo A3B). El adaptador no modifica los pesos del backbone: es un paquete PEFT de 11,7 millones de parametros entrenables (22,3 MB en safetensors) que se inyecta sobre el modelo base para dotarlo de memoria factual de largo plazo y de citacion verbatim de URLs.

El problema que aborda es concreto: los LLM tienden a alucinar enlaces y a olvidar hechos recientes. Este adaptador se entrena para que el modelo reproduzca URLs exactas de releases de SDK de GitHub y noticias de 2026, y para que se abstenga (tasa de falso 404 del 0,00 %) cuando no conoce el dato. Se distribuye en tres recetas: M2 (SFT con rsLoRA en 7 vistas), M6_AbstentionCPO y M6_Soup35, un "rewarded soup" que mezcla 0,65 de M2 con 0,35 de M6_CPO y que el autor presenta como la mejor opcion drop-in.

La relevancia actual es doble: por un lado, la licencia Apache 2.0 y el tamano reducido del adaptador permiten integrarlo en pipelines existentes sin reentrenar el modelo base; por otro, el autor publica un benchmark reproducible de 278 hechos publicos de 2026 y un estudio mecanistico de 7 brazos, lo que facilita la evaluacion independiente. El adaptador es compatible con llama.cpp (GGUF), mlx-lm (Apple Silicon) y PEFT/vLLM/SGLang, y funciona sin reentrenamiento sobre la actualizacion MTP del 7 de diciembre de 2026 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; rango r=48 en capas L12-L39 y r=16 en capas mid-QSA L{11,15,19,23}, con rsLoRA |
| Parametros totales | 11 698 176 (adaptador); modelo base: 35 000 millones (aproximado, segun nomenclatura A3B) |
| Parametros activos | Aproximadamente 3 000 millones en el modelo base (MoE, 256 expertos segun la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se publica en f16 (GGUF) y safetensors; el modelo base admite UD-Q4_K_M, Q8_0 y BF16 segun los ejemplos de la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp LoRA), MLX (mlx-lm) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un transformer MoE con 256 expertos y enrutador frio (cold router), segun el perfilado incluido en el estudio del autor. La receta M2 combina un adaptador compartido de rango 48 en las capas 12 a 39 con adaptadores de rango 16 en cuatro capas intermedias (11, 15, 19 y 23) mediante rsLoRA, entrenados con SFT sobre 7 vistas del dataset. La receta M6_Soup35 es una mezcla ponderada de pesos: 0,65 x M2 + 0,35 x M6_AbstentionCPO, donde el segundo componente se entrena con CPO (preferencia) para forzar la abstitencion ante hechos desconocidos. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las 278 entradas publicas del benchmark.

La innovacion tecnica principal es el diseno de dos conjuntos de tokens separados, `fact_tokens` y `url_tokens`, con un perfilador de gradientes de 40 capas que guia la colocacion de los adaptadores. El autor reporta que el adaptador es "drop-in" puro (0 modulos a guardar) y que las conversiones PEFT, GGUF y MLX son equivalentes con coseno 1,000000. Ademas, el adaptador se mantiene compatible con la actualizacion MTP (multi-token prediction) del 7 de diciembre de 2026 del modelo base, que deja los pesos del backbone bit-exactos y aporta un 15-20 % mas de velocidad de decodificacion.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen4-35B-A3B.
- Memoria factual de largo plazo: recuperacion de hechos concretos de 2026 (releases de SDK, noticias) con una tasa de acierto verbatim del 60,67 % en el brazo M6_Soup35.
- Citacion verbatim de URLs: reproduccion exacta de enlaces de GitHub y Wikipedia, con 61,33 % de acierto exacto en M6_Soup35 (98 % en noticias de 2026 y 60 % en SDK).
- Abstitencion calibrada: 40 de 40 casos de abstitencion correcta y 0,00 % de tasa de falso 404, lo que reduce enlaces inventados.
- Soporte de tool calling y function calling: heredado del modelo base, no modificado por el adaptador.
- Capacidades de agente y razonamiento multi-paso: disponibles a traves del backbone; el adaptador no las altera.
- Capacidades multilingues: limitadas al ingles segun la model card; el backbone puede tener mas, pero no se documenta aqui.
- Compatibilidad con decodificacion especulativa MTP en llama.cpp (draft-mtp) y con offload de Engram en RAM/SSD de Unsloth (18-24 GB de VRAM o RAM unificada).

## Casos de uso

- Asistente de documentacion tecnica con citas verificables: el adaptador permite que el modelo devuelva la URL exacta de una release de SDK (por ejemplo, tailwindlabs/tailwindcss v4.3.3) en lugar de inventarla, lo que es util en portales de desarrolladores donde un enlace roto rompe la confianza.
- Atencion al cliente con base de conocimiento factual: al abstenerse cuando no conoce un dato (0 % de falso 404), el modelo puede escalar a un humano en lugar de alucinar, lo que reduce el coste de correccion en produccion.
- Generacion de changelogs y notas de version: el modelo puede redactar entradas de release citando el commit o la release de GitHub exacta, integrable en pipelines de CI/CD que publican notas automaticamente.
- Verificacion de hechos en articulos y blogs: dado un texto, el modelo puede contrastar afirmaciones contra su memoria factual de 2026 y devolver la fuente URL, util para editores y equipos de contenido.
- Investigacion sobre memoria en LLM: el adaptador y el benchmark de 278 hechos publicos sirven como baseline reproducible para estudiar colocacion de adaptadores, abstitencion y olvido catastrofico en arquitecturas MoE.
- Despliegue en Apple Silicon para prototipado: la version MLX (27,6 MB) permite probar el adaptador en un Mac con mlx-lm sobre el modelo base cuantizado a 4 bits, sin GPU dedicada.
- Servicio de inferencia de bajo coste: con llama.cpp y offload de Engram (18-24 GB de VRAM), el adaptador se puede servir en una unica GPU consumer de gama alta o en RAM unificada, manteniendo la decodificacion especulativa MTP.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (benchmark Base-Qwen4 Knowledge-Frontier 2026, 278 hechos publicos):

| Brazo | Hecho no visto % | URL verbatim exacta % | Hecho + URL % | Tasa falso 404 % | Retencion general % |
|---|---|---|---|---|---|
| M0_Base (referencia) | 43,33 | 2,67 | 2,00 | 20,00 | 95,83 |
| M2_Shared_Peak_DropIn | 58,00 | 56,67 (98 % en noticias 2026) | 55,33 | 0,00 (40/40 abstitencion) | 95,83 (0,00 pp de perdida) |
| M6_Soup35 (mejor drop-in) | 60,67 | 61,33 (60 % SDK, 98 % noticias) | 59,33 | 0,00 (40/40 abstitencion) | 91,67 |
| M4_ColdMoE_Router (mejor global, no incluido en este repo) | no disponible | 72,67 | no disponible | 0,00 | 95,83 (0,00 pp de olvido) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son especificos del benchmark del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 22,3 MB (PEFT/GGUF) o 27,6 MB (MLX); el coste real lo determina el modelo base. Con cuantizacion UD-Q4_K_M y offload de Engram de Unsloth, el autor reporta 18-24 GB de VRAM o RAM unificada.
- GPU recomendadas: no especificadas en la informacion; por el perfil del modelo base (35B MoE con 3B activos) son razonables una RTX 4090 (24 GB) con cuantizacion agresiva, una A100 40/80 GB o una H100 para BF16.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M y offload de Engram en una GPU de 24 GB; en Apple Silicon mediante mlx-lm con el modelo base a 4 bits.
- Opciones de despliegue: llama.cpp (llama-server con `--lora` y `--spec-type draft-mtp`), mlx-lm, PEFT con Transformers, vLLM y SGLang.
- Latencia y throughput: el autor reporta un 15-20 % mas de velocidad de decodificacion con la actualizacion MTP del modelo base; no se aportan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ch5-MemoryCitation-LoRA (M6_Soup35) | 11,7 M en adaptador; 35B base con 3B activos | No disponible | LoRA de memoria factual y citacion verbatim | Apache 2.0 | Hugging Face (87 descargas) |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | Modelo generalista MoE | No disponible en la informacion | Hugging Face (Qwen) |
| M4_ColdMoE_Router (mismo estudio, no incluido en este repo) | No disponible | No disponible | Congelacion selectiva de 2 expertos por capa en L16-L31 | Apache 2.0 (segun el estudio) | GitHub del autor |

No se dispone de comparativas con adaptadores de memoria de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo cubre ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La memoria factual esta acotada al benchmark de 278 hechos de 2026; fuera de ese dominio la abstitencion puede ser excesiva o insuficiente.
- La retencion general de M6_Soup35 cae al 91,67 % frente al 95,83 % del base (una perdida de 4,16 pp), por lo que puede degradar ligeramente tareas generales.
- El modelo base puede alucinar en dominios no cubiertos por el adaptador; la abstitencion calibrada no elimina el riesgo fuera del benchmark.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las citas en produccion; se recomienda verificacion externa de URLs.
- El adaptador depende de la version del modelo base; la compatibilidad con futuras actualizaciones de Qwen4 no esta garantizada mas alla de la MTP del 7 de diciembre de 2026.
- El repositorio tiene 87 descargas y 2 likes, por lo que la validacion comunitaria es todavia muy limitada.
- No se documentan sesgos especificos del adaptador; los del modelo base no se detallan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-Ch5-MemoryCitation-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de estudio: https://github.com/Rhein-Industries/qwen4-longterm-memory-study
- Estudio de colocacion y N-gram PLE: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- GGUF del modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX del modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
