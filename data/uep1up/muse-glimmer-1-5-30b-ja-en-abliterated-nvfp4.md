# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4 es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario uep1up. Se distribuye como checkpoint NVFP4 (FP4 E2M1) cuantizado con ModelOpt y pensado para GPUs NVIDIA Blackwell (`sm_120`: RTX 5090, RTX PRO 6000, B200), con un tamaño de repositorio de 17,4 GB repartido en cinco shards de safetensors.

El modelo parte del checkpoint cuantizado `meta-models/Muse-Glimmer-1.5-30B-NVFP4` y aplica una técnica propia de "difusión de error ortogonal en rejilla fija FP4" sobre 104 matrices residuales (`self_attn.o_proj` y `mlp.down_proj`), manteniendo intactos los tensores de escala de ModelOpt y el codificador de visión. El resultado es un modelo bilingüe inglés-japonés con modos de chat (`low`) y razonamiento (`xhigh`), orientado a investigación personal y evaluación.

Su relevancia radica en que demuestra que es posible eliminar la dirección de rechazo directamente sobre pesos NVFP4 sin de-cuantizar, preservando la optimalidad del entrenamiento con conciencia de cuantización (QAT) y manteniendo soporte de visión y de etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, block_size=16) con ModelOpt; 8-bit según tags |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards), más `hf_quant_config.json`, `qat_quantization_spec.json`, `config.json`, `tokenizer.json`, `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Muse-Glimmer-1.5-30B de Meta, con un codificador de visión preservado íntegramente y un pipeline `image-text-to-text` (los tags también mencionan `video-text-to-text`). La cuantización NVFP4 se realizó mediante entrenamiento con conciencia de cuantización (QAT) con ModelOpt de NVIDIA, generando escalas `weight_scale`, `weight_scale_2` e `input_scale` que se conservan sin modificar en esta variante.

La modificación "abliterated" se aplica mediante difusión de error ortogonal en rejilla fija FP4 E2M1: se retroalimenta el residuo de cuantización de rango 2 dentro del subespacio de rechazo `span(U)` durante 16 iteraciones con paso 0,75, sobre las 104 matrices residuales. Según la model card, esto reduce el error de cuantización en el subespacio de rechazo del 98,13 % al 1,34 % (factor 73,2), con un error relativo ortogonal inocuo del 3,61 % y un 9,89 % de códigos FP4 modificados. Embeddings, proyecciones `q/k/v/gate/up`, normalizaciones, `lm_head` y el codificador de visión permanecen idénticos bit a bit al modelo base. No se detallan el número de tokens de entrenamiento ni la composición del dataset original de Meta.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Modo de razonamiento con etiquetas think (`xhigh`) y modo de chat rápido (`low`).
- Comprensión de imágenes: lectura de gráficos, OCR y descripción visual (pipeline image-text-to-text).
- Capacidades de vídeo-texto según los tags del repositorio (no verificadas en la model card).
- Generación de código, con ejemplo verificado de implementación de LIS en Python (`O(n log n)`).
- Razonamiento matemático en japonés (ejemplo verificado con resultado correcto).
- Ausencia de rechazos en el conjunto de prueba del autor (0/40 en cuatro cuadrantes: EN/JA × chat/think).
- Compatibilidad con runtimes que soporten el formato ModelOpt NVFP4 (vLLM, TensorRT-LLM, SGLang, ExecuTorch).
- Soporte de decodificación especulativa DFlash-2 mediante el paquete `muse-inference`.

## Casos de uso

- Asistente conversacional bilingüe inglés-japonés: el modelo mantiene conversaciones multi-turno en ambos idiomas con plantilla de chat incluida (`chat_template.jinja`), adecuado para prototipos de atención al usuario en mercados japoneses.
- Generación de código en local sobre RTX 5090: con DFlash-2 activado alcanza 391 tok/s en tareas de programación Python, lo que permite integrarlo en flujos de autocompletado o revisión de código en estación de trabajo.
- Análisis de documentos con gráficos: su codificador de visión permite extraer datos de gráficas y tablas (OCR verificado a 324,7 tok/s en modo thinking), útil para pipelines de digitalización de informes.
- Razonamiento matemático asistido: el modo thinking (`xhigh`) resuelve problemas aritméticos y explicativos en japonés, aplicable a herramientas educativas o de cálculo explicado.
- Investigación sobre alineación y seguridad: al estar "abliterated", sirve como objeto de estudio para medir direcciones de rechazo y evaluar técnicas de edición de pesos en modelos cuantizados.
- Despliegue en hardware Blackwell de gama alta: el formato NVFP4 nativo permite servir el modelo en RTX PRO 6000 o B200 con el paquete ExecuTorch preexportado, reduciendo el coste de memoria frente a BF16.
- Evaluación comparativa de cuantización: útil para investigadores que comparan QAT NVFP4 frente a GGUF o MLX del mismo modelo base en tareas de visión y texto.

## Benchmarks y rendimiento

Datos de verificación publicados por el autor en NVIDIA RTX PRO 6000 Blackwell (`sm_120`) con ExecuTorch `cuda-nvfp4-text-vision`:

| Prueba | DFlash-2 OFF | DFlash-2 ON (n_draft=15) | Mejora / Resultado |
|---|---:|---:|---|
| Programación Python (`low`, greedy) | 81,34 tok/s (3,12 s) | 391,15 tok/s (0,69 s) | 4,81× · Aprobado (LIS O(n log n)) |
| Matemáticas en japonés, thinking (`xhigh`, greedy) | 80,28 tok/s (8,07 s) | 296,49 tok/s (2,42 s) | 3,69× · Aprobado (3.960 yenes) |
| OCR de gráfico con visión, thinking (`xhigh`, greedy) | — | 324,71 tok/s (3,15 s) | Aprobado (KL=0,056, JA Think 1,0 %) |
| Explicación / prosa literaria en japonés (`low`) | — | 94,5–104,6 tok/s | Japonés natural verificado |
| Rechazos en 4 cuadrantes (n=40, EN/JA × chat/think) | — | 0/40 (0,0 %) | Media 149,1 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,4 GB en NVFP4; se necesita algo más de esa cifra para inferencia con caché KV y overhead del runtime (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: NVIDIA Blackwell `sm_120`, es decir, RTX 5090, RTX PRO 6000 y B200. El formato NVFP4 nativo requiere estas arquitecturas para aprovechar la aceleración hardware.
- GPU de consumo: cabe en RTX 5090 (32 GB) en NVFP4; para GPUs con menos memoria existen variantes GGUF (12 GB–48 GB+), MLX 3-bit (24 GB Mac) y MLX 4-bit (32 GB Mac) publicadas por el mismo autor.
- Opciones de despliegue: `muse-inference` con paquete ExecuTorch preexportado (`cuda-nvfp4-text-vision`) y DFlash-2; vLLM, TensorRT-LLM y SGLang mediante el checkpoint ModelOpt NVFP4; llama.cpp/Ollama a través de la variante GGUF.
- Latencia y throughput: hasta 391 tok/s en código Python y 296 tok/s en matemáticas con DFlash-2 activado; sin DFlash-2, alrededor de 80 tok/s en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4 | 30B (no verificado) | No disponible | NVFP4 safetensors | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (no verificado) | No disponible | NVFP4 safetensors | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | 30B (no verificado) | No disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B (no verificado) | No disponible | GGUF (Q4_K, Q3_K_XL, Q5_K_XL) | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo base de Meta es la eliminación de rechazos y el soporte explícito de japonés verificado; frente a las variantes BF16, GGUF y MLX del mismo autor, esta versión NVFP4 es la única optimizada para GPUs Blackwell con aceleración FP4 nativa.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se ha eliminado deliberadamente la dirección de rechazo, por lo que puede generar contenido inapropiado o dañino sin filtros; el autor declara que es para investigación personal y que el usuario es responsable del uso.
- Riesgo de alucinación estándar en modelos de 30B; no hay benchmarks públicos de precisión factual.
- Soporte lingüístico limitado a inglés y japonés; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada en la información disponible.
- Requiere GPU Blackwell (`sm_120`) para el formato NVFP4 nativo; en otras GPUs hay que recurrir a las variantes GGUF o MLX.
- El recuento de parámetros de 30B proviene del nombre y no está verificado.
- El repositorio tiene 0 descargas y 0 likes, sin validación de la comunidad; los datos de rendimiento proceden únicamente del autor.
- Aunque la licencia es Apache 2.0, el modelo base de Meta incluye un `USAGE_POLICY.md` que conviene revisar antes de un despliegue comercial.
- El proceso de abliteración modifica el 9,89 % de los códigos FP4 en 104 módulos, lo que puede degradar ligeramente capacidades no medidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Colección completa: https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- Variante ExecuTorch: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Variante GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Variante MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Versión BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
