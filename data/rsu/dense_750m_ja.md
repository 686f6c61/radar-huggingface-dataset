# rsu/Dense_750M_ja

## Resumen

Dense_750M_ja es un modelo de lenguaje causal de tipo transformer denso con 746.694.144 parámetros (aproximadamente 747M), desarrollado por el usuario rsu y entrenado desde cero en japonés sobre 20.000 millones de tokens. Es compatible con la clase `LlamaForCausalLM` de Hugging Face, por lo que se carga directamente con `AutoModelForCausalLM` sin conversiones. Su relevancia radica en que demuestra que es posible completar un preentrenamiento de 20B tokens (305.176 pasos) en una única GPU de consumo (NVIDIA RTX 4060 Ti de 8 GB) mediante técnicas de optimización de memoria propias (`FastSRAdafactor` con residuo maestro FP32 descargado a CPU).

El modelo emplea una arquitectura Llama estándar con 24 capas, dimensión oculta de 1.536, FFN de 4.608 con SwiGLU, 12 cabezas de atención con GQA 3:1 (4 cabezas KV), vocabulario SentencePiece de 28.000 tokens y longitud máxima de secuencia de 1.024 tokens con RoPE (theta=10000.0). Se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamaño de repositorio de 1,5 GB. Es un modelo base (no instruct), orientado a generación de continuación de texto en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal denso, compatible con Hugging Face) |
| Parametros totales | 746.694.144 (aproximadamente 747M, incluidas embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (RoPE, theta=10000.0) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Japonés (ja); la model card declara también inglés (en) en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, PyTorch) |

Datos adicionales de arquitectura: dimensión oculta 1.536, dimensión FFN 4.608 (SwiGLU), 12 cabezas de atención, 4 cabezas KV (GQA 3:1), 24 capas, normalización RMSNorm (eps=1e-6, Pre-Norm), vocabulario de 28.000 tokens (SentencePiece), embeddings no atados (Tied Embeddings = False).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estándar: transformer causal denso con 24 capas, atención con Grouped-Query Attention en proporción 3:1 (12 cabezas de consulta y 4 de clave/valor), activación SwiGLU en la FFN, RMSNorm pre-norm y RoPE para codificación posicional. La ventana de contexto máxima es de 1.024 tokens. El vocabulario de 28.000 tokens se construyó con SentencePiece, adecuado para japonés.

El preentrenamiento consumió 20.000 millones de tokens en 305.176 pasos, con un tamaño de lote efectivo de 64 (65.536 tokens por paso). El corpus, publicado como `rsu/japanese-pretrain-20b`, combina japonés FineWeb-2 Edu (55 %), Wikipedia en japonés (25 %), código Python permisivo (15 %) y Aozora Bunko (5 %). Se entrenó en una sola NVIDIA RTX 4060 Ti de 8 GB usando `FastSRAdafactor` con residuo maestro FP32 descargado a CPU, una optimización de memoria propia del autor. La pérdida de validación final fue de 2,5531 (mejor valor 2,5514 en el paso 294k, perplejidad aproximada de 12,85). No se documenta RLHF, DPO ni ajuste por instrucciones en esta versión base.

## Capacidades

- Generación de texto en japonés por continuación de prompt (modelo base, no instruct).
- Conocimiento general y generación de texto natural en japonés gracias al corpus FineWeb-2 Edu y Wikipedia.
- Generación de código Python básico, al haber incluido un 15 % de código permisivo en el entrenamiento.
- Capacidad de texto literario en japonés, por la inclusión de Aozora Bunko.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión o audio.
- Capacidad multilingüe limitada: el entrenamiento es fundamentalmente en japonés, aunque los metadatos declaran inglés.

## Casos de uso

