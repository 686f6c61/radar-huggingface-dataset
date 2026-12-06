# shivrajgurjar/Inkling-2-Mini-E8-8GB

## Resumen
Inkling-2-Mini-E8-8GB es una versión comprimida y cuantizada del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario shivrajgurjar. El modelo original es un MoE multimodal de 26,39B parámetros totales con 3,4B activos (5,4B efectivos por el bucle de tres pasadas), que ocupa 52,80 GB en BF16 y 20,20 GB en la versión oficial NVFP4+MXFP8. Esta release reduce el peso en disco a 7,92 GB (7,37 GiB) mediante una cuantización de 5 bits basada en retículos E8 con rotación, junto con un proceso de "healing" (ajuste de los pesos cuantizados para recuperar fidelidad respecto al profesor).

El objetivo es hacer viable la inferencia de un MoE multimodal de gran tamaño en una única GPU de 24 GB (RTX 3090/4090, L4, A10G) e incluso en el entorno gratuito de Kaggle con 2x T4. Para ello el autor incluye un cargador universal de configuración cero y kernels Triton fusionados (Sync-Free Fused Triton 5-Bit Rotated-E8 MoE + INT8 Healer GEMV), además de una ruta BF16 con torch._grouped_mm para GPUs de 80 GB o más.

La relevancia actual reside en la compresión agresiva con preservación de fidelidad: según los datos declarados por el autor, mantiene un 96,95% de retención de perplejidad y un 92,50% de acuerdo Top-1 con el profesor BF16 en un benchmark de cuatro dominios. La licencia es Apache 2.0 y el modelo está pensado para conversación, generación de texto y tareas imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con bucle de 3 pasadas (inkling2_loop), transformer con capas core looped |
| Parametros totales | 26,39B |
| Parametros activos | 3,4B (5,4B efectivos por el bucle 3x) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits con reticulos E8 rotados (Triton), INT8 para el healer GEMV; ruta BF16 nativa; existen variantes GGUF IQ3_S e IQ2_XXS de terceros como referencia |
| Idiomas soportados | ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,9 GB; 7,92 GB en disco, 7,37 GiB) |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal con un diseño de bucle de tres pasadas: las capas core (L06-L17) se ejecutan repetidamente, lo que eleva los parámetros efectivamente activos de 3,4B a 5,4B. Esta release no reentrena el modelo desde cero, sino que aplica una cuantización post-entrenamiento de 5 bits sobre retículos E8 con rotación, implementada en kernels Triton fusionados que evitan sincronizaciones entre bloques. El proceso de "healing" ajusta los pesos cuantizados para minimizar la divergencia KL respecto al profesor BF16, usando datos de los conjuntos cais/mmlu, Salesforce/wikitext, openai/gsm8k, HuggingFaceFW/fineweb-edu y meta-math/MetaMathQA. Los tags de la model card mencionan QAT (quantization-aware training) y destilación de conocimiento, aunque no se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica principal es el cargador universal con selección automática de motor: en GPUs de 80 GB o más usa BF16 con torch._grouped_mm (unos 50 GiB de VRAM); en una GPU de 24 GB usa el motor triton_5bit con unos 17,6 GiB estáticos y unos 6,4 GiB libres para caché KV; en Kaggle 2x T4 reparte las capas core looped entre ambas GPUs (10,4 + 7,2 GiB). No se dispone de información sobre la longitud de contexto del modelo base.

## Capacidades
- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas, con soporte para GSM8K y MetaMathQA en el dataset de ajuste.
- Generación y explicación de código (el ejemplo de la model card pide un merge sort estable en Python).
- Capacidades multimodales imagen-texto (pipeline image-text-to-text), con soporte de entrada de imágenes en la CLI y en la UI de Gradio.
- Modo de esfuerzo configurable ("effort": xhigh) en la sesión de chat.
- Soporte multilingüe declarado, aunque el idioma principal es el inglés.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso
- Despliegue en una única GPU de consumo: el modelo cabe en una RTX 3090 o 4090 con unos 17,6 GiB de VRAM estática, lo que permite ejecutar un MoE multimodal de 26B en hardware de gama alta para consumidores.
- Prototipado gratuito en Kaggle: el reparto de capas core entre 2x T4 (10,4 + 7,2 GiB) permite experimentar con el modelo sin coste de infraestructura.
- Asistente conversacional multimodal: la sesión de chat con entrada de imagen y texto sirve para responder preguntas sobre capturas, diagramas o documentos escaneados.
- Generación de código en local: el ejemplo de merge sort y la retención del 99,64% de perplejidad en Python sugieren un uso viable para asistencia de programación en entornos sin GPU de datacenter.
- Evaluación de técnicas de cuantización: investigadores pueden comparar la fidelidad del esquema E8 de 5 bits frente a GGUF IQ3_S/IQ2_XXS usando el benchmark de cuatro dominios incluido.
- Fine-tuning o destilación sobre una base compacta: al ocupar 7,92 GB en disco, el modelo se puede cargar y adaptar en flujos de trabajo con recursos limitados, aunque no se documenta el procedimiento de entrenamiento.
- Docencia y demostraciones: la UI de Gradio y la CLI permiten mostrar un MoE multimodal funcionando en un portátil con GPU de 24 GB.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en el benchmark held-out de cuatro dominios (MMLU + WikiText-2 + GSM8K + Python, 32.768 tokens):

