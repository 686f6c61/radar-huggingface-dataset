# precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD es una cuantizacion de precision mixta en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario precisit. El objetivo es ejecutar un modelo MoE de gran tamano en Apple Silicon con 24 GB de memoria unificada, manteniendo la torre de vision en BF16 sin cuantizar y aplicando una asignacion de bits guiada por sensibilidad (metodo SegKGB) sobre los 624 tensores cuantizables del modelo de lenguaje.

El checkpoint completo contiene 56.823 millones de parametros (el nombre "35B" corresponde al modelo original; el total incluye una tabla de embeddings n-gram de 20,48B y una torre de vision de 0,45B). La cuantizacion resultante tiene un tamano efectivo de 4,234 bits por parametro y un payload de 30.070.706.168 bytes (28,01 GiB) repartidos en 6 shards. La innovacion principal es el soporte de streaming SSD-PLE bit-exacto: la tabla n-gram de 128 shards se transmite desde NVMe mediante `ple-store.json`, reduciendo la RAM de carga a unos 15,63 GiB (17,25 GiB con 1,6k de contexto).

Es relevante porque demuestra que la reasignacion de bits desde tensores poco sensibles (la tabla n-gram, 36,9% de los pesos) hacia la columna vertebral de computo siempre activa (hyper_connection, self_attn, shared_expert, lm_head, linear_attn) reduce la divergencia KL frente a BF16 un 48,1% respecto a una cuantizacion uniforme de 4 bits del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con DeltaNet, atencion dispersa, hyper-connection de 4 flujos y torre de vision BF16; cuantizacion mixta MLX |
| Parametros totales | 56.823.261.843 (checkpoint completo, incluye tabla n-gram de 20,48B y torre de vision de 0,45B) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible (se menciona un punto de medida a 1,6k de contexto) |
| Tipos de cuantizacion | Precision mixta afin: 2@128, 2@64, 3@128, 3@64, 4@128, 4@32, 4@64, 5@64, 6@64, 8@32, 8@64; tabla n-gram uniforme 4@32; torre de vision, routers, gates, normas y conv1d en BF16 |
| Idiomas soportados | no disponible (las medidas de perplejidad cubren EN y SV) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 6 shards, con `ple-store.json` para streaming SSD-PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con componentes hibridos: capas de atencion lineal DeltaNet, atencion dispersa con indexador, bloques hyper-connection de 4 flujos, expertos compartidos y una torre de vision. Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: no se ha realizado ajuste fino ni RLHF adicional. La cuantizacion se genero midiendo la sensibilidad KL-Fisher de segundo orden en BF16 completo sobre los 624 tensores cuantizables del modelo de lenguaje, con un reparto de bits asignado por SegKGB (RDO minimax multi-eje sobre ingles, codigo y matematicas, con ponderacion de margen de decision beta = 1,0 y sin suelos manuales).

El analisis de sensibilidad revelo un rango de aproximadamente 1.000x por byte: la columna vertebral siempre activa (4,1% de los parametros: hyper_connection 0,61%, self_attn 0,49%, shared_expert 0,23%, lm_head 0,92%, linear_attn 1,81%) concentra entre el 79% y el 85% del error de una cuantizacion uniforme 4@64, mientras que la tabla n-gram de 20,48B (36,9% de los pesos) es unas 1.000x menos sensible por byte. Se conservan sin cuantizar la torre de vision completa (333 tensores, 446,6M de parametros), los routers MoE y gates de expertos compartidos, los pesos de inyeccion de bloque hyper-connection, `in_proj_a`/`in_proj_b` de DeltaNet, el indexador de atencion dispersa, normas y conv1d, y los buffers hash n-gram en I64. Tambien se incluyen pesos de cabeza MTP (4@64, descartados por `mlx-vlm` al cargar) y el `lm_head` sin atar.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat Jinja de Qwen, incluidos los parametros `enable_thinking` y `reasoning_effort` (etiquetas think).
- Entrada multimodal imagen-texto: la torre de vision BF16 se mantiene intacta y se incluyen los configuradores de procesador de imagen y video.
- Razonamiento y matematicas: se reportan resultados en GSM8K (196/200 en esta cuantizacion).
- Generacion de codigo: se reporta HumanEval+ 164 al 89,63% y medidas de perplejidad sobre codigo.
- Capacidades de agente y razonamiento multi-paso derivadas del modelo base MoE; no se detallan funciones especificas de tool calling en la informacion disponible.
- Multilingue: las medidas de perplejidad cubren ingles y sueco; no se especifica la lista completa de idiomas.
- Streaming de la tabla n-gram desde SSD NVMe con precision bit-exacta (`max_abs_diff = 0.0`).

## Casos de uso

