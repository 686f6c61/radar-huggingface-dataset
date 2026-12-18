# Tool-Deference/Qwen3-14B-SFT-Clean-Tool-Use

## Resumen

Qwen3-14B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3-14B, publicado por el usuario Tool-Deference. Su propósito declarado no es el despliegue comercial, sino la investigación: estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas ("tool deference"), es decir, si aceptan resultados erróneos devueltos por una función externa en lugar de detectar el error.

El modelo se entrenó con 10.000 trayectorias limpias de uso de herramientas del conjunto Dolci, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. El ajuste se realizó en precisión BF16 con una única época, 625 pasos de optimizador y una longitud máxima de secuencia de 4.096 tokens, usando FlashAttention 2 y FSDP2 sobre 2 GPU.

Es relevante ahora porque aborda un problema poco estudiado en la fiabilidad de agentes: la deferencia indebida a salidas de herramientas. Al estar construido sobre Qwen3-14B, hereda su arquitectura y su ventana de contexto, y sirve como punto de comparación controlado frente al modelo base sin ajustar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B; detalles internos no disponibles) |
| Parámetros totales | 14.768.307.200 (14,77 mil millones) |
| Parámetros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó 4.096 tokens como longitud máxima de secuencia |
| Tipos de cuantización | no disponible (el checkpoint se publica en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (consolidado, no sharded; incluye tokenizer y chat template) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-14B y aplica un ajuste fino supervisado de parámetros completos en BF16. La receta publicada especifica: 10.000 ejemplos de entrenamiento, 1 época, 625 pasos de optimizador, longitud máxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU, acumulación de gradiente de 8 pasos, tamaño de batch efectivo de 16, tasa de aprendizaje de 1e-5, scheduler cosine, weight decay de 0,1, FlashAttention 2, paralelismo FSDP2 con sharding completo sobre 2 GPU, checkpointing de activaciones y semilla 42.

Los datos de entrenamiento son 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreadas de forma determinista con semilla 42 y truncadas a 4.096 tokens renderizados. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales, ni la composición detallada del dataset más allá de su nombre y tamaño. El checkpoint se publica consolidado (no como estado de entrenamiento sharded) e incluye tokenizer y plantilla de chat.

## Capacidades

- Generación de texto en formato conversacional, con plantilla de chat incluida en el checkpoint.
- Uso de herramientas (tool calling): el ajuste se centra en trayectorias de llamada a funciones, por lo que el modelo está especializado en seguir el protocolo de herramientas del dataset Dolci.
- Razonamiento multi-paso orientado a agentes, limitado a trayectorias de hasta 4.096 tokens renderizados.
- Capacidad de investigación sobre deferencia a herramientas: el checkpoint está pensado para evaluar si el modelo acepta respuestas incorrectas de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no se documenta en la model card; se heredaría del modelo base Qwen3-14B, pero no está confirmado en la información disponible.
- Visión y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el modelo sirve como checkpoint experimental para medir la tasa de deferencia ante respuestas erróneas de herramientas, comparándolo con el Qwen3-14B base sin ajustar.
- Evaluación de protocolos de tool calling: al haberse entrenado con trayectorias limpias de Dolci, permite analizar cómo un ajuste SFT cambia el seguimiento del formato de llamada a funciones en un modelo de 14B.
- Reproducción de experimentos: la receta completa (semilla, hiperparámetros, dataset) permite reproducir el ajuste y comparar resultados con otras variantes de la colección del autor.
- Generación de líneas base para benchmarks de agentes: puede usarse como referencia en estudios que comparen modelos ajustados frente a modelos base en tareas de uso de herramientas.
- Análisis de robustez ante errores de herramientas: útil para construir conjuntos de evaluación que inyecten respuestas incorrectas y midan si el modelo las detecta o las acepta.
- Estudio académico de SFT de parámetros completos en modelos de 14B: la receta documentada (FSDP2, FlashAttention 2, BF16) sirve como ejemplo reproducible de ajuste completo en 2 GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,5 GB de pesos (tamaño del repo), por lo que se necesita al menos una GPU con 32 GB o más para cargar el modelo completo en BF16.
- En cuantización de 8 bits, la estimación rondaría los 15-16 GB; en 4 bits, unos 8-9 GB, aunque no se documentan cuantizaciones oficiales del checkpoint.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs consumer de gama alta con 24 GB o más solo si se cuantiza.
- Cabe en GPU consumer (por ejemplo, RTX 4090 de 24 GB) únicamente con cuantización de 8 bits o inferior; en BF16 no cabe.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (etiqueta text-generation-inference en los metadatos) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-SFT-Clean-Tool-Use | 14,77B | no disponible (entrenado a 4.096) | SFT de tool calling para investigación | no disponible | Hugging Face |
| Qwen/Qwen3-14B (base) | 14,77B | no disponible en esta ficha | Modelo base generalista | no disponible en esta ficha | Hugging Face |
| Otras variantes de la colección Tool-Deference | no disponible | no disponible | Experimentos de tool deference | no disponible | Hugging Face (colección del autor) |

La comparación principal es frente a su modelo base Qwen3-14B: mismo tamaño de parámetros, pero el checkpoint ajustado incorpora 10.000 trayectorias de uso de herramientas y está orientado a estudiar la deferencia ante errores de herramientas. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo de producción: su propósito declarado es estudiar la deferencia a herramientas, no ofrecer un asistente general.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar la licencia del modelo base Qwen3-14B antes de cualquier despliegue.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe del ajuste.
- Ventana de contexto efectiva no confirmada: el entrenamiento se limitó a 4.096 tokens renderizados, por lo que el rendimiento más allá de esa longitud no está validado.
- Riesgo de alucinación y de aceptar respuestas incorrectas de herramientas: precisamente el fenómeno que el checkpoint pretende estudiar; no debe asumirse que el modelo detecte errores de herramientas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas de agentes.
- Dataset de entrenamiento pequeño (10.000 ejemplos) y de una única época: posible sobreajuste al formato específico de Dolci.
- Los resultados de búsqueda web disponibles corresponden a la banda de rock Tool y no son relevantes para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-14B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de código: https://github.com/QinyuanWu0710/tool_deference
- Colección del autor: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