| Modelo / variante | Tamano real | KLD medio (menor mejor) | Top-1 | Top-2 | Top-5 | Retencion PPL |
|---|---|---|---|---|---|---|
| Profesor BF16 (referencia) | 52,80 GB | 0,00000 | 100,0% | 100,0% | 100,0% | 100,0% |
| AtomicChat AD-IQ3_S (GGUF 3 bits) | 13,34 GB | 0,02050 | 94,20% | no disponible | no disponible | ~98,0% |
| Unsloth UD-IQ2_XXS (GGUF 2 bits) | 8,49 GB | ~0,050+ | 90,60% | no disponible | no disponible | ~94,5% |
| Shell-E8 base (0 pasos de healing) | 7,71 GB | 0,04541 | 91,62% | 97,68% | 99,72% | 95,96% |
| Inkling-2-Mini-E8-8GB (final) | 7,92 GB | 0,03618 | 92,50% | 98,05% | 99,75% | 96,95% |

Métricas adicionales del modelo final: retención de perplejidad en Python del 99,64% y retención de perplejidad en conocimiento MMLU del 98,29%.

## Requisitos de hardware
- VRAM estimada: unos 17,6 GiB estáticos en una GPU de 24 GB con el motor triton_5bit, dejando unos 6,4 GiB para caché KV; unos 50 GiB en BF16 para GPUs de 80 GB o más.
- GPUs recomendadas: A100-80GB, H100, H200 o B200 para la ruta BF16 con torch._grouped_mm; RTX 3090, RTX 4090, L4 o A10G para la ruta triton_5bit de una GPU; 2x T4 (Kaggle) para el reparto de capas core.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB; no se documenta su funcionamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: cargador propio load_inkling2_e8 con mode="auto", CLI inference.py, UI Gradio gradio_app.py y la rama de transformers del PR 51050. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-E8-8GB | 26,39B totales / 3,4B activos | no disponible | 7,92 GB | Apache 2.0 | Cuantizacion E8 de 5 bits con healing; multimodal |
| thinkingmachines/Inkling-2-Mini (BF16) | 26,39B totales / 3,4B activos | no disponible | 52,80 GB | no disponible en esta ficha | Modelo base sin cuantizar; requiere 80 GB o más |
| AtomicChat AD-IQ3_S | mismo base | no disponible | 13,34 GB | no disponible | GGUF de 3 bits; Top-1 94,20% |
| Unsloth UD-IQ2_XXS | mismo base | no disponible | 8,49 GB | no disponible | GGUF de 2 bits; Top-1 90,60% |

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false en el model-index).
- La cuantización de 5 bits introduce una divergencia media de KLD de 0,03618 respecto al profesor BF16 y un 7,5% de desacuerdo Top-1; no es equivalente al modelo original en tareas sensibles a la precisión.
- El proceso de healing se evaluó en cuatro dominios concretos (MMLU, WikiText-2, GSM8K y Python); el rendimiento fuera de esos dominios no está documentado.
- El idioma principal es el inglés; el soporte multilingüe está declarado pero no cuantificado.
- No se documenta la longitud de contexto, lo que impide planificar despliegues con ventanas largas.
- Requiere una versión específica de transformers (rama del PR 51050) y kernels Triton propios; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita su integración en infraestructuras estándar.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgos.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de un uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/shivrajgurjar/Inkling-2-Mini-E8-8GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Notebook quickstart: https://huggingface.co/shivrajgurjar/Inkling-2-Mini-E8-8GB/blob/main/quickstart.ipynb
- Kaggle: https://www.kaggle.com/notebooks/welcome?src=https://huggingface.co/shivrajgurjar/Inkling-2-Mini-E8-8GB/resolve/main/quickstart.ipynb
- Rama de transformers requerida: https://github.com/huggingface/transformers/pull/51050
