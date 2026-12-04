# rasikarsw/Sinhala-NanoLlama-250M-Base

## Resumen

Sinhala-NanoLlama-250M-Base es un modelo de lenguaje fundacional para cingalés (sinhala, `si`) desarrollado por el usuario rasikarsw, entrenado completamente desde cero en PyTorch. Emplea una arquitectura decoder-only estilo Llama-3 con 24 capas, 14 cabezas de atención de consulta y 7 de clave/valor (GQA 2:1), dimensión oculta de 896 y FFN SwiGLU de 2432, sumando 243,4 millones de parámetros. Incorpora un tokenizador SentencePiece BPE nativo de 32.000 tokens diseñado específicamente para cingalés, con una eficiencia de aproximadamente 1,15 tokens por palabra.

El modelo se distribuye como checkpoint base preentrenado, pensado para ajuste fino (SFT completo o LoRA) y no para uso conversacional directo. Su ventana de contexto es de 2.048 tokens y fue entrenado sobre un corpus de FineWeb-2 (`sin_Sinh`) y Wikipedia en cingalés con sobremuestreo 4x, totalizando 438,5 millones de tokens únicos de entrenamiento y 1,57 mil millones de tokens procesados en 6.000 pasos sobre una única GPU NVIDIA L4 en bf16.

Su relevancia radica en ser uno de los pocos modelos fundacionales de cingalés entrenados íntegramente desde cero con ingeniería de datos lingüísticamente consciente (reparación de ZWJ, filtrado de pureza por línea), publicado bajo licencia Apache 2.0 y con un tamaño que permite ajuste fino en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama-3 (RMSNorm, SwiGLU, RoPE intercalado, GQA, embeddings con pesos atados, sin sesgos lineales) |
| Parametros totales | 243,4 M (243.410.000 aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 en GGUF (488 MB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Cingalés (`si`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); GGUF F16 disponible en repositorio separado |

Detalles adicionales: 24 capas, 14 cabezas Q / 7 cabezas KV, dimensión oculta 896, FFN SwiGLU 2432, RoPE theta 500.000, tokenizador SentencePiece BPE de 32.000 tokens con `byte_fallback=True`, `normalization_rule_name="identity"`, ZWJ preservado y tokens ChatML (`<|im_start|>` y `<|im_end|>`) integrados.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama-3 con normalización RMSNorm, activación SwiGLU, embeddings con pesos atados y atención con grupos de consulta (GQA) en proporción 2:1. El RoPE emplea pares intercalados con theta 500.000, compatible de forma nativa con `LLAMA_ROPE_TYPE_NORM` de llama.cpp. La implementación es autocontenida en `model.py` y el checkpoint incluye el state dict junto con la configuración.

El preentrenamiento se realizó desde cero sobre 438,5 millones de tokens únicos (2,23 millones de validación), procesando 1,57 mil millones de tokens en 6.000 pasos de 262.144 tokens por paso, en bf16 con `torch.compile` sobre una NVIDIA L4. El corpus combina FineWeb-2 (`sin_Sinh`) y Wikipedia en cingalés con sobremuestreo 4x. Antes del entrenamiento se aplicó un pipeline de limpieza (`textutil.py`) con filtrado estricto de pureza de cingalés por línea (eliminación de HTML, spam SEO, líneas con exceso de inglés y plantillas de WordPress/WooCommerce) y reparación lingüística de ZWJ (U+200D) para reconstruir conjuntos cingaleses rotos, protegiendo palabras que no deben recibirlo. La mejor pérdida de validación fue 3,496 (perplejidad 33,0). No se menciona RLHF ni DPO; es un checkpoint exclusivamente preentrenado.

## Capacidades

- Generación y continuación de texto en cingalés (modelo base, no instruido).
- Modelado de lenguaje y representaciones para ajuste fino posterior.
- Tokenización nativa eficiente de cingalés (aprox. 1,15 tokens por palabra).
- Soporte de plantilla ChatML en el tokenizador, lista para SFT conversacional.
- Base para ajuste fino en tareas de Q&A, resumen y dominios específicos.
- Capacidades multilingües: limitadas al cingalés; no se declara soporte de otros idiomas.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Ajuste fino para asistentes conversacionales en cingalés: partiendo del checkpoint base, un SFT completo con 10.000 a 50.000 pares limpios en formato ChatML y enmascaramiento de pérdida solo en el asistente produce un modelo de chat ligero desplegable en local.
- Adaptación de dominio mediante LoRA: con `r=16` o `r=32` y 500 a 5.000 pares se especializa en sectores concretos (legal, salud, educación) preservando la fluidez preentrenada.
- Generación de texto y autocompletado en cingalés: el modelo continúa texto de forma coherente dentro de su ventana de 2.048 tokens, útil para borradores y plantillas.
- Investigación en PLN de bajos recursos: sirve como línea base reproducible para estudiar tokenización, limpieza de corpus y técnicas de entrenamiento en cingalés.
- Despliegue en el borde: con 243,4 M de parámetros y una versión GGUF F16 de 488 MB, cabe en dispositivos con recursos limitados mediante llama.cpp o LM Studio.
- Educación y experimentación: su tamaño permite entrenar y ajustar en una única GPU de consumo de 8 GB o más, facilitando la docencia y la experimentación.
- Preprocesamiento lingüístico: el pipeline de reparación de ZWJ y filtrado de pureza puede reutilizarse en la construcción de otros corpus cingaleses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de validación de 3,496 (perplejidad 33,0) sobre 2,23 millones de tokens de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint PyTorch en bf16 ocupa aproximadamente 0,5 GB de pesos; con activaciones y overhead, menos de 2 GB en FP16.
- Ajuste fino: el autor indica que es posible en una GPU de consumo con 8 GB o más de VRAM.
- GPU recomendadas: NVIDIA L4 (usada en el preentrenamiento), así como RTX 3060/4060/4090 para ajuste fino e inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más para ajuste fino; para inferencia basta con menos.
- Opciones de despliegue: PyTorch nativo, llama.cpp y LM Studio mediante el GGUF F16 publicado; vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sinhala-NanoLlama-250M-Base | 243,4 M | 2.048 | Cingalés | Apache 2.0 | PyTorch, GGUF |
| Modelos fundacionales de cingalés de mayor escala | no disponible | no disponible | no disponible | no disponible | no disponible |
| Llama-3.2 1B | 1.240 M aprox. | 128.000 | Multilingüe | Llama 3.2 Community License | PyTorch, GGUF |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría (fundacionales de cingalés de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está instruido y continúa texto en lugar de responder preguntas; para chat hay que usar la variante Instruct.
- Escala reducida: con 243,4 M de parámetros no es una referencia factual autoritativa y puede alucinar hechos.
- Contexto corto: 2.048 tokens limitan tareas que requieran documentos largos.
- Alcance lingüístico: entrenado principalmente en cingalés; el rendimiento en otros idiomas no está garantizado.
- Sesgos: puede reflejar sesgos presentes en FineWeb-2 y Wikipedia; no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre exactitud ni idoneidad.
- Dataset y cómputo modestos (438,5 M tokens únicos, 1,57 B tokens procesados): la cobertura factual y estilística es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Base
- GGUF base: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Base-GGUF
- Instruct PyTorch: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Instruct
- Instruct GGUF: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Instruct-GGUF
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
