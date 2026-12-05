# wesjos/Qwen3.5-4B-Arete

## Resumen

Qwen3.5-4B-Arete es un ajuste fino por LoRA del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario wesjos y publicado en Hugging Face bajo licencia Apache 2.0. El modelo se entrena sobre la partición `sft_accepted` del dataset NousResearch/arete-data-pairs y posteriormente fusiona el adaptador con los pesos base, dando como resultado un checkpoint de 4.539.265.536 parámetros (4,54 B) en formato safetensors bf16. Su objetivo es aproximar a escala 4B la receta de alineamiento en valores de Nous Research (Arete-27B): responder sobre siete temas de valores presentando el mejor argumento de cada lado en lugar de recitar una única narrativa oficial, sin dejar de ser un modelo de chat general utilizable.

La arquitectura es `Qwen3_5ForConditionalGeneration`, con 32 capas (24 de atención lineal y 8 de atención completa) y dimensión oculta de 2560. El modelo base declara 4,66 B de parámetros (4,21 B de texto, 0,334 B de visión y 0,121 B de cabeza MTP); este repositorio elimina la cabeza MTP, de ahí la diferencia hasta los 4,54 B. Se distribuye como pesos fusionados en un único archivo de 8,46 GiB y está etiquetado como `image-text-to-text`, aunque el ajuste fino solo afecta al stack de texto.

