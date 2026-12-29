# qwasqwasqwasqwas/Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF

## Resumen

Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF es una cuantización GGUF mixta de precisión reducida del modelo multimodal Qwen/Qwen4-35B-A3B (arquitectura MoE, pipeline image-text-to-text), publicada por el usuario qwasqwasqwasqwas. Emplea dos tipos de tensor propietarios, GGML_TYPE_Q2_H (2,125 bits por peso) y GGML_TYPE_Q3_H (3,125 bits por peso), basados en una rotación Hadamard online FWHT-256, y requiere compilar una rama específica de llama.cpp (Q2+Q3_hadamard de LuzginDev/llama.cpp-faster-MoE) para funcionar.

El objetivo es comprimir los 35.000 millones de parámetros totales del modelo base (con solo 3.000 millones activos por token, al tratarse de un MoE top-8 sobre 40 capas y 256 expertos) hasta un shard de 13,873 GB, manteniendo una perplejidad muy cercana a la referencia Q5_K_S (PPL 5,0268 frente a 4,9489, un incremento del 1,57%). El resultado es relevante porque demuestra que es posible servir un MoE de 35B con cuantizaciones de ~2,5 bits por peso efectivos sin degradación severa, aunque a costa de un ecosistema de herramientas no estándar.

La ficha cubre únicamente los datos publicados en la model card y en los metadatos de Hugging Face; todo dato ausente se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 capas x 256 expertos enrutados, top-8; tensor types GGML_TYPE_Q2_H (144) y GGML_TYPE_Q3_H (145) con rotación Hadamard FWHT-256 |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre del modelo base, A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en la evaluación y en el comando de ejemplo `-c 32768`); máximo oficial del base: no disponible |
| Tipos de cuantizacion | Expertos enrutados en Q2_H (2,125 bpw) y Q3_H (3,125 bpw), media 2,467 bpw; tensores densos heredados en Q2_K_S; token_embd en BF16; lm_head en Q6_K; shared_expert en Q8_0; blk.40 MTP en Q8_0 |
| Idiomas soportados | en, ru, uk (según la model card; evaluación agentic cubre RU-UK-EN) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shard 1 de 2: 13,873 GB / 12,920 GiB; repo total 13,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 capas, 256 expertos por capa y enrutamiento top-8, con 35B de parámetros totales y aproximadamente 3B activos por token. Incluye además un experto compartido (shared_expert), pesos MTP (Multi-Token Prediction) en la capa 40 y una tabla Engram/PLE (`per_layer_token_embd`) que en esta distribución se sirve como shard-2 separado. El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora entrada multimodal, aunque la model card no detalla el componente de visión.

La cuantización aplica un pipeline de tres fases indicado por el autor: escalado AWQ por canal y por experto, rotación Hadamard FWHT-256 online, cuantización de Hessian vectorizada con Qronos, asignación de bits RCO en crudo y refinamiento de escalas Joint SwiGLU con AdamW por capa. En el conjunto de validación `eval_32k.pt` (32K tokens de Web, Code, Math y Agentic RU-UK-EN), la validación completa en PyTorch lleva la KL@10 de 0,12418 a 0,09563 y el top-1 de 85,02% a 87,77%. No se indica el número de tokens sobre el que se ha calibrado, más allá de ese conjunto de validación. El modelo base no documenta en esta ficha su proceso de entrenamiento (pretrain, RLHF, DPO): no disponible.

## Capacidades

