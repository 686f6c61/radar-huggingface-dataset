# shambhuraje/qwen2.5-0.5b-instruct-fine-GGUF11

## Resumen

Qwen2.5-0.5B-Instruct-fine-GGUF11 es un ajuste fino ligero del modelo Qwen2.5-0.5B-Instruct desarrollado por el equipo Qwen (Alibaba), publicado por el usuario shambhuraje en Hugging Face. Se trata de un fine-tune mediante QLoRA de 4 bits sobre el conjunto de datos yahma/alpaca-cleaned, exportado posteriormente a formato GGUF con cuantización Q4_K_M para inferencia local con llama.cpp, Ollama y LM Studio.

El modelo resuelve un caso de uso muy concreto: disponer de un asistente conversacional de instrucciones extremadamente pequeño (494 millones de parámetros, 398 MB en Q4_K_M) que pueda ejecutarse en CPU o en GPUs de gama baja con 4 GB de VRAM. No pretende competir con modelos de mayor tamaño, sino servir como experimento reproducible de fine-tuning y como base para prototipos locales.

Es relevante por su accesibilidad: el entrenamiento se realizó en una NVIDIA RTX 2050 de 4 GB, con solo 50 pasos de entrenamiento y un contexto de 512 tokens, lo que lo convierte en un ejemplo didáctico de pipeline QLoRA + GGUF. La licencia Apache 2.0 y el soporte nativo en Ollama y llama.cpp facilitan su integración inmediata en flujos de trabajo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune QLoRA 4-bit |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; 2048 tokens recomendados en inferencia (n_ctx) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (entrenamiento); hi declarado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 398 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parámetros. Sobre esa base se aplicó un ajuste fino QLoRA de 4 bits utilizando Unsloth Studio como framework. El dataset empleado es yahma/alpaca-cleaned (split de entrenamiento), una versión limpiada de los datos Stanford Alpaca con pares instrucción-respuesta en inglés.

Los hiperparámetros documentados son: 50 pasos de entrenamiento, batch size de 2 con acumulación de gradientes de 4 (batch efectivo de 8), contexto de 512 tokens, learning rate de 2e-4 y valores por defecto de Unsloth Studio. Con 50 pasos y batch efectivo de 8, el modelo vio aproximadamente 400 ejemplos, una fracción mínima del dataset. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 2050 con 4 GiB de VRAM. Posteriormente, los pesos se fusionaron y se convirtieron a GGUF Q4_K_M. No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado sobre instrucciones.

## Capacidades

- Generación de texto conversacional y seguimiento básico de instrucciones en inglés, con un sesgo hacia el formato instrucción/respuesta de Alpaca.
- Respuestas multi-turno en formato chat (soporte de plantilla Jinja en llama.cpp mediante `--jinja`).
- Capacidad limitada de razonamiento de un solo paso; el razonamiento multi-paso, matemáticas y recuperación factual son débiles por el tamaño de 0.5B.
- Soporte de tool calling / function calling: no documentado de forma explícita en la model card; hereda lo que ofrezca el modelo base, sin garantías.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma fiable.
- Multilingüismo: entrenado principalmente en inglés; el tag `hi` (hindi) aparece en la model card, pero no hay evaluación que lo respalde.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente local de bajo consumo: ejecutable en CPU o en una GPU de 4 GB, ideal para prototipos de chatbot en portátiles sin acelerador dedicado, usando Ollama o llama.cpp.
- Pruebas de integración de pipelines GGUF: sirve como modelo de humo para validar flujos con llama-cpp-python, LM Studio o Jan antes de escalar a modelos mayores.
- Generación de respuestas cortas en formato Alpaca: útil para tareas de transformación de texto simple (resúmenes breves, reformulación, extracción de listas) donde la latencia importa más que la precisión.
- Educación y experimentación con QLoRA: ejemplo reproducible de fine-tuning de 50 pasos en hardware consumer, útil para talleres y tutoriales.
- Clasificación y etiquetado ligero de texto en inglés: con prompts adecuados puede asignar categorías simples en lotes pequeños, aunque sin garantías de robustez.
- Base para fine-tunes posteriores: al ser Apache 2.0 y estar en GGUF, puede servir como punto de partida para ajustes específicos de dominio con presupuesto mínimo.
- Demo interactiva en espacios de Hugging Face: su tamaño reducido permite desplegarlo en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo "no ha sido evaluado en benchmarks formales" y que se espera un comportamiento cercano al modelo base con un sesgo hacia el formato Alpaca.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con Q4_K_M (archivo de 398 MB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más; el propio autor entrenó en una RTX 2050 de 4 GiB. Funciona también en CPU.
- Cabe en GPU consumer: sí, en RTX 2050, RTX 3050, GTX 1650, e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (`ollama run hf.co/shambhuraje/qwen2.5-0.5b-instruct-fine-GGUF11:Q4_K_M`), llama-cpp-python, LM Studio y Jan.
- Latencia y throughput: no disponibles de forma medida; por el tamaño del modelo se espera latencia de decenas de milisegundos por token en CPU moderna y aún menor en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| shambhuraje/qwen2.5-0.5b-instruct-fine-GGUF11 | 494 M | 512 (entrenamiento) / 2048 (inferencia) | Apache 2.0 | GGUF Q4_K_M | Fine-tune ligero de 50 pasos sobre Alpaca |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32 768 (modelo base) | Apache 2.0 | safetensors, GGUF | Modelo base oficial, más contexto y evaluación |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5 B | 32 768 | Apache 2.0 | safetensors, GGUF | Mayor capacidad de razonamiento, requiere más VRAM |
| TinyLlama-1.1B-Chat | 1.1 B | 2048 | Apache 2.0 | safetensors, GGUF | Alternativa pequeña para chat local |

## Limitaciones y advertencias

- Con 0.5B parámetros, el modelo es débil en razonamiento multi-paso, matemáticas y recuperación factual; no debe usarse para tareas que requieran precisión.
- Riesgo alto de alucinación; no es adecuado para asesoramiento médico, legal o financiero.
- Entrenamiento muy corto (50 pasos, ~400 ejemplos) con contexto de 512 tokens: el ajuste es superficial y el comportamiento se mantiene cercano al modelo base.
- La cuantización Q4_K_M introduce pérdida adicional de calidad frente a los pesos originales.
- Idiomas: entrenado principalmente en inglés; el soporte de hindi no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluación formal.
- No se han publicado benchmarks, por lo que cualquier comparación de rendimiento es especulativa.
- Para producción real se recomienda el modelo base oficial Qwen2.5-0.5B-Instruct o un modelo de mayor tamaño con evaluación documentada.

## Enlaces

- Hugging Face: https://huggingface.co/shambhuraje/qwen2.5-0.5b-instruct-fine-GGUF11
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
