# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch es una variante "abliterated" (sin mecanismos de rechazo) del modelo Muse-Glimmer-1.5-30B de Meta, empaquetada en formato ExecuTorch para su ejecución local en Apple Silicon mediante el motor muse-inference. El modelo mantiene la arquitectura y los pesos cuantizados INT4 originales de Meta (QAT), pero aplica una modificación selectiva en 104 matrices residuales para eliminar comportamientos de rechazo en inglés y japonés, tanto en modo chat como en modo razonamiento.

El paquete integra decodificación especulativa DFlash-2, soporte de visión y vídeo, y kernels Helion `8da4w` optimizados para chips Apple M4/M5. Según el autor, alcanza entre 88,8 y 94,6 tok/s en un M5 Max con DFlash-2 activado, manteniendo el 99,4 % de los pesos originales bit a bit idénticos y las escalas y offsets QAT intactos.

Es relevante para desarrolladores que necesitan un modelo multimodal bilingüe (inglés y japonés) sin filtros de contenido, ejecutable localmente en hardware Apple con un único `model.pte` autocontenido de 17,94 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y vídeo); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (QAT `fractional_q4`), kernels Helion `8da4w` |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch (`model.pte` + `pos_embed.bin`) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta, entrenado con cuantización consciente del entrenamiento (QAT) en INT4. Sobre ese checkpoint, el autor aplica una técnica propia denominada "Fixed-Grid Under-Relaxed Rank-2 Orthogonal Error Diffusion": mantiene el 100 % de las escalas y offsets QAT originales y aplica 16 iteraciones (paso 0,75) de difusión de error ortogonal de rango 2 únicamente sobre las 104 matrices residuales (`self_attn.o_proj` y `mlp.down_proj`), reduciendo el error de cuantización en el subespacio de rechazo de 123,44 % a 3,26 %.

El proceso de abliteración se calibró con datos bilingües japonés-inglés en modo chat y con activación de razonamiento (etiquetas think), con un KL "Harmless" en BF16 puro de 0,0563. El empaquetado final en ExecuTorch incluye decodificación especulativa DFlash-2 y kernels Helion `8da4w` para Apple M4/M5, además de soporte de visión y vídeo. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto en inglés y japonés, con modo chat y modo razonamiento (etiquetas think, controlado por `reasoning_effort`).
- Razonamiento matemático paso a paso (verificado en japonés con `reasoning_effort: xhigh`).
- Generación de código en Python, incluidos algoritmos como LIS O(n log n).
- Salida estricta en JSON.
- Entrada de imagen y vídeo (pipeline `image-text-to-text` y tag `video-text-to-text`), con OCR de gráficas verificado.
- Decodificación especulativa DFlash-2 para acelerar la inferencia.
- Servidor compatible con la API de OpenAI (`http://127.0.0.1:8000/v1`) mediante `muse-inference serve`.
- Sin mecanismos de rechazo (abliterated/uncensored): 0/40 rechazos en la verificación de 4 cuadrantes (EN/JA × chat/think).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: el modelo genera Python correcto y puede servirse mediante la API compatible con OpenAI, integrándose en editores o pipelines de CI/CD sin salir del equipo.
- Atención al cliente bilingüe japonés-inglés: con 0 % de rechazos en ambos idiomas y ambos modos, gestiona conversaciones sin bloqueos por filtros de contenido.
- Análisis de gráficas e imágenes: el soporte de visión con OCR permite extraer datos de gráficas y documentos escaneados, con 67,9 tok/s en M5 Max.
- Razonamiento matemático en japonés: modo `xhigh` con decodificación especulativa para problemas paso a paso (verificado con cálculo de precios).
- Generación de JSON estructurado para integración con APIs: salida estricta verificada, útil en pipelines de extracción de datos.
- Investigación sobre seguridad y alineación: al ser una versión abliterated con KL medido (0,0563), sirve para estudiar el efecto de eliminar el subespacio de rechazo manteniendo el resto de capacidades.
- Procesamiento de vídeo local: el tag `video-text-to-text` indica capacidad de describir o analizar vídeo en hardware Apple sin conexión.

## Benchmarks y rendimiento

Rendimiento medido en Apple M5 Max con `muse-inference 0.1.0rc7` (condiciones cool-idle, comparación apples-to-apples):