- Generación de texto en japonés para completar artículos o párrafos: el modelo está entrenado sobre 20B tokens de japonés limpio y produce continuaciones coherentes con los parámetros de muestreo recomendados (temperature=0.4, top_k=30, top_p=0.85, repetition_penalty=1.1).
- Prototipado de modelos de lenguaje en japonés en hardware de consumo: con 747M parámetros y pesos en bfloat16 (aproximadamente 1,5 GB), cabe en GPUs de 8 GB como la RTX 4060 Ti, lo que permite experimentar con preentrenamiento y fine-tuning en un único equipo.
- Base para fine-tuning específico de dominio en japonés: al ser un modelo base con licencia Apache 2.0, se puede adaptar mediante fine-tuning supervisado a tareas como clasificación, resumen o generación de documentación técnica.
- Generación de código Python en contextos educativos o de prototipado: el 15 % de código permisivo en el corpus permite completar fragmentos sencillos, aunque sin garantías de corrección en producción.
- Investigación sobre técnicas de entrenamiento de bajo consumo de memoria: el modelo y su receta (`FastSRAdafactor` con residuo FP32 en CPU) sirven como referencia reproducible para estudiar preentrenamiento en GPUs de 8 GB.
- Generación de texto literario o creativo en japonés: la inclusión de Aozora Bunko aporta estilo literario, útil para experimentos de escritura asistida o generación de narrativa breve.
- Evaluación comparativa de modelos pequeños en japonés: sirve como línea base de 750M parámetros para medir perplejidad y calidad de generación frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la pérdida de validación del preentrenamiento:

| Metrica | Valor |
|---|---|
| Fixed Val Loss (final) | 2,5531 |
| Best Val Loss | 2,5514 (paso 294k) |
| Perplejidad aproximada | 12,85 |
| Tokens de entrenamiento | 20.000 millones |
| Pasos de entrenamiento | 305.176 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,5 GB de pesos más overhead de activaciones y caché KV (contexto máximo de 1.024 tokens), por lo que cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; el autor entrenó el modelo en una NVIDIA RTX 4060 Ti de 8 GB, que también sirve para inferencia.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti, RTX 4070, RTX 3080, RTX 4090 y similares; también en Apple Silicon vía MPS (el código de ejemplo contempla MPS y CPU).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte oficial); el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con TGI y endpoints de Hugging Face. No se documentan pesos GGUF ni integración con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Dense_750M_ja (rsu) | 747M | 1.024 | ja (en en metadatos) | Apache 2.0 | Entrenado desde cero en 20B tokens de japonés en una RTX 4060 Ti |
| Modelos Llama de 1B (referencia) | ~1B | 2.048 o superior | multilingüe | licencia Llama | Arquitectura similar, pero entrenamiento multilingüe y mayor contexto |
| Modelos japoneses pequeños de terceros | no disponible | no disponible | ja | variable | No se dispone de datos verificados en la información proporcionada |

No se dispone de comparativas publicadas con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base (no instruct): no está diseñado para responder preguntas ni mantener diálogos; para tareas de instrucción el autor recomienda `Dense_750M_ja_instruct`.
- Ventana de contexto muy limitada (1.024 tokens), lo que restringe tareas que requieran contexto largo.
- Entrenamiento principalmente en japonés; el rendimiento en otros idiomas, incluido el inglés declarado en metadatos, no está documentado.
- Riesgo de alucinación inherente a un modelo de 747M parámetros entrenado sobre 20B tokens; no se han publicado evaluaciones de fidelidad factual.
- Sesgos potenciales derivados del corpus (FineWeb-2 Edu, Wikipedia, Aozora Bunko y código Python), no evaluados en la model card.
- No se documentan cuantizaciones oficiales ni pesos GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversión propia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no incluye garantías ni evaluación de seguridad para producción.
- El modelo se creó en diciembre de 2026 según los metadatos del Hub; no hay historial de mantenimiento ni actualizaciones documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rsu/Dense_750M_ja
- Dataset de preentrenamiento: https://huggingface.co/datasets/rsu/japanese-pretrain-20b
- Modelo instruct relacionado: https://huggingface.co/rsu/Dense_750M_ja_instruct
- Dataset FineWeb-2 Edu japonés: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset de código: https://huggingface.co/datasets/codeparrot/codeparrot-clean
