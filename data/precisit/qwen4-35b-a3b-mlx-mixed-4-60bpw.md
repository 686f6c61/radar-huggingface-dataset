# precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.60bpw es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit para su ejecución en Apple Silicon. El paquete incluye el modelo de lenguaje, la torre de visión en BF16 sin cuantizar (333 tensores, 446,6M parámetros), la tabla de embeddings n-gram PLE en 128 shards, los pesos de la cabeza MTP y el procesador de imagen y vídeo, todo ello en 7 shards safetensors que suman 32.670.658.400 bytes (30,43 GiB).

La particularidad técnica es la asignación de bits por sensibilidad mediante el método SegKGB, que reasigna precisión desde la tabla n-gram (20,48B parámetros, 36,9% del total) hacia la columna vertebral de cómputo siempre activa (hyper_connection, self_attn, shared_expert, lm_head, linear_attn), que concentra entre el 79% y el 85% del error de cuantización a 4 bits. El resultado son 4,600 bits por parámetro efectivos sobre 56.823.261.843 parámetros del checkpoint, con una divergencia KL frente a BF16 de 0,07564 (5,17 veces menor que la cuantización uniforme 4-bit) y 90,85% en HumanEval+ y 79,0% en MMLU-Pro.

Es relevante porque demuestra que una cuantización de precisión mixta guiada por sensibilidad puede acercarse a BF16 en modelos MoE grandes manteniendo el tamaño de una cuantización uniforme de 4 bits, y porque añade streaming bit-exacto de la tabla PLE desde SSD NVMe para reducir el consumo de RAM de 29,98 GiB a 20,71 GiB en Macs de 32 GB con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capas de atención lineal DeltaNet, atención dispersa con indexador y bloques hyper_connection; torre de visión multimodal |
| Parametros totales | 56.823.261.843 en el checkpoint (35B en el nombre del modelo base; incluye 20,48B de tabla n-gram PLE y 0,45B de torre de visión) |
| Parametros activos | No disponible (el nombre A3B sugiere 3B activos, pero no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible (se mencionan mediciones de RAM a 1,6k de contexto, sin especificar el máximo) |
| Tipos de cuantizacion | Precisión mixta afín: 3@128 (1 unidad), 3@32 (128), 3@64 (1), 4@128 (34), 4@64 (25), 5@64 (34), 6@64 (151), 8@32 (116), 8@64 (134) sobre 624 unidades LM; tabla PLE uniforme 3@32; torre de visión, routers MoE, gates de shared-expert, norms, conv1d e indexador en BF16; buffers hash n-gram en I64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (7 shards, 32.670.658.400 bytes, 30,43 GiB); 4,600 bits/parámetro efectivos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con innovaciones estructurales que el autor identifica explícitamente: bloques hyper_connection de 4 flujos (0,61% de los parámetros), atención lineal DeltaNet (1,81%), atención dispersa con indexador, shared_expert (0,23%) y una tabla de embeddings n-gram PLE de 20,48B parámetros. El checkpoint completo pesa 105 GiB en BF16 y la torre de visión aporta 446,6M parámetros. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación de esta ficha concreta es la cuantización. El autor midió la sensibilidad KL-Fisher de segundo orden en BF16 completo sobre los 624 tensores cuantizables del modelo de lenguaje y encontró un rango de sensibilidad de aproximadamente 1.000 veces por byte. Con esa medida, el método SegKGB (RDO minimax multi-eje sobre inglés, código y matemáticas, con ponderación por margen de decisión β = 1,0 y sin mínimos manuales) asignó 5 a 8 bits a la columna vertebral siempre activa y degradó la tabla n-gram fría a 3@32. Los pesos de la cabeza MTP se conservan a 4@64, aunque mlx-vlm los descarta al cargar. La tabla PLE admite streaming desde SSD NVMe con verificación bit-exacta (max_abs_diff = 0,0 en todos los logits de salida).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja de Qwen y soporte de las opciones enable_thinking y reasoning_effort.
- Razonamiento con esfuerzo configurable (reasoning_effort=low en las mediciones publicadas) y modo de pensamiento.
- Generación y comprensión de código, con 90,85% en HumanEval+ (164) y perplejidad de código en held-out de 2,992 frente a 2,968 en BF16.
- Matemáticas, con resultados de GSM8K sobre n=200 (el dato queda truncado en la información disponible).
- Multimodalidad imagen-texto: pipeline image-text-to-text con torre de visión BF16 intacta y procesadores de imagen y vídeo incluidos.
- Comprensión de vídeo, según los procesadores incluidos en el paquete.
- Capacidades multilingües: las mediciones de perplejidad cubren inglés y sueco (EN+SV), pero no se declara la lista de idiomas soportados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de pensamiento y reasoning_effort apuntan a razonamiento estructurado.
- Streaming de la tabla PLE desde SSD NVMe para contextos largos en memoria reducida.

## Casos de uso

- Asistente multimodal local en Mac: el paquete incluye la torre de visión BF16 y los procesadores de imagen y vídeo, de modo que un Mac de 48-64 GB puede describir imágenes y vídeos con el comando de mlx-vlm sin depender de la nube.
- Desarrollo de código asistido en estación de trabajo Apple Silicon: con 90,85% en HumanEval+ y perplejidad de código de 2,992, el modelo sirve para autocompletado, revisión y generación de pruebas dentro de un flujo local, aunque no se documenta integración con herramientas de CI/CD.
- Razonamiento matemático de nivel escolar y competición: los resultados de GSM8K (n=200) y la ponderación específica de matemáticas en el asignador de bits lo orientan a problemas de varios pasos con reasoning_effort ajustable.
- Contexto largo en Mac de 32 GB: activando el streaming SSD-PLE con los ficheros config.ssd-ple.json y model.safetensors.index.ssd-ple.json, la RAM de carga baja de 29,98 GiB a 20,71 GiB (22,05 GiB a 1,6k de contexto), lo que permite procesar documentos extensos en equipos con memoria limitada.
- Evaluación e investigación de cuantización: el paquete publica métricas KL, acuerdo top-1, perplejidad y benchmarks frente a BF16 y 4-bit uniforme, por lo que sirve como referencia reproducible para estudiar asignación de bits por sensibilidad en MoE.
- Servicio conversacional multilingüe (inglés y sueco verificados): la perplejidad held-out de chat es de 7,19 en inglés y 9,78 en sueco, adecuada para asistentes de chat en esos idiomas.
- Despliegue en pipelines de visión por computador: al conservar la torre de visión sin cuantizar, las representaciones visuales no sufren el error de cuantización del LM, lo que resulta útil en tareas de descripción, etiquetado y respuesta a preguntas sobre imágenes.

## Benchmarks y rendimiento

| Metrica | BF16 completo (105 GiB) | 4-bit uniforme (4@64, 29,6 GiB texto) | Este modelo | Delta vs 4-bit uniforme |
|---|---:|---:|---:|---:|
| KL(p_BF16 \|\| q), 32.768 tokens held-out | 0,00000 | 0,39077 | 0,07564 | -80,6% (5,17x menor, p=0,0001, 64/64 victorias) |
| Acuerdo top-1 con BF16 | 100,00% | 77,96% | 89,69% | +11,73 pp |
| Perplejidad chat held-out (169 docs, 217k tok, EN+SV) | no disponible | 10,6896 (8,25 EN / 12,05 SV) | 8,8743 (7,19 EN / 9,78 SV) | -1,8153 |
| Perplejidad código held-out (8,2k tok) | 2,968 | 3,836 | 2,992 | -0,844 |
| HumanEval+ | no disponible | no disponible | 90,85% (164) | no disponible |
| MMLU-Pro | no disponible | no disponible | 79,0% (200) | no disponible |
| GSM8K (n=200) | no disponible | 197/... (truncado) | no disponible | no disponible |

Las mediciones se realizaron en un Mac mini M5 Pro (64 GB, macOS 27, límite de memoria cableada 56 GB) con mlx 0.32.5, mlx-vlm en el commit bb224121 y decodificación greedy (reasoning_effort=low, max_tokens=2048). Los 2.415 tensores del LM del paquete VL se verificaron byte a byte idénticos a la build solo-texto.

## Requisitos de hardware

- RAM de carga residente: aproximadamente 29,98 GiB; el paquete ocupa 30,43 GiB en disco.
- RAM con streaming SSD-PLE activado: 20,71 GiB de carga y 22,05 GiB a 1,6k de contexto, apto para Macs de 32 GB.
- Hardware objetivo: Apple Silicon; el autor indica ejecución residente en Macs de 48-64+ GB.
- GPU recomendadas: no disponibles; el formato MLX está orientado a Apple Silicon y no se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para GPUs NVIDIA o AMD; en Apple Silicon requiere al menos 32 GB con streaming SSD-PLE.
- Opciones de despliegue: mlx-vlm (requiere soporte qwen4_moe, probado en el commit bb224121 con mlx 0.32.5); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- En macOS es necesario elevar ulimit -n a 4096 porque los 128 shards abren 384 descriptores mmap frente al límite por defecto de 256.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B MLX Mixed 4.60bpw) | 56,8B en checkpoint (4,600 bits/param) | no disponible | KL 0,07564; HumanEval+ 90,85%; MMLU-Pro 79,0% | Apache 2.0 | Hugging Face, 121 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B | no disponible | Referencia BF16 (KL 0) | Apache 2.0 | Hugging Face |
| Cuantización uniforme 4-bit (4@64) del mismo base | 56,8B (29,6 GiB texto) | no disponible | KL 0,39077; acuerdo top-1 77,96% | Apache 2.0 | No disponible como paquete concreto |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros modelos comparables de la misma categoría, por lo que la comparación se limita a las tres variantes del propio Qwen4-35B-A3B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser una cuantización del modelo base, hereda los sesgos de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinación: no se cuantifica; el acuerdo top-1 con BF16 es del 89,69%, de modo que aproximadamente uno de cada diez tokens difiere de la referencia BF16, con mayor impacto en tareas de facto preciso.
- La perplejidad held-out es peor en sueco (9,78) que en inglés (7,19), lo que sugiere menor calidad en idiomas distintos del inglés; no se declara la lista completa de idiomas.
- La longitud máxima de contexto no se especifica, lo que impide planificar cargas de contexto largo más allá de las mediciones a 1,6k.
- La cuantización solo es ejecutable con mlx-vlm en un commit concreto (bb224121); versiones distintas pueden no cargar el formato qwen4_moe o el streaming PLE.
- El streaming SSD-PLE requiere copiar config.ssd-ple.json y model.safetensors.index.ssd-ple.json sobre los ficheros activos y ajustar ulimit -n en macOS; sin ese ajuste la carga falla por límite de descriptores.
- La cabeza MTP incluida (4@64) es descartada por mlx-vlm al cargar, por lo que no aporta decodificación especulativa en ese runtime.
- El recuento de parámetros del modelo base no está verificado por la plataforma y no debe usarse para inferir tamaño de pesos o VRAM.
- El dato de GSM8K está truncado en la información disponible y no permite evaluar el rendimiento en matemáticas.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar la licencia y las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La información no documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Visualización de la asignación de bits en TensorLens: https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
- Repositorio mlx-vlm (commit probado bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1): https://github.com/Blaizzy/mlx-vlm
- Licencia: LICENSE en el repositorio de Hugging Face del modelo