- Generación de texto multimodal (image-text-to-text): entrada de texto e imágenes, salida de texto.
- Razonamiento y generación de código y matemáticas implícitos en la evaluación (conjuntos Web / Code / Math).
- Decodificación especulativa mediante MTP (`--spec-type draft-mtp --spec-draft-n-max 2`), lo que acelera la generación.
- Soporte de agentes y flujo multi-turno multilingüe: la evaluación agentic incluye RU-UK-EN.
- Tool calling / function calling: no se documenta explícitamente en la model card (el uso de `--jinja` en llama-server sugiere plantilla Jinja con soporte de chat template, pero no se detalla soporte de herramientas).
- Idiomas: inglés, ruso y ucraniano; el resto no están declarados.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de 24 GB: el shard 1 ocupa 13,873 GB, y con `token_embd.weight` y `per_layer_token_embd` en CPU el autor indica que se queda en ~11,94 GB en GPU, lo que permite ejecutarlo en una RTX 4090 o una A6000 con margen.
- Servicio de chat multilingüe en inglés, ruso y ucraniano: un `llama-server` con ventana de 32K atiende conversaciones largas con contexto multi-turno y decodificación especulativa activada.
- Análisis de imágenes con texto (image-text-to-text): el pipeline del modelo base admite descripción y preguntas sobre imágenes, útil en clasificación documental o generación de descripciones asistida.
- Evaluación de agentes y tareas de razonamiento en producción: el autor valida específicamente sobre un conjunto Agentic en EN/RU/UK, lo que respalda su uso en flujos de agente de varios pasos.
- Generación de código asistida en entornos con recursos limitados: el bajo coste por token (2,467 bpw medios en expertos) permite mantener una instancia de codificación en GPU de consumo manteniendo la precisión frente a la referencia Q5_K_S (top-1 coincidente del 86,72%).
- Experimentación en cuantización de precisión mixta: el repositorio publica `bit_plan.json` con la asignación de bits por capa y el pipeline Qronos/Hadamard, lo que permite reproducir o ajustar la configuración de bits para otras cargas de trabajo.
- Punto de partida para despliegues embebidos de Mixture of Experts: con 3B activos por token y cuantización de ~2,5 bits, es viable servir el modelo desde un único nodo sin tensor parallelism, usando `-fa on` y offload selectivo de embeddings a CPU.

## Benchmarks y rendimiento

Validación PyTorch completa del autor (`eval_32k.pt`, 32K tokens; EUR/KL sobre el base):

| Metrica | Baseline Qronos (16K) | Final (32K) |
|---|---:|---:|
| KL@10 | 0,12418 | 0,09563 |
| Top-1 | 85,02% | 87,77% |

Benchmark en `llama.cpp` CUDA sobre NVIDIA A100-SXM4-80GB, 24 chunks de `eval_test.txt` (`-c 512`), comparado con `dondon-Q5_K_S` (PPL de referencia 4,9489):

| Metrica | dondon-Q2_K_S | Qwen4-35B-A3B-Q2_H_Q3_H-GSQ |
|---|---:|---:|
| Tamaño shard 1 | 13,927 GB | 13,873 GB |
| `llama-bench pp512` (tok/s) | 3784,97 ± 269,03 | 4480,18 ± 101,76 |
| `llama-bench tg128` (tok/s) | 115,02 ± 0,12 | 131,37 ± 0,40 |
| PPL (sobre Q5_K_S = 4,9489) | 5,0661 (+2,37%) | 5,0268 (+1,57%) |
| Mean Δp | -0,806 ± 0,103 % | -0,005 ± 0,111 % |
| Max KLD | 12,9006 | 9,0570 |
| Mean KLD vs Q5_K_S | 0,1013 ± 0,0038 | 0,1162 ± 0,0038 |
| Same top-1 vs Q5_K_S | 87,761 ± 0,419 % | 86,716 ± 0,434 % |