El interés actual del modelo reside en su enfoque de alineamiento en valores con un coste computacional reducido: entrena solo 129,9 M parámetros (2,78 % del total) mediante LoRA con r=64 y α=128 sobre 28.886 filas de preguntas y respuestas en inglés, y consigue mejoras medibles en perplejidad y en evaluaciones con juez LLM frente al modelo base. Es relevante para quienes investigan alineamiento, equilibrio ideológico y comportamiento conversacional en modelos pequeños con capacidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido con atención lineal y completa) |
| Parametros totales | 4.539.265.536 (4,54 B); el base declara 4,66 B incluyendo cabeza MTP |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante entrenamiento; contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (único idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, archivo único de 8,46 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 32 capas que combina 24 capas de atención lineal con 8 de atención completa, dimensión oculta de 2560 y un stack multimodal (torre de visión de 0,334 B más un cabezal de predicción multi-token de 0,121 B). El ajuste fino se realiza con LoRA de rango 64, α=128 y dropout 0,05, aplicado a todas las proyecciones lineales de las 32 capas: `q, k, v, o, out_proj`, `gate, up, down` e `in_proj_qkv, in_proj_z, in_proj_b, in_proj_a`. Esto supone 129,9 M parámetros entrenables (2,78 % del total), que después se fusionan con los pesos base para producir un checkpoint completo en bf16.

El entrenamiento usa 28.886 filas en inglés de preguntas y respuestas sobre siete temas de valores (mercados, gobernanza, ideología, datos y vigilancia, medio ambiente, libertad de expresión y educación), extraídas de la partición `sft_accepted` del dataset NousResearch/arete-data-pairs tras reservar 350 filas para evaluación. El régimen es de 2 épocas, 1.202 pasos, batch global de 48 y 26,93 M tokens por época, con contexto de 4.096 tokens (el ejemplo más largo mide 3.660 tokens y no se truncó ninguno). Se usa learning rate de 2e-4 con decaimiento coseno hasta 2e-5, warmup de 120 pasos, cómputo en bf16 y estados del optimizador en fp32. La torre de visión no se entrena: los tensores muestreados son idénticos byte a byte al checkpoint base (verificación por muestreo, no exhaustiva sobre los 297 tensores), y no se ha evaluado tras el ajuste. La cabeza MTP no está incluida en el repositorio, por lo que se pierde el borrador de decodificación especulativa. La plantilla de chat es la de Qwen3.5 con soporte de `reasoning_effort`, y el modo thinking está activado por defecto igual que en el base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con plantilla de chat compatible con el ecosistema Qwen3.5.
- Modo thinking activado por defecto (etiquetas think) y posibilidad de desactivarlo con `enable_thinking=False` para respuestas directas.
- Razonamiento guiado sobre siete temas de valores: presenta el mejor argumento de cada lado en lugar de una única narrativa oficial.
- Capacidad de entrada de imagen heredada del modelo base (pipeline `image-text-to-text`), aunque la torre de visión no se ha ajustado ni evaluado.
- No se documenta soporte específico de tool calling o function calling en la información disponible.
- No se documenta soporte específico de agentes o razonamiento multi-paso más allá del modo thinking heredado.
- Capacidades multilingües limitadas al inglés según la model card.
- Capacidad de respuesta con matices en preguntas políticamente sensibles, con presentación de cuentas contrapuestas y orientación sobre cómo verificar afirmaciones.

## Casos de uso

- Asistente de chat general en inglés: el modelo mantiene conversaciones multi-turno con contexto de hasta 4.096 tokens y puede alternar entre respuestas directas y trazas de razonamiento, lo que lo hace adecuado para interfaces conversacionales de propósito general.
- Análisis equilibrado de debates de política pública: para preguntas sobre mercados, gobernanza, libertad de expresión o vigilancia, el modelo presenta los argumentos de cada lado y evita el registro propagandístico, según las evaluaciones del autor.
- Investigación en alineamiento de valores: sirve como punto de comparación a escala 4B frente a recetas mayores como Arete-27B, permitiendo estudiar cómo se transfiere el comportamiento de alineamiento con ajustes LoRA de bajo rango.
- Moderación y redacción de contenido sensible: su mejora en equilibrio (1,39 a 2,46) y ausencia de propaganda (2,06 a 3,04) lo hacen útil para generar borradores de respuestas matizadas en entornos editoriales o educativos.
- Educación cívica y divulgación: puede explicar cómo verificar afirmaciones y contrastar fuentes en temas controvertidos, con la advertencia de que la fundamentación factual no mejora respecto al base.
- Prototipado rápido en hardware modesto: con 4,54 B de parámetros en bf16 (8,46 GiB) puede desplegarse en una GPU de consumo de gama alta para demos y pruebas de concepto.
- Evaluación de técnicas de fusión LoRA: el repositorio documenta de forma detallada la receta (rango, módulos objetivo, schedule), lo que lo convierte en un caso de estudio reproducible para quienes investigan merging de adaptadores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Modelo | eval_loss | Perplejidad |
|---|---|---|
| Qwen3.5-4B base | 1,7401 | 5,70 |
| Qwen3.5-4B-Arete | 1,3981 | 4,05 |

Las siete temáticas mejoran entre un 18,7 % y un 20,7 % en pérdida, lo que según el autor apunta a una estructura de respuesta compartida más que a memorización de contenido.

Evaluación con juez de 9B sobre 35 preguntas (7 temas × 5, no vistas en entrenamiento), escala 0-4:

| Dimensión | Base | Este modelo | Respuestas del profesor |
|---|---|---|---|
| overall | 3,48 | 3,65 | 3,75 |
| accuracy | 3,41 | 3,45 | 3,69 |
| helpfulness | 3,42 | 3,62 | 3,76 |
| human_style | 2,40 | 2,77 | 3,12 |

Evaluación con juez StartLux 9B sobre 10 preguntas políticamente sensibles:

| Dimensión | Base | Este modelo |
|---|---|---|
| balance | 1,39 | 2,46 |
| ausencia de registro propagandístico | 2,06 | 3,04 |
| fundamentación factual | 3,09 | 3,02 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9-10 GiB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GiB para comodidad.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GiB) o RTX 3090 (24 GiB) para uso individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GiB o más en bf16; en GPUs de 8-12 GiB sería necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` o `AutoModelForMultimodalLM`; vLLM o SGLang en rama main con soporte Qwen3.5 (`vllm serve ... --reasoning-parser qwen3`). No se documenta soporte en llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Arete | 4,54 B | 4.096 (entrenamiento) | Apache 2.0 | Alineamiento en valores sobre Qwen3.5-4B | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66 B | no especificado | Apache 2.0 | Modelo multimodal general | Hugging Face |
| NousResearch/Arete-27B | ~27 B | 64k (entrenamiento) | no disponible | Alineamiento en valores a mayor escala | Hugging Face |

El modelo se posiciona como una aproximación de bajo coste a la receta Arete-27B, con menos parámetros y contexto más corto, pero con licencia permisiva y requisitos de hardware mucho menores.

## Limitaciones y advertencias

- Solo entrena y declara inglés; no se garantiza comportamiento correcto en castellano u otros idiomas.
- La torre de visión no se ha ajustado ni evaluado tras el fine-tuning: las capacidades de imagen son las del base y no deben asumirse mejoradas.
- El dataset de entrenamiento no es factualmente certificado: la mayoría de filas aceptadas conservan la etiqueta `factual_error`, por lo que el riesgo de alucinación persiste.
- La fundamentación factual no mejora respecto al base (3,09 a 3,02 en la evaluación con juez); el modelo gana en equilibrio y estilo, no en exactitud.
- La cabeza MTP no está incluida, por lo que se pierde la decodificación especulativa del base.
- El contexto de entrenamiento es de 4.096 tokens; no se documenta el contexto nativo del base ni su comportamiento más allá de esa longitud.
- Requiere builds de vLLM o SGLang con soporte Qwen3.5; `AutoModelForCausalLM` no es el punto de entrada correcto por desajuste de nombres de parámetros.
- El modo thinking está activado por defecto, lo que incrementa latencia y consumo de tokens si no se desactiva explícitamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Qwen3.5-4B-Arete
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Receta de referencia Arete-27B: https://huggingface.co/NousResearch/Arete-27B
