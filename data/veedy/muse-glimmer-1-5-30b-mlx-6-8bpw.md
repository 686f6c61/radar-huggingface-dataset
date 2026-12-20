# Veedy/Muse-Glimmer-1.5-30B-MLX-6.8bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-6.8bpw es una cuantizacion de precision mixta en formato MLX del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Veedy. El trabajo combina GPTQ secuencial con descomposicion de Cholesky sobre el Hessian completo y un pulido posterior mediante descenso por coordenadas en Metal, logrando un peso efectivo de aproximadamente 6,8 bits por peso (bpw) en el modulo de lenguaje mientras mantiene el torre de vision en BF16 nativo sin tocar.

La relevancia de esta ficha radica en que demuestra que es posible reducir un modelo de 30B a 28,26 GB de checkpoint con una perdida de fidelidad muy baja frente a la referencia BF16: 0,00310 de KLD media en FP32, 97,75 % de acuerdo top-1 y 100 % de acuerdo top-5 sobre 9.240 tokens estrictamente reservados. Ademas, el modelo esta preparado para dos runtimes de Apple Silicon (MLX-Serve y oMLX/mlx-vlm) sin conversion, e incluye soporte de decodificacion especulativa con DFlash-2, alcanzando 134,9 tok/s en codigo sobre un M5 Ultra.

