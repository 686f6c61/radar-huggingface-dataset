# scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp

## Resumen

`scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp` es una cuantizacion de 2 bits en formato MLX del modelo `Qwen/Qwen3.5-122B-A10B`, un transformer MoE multimodal (image-text-to-text) de Qwen, a la que el autor ha reincorporado la cabeza de multi-token prediction (MTP) que la conversion OptiQ original elimina. La cabeza MTP es necesaria para decodificacion especulativa: genera borradores que el modelo objetivo verifica en un unico forward batcheado, acelerando la inferencia en Apple Silicon.

El modelo base tiene 122B parametros totales con 10B activos por token (arquitectura MoE) y capacidades de vision. Esta variante pesa 44.1 GiB en disco (42.8 GiB sin la cabeza MTP de 1.32 GiB) y esta pensada para ejecutarse en Macs con al menos 64 GiB de memoria unificada mediante MLX. Su relevancia practica es que permite servir un modelo MoE de 122B en hardware de consumo Apple con un 48% de mejora de throughput gracias a la decodificacion especulativa, algo que la version sin cabeza MTP no puede hacer.

La ficha se centra en esta variante cuantizada; los datos del modelo base que no aparecen en la informacion disponible se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP (multi-token prediction) y modulo de vision |
| Parametros totales | 122B (modelo base, segun nomenclatura) |
| Parametros activos | 10B (modelo base, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits mixta (target OptiQ) + cabeza MTP en 4 bits affine, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards + sidecar de vision + `model-mtp.safetensors` (1.32 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados, empaquetados como `switch_mlp`, mas expertos compartidos. La variante aqui descrita es una cuantizacion MLX de 2 bits (OptiQ, precision mixta estatica) que conserva el sidecar de vision y el tokenizer del original. La cabeza MTP anadida tiene 46 tensores bajo el prefijo `language_model.mtp.*`, cuantizados en 4 bits affine con group size 64 en todas las capas lineales (incluido el router y la compuerta del experto compartido); los gains de RMSNorm se guardan en bf16. La cabeza no tiene embeddings ni `lm_head` propios y reutiliza los del modelo.

La cabeza se construyo a partir del checkpoint oficial en bf16 con `tools/mtp_drafter.py`, que descarga solo los rangos de bytes de los 785 tensores `mtp.*` (4.7 GB), apila las proyecciones por experto, suma 1 a los gains de normalizacion y cuantiza con `mx.quantize` (mlx 0.32.2). El resto de archivos (shards de pesos, sidecar de vision, tokenizer, configs e indices) son byte-identicos al repo OptiQ original, verificado con sha256 archivo por archivo. No hay informacion disponible sobre el dataset de entrenamiento del modelo base, numero de tokens ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto combinados (capacidad de vision).
- Razonamiento y generacion de codigo (heredados del modelo base Qwen3.5, aunque no hay benchmarks publicados en la informacion disponible).
- Decodificacion especulativa mediante la cabeza MTP inline: genera borradores que el modelo objetivo verifica, con 2.72 tokens borrador por paso de verificacion y 86.2% de aceptacion en la medicion del autor.
- Soporte de tool calling y function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona en la informacion).
- Capacidades multilingues: no disponible.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Inferencia local de un MoE de 122B en Apple Silicon: con 44.1 GiB en disco y al menos 64 GiB de memoria unificada, el modelo se carga en MLX y se sirve con `scr serve` o `mlx-lm`, permitiendo ejecutar un modelo de gran escala sin GPU dedicada ni nube.
- Decodificacion especulativa en produccion local: la cabeza MTP permite pasar de 97.3 tok/s a 143.9 tok/s (+48%) en un M5 Max, util para aplicaciones interactivas de chat donde la latencia por token importa (ITL p50 de 18.67 ms con drafting frente a 10.29 ms sin el, con TTFT similar de ~91-95 ms).
- Asistentes multimodales con vision: el pipeline `image-text-to-text` y el sidecar de vision permiten tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos escaneados en local.
- Prototipado de pipelines de razonamiento y codigo: el modelo base Qwen3.5 esta orientado a generacion de codigo y razonamiento; esta variante cuantizada permite probar flujos agenticos y de codigo en un portatil antes de desplegar en infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion extrema: el repo incluye scripts de validacion (`tools/run-acceptance.sh`, `tools/xcheck_source.py`, `tools/xcheck_experts.py`) que permiten reproducir la aceptacion de borradores y comparar expertos cuantizados frente a bf16, util para investigadores que estudian el impacto de 2 bits en MoE.
- Servicio de chat con API local: `scr serve scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp` expone un endpoint que detecta automaticamente la cabeza MTP dentro del checkpoint, sin configuracion por modelo.
- Reproduccion de experimentos de decodificacion especulativa: el script de aceptacion offline permite medir tokens borrador por paso de verificacion para k=1..3 sobre vocabulario completo y sobre los primeros 65536 ids, comparable con otros drafters como `Qwen3.6-35B-A3B-MTP-4bit`.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en un M5 Max con `scr chat --bench`, mediana de tres rondas alternadas con decodificacion plana:

| Metrica | Decodificacion plana | Drafting con cabeza MTP (2 borradores por paso) |
|---|---|---|
| Tokens por segundo | 97.3 | 143.9 (+48%) |
| TTFT | 91.2 ms | 94.8 ms |
| ITL p50 | 10.29 ms | 18.67 ms |

Aceptacion de borradores: 2.72 tokens borrador por paso de verificacion, 86.2% de borradores aceptados (162 de 188) en una peticion greedy de 256 tokens con `scr serve`.

Comparativa de aceptacion con `mlx-community/Qwen3.6-35B-A3B-4bit` y su drafter MTP-4bit, mismos prompts, k=3, vocabulario completo: 2.87 (codigo), 2.66 (historia) y 3.54 (repeticion).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repo pesa 44.1 GiB en disco; el script de aceptacion offline requiere un Mac con al menos 64 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada suficiente (el autor mide en un M5 Max). No aplica a GPUs NVIDIA/AMD porque el formato es MLX.
- Cabeza MTP: 1.32 GiB adicionales sobre los 42.8 GiB del modelo OptiQ sin cabeza.
- Despliegue: MLX (`mlx-lm`, `scr serve` de scratchy con features `metal,serve,model/qwen3.5-122b-a10b,spec/mtp,quant/mlx-affine-b4-g64-qembed`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual (formato MLX).
- Latencia y throughput: 143.9 tok/s con drafting, TTFT 94.8 ms, ITL p50 18.67 ms en M5 Max (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp` | 122B totales / 10B activos | no disponible | 2 bits + cabeza MTP 4 bits | Apache 2.0 | Con cabeza MTP para decodificacion especulativa |
| `mlx-community/Qwen3.5-122B-A10B-OptiQ-2bit` | 122B totales / 10B activos | no disponible | 2 bits | Apache 2.0 | Sin cabeza MTP; 42.8 GiB en disco; no soporta drafting |
| `mlx-community/Qwen3.5-122B-A10B-oQ4-mtp` | 122B totales / 10B activos | no disponible | 4 bits + MTP inline | Apache 2.0 | Mayor precision, mayor tamano en disco |
| `scaryrawr/Qwen3.5-122B-A10B-oQ2.5e-mtp` | 122B totales / 10B activos | no disponible | 2.5 bits + MTP | no disponible | Expertos construidos de forma independiente; usado como control de validacion |
| `mlx-community/Qwen3.6-35B-A3B-MTP-4bit` | 35B totales / 3B activos | no disponible | 4 bits + MTP | no disponible | Modelo mas pequeno; drafter de referencia con aceptacion 2.87/2.66/3.54 tokens por paso |

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce ruido apreciable: el autor reporta diferencias relativas de 0.091-0.098 frente a bf16 en expertos dequantizados, y la cabeza MTP fue entrenada sobre estados ocultos del modelo en precision completa, no de esta variante de 2 bits.
- La salida greedy con drafting puede diferir de la decodificacion plana en tokens casi empatados (near-ties), porque el paso de verificacion procesa k+1 tokens en un forward batcheado cuyos logits difieren en los ultimos bits. Cada ruta es reproducible, pero no identica entre si.
- Formato MLX exclusivo para Apple Silicon: no se puede desplegar en GPUs NVIDIA/AMD ni en servidores Linux convencionales sin reconversion.
- Requiere al menos 64 GiB de memoria unificada para el script de aceptacion; el modelo no cabe en Macs de gama media.
- No hay informacion disponible sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Qwen y conviene verificar los terminos del checkpoint original.
- El repo tiene solo 92 descargas y 0 likes en el momento de la consulta: es una variante reciente y poco validada por la comunidad.
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Repo OptiQ original: https://huggingface.co/mlx-community/Qwen3.5-122B-A10B-OptiQ-2bit
- Variante oQ4 con MTP: https://huggingface.co/mlx-community/Qwen3.5-122B-A10B-oQ4-mtp
- Variante independiente oQ2.5e-mtp: https://huggingface.co/scaryrawr/Qwen3.5-122B-A10B-oQ2.5e-mtp
- Drafter de referencia Qwen3.6-35B-A3B: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-MTP-4bit
- Proyecto scratchy: https://github.com/AI-native-Systems-Research/scratchy
- PR de soporte MTP en scratchy: https://github.com/AI-native-Systems-Research/scratchy/pull/419
- Toolkit mlx-optiq: https://mlx-optiq.com
