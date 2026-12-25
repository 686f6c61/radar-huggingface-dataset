# superbolt-labs/gemma-4-26B-A4B-it-EXL3

## Resumen

`superbolt-labs/gemma-4-26B-A4B-it-EXL3` es una cuantizacion EXL3 del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por SuperBolt Labs y orientada a inferencia con ExLlamaV3 y servidores compatibles como TabbyAPI, vLLM (mediante plugin) y SGLang. El modelo base es un transformer con arquitectura MoE de 30 capas, 128 expertos enrutados y 8 activos, con torre de vision para tareas imagen-texto.

La cuantizacion emplea una asignacion de bits guiada por sensibilidad KL por tensor (flujo `sc_trace`, `sc_measure --shaped` y `sc_optimize --alpha 2.0`) con el metodo SuperBolt EXL3-SC (`hq2`), preservando embeddings, `lm_head` y torre de vision en 6 bits. El resultado son cuatro variantes (4.00, 3.50, 3.00 y 2.50 bits por peso) que reducen el peso en VRAM desde 50,90 GiB en BF16 a entre 13,64 GiB y 8,90 GiB, con perdidas de calidad medidas mediante KLD y coincidencia Top-1.

Es relevante para desarrolladores que quieran ejecutar un modelo MoE multimodal de ~26B parametros totales y ~4B activos en GPUs de consumo (16 GiB o 12 GiB segun variante) manteniendo la torre de vision y una degradacion medible y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (30 capas, 128 expertos enrutados, 8 activos) con torre de vision |
| Parametros totales | ~26B (segun nombre del modelo base; dato exacto no disponible) |
| Parametros activos | ~4B (segun nombre del modelo base; dato exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 / EXL3-SC (`hq2`), variantes 4.00, 3.50, 3.00 y 2.50 bpw; embeddings, `lm_head` y torre de vision en 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | EXL3 (libreria `exllamav3`, repositorio Hugging Face) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 30 capas, 128 expertos enrutados y 8 activos por token, con capacidad multimodal imagen-texto mediante torre de vision. La variante publicada en este repositorio no ha sido entrenada desde cero: es una cuantizacion post-entrenamiento del checkpoint `google/gemma-4-26B-A4B-it`.

El proceso de cuantizacion usa un trazado de sensibilidad KL por tensor (`sc_trace`), una medicion con forma (`sc_measure --shaped`) y una optimizacion con `alpha 2.0` (`sc_optimize --alpha 2.0`), con notas de asignacion tipo LDLQ. Se preservan en 6 bits los embeddings, `lm_head` y la torre de vision, y se ofrecen cuatro niveles de compresion. La verificacion reporta PPL, KLD medio y coincidencia Top-1% frente a la referencia BF16 (50,90 GiB, PPL 1,1776, suelo de ruido KLD 0,00075 y Top-1 99,43%). No hay informacion sobre datasets de entrenamiento, RLHF/DPO ni innovaciones de atencion del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en un modelo de tipo instruccion (`-it`).
- Procesamiento multimodal imagen-texto mediante torre de vision cuantizada a 6 bits.
- Ejecucion eficiente por arquitectura MoE con 8 expertos activos de 128.
- Compatibilidad con ExLlamaV3, TabbyAPI, vLLM (plugin `yeasah/vllm-exl3-plugin`, NVIDIA sm_80+) y SGLang (`sybil-solutions/trellis-serve`).
- Soporte de cache KV en FP8 en los ejemplos de servicio (`--kv-cache-dtype fp8` / `fp8_e4m3`).
- Tool calling, function calling, uso de agentes, capacidades multilingues, modo de razonamiento extendido y soporte de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal en GPU de 16 GiB: la variante `main` (4.00 bpw) ocupa 13,64 GiB de pesos y deja 8,9 GiB de cache KV en una RTX 3090 o 16,9 GiB en una RTX 5090, suficiente para cargas de vision y texto en un mismo servicio.
- Servicio en entornos de 12 GiB: las variantes 3.00 bpw (10,54 GiB de pesos) y 2.50 bpw (8,90 GiB) caben en GPUs de 12 GiB con 12,0 GiB o 13,6 GiB de cache KV disponible en una 3090 respectivamente.
- Evaluacion de calidad frente a BF16: los datos de KLD y Top-1% permiten decidir la variante segun el presupuesto de VRAM, con una degradacion documentada de 0,00712 a 0,04814 nats de KLD entre 4.00 y 2.50 bpw.
- Servidor de inferencia con vLLM o SGLang: los comandos de ejemplo permiten levantar un endpoint HTTP (`--port 8000`) con cache KV FP8 sobre GPUs NVIDIA sm_80+.
- Integracion en pipelines de vision por computador y analisis documental: el modelo acepta entradas imagen-texto y mantiene la torre de vision sin cuantizar a baja precision, lo que resulta adecuado para descripcion de imagenes y preguntas sobre documentos escaneados.
- Experimentacion local con TabbyAPI/ExLlamaV3: la descarga por revision (`main`, `3.50bpw`, `3.00bpw`, `2.50bpw`) permite seleccionar el compromiso entre huella de VRAM y fidelidad al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona metricas de fidelidad de cuantizacion frente a BF16:

| Variante | Peso en VRAM | PPL | KLD medio (nats) | Coincidencia Top-1% | Min GPU |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 50,90 GiB | 1,1776 | 0,00075 (suelo) | 99,43% | no disponible |
| `main` (4.00bpw_hq2_sc) | 13,64 GiB | 1,1856 | 0,00712 | 98,22% | 16 GiB |
| 3.50bpw | 11,99 GiB | 1,1924 | 0,01330 | 97,76% | 16 GiB |
| 3.00bpw | 10,54 GiB | 1,2054 | 0,02411 | 96,82% | 12 GiB |
| 2.50bpw | 8,90 GiB | 1,2360 | 0,04814 | 95,42% | 12 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,64 GiB de pesos en la variante `main`, 11,99 GiB en 3.50bpw, 10,54 GiB en 3.00bpw y 8,90 GiB en 2.50bpw, sin contar la cache KV.
- Cache KV disponible indicada: 8,9 GiB en RTX 3090 y 16,9 GiB en RTX 5090 con la variante `main`; 13,6 GiB en 3090 y 21,6 GiB en 5090 con 2.50bpw.
- GPU recomendadas: la model card cita RTX 3090 y RTX 5090 como referencias de memoria; el soporte de vLLM indica NVIDIA sm_80 o superior.
- GPUs de consumo: si, cabe en GPUs de 16 GiB con las variantes `main` y 3.50bpw, y en GPUs de 12 GiB con 3.00bpw y 2.50bpw.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI; vLLM con el plugin `yeasah/vllm-exl3-plugin`; SGLang con `sybil-solutions/trellis-serve` y `--quantization exl3`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `superbolt-labs/gemma-4-26B-A4B-it-EXL3` | ~26B totales, ~4B activos (MoE) | no disponible | PPL 1,1856 y KLD 0,00712 en `main` | Gemma Terms of Use | EXL3, 4 variantes bpw |
| `google/gemma-4-26B-A4B-it` (BF16, referencia) | ~26B totales, ~4B activos | no disponible | PPL 1,1776 | Gemma Terms of Use | BF16, 50,90 GiB |
| Otras cuantizaciones del mismo modelo base | ~26B totales | no disponible | no disponible | Gemma Terms of Use | no disponible |

No se dispone de datos sobre alternativas externas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida medible de calidad: incluso la variante `main` baja la coincidencia Top-1 del 99,43% al 98,22% y eleva el KLD de 0,00075 a 0,00712 nats; en 2.50bpw el KLD alcanza 0,04814 nats.
- El repositorio figura con 0 descargas y 0 likes y con un tamano declarado de 0,0 GB, por lo que conviene verificar los archivos reales antes de un despliegue en produccion.
- La licencia Gemma Terms of Use impone condiciones de uso que deben revisarse antes de un uso comercial.
- El modelo puede alucinar; no hay datos publicados sobre tasas de alucinacion ni sobre sesgos del modelo base en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan documentados en esta ficha.
- El soporte de vLLM depende de un plugin externo (`yeasah/vllm-exl3-plugin`) y el de SGLang de `sybil-solutions/trellis-serve`; no son rutas oficiales de esos servidores.
- La atencion y el rendimiento en sm_80 o superiores se citan para vLLM; otros backends pueden requerir verificacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/gemma-4-26B-A4B-it-EXL3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion de SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/gemma-4-26b-a4b-it-6b2ebaa67ab2b278c1abc60b
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes/tree/main/models/google/gemma-4-26b-a4b-it
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Activos citados en la model card: https://huggingface.co/superbolt-labs/gemma-4-26B-A4B-it-EXL3/resolve/main/assets/overview_light.png, https://huggingface.co/superbolt-labs/gemma-4-26B-A4B-it-EXL3/resolve/main/assets/quality_frontier_light.png, https://huggingface.co/superbolt-labs/gemma-4-26B-A4B-it-EXL3/resolve/main/assets/vram_kv_light.png