El modelo base es multimodal (image-text-to-text), con torre de vision ViT-G/14 de 809 tensores, y esta orientado a cargas agenticas con emision de llamadas a herramientas en formato `<atem:function_calls>`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM de 52 capas + torre de vision ViT-G/14 con adaptador y proyeccion) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX safetensors de precision mixta: 8-bit affine (gs=64) en atencion, embeddings y lm_head; 6-bit affine (gs=64) en MLPs SwiGLU; BF16 nativo en torre de vision y layer norms; ~6,8 bpw efectivos en el LLM |
| Idiomas soportados | no disponible (la evaluacion cubre prose_en, prose_ja y code_mixed, pero no se declara lista oficial de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (7 shards, 2.272 tensores, 28,26 GB / 26,32 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B con 52 capas en el modulo de lenguaje y una torre de vision ViT-G/14 que incluye `vision_tower`, `vision_adapter`, `vision_projection` y `perception_emb_norm` (809 tensores en total). La cuantizacion se aplica de forma selectiva: las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `gate_proj`, `o_proj` en las 52 capas), `embed_tokens` y `lm_head` se cuantizan a 8 bits afines con group size 64; los MLPs SwiGLU (`gate_proj`, `up_proj`, `down_proj` en las 52 capas) bajan a 6 bits afines con group size 64; y tanto la torre de vision como las layer norms y escalares (209 tensores) permanecen en BF16 nativo byte a byte.

El metodo de cuantizacion es GPTQ secuencial con Cholesky sobre el Hessian completo, calibrado con 101.376 tokens que cubren codigo, multilingue, prosa y llamadas a herramientas ATEM, seguido de un pulido por descenso de coordenadas en Metal. El autor reporta una reduccion adicional del 16,2 % del error de Hessian sobre GPTQ en los MLPs. `lm_head` se cuantiza mediante GPTQ con Cholesky por bloques de filas. El checkpoint conserva el layout canonico `model.language_model.*` / `lm_head.*` de Meta con metadatos por modulo en `config.json`, lo que permite carga directa en MLX-Serve (incluyendo fusiones 8-bit `QKV+Gate` y 6-bit `Gate+Up`) y en oMLX/mlx-vlm sin conversion. Se preserva `vision_config.use_ij_pos_encoding: true` para imagenes no cuadradas. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes: OCR de graficos, lectura de colores y entrada de imagenes no cuadradas (verificado con 1024x768).
- Razonamiento y matematicas (dominio `math_systems` evaluado en la calibracion y en la evaluacion).
- Generacion de codigo en Python y codigo mixto (dominios `code_python` y `code_mixed` evaluados).
- Soporte multilingue parcial: la evaluacion incluye prosa en ingles y japones.
- Emision estructurada de llamadas a herramientas en formato `<atem:function_calls>` (verificado de extremo a extremo en MLX-Serve y oMLX).
- Capacidades agenticas y de razonamiento multi-paso (etiqueta `agentic` y dominio `agentic_atem`).
- Decodificacion especulativa con DFlash-2: cinco capas de draft `[1, 13, 25, 37, 49]`, con coseno minimo de 0,99552 frente a BF16.
- Compatibilidad dual con MLX-Serve y oMLX/mlx-vlm.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas o imagenes junto con texto y mantener conversaciones multi-turno, apoyandose en la torre de vision BF16 sin perdida de fidelidad y en la emision de llamadas a herramientas para consultar sistemas internos.
- Automatizacion de agentes con tool calling: la emision estructurada en `<atem:function_calls>` permite integrar el modelo en orquestadores de agentes que ejecutan funciones externas, con el dominio `agentic_atem` evaluado y un acuerdo top-5 del 100 % frente a BF16.
- Generacion de codigo en produccion local: con 134,9 tok/s en codigo sobre M5 Ultra y 37,8 tok/s en autoregresivo puro, es viable como asistente de codigo en estaciones de trabajo Apple Silicon sin GPU dedicada.
- Extraccion de datos de graficos e imagenes: el OCR de graficos y la lectura de colores con `use_ij_pos_encoding: true` lo hacen apto para pipelines de digitalizacion de informes y dashboards.
- Procesamiento de documentacion tecnica multilingue: la evaluacion en prosa inglesa y japonesa con KLD de 0,00573 y 0,00234 respectivamente respalda su uso en resumenes y traduccion asistida de documentacion.
- Servicio de inferencia en Mac Studio: con 28,26 GB de checkpoint y la opcion `--no-vision` para ahorrar ~3,8 GB de RAM, puede desplegarse como servidor local en un M5 Ultra de 256 GB con MLX-Serve.
- Razonamiento matematico asistido: el dominio `math_systems` muestra 98,75 % de acuerdo top-1 y +0,098 % de delta de perplejidad, adecuado para tutoria o resolucion de problemas con verificacion humana.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 (evaluada en logits FP32 sobre 9.240 tokens reservados):

| Dominio | Tokens | KLD media | KLD p95 | Top-1 | Top-5 | Delta PPL | Coseno minimo DFlash-2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `code_mixed` | 2.047 | 0,00306 | 0,01383 | 98,39 % | 100,00 % | +0,158 % | 0,99586 |
| `code_python` | 2.047 | 0,00168 | 0,00729 | 98,83 % | 100,00 % | +0,352 % | 0,99552 |
| `prose_en` | 2.047 | 0,00573 | 0,02127 | 96,53 % | 100,00 % | +0,675 % | 0,99763 |
| `prose_ja` | 2.047 | 0,00234 | 0,00677 | 96,82 % | 100,00 % | -0,033 % | 0,99935 |
| `agentic_atem` | 651 | 0,00248 | 0,00593 | 98,46 % | 100,00 % | -1,304 % | 0,99630 |
| `math_systems` | 401 | 0,00206 | 0,00891 | 98,75 % | 100,00 % | +0,098 % | 0,99870 |
| **Total** | **9.240** | **0,00310** | no disponible | **97,75 %** | **100,00 %** | **+0,166 %** | **0,99552** |

Rendimiento en Apple Silicon (Mac Studio M5 Ultra 256 GB, `temperature=0.0`, 512 tokens generados, desde NVMe local):

| Motor y modo | Codigo (tok/s) | JSON (tok/s) | Prosa (tok/s) | Aceptados por ronda |
|---|---:|---:|---:|---|
| MLX-Serve + DFlash-2 4-bit (`block_size=16`) | 134,9 | 130,2 | 47,6 | 5,65 codigo / 5,40 JSON |
| MLX-Serve + DFlash-2 4-bit (`block_size=8`) | 95,4 | 109,2 | 55,4 | 3,92 codigo / 4,63 JSON / 1,86 prosa |
| MLX-Serve autoregresivo puro | 37,8 | 37,9 | 37,9 | no aplica |
| oMLX 0.8.7 (mlx-vlm) + DFlash-2 4-bit | 58,6 | no disponible | no disponible | no disponible |
| oMLX 0.8.7 (mlx-vlm) autoregresivo puro | 35,0 | no disponible | no disponible | no disponible |

El autor indica que a `block_size=16` la prosa abierta cae justo por debajo del umbral `gate_min=2.00` de MLX-Serve (1,99 de media), por lo que `--draft-block-size 8` mantiene DFlash-2 activo en prosa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Checkpoint de 28,26 GB (26,32 GiB) en 7 shards; requiere espacio en disco y RAM unificada de al menos ~30 GB para cargar el modelo completo.
- Torre de vision BF16: ocupa ~3,8 GB de RAM adicionales; puede desactivarse con `--no-vision` para servir solo texto.
- Plataforma objetivo: Apple Silicon (etiqueta `apple-silicon`), con MLX como libreria. No se indica soporte para CUDA ni ROCm.
- Hardware de referencia medido: Mac Studio M5 Ultra con 256 GB de memoria unificada.
- Drafter opcional para decodificacion especulativa: `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` (1,8 GB, codebooks de seleccion BF16).
- Opciones de despliegue: MLX-Serve (con soporte de drafter y fusion de pesos) y oMLX / mlx-vlm (carga directa desde `~/.omlx/models/` y `~/.omlx/drafts`).
- Throughput medido: hasta 134,9 tok/s en codigo y 130,2 tok/s en JSON con DFlash-2 a `block_size=16` en MLX-Serve; 37,9 tok/s en autoregresivo puro.
- No cabe en GPU consumer convencionales (RTX 4090 con 24 GB) por el tamano del checkpoint; esta disenado para memoria unificada de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veedy/Muse-Glimmer-1.5-30B-MLX-6.8bpw | 30B | no disponible | 6,8 bpw MLX, 28,26 GB | apache-2.0 | Hugging Face, MLX-Serve y oMLX |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | BF16 | apache-2.0 | Hugging Face |
| seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | 30B | no disponible | 4-bit QAT + drafter, 1,8 GB (drafter) | no disponible | Hugging Face, usado como drafter |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tamano, precision y disponibilidad.

## Limitaciones y advertencias

- La ficha corresponde a una cuantizacion de terceros (autor Veedy) sobre un modelo base de meta-models; la calidad final depende del checkpoint base y del proceso de cuantizacion, no de un entrenamiento propio.
- La cuantizacion a 6 bits en MLPs introduce una perdida medible: KLD media de 0,00310 y delta de perplejidad de +0,166 % frente a BF16; en `prose_en` el delta de perplejidad sube a +0,675 % y el acuerdo top-1 baja a 96,53 %.
- El recuento de parametros de 30B procede del nombre del modelo base y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La longitud de contexto y la lista oficial de idiomas no estan disponibles en la informacion proporcionada.
- El modelo esta restringido a Apple Silicon y a los runtimes MLX-Serve y oMLX/mlx-vlm; no se documenta soporte para CUDA, ROCm ni llama.cpp.
- La decodificacion especulativa con DFlash-2 a `block_size=16` degrada en prosa abierta (cae por debajo del umbral `gate_min=2.00`); se recomienda `block_size=8` para prosa.
- No se han publicado evaluaciones de sesgo, seguridad ni alucinacion en la informacion disponible; en produccion conviene anadir verificacion humana en tareas agenticas y de codigo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que deben revisarse por separado.
- El repositorio tiene 7 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 20 de diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Veedy/Muse-Glimmer-1.5-30B-MLX-6.8bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 4-bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