No se publican resultados en benchmarks de referencia estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~11,94 GB en GPU si se dejan `token_embd.weight` y `per_layer_token_embd` en CPU (`-ot token_embd.weight=CPU -ot per_layer_token_embd=CPU`); sin offload, el shard 1 completo (13,873 GB) más el shard 2 de PLE debe caber en GPU.
- GPU recomendadas: el benchmark del autor se realizó con NVIDIA A100-SXM4-80GB; por tamaño de pesos cabe en RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), L40S (48 GB) y H100 (80 GB).
- Cabe en GPU de consumo: sí, en cualquier GPU con 16 GB o más si se aplica offload de embeddings a CPU; 24 GB recomiendan para holgura de contexto e imagen.
- Opciones de despliegue: `llama.cpp` rama `Q2+Q3_hadamard` de LuzginDev/llama.cpp-faster-MoE (requerido, no compatible con llama.cpp upstream ni con Ollama/LM Studio/vLLM sin soporte de estos tipos de tensor); se usa `llama-server` o `llama-cli` con `--ple` y `-fa on`.
- Throughput observado en A100-80GB: pp512 de 4480,18 ± 101,76 tok/s y tg128 de 131,37 ± 0,40 tok/s. Latencia estimada en GPU de consumo: no disponible.
- Requiere además un shard-2 Engram/PLE de un tercero (p. ej. IQ4_NL de `kaitchup/Qwen4-35B-A3B-dondon-GGUF` o Q8_0/BF16 de Unsloth / ISTA-DASLab).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF | 35B totales / 3B activos | 32.768 (uso) | GGUF propietario (Q2_H / Q3_H) | Apache 2.0 | PPL 5,0268; 86,7% top-1 vs Q5_K_S |
| kaitchup/Qwen4-35B-A3B-dondon-GGUF (Q2_K_S) | 35B / 3B | no disponible | GGUF estándar (K-quant) | Apache 2.0 (heredada) | PPL 5,0661; 87,8% top-1 vs Q5_K_S |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | GGUF estándar | Apache 2.0 (heredada) | no disponible |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B / 3B | no disponible | safetensors | Apache 2.0 | no disponible en esta ficha |

La ventaja del modelo descrito es la combinación de menor PPL, mayor top-1 frente a Q2_K_S y un throughput ~13% superior en `tg128` y ~18% superior en `pp512` en A100, con casi el mismo tamaño (13,873 frente a 13,927 GB). La desventaja es la incompatibilidad con las herramientas estándar: requiere un fork de llama.cpp.

## Limitaciones y advertencias

- Los tipos de tensor GGML_TYPE_Q2_H (144) y GGML_TYPE_Q3_H (145) no son estándar y solo funcionan con la rama `Q2+Q3_hadamard` de `LuzginDev/llama.cpp-faster-MoE`; no se pueden cargar en llama.cpp upstream, Ollama, LM Studio, vLLM ni TGI sin cambios en el código.
- La model card solo declara idiomas en/ru/uk; el comportamiento en castellano no está documentado.
- Es una cuantización de 2,467 bpw medios: el PPL publicado empeora un 1,57% frente a Q5_K_S y la misma top-1 se queda en el 86,7%, frente al 87,8% del modelo dondon-Q2_K_S; el mean KLD es peor (0,1162 frente a 0,1013).
- El repositorio es un shard-1 incompleto: el shard-2 (Engram/PLE) hay que obtenerlo por separado de terceros; sin él el modelo no arranca con `--ple`.
- Descargas y likes a fecha de consulta son 0; es una publicación reciente (28 de diciembre de 2026) sin validación comunitaria ni revisiones independientes.
- No hay datos sobre sesgos, alucinación, comportamiento bajo jailbreaks ni evaluación MMLU/HumanEval/GSM8K; las métricas de calidad provienen solo del autor.
- Aunque la licencia del base es Apache 2.0, el uso comercial requiere verificar las licencias de los shards de terceros (kaitchup, Unsloth, ISTA-DASLab) que aportan densos, embeddings y MTP.
- La cuantización está optimizada para una carga descrita como Web/Code/Math/Agentic multilingüe en EN/RU/UK; el rendimiento fuera de ese tipo de tareas no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qwasqwasqwasqwas/Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp requerido (rama Q2+Q3_hadamard): https://github.com/LuzginDev/llama.cpp-faster-MoE/tree/Q2+Q3_hadamard
- Shard de densos/embeddings/MTP: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- GGUF alternativo de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Otros: shards Q8_0/BF16 de PLE en Unsloth / ISTA-DASLab (enlaces concretos no disponibles en la información recibida).
