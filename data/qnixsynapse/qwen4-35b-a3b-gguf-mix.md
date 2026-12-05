# qnixsynapse/Qwen4-35B-A3B-GGUF-MIX

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (mezcla de expertos) desarrollado por el equipo Qwen (Alibaba). Con 35.900 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B), combina una arquitectura hibrida que incluye atencion lineal/SSM, un mecanismo de "engram" o tabla PLE (per-layer token embeddings) y conexiones hiper-residuales. Esta ficha describe la cuantizacion GGUF personalizada publicada por qnixsynapse, no los pesos originales en precision completa.

La publicacion de qnixsynapse es una mezcla de cuantizaciones de precision mixta disenada especificamente para GPUs con 8 GiB de VRAM (probada en una Intel Arc A750 via Vulkan) combinadas con 31 GiB de RAM del sistema, usando el offload de expertos MoE a CPU de llama.cpp. Se compone de dos ficheros: el modelo base cuantizado a Q4_K_M con capas densas promovidas a Q5_K y Q6_K, y una tabla de embeddings "engram" separada cuantizada a Q5_1.

Es relevante ahora porque demuestra una tecnica de cuantizacion por analisis de SQNR y valores atipicos por tensor, que permite ejecutar un modelo MoE de casi 36.000 millones de parametros en hardware de gama media mediante la separacion de la tabla de embeddings y el offload selectivo de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal/SSM, engram (PLE) e hyper-connections (arquitectura `qwen4exp`) |
| Parametros totales | 35.896.231.808 (35,90 B) |
| Parametros activos | ~3 B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (base), Q5_K, Q6_K, Q5_1 (engram), BF16, F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 41 bloques y 911 tensores en la version cuantizada. Los expertos enrutados (`ffn_*_exps`) concentran 33.020 millones de parametros, aproximadamente el 92% del total, mientras que el tronco denso suma unos 1.790 millones de parametros (5%). El tronco incluye atencion estandar (`attn_q`, `attn_k`, `attn_v`, `attn_output`), atencion lineal/SSM (`attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha`), un indexador (`indexer.q_proj`, `indexer.k_proj`), expertos compartidos (`ffn_*_shexp`), routers (`ffn_gate_inp`) y conexiones hiper-residuales (`hc_*`).

La innovacion principal de esta publicacion no reside en el entrenamiento sino en la cuantizacion. El autor uso `ggml-inspect_v2.py` para analizar por tensor el SQNR y los valores atipicos. Los expertos enrutados presentan distribuciones casi gaussianas (factor de cresta bajo) y se cuantizaron a Q4_K (22,5-22,6 dB SQNR) con `ffn_down_exps` promovido a Q6_K (34,8 dB). El tronco denso muestra colas pesadas (curtosis excesiva) y se fijo a Q5_K (27,0-28,3 dB SQNR). La tabla engram `per_layer_token_embd.weight`, con forma [128, 160003584] y 20.480 millones de elementos, no admite K-quants por tener filas de longitud 128 no divisible por 256, por lo que se evaluaron formatos de bloque 32 y se eligio Q5_1 (28,5 dB SQNR, 0,02% de valores a cero) frente a Q5_0 (5,73% de valores a cero). No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Razonamiento y procesamiento de lenguaje natural segun el modelo base Qwen4.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no confirmado en la informacion disponible.
- Capacidad especial de "engram" (tabla PLE de embeddings por capa y token) que el modelo base incorpora de forma nativa.
- Ejecucion en llama.cpp con offload de expertos MoE a CPU y cache LRU de expertos en VRAM.

## Casos de uso

- Inferencia en GPUs de 8 GiB de VRAM: el diseno esta optimizado para ejecutar un MoE de 35,9 B con solo 8 GiB de VRAM y 31 GiB de RAM, usando `-cmoe` para offload de expertos y `--moe-cache-mib` para cachear expertos en VRAM. Adecuado para estaciones de trabajo modestas.
- Despliegue en hardware Intel Arc: probado en una Arc A750 via Vulkan, lo que permite aprovechar GPUs de Intel en entornos donde no hay CUDA.
- Servicio de chat local con `llama-server`: la model card incluye un comando de ejemplo con temperatura 1.0, top-p 0.95, top-k 20 y min-p 0.0, pensado para conversacion.
- Prototipado de agentes y asistentes en local: al ser un modelo conversacional con licencia Apache 2.0, sirve para experimentar sin restricciones de uso comercial.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta el analisis SQNR por tensor, util como referencia para quien quiera replicar cuantizaciones mixtas en otros MoE.
- Investigacion sobre arquitecturas hibridas SSM/atencion: al conservar el tronco denso a Q5_K y los kernels SSM en F32/BF16, permite estudiar el comportamiento de estas capas con perdida de precision controlada.
- Despliegue con separacion de ficheros: la tabla engram en un GGUF independiente permite cargarla o descartarla segun la RAM disponible, util en entornos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de calidad de cuantizacion (SQNR por tensor), no resultados de tareas como MMLU, HumanEval o GSM8K:

| Metrica de cuantizacion | Valor |
|---|---|
| SQNR expertos `ffn_gate_exps`/`ffn_up_exps` (Q4_K) | 22,5-22,6 dB |
| SQNR `ffn_down_exps` (Q6_K) | 34,8-34,9 dB |
| SQNR tronco denso (Q5_K) | 27,0-28,3 dB |
| SQNR `output.weight` (Q6_K) | 34,8 dB |
| SQNR tabla engram (Q5_1) | 28,5 dB |
| Coseno por fila engram Q5_1 (media / p1) | 0,99929 / 0,99903 |

## Requisitos de hardware

- VRAM: 8 GiB es el objetivo de diseno (probado en Intel Arc A750). El modelo base Q4_K_M ocupa 21,26 GiB y la tabla engram Q5_1 ocupa 14,31 GiB, pero gracias al offload de expertos a CPU solo una parte reside en VRAM.
- RAM del sistema: 31 GiB en la configuracion de referencia.
- GPU recomendadas: Intel Arc A750 (probada); cualquier GPU con 8 GiB o mas de VRAM compatible con Vulkan o CUDA deberia poder usar el mismo esquema, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs de 8 GiB mediante offload de expertos a CPU.
- Opciones de despliegue: llama.cpp (`llama-server` y binarios compatibles) con las opciones `-cmoe` y `--moe-cache-mib`; el fichero engram se carga con `--ple`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos comparables ni especificaciones del modelo base original que permitan una comparacion fiable de parametros, contexto o benchmarks.

## Limitaciones y advertencias

- Es una cuantizacion de comunidad (autor qnixsynapse), no una publicacion oficial de Qwen; la calidad puede diferir de los pesos originales.
- La cuantizacion introduce perdida de precision: el tronco denso y la tabla engram son los elementos mas sensibles, segun el propio analisis SQNR del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue especifico de esta cuantizacion.
- La longitud de contexto no esta documentada en la informacion disponible; no se debe asumir un valor concreto.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base original Qwen/Qwen4-35B-A3B.
- El esquema de offload de expertos a CPU depende de llama.cpp y de opciones concretas (`-cmoe`, `--moe-cache-mib`, `--ple`); otras herramientas pueden no soportar la separacion de la tabla engram.
- El rendimiento depende fuertemente del ancho de banda de memoria del sistema y de la GPU; no hay datos de latencia publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qnixsynapse/Qwen4-35B-A3B-GGUF-MIX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