- Asistente multimodal local en Mac de 24 GB: el modelo carga en unos 15,63 GiB de RAM con streaming SSD-PLE activado por defecto, lo que permite ejecutar un MoE de 56,8B con vision en un Mac mini o MacBook de 24 GB sin recurrir a la nube.
- Descripcion y analisis de imagenes: la torre de vision BF16 sin cuantizar permite tareas de image-text-to-text (descripcion, respuesta a preguntas sobre imagenes) con la calidad de la torre original de Qwen.
- Generacion de codigo asistida en local: con HumanEval+ al 89,63% y perplejidad de codigo de 3,071 frente a 3,836 en cuantizacion uniforme 4-bit, es adecuado para autocompletado y generacion de funciones en entornos sin conexion.
- Razonamiento matematico de pocos pasos: GSM8K 196/200 (98,0%) lo hace viable para resolucion de problemas aritmeticos en aplicaciones educativas o de validacion automatica.
- Agentes conversacionales con contexto moderado: el modo residente (ficheros `config.resident.json`) permite cargar los 128 shards n-gram en RAM en Macs de 48-64 GB para reducir latencia en flujos multi-turno.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para investigar asignacion de bits por sensibilidad, ya que todos los tensores del modelo de lenguaje se verificaron byte-identicos (2.415/2.415) respecto a la build solo-texto confirmada.
- Procesamiento de video e imagen en pipelines de vision: los configuradores de procesador de imagen y video incluidos habilitan tareas de image-text-to-text sobre clips o fotogramas.

## Benchmarks y rendimiento

Medidas realizadas en un Mac mini M5 Pro (64 GB, macOS 27, limite cableado 56 GB), `mlx 0.32.5`, `mlx-vlm bb224121`, decodificacion greedy (`reasoning_effort=low`, `max_tokens=2048`).

| Metrica | Full-BF16 (105 GiB) | Uniforme 4-bit (4@64, 29,6 GiB) | Este modelo | Delta vs uniforme 4-bit |
|---|---:|---:|---:|---|
| KL verdadera (p_BF16 \|\| q), 32.768 tokens | 0,00000 | 0,39077 | 0,20289 | -48,1% (1,93x menor, p=0,0001, 61/64 victorias) |
| Acuerdo Top-1 con BF16 | 100,00% | 77,96% | 83,55% | +5,59 pp |
| Perplejidad chat (169 docs, 217k tokens, EN+SV) | — | 10,6896 (8,25 EN / 12,05 SV) | 9,6789 (7,49 EN / 10,89 SV) | -1,0107 |
| Perplejidad codigo (8,2k tokens) | 2,968 | 3,836 | 3,071 | -0,765 |
| GSM8K (n=200) | — | 197/200 (98,50%) | 196/200 (98,00%) | -1 caso |
| HumanEval+ | — | no disponible | 164 (89,63%) | no disponible |
| MMLU-Pro (200) | — | no disponible | 78,5% | no disponible |

## Requisitos de hardware

- RAM de carga: aproximadamente 15,63 GiB con streaming SSD-PLE activado por defecto; aproximadamente 17,25 GiB con 1,6k de contexto. Disenado para Macs de 24 GB.
- Modo residente: requiere cargar los 128 shards n-gram en RAM; orientado a Macs de 48-64 GB o superiores.
- GPU: exclusivamente Apple Silicon (formato MLX). No hay soporte documentado para GPU NVIDIA/AMD en esta ficha.
- Requisito de sistema: `ulimit -n 4096` en macOS para el streaming mmap de 128 shards (384 descriptores superan el limite por defecto de 256).
- Software: `mlx-vlm` con soporte `qwen4_moe` (probado en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`) y `mlx 0.32.5`.
- Almacenamiento: payload de 28,01 GiB en 6 shards; se recomienda SSD NVMe para el streaming PLE.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B MLX Mixed 4.23bpw SSD) | 56,8B totales (checkpoint completo) | no disponible | KL 0,20289; HumanEval+ 89,63%; MMLU-Pro 78,5% | apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (BF16 original) | 56,8B (incluye tabla n-gram y vision) | no disponible | Referencia BF16 (KL 0) | apache-2.0 | Hugging Face |
| Cuantizacion uniforme 4-bit 4@64 (29,6 GiB texto) | mismo checkpoint | no disponible | KL 0,39077; GSM8K 197/200 | apache-2.0 | build de referencia en la model card |
| Full-BF16 (105 GiB) | mismo checkpoint | no disponible | KL 0,00000; PPL codigo 2,968 | apache-2.0 | build de referencia en la model card |

Las alternativas comparadas son variantes de cuantizacion del mismo modelo base; no se dispone de datos de modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta disenado exclusivamente para Apple Silicon mediante MLX; no es portable a CUDA ni a otros backends sin reconversion.
- El streaming SSD-PLE anade dependencia de almacenamiento NVMe y del limite de descriptores de fichero (`ulimit -n 4096`); sin el, la carga falla en macOS con la configuracion por defecto.
- La cuantizacion introduce perdida frente a BF16: acuerdo Top-1 del 83,55% y KL de 0,20289, lo que puede degradar tareas de razonamiento largo o generacion de codigo complejo.
- El nombre "35B" no refleja el tamano real del checkpoint (56,8B); cualquier estimacion de VRAM o RAM debe basarse en los 28,01 GiB del payload, no en el nombre.
- La tabla n-gram de 20,48B domina el recuento de parametros; los parametros activos reales no estan detallados en la informacion disponible.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni lista completa de idiomas; las medidas de perplejidad solo cubren EN y SV.
- La cabeza MTP incluida (4@64) es descartada por `mlx-vlm` al cargar; no aporta capacidad en inferencia con esa libreria.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado en su propia ficha.
- El recuento de parametros de la ficha de Hugging Face aparece marcado como no verificado; los datos de esta ficha provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Visualizacion de asignacion de bits (TensorLens): https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm (commit probado `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`)
