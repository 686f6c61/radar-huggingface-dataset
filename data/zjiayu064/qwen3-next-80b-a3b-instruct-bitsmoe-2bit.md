# zjiayu064/Qwen3-Next-80B-A3B-Instruct-BitsMoE-2bit

## Resumen

BitsMoE-Qwen3-Next-80B-A3B-Instruct-2bit es una versión cuantizada a 2 bits del modelo Qwen3-Next-80B-A3B-Instruct, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Alibaba Qwen. La cuantización ha sido realizada por Jiayu Zhao y colaboradores mediante el framework BitsMoE, presentado en el artículo "BitsMoE: Cost-Aware Bit Allocation in Spectral Space for MoE LLM Quantization". El objetivo es reducir drásticamente la huella de memoria de un modelo MoE de gran tamano para permitir su inferencia en entornos con recursos limitados.

La innovación principal de BitsMoE es una asignación de bits consciente del coste en el espacio espectral, aplicada exclusivamente a los expertos del MoE (Experts-Only). Esto permite comprimir los pesos de los expertos a 2 bits mientras se preserva el resto de la arquitectura en mayor precisión. El repositorio ocupa 27,1 GB y contiene 8.284.658.347 parámetros en formato safetensors, lo que refleja la fuerte compresión respecto al modelo base.

Este modelo es relevante para investigadores y desarrolladores que necesitan desplegar un MoE de gran escala en hardware con VRAM limitada, aunque requiere kernels personalizados y parcheo del modelo a través del repositorio BitsMoE. No es un modelo plug-and-play con las herramientas estándar de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (Qwen3-Next) |
| Parametros totales | 8.284.658.347 (pesos cuantizados en safetensors); modelo base: 80B totales / 3B activos |
| Parametros activos | 3B (según denominación del modelo base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits en expertos (Experts-Only); resto de componentes en precisión no especificada |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (pesos); código BitsMoE bajo licencia NTU para uso no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Instruct es un transformer MoE con 80.000 millones de parámetros totales y 3.000 millones activos por token, disenado para inferencia eficiente. La versión aquí descrita aplica la técnica BitsMoE, que asigna bits de forma consciente del coste en el espacio espectral, concentrando la compresión en los expertos del MoE. El resultado son pesos de expertos a 2 bits, lo que reduce el tamano del repositorio a 27,1 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. La cuantización no implica reentrenamiento; se trata de un proceso post-entrenamiento que requiere kernels personalizados y lógica de parcheo del modelo, disponibles en el repositorio GitHub de BitsMoE. El artículo asociado (arXiv:2606.00079) detalla el marco de asignación de bits, pero sus contenidos no se incluyen en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base instruct.
- Razonamiento y matemáticas (capacidades del Qwen3-Next-80B-A3B-Instruct, sujetas a degradación por cuantización a 2 bits).
- Generación de código, según las capacidades del modelo base.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta versión cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: la model card declara únicamente inglés (`en`), aunque el modelo base Qwen suele soportar más idiomas; no confirmado para esta versión.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Investigación en cuantización de MoE: el modelo sirve como referencia para estudiar el impacto de la asignación de bits en el espacio espectral sobre la calidad de un MoE de 80B, comparando con el modelo base en tareas de evaluación como MMLU o Hellaswag mediante `bitsmoe eval`.
- Despliegue en hardware con VRAM limitada: al reducir los expertos a 2 bits y ocupar 27,1 GB, permite explorar la inferencia de un MoE de gran escala en GPUs de gama alta para consumidores, siempre que se usen los kernels personalizados de BitsMoE.
- Evaluación comparativa de frameworks de cuantización: útil para medir la degradación de calidad frente a otras técnicas (GPTQ, AWQ, GGUF) en un mismo modelo base.
- Generación de texto en inglés para prototipos: tareas de generación y conversación en inglés donde la huella de memoria es crítica y se acepta cierta pérdida de calidad por la cuantización agresiva.
- Reproducción de resultados académicos: el repositorio incluye configuraciones de evaluación (`configs/qwen3next/eval.yaml`) para replicar los experimentos del artículo.
- Docencia y experimentación: permite a estudiantes e investigadores ejecutar un MoE de 80B en entornos de laboratorio con recursos moderados, usando el CLI `bitsmoe demo`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la posibilidad de ejecutar evaluaciones en MMLU o Hellaswag mediante `bitsmoe eval`, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 27,1 GB en safetensors; se requiere al menos esa cantidad de VRAM más overhead de activaciones y kernels, por lo que se estima un mínimo práctico en torno a 32 GB, aunque no se confirma en la información disponible.
- GPU recomendadas: no disponible de forma explícita; por tamano, GPUs con 40-80 GB (A100, H100) son las más seguras, y GPUs de consumo con 24 GB probablemente no sean suficientes sin técnicas adicionales.
- ¿Cabe en GPU de consumo? No confirmado; con 27,1 GB de pesos, una RTX 4090 (24 GB) no cabría sin offloading o cuantización adicional.
- Opciones de despliegue: requiere el framework BitsMoE (kernels personalizados y parcheo del modelo); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BitsMoE-Qwen3-Next-80B-A3B-Instruct-2bit | 80B totales / 3B activos (8,28B en safetensors) | no disponible | 2 bits (expertos) | apache-2.0 (pesos) / NTU no comercial (código) | Hugging Face, requiere BitsMoE |
| Qwen3-Next-80B-A3B-Instruct (base) | 80B totales / 3B activos | no disponible | BF16/FP16 original | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-Next-80B-A3B (GPTQ/AWQ/GGUF) | 80B totales / 3B activos | no disponible | 4-8 bits típicamente | según autor | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits en los expertos puede degradar notablemente la calidad respecto al modelo base; no hay benchmarks publicados que cuantifiquen esta pérdida.
- Requiere kernels personalizados y parcheo del modelo; no es compatible con herramientas estándar de inferencia sin el framework BitsMoE.
- El código BitsMoE se distribuye bajo licencia NTU para uso no comercial, lo que restringe el uso comercial del pipeline completo aunque los pesos sean apache-2.0.
- Idiomas declarados: solo inglés; el comportamiento multilingüe no está confirmado.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente amplificado por la cuantización agresiva.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no especificada para esta versión.
- Repositorio con muy pocas descargas (27) y un solo like, lo que sugiere poca validación comunitaria.
- Fecha de creación (2026-05-21) y actualización (2026-12-10) según metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/zjiayu064/Qwen3-Next-80B-A3B-Instruct-BitsMoE-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Paper: https://huggingface.co/papers/2606.00079
- arXiv: https://arxiv.org/abs/2606.00079
- Código: https://github.com/ntuliuteam/BitsMoE
- Licencia del código: https://github.com/ntuliuteam/BitsMoE
