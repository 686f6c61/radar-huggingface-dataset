# philbert440/rivet-1-MLX-4bit

## Resumen

`rivet-1-MLX-4bit` es una cuantizacion de precision mixta para Apple Silicon del modelo `philbert440/rivet-1`, un modelo multimodal (image-text-to-text) de arquitectura MoE con 55.964.637.075 parametros totales, orientado a tareas de memoria de agente, generacion de JSON estructurado y enrutamiento de decisiones. Lo desarrolla el autor `philbert440` bajo el paraguas de "rivethub" y se distribuye con licencia Apache 2.0. La cuantizacion emplea la libreria MLX de Apple con un promedio de 4,922 bits por peso, group_size=64 y modo affine, produciendo 7 shards safetensors que suman 34,48 GB.

El modelo resuelve dos problemas concretos: por un lado, la generacion de memoria estructurada en agentes (un "memory worker" que emite JSON estricto con citas verificables); por otro, el enrutamiento de decisiones sobre un indice de 264 slots denominado JEV, expuesto mediante un endpoint `/v1/decide`. La model card reporta una paridad del 88,9% (16 de 18) frente al modelo BF16 original en esa tarea de enrutamiento, con un KL de slot de 0,1085.

Es relevante ahora porque permite ejecutar un modelo de casi 56.000 millones de parametros en equipos Apple Silicon con 48 GB o 64 GB de memoria unificada, algo impensable en BF16, manteniendo preservada la cabeza de decision JEV (`decision_head.json`, `calibration.json`, `verbalizer.json`). La familia de cuantizaciones incluye ademas variantes NVFP4, GGUF, AWQ y MLX 6-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen4_moe` con componentes GDN/QSA, hyper-connections, router gates y shared experts; multimodal (vision blocks) |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit mixed-precision (4,922 bpw promedio, group_size=64, affine); familia: NVFP4, GGUF (IQ4_XS–Q8_0), W4A16-AWQ, MLX 6-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, 34,48 GB) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE identificado en los tags como `qwen4_moe`, con mezcla de expertos enrutados (`switch_mlp.gate_proj`, `up_proj`, `down_proj`) y expertos compartidos. Incorpora proyecciones GDN/QSA, hyper-connections, un `indexer.index_qk_proj` y shards PLE (n-gram) con proyecciones `key_proj`/`value_proj`. Dispone de una cabeza de decision JEV independiente que opera sobre 264 slots y que se conserva intacta en la cuantizacion mediante `decision_head.json`, `calibration.json` y `verbalizer.json`. La parte multimodal se materializa en bloques de vision que permiten la pipeline `image-text-to-text`.

Sobre el entrenamiento no se ofrece informacion en la model card: no se detalla el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO. La cuantizacion se aplico sobre la revision BF16 fijada `a3b6bb302b6428d85c63b0cf55ead5fa82ef5a1f` con una receta de asignacion mixta de bits: 292 tensores a 4-bit (expertos enrutados `gate_proj`/`up_proj`, shards PLE n-gram, bloques de vision), 40 tensores a 5-bit (expertos enrutados `down_proj`) y 646 tensores a 8-bit (`embed_tokens`, `lm_head`, proyecciones GDN/QSA, hyper-connections, router gates, expertos compartidos, `ple.{key_proj,value_proj}`, `indexer.index_qk_proj`). La verificacion se realizo con `mlx-vlm` tanto en generacion de memoria JSON estructurada como en el enrutamiento `/v1/decide`.

## Capacidades

- Generacion de texto y razonamiento multi-turno en ingles.
- Generacion de JSON estricto con campo de citas verificables (formato `{"status", "fix", "citations"}`), verificado en la model card con la salida `{"status": "ok", "fix": "Enabled SQLite WAL mode with busy_timeout=5000.", "citations": ["S1:T2"]}`.
- Memoria de agente ("agent-memory", "memory-worker"): sintesis y consolidacion de memoria estructurada a partir de trazas de conversacion.
- Enrutamiento de decisiones JEV sobre 264 slots mediante el endpoint `/v1/decide`, con cabeza de decision preservada.
- Capacidades multimodales image-text-to-text (procesamiento de imagenes junto a texto).
- Soporte de modo thinking mediante etiquetas think (la plantilla de chat usa `im_start`/`im_end` y un bloque think vacio para forzar respuesta directa).
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Capacidades de agente multi-paso: orientado a ese uso por su naturaleza de memory worker y decision index, aunque sin detalle de orquestacion en la model card.

## Casos de uso

- Memoria de agente en produccion: el modelo actua como "memory worker" que recibe trazas de conversacion (por ejemplo `[S1:T2] Assistant: ...`) y devuelve JSON estructurado con resumen, titulo y citas, lo que permite construir sistemas de memoria a largo plazo auditables en asistentes conversacionales.
- Enrutamiento de decisiones en pipelines agenticos: mediante el endpoint `/v1/decide` y la cabeza JEV de 264 slots, el modelo puede seleccionar la accion o ruta adecuada entre un conjunto discreto de opciones, con una paridad del 88,9% frente al BF16.
- Extraccion de conocimiento estructurado de documentacion tecnica: dado que genera JSON estricto con citas, encaja en tareas de post-procesado de logs, tickets o runbooks para producir registros normalizados.
- Procesamiento multimodal en local: la pipeline image-text-to-text permite describir o etiquetar imagenes junto a texto en un Mac con 48-64 GB de memoria unificada, sin depender de la nube.
- Asistente de desarrollo en Apple Silicon: al ejecutarse con `mlx-vlm`, puede integrarse en flujos de trabajo de un desarrollador que necesite un modelo de ~56B en su propio portatil o estacion de trabajo Mac.
- Investigacion sobre cuantizacion mixta: sirve como referencia para estudiar el impacto de asignaciones 4/5/8-bit en cabezas de decision especializadas, comparando con la variante MLX 6-bit (paridad 18/18, KL 0,0185).

## Benchmarks y rendimiento

| Metrica | `rivet-1-MLX-4bit` | Referencia BF16 / 6-bit |
|---|---|---|
| Tamano en disco / bpw | 34,48 GB / 4,922 bpw | BF16 no disponible; 6-bit no disponible |
| Paridad `/v1/decide` 264 slots | 16/18 (88,9%) | 6-bit: 18/18 (100%) |
| KL de slot | 0,1085 | 6-bit: 0,0185 |
| Masa on-slot | 58,88% | no disponible |
| Smoke check memory worker | PASS (JSON estricto citado) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 34,48 GB de pesos; la model card indica que cabe comodamente en 48 GB o 64 GB de memoria unificada de Apple Silicon, junto con el embedder `rh-embed-1`.
- GPU recomendadas: Apple Silicon con 48 GB o 64 GB de memoria unificada (M-series Pro/Max/Ultra). No aplica a GPUs NVIDIA/AMD en esta variante concreta; para esas plataformas existen NVFP4, AWQ y GGUF.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: `mlx-vlm` (verificado en la model card); variantes alternativas para vLLM/SGLang (NVFP4), llama.cpp (GGUF con `mmproj` y `MTP`) y AWQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `philbert440/rivet-1-MLX-4bit` | 55.964.637.075 | no disponible | MLX 4-bit mixed (4,922 bpw) | apache-2.0 | Hugging Face |
| `philbert440/rivet-1-MLX-6bit` | mismo base | no disponible | MLX 6-bit | apache-2.0 | Hugging Face |
| `philbert440/rivet-1` (BF16) | mismo base | no disponible | BF16 | apache-2.0 | Hugging Face |
| `philbert440/rivet-1-GGUF` | mismo base | no disponible | IQ4_XS–Q8_0 + mmproj + MTP | apache-2.0 | Hugging Face |
| `philbert440/rivet-1-NVFP4` | mismo base | no disponible | NVFP4 | apache-2.0 | Hugging Face |

No se dispone de informacion sobre modelos de terceros comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se declaran capacidades multilingues.
- La paridad frente al BF16 en `/v1/decide` es del 88,9%, no del 100%; para aplicaciones sensibles a la precision del enrutamiento conviene evaluar la variante MLX 6-bit (18/18).
- La cuantizacion a 4-bit puede degradar tareas distintas de las verificadas (memoria JSON y decision JEV); no hay benchmarks generales publicados.
- Riesgo de alucinacion inherente a modelos generativos; el diseno con citas (`citations`) mitiga pero no elimina el problema.
- No se documentan sesgos conocidos ni datos de entrenamiento, lo que impide evaluar su procedencia y posibles sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que sugiere escasa validacion externa.
- Requiere Apple Silicon con 48 GB o mas de memoria unificada; no es desplegable en GPUs de consumo estandar en esta variante.
- El uso de `trust_remote_code=True` en `mlx-vlm` implica ejecutar codigo del autor; conviene revisarlo antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/philbert440/rivet-1-MLX-4bit
- Modelo base BF16: https://huggingface.co/philbert440/rivet-1
- Variante MLX 6-bit: https://huggingface.co/philbert440/rivet-1-MLX-6bit
- Variante NVFP4: https://huggingface.co/philbert440/rivet-1-NVFP4
- Variante GGUF: https://huggingface.co/philbert440/rivet-1-GGUF
- Variante AWQ: https://huggingface.co/philbert440/rivet-1-AWQ
- Embedder complementario: https://huggingface.co/philbert440/rh-embed-1
- Pagina del proyecto: https://rivethub.ai/rivet-1.html