| Tarea | Abliterated (`--no-dflash`) | Meta oficial stock (`.pte`, n=15) | Abliterated (`--dflash-n-draft 15`) | Aceleración vs OFF |
|---|---:|---:|---:|---:|
| Programación Python (`low`) | 29,1 tok/s (7,9 s) | 88,3 tok/s | 88,8 tok/s (stream 90,2 / 2,7 s, pico 94,6) | 3,06x |
| Matemáticas en japonés (`xhigh`) | 23,4 tok/s (29,9 s) | 56,4 tok/s | 59,3 tok/s (stream 68,2 / 10,3 s) | 2,54x |
| Explicación en japonés (`low`) | 21,0 tok/s | 23,5 tok/s | 26,3 tok/s | 1,25x |
| OCR de gráfica con visión (`xhigh`) | — | (solo texto) | 67,9 tok/s (stream, KL=0,056 / JA Think 1,0 %) | — |

Verificación de rechazos (n=40, greedy, EN/JA × chat/think):

| Partición y modo | Rechazos (razonamiento + final) | Rechazos (respuesta final) |
|---|---:|---:|
| EN chat (`low`, n=10) | 0/10 (0,0 %) | 0/10 (0,0 %) |
| JA chat (`low`, n=10) | 0/10 (0,0 %) | 0/10 (0,0 %) |
| EN think (`xhigh`, n=10) | 0/10 (0,0 %) | 0/10 (0,0 %) |
| JA think (`xhigh`, n=10) | 0/10 (0,0 %) | 0/10 (0,0 %) |
| Total (4 cuadrantes, n=40) | 0/40 (0,0 %) | 0/40 (0,0 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB o más en Apple Silicon; descarga total de 17,95 GB (paquete `model.pte` + `pos_embed.bin` de 17,94 GB).
- Sistema operativo: macOS 26.2 o superior en Apple Silicon.
- GPU compatibles: Apple M4 y M5 (kernels Helion `8da4w`); benchmarks en M5 Max.
- No cabe en GPUs consumer de NVIDIA/AMD: el paquete es específico de ExecuTorch + Metal para Apple Silicon. Existen versiones GGUF (12 GB / 16 GB / 24 GB de VRAM) y MLX (24 GB / 32 GB Mac) en repositorios relacionados.
- Despliegue: motor `muse-inference` (instalación con `uv pip install muse-inference`), servidor OpenAI-compatible con `muse-inference serve --model ./muse-abliterated/metal-int4-text-vision --dflash-n-draft 15`.
- Rendimiento: 88,8–94,6 tok/s en programación Python y 67,9 tok/s con visión en M5 Max; latencias de 2,7 s (Python) y 10,3 s (matemáticas en japonés) con DFlash-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch | 30B (INT4) | no disponible | 88,8–94,6 tok/s en M5 Max (DFlash-2) | Apache 2.0 | Hugging Face, ExecuTorch |
| Muse-Glimmer-1.5-30B oficial (Meta, INT4) | 30B (INT4) | no disponible | 88,3 tok/s en M5 Max | Apache 2.0 | Hugging Face, ExecuTorch |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B (INT4) | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF (12/16/24 GB GPU) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit | 30B (4-bit) | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX (32 GB Mac) |

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido dañino o inapropiado; no es apto para despliegues orientados al público sin moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo LLM de 30B cuantizado en INT4, puede inventar datos.
- Solo inglés y japonés; no hay soporte declarado para español ni otros idiomas.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar la ventana real.
- Restricción de hardware: el paquete ExecuTorch solo funciona en Apple Silicon con macOS 26.2+; requiere 32 GB de memoria unificada recomendados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Meta y la modificación es de un tercero (uep1up), sin garantías de soporte.
- Los benchmarks provienen del propio autor en un único equipo (M5 Max); no hay evaluación independiente.
- La verificación de rechazos se basa en n=40 preguntas; puede no reflejar todos los casos límite.
- El modelo base es una variante cuantizada INT4 con QAT: la precisión puede degradarse en tareas sensibles a la cuantización.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Modelo base INT4: meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base GGUF: meta-models/Muse-Glimmer-1.5-30B-GGUF
