# vaishnav-kakade01/SLOS-Veda-14B

## Resumen

SLOS-Veda-14B es un modelo de lenguaje de 14.770.033.664 parámetros desarrollado por el usuario vaishnav-kakade01, obtenido mediante ajuste fino (finetune) sobre Qwen/Qwen2.5-14B-Instruct. Está orientado a tareas educativas y de tutoría, con especial énfasis en los exámenes indios JEE y NEET, y declara soporte para inglés y hindi. Su arquitectura es la de Qwen2 (transformer decoder-only denso) y se distribuye en formato safetensors bajo una licencia propia denominada slos-veda-eval-license, con acceso restringido (gated) en Hugging Face.

El modelo resulta relevante ahora porque combina una base consolidada de 14B con un ajuste específico para razonamiento matemático y seguimiento de instrucciones en el ámbito educativo, y publica resultados propios en GSM8K, MATH-500 e IFEval junto con un paquete de evaluación en el repositorio. No obstante, se trata de un modelo con muy poca tracción (57 descargas y 0 likes en el momento de la consulta), resultados no verificados por terceros y una licencia personalizada que conviene revisar antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only denso) |
| Parámetros totales | 14.770.033.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | inglés (en) y hindi (hi) |
| Licencia | slos-veda-eval-license (licencia "other" personalizada) |
| Formato de pesos | safetensors (tamaño del repo: 59,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-14B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 con 14.770.033.664 parámetros. No se ha publicado en la información disponible el detalle del proceso de ajuste fino aplicado: no se indica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal u otras) más allá de las propias de la arquitectura base Qwen2.

El repositorio incluye un directorio eval_results con el "SLOS proof pack", que respalda los resultados de benchmarks declarados por el autor. La licencia propia slos-veda-eval-license sugiere un marco de evaluación y uso específico que no se detalla en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de tutoría educativa.
- Razonamiento matemático orientado a exámenes (JEE, NEET) y problemas tipo GSM8K y MATH-500.
- Seguimiento de instrucciones (evaluado con IFEval).
- Soporte de tool calling / function calling, según las etiquetas del repositorio.
- Capacidades multilingües limitadas a inglés y hindi.
- Uso en contextos de educación y preparación de exámenes indios.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Tutoría matemática para aspirantes a JEE/NEET: el modelo puede resolver paso a paso problemas de cálculo y física-química, apoyándose en los resultados declarados en GSM8K (94,01 pass@1) y MATH-500 (80,4 pass@1) para justificar su uso en ese dominio.
- Generación de explicaciones en hindi e inglés: útil para plataformas educativas indias que atienden a estudiantes en ambos idiomas, aprovechando el soporte bilingüe declarado.
- Asistentes conversacionales con tool calling: integrable en chatbots que consulten calculadoras, bases de datos de exámenes o APIs de contenidos mediante function calling.
- Evaluación y comparación de modelos educativos: el "SLOS proof pack" y el directorio eval_results facilitan reproducir y auditar los resultados declarados.
- Generación de baterías de ejercicios: el modelo puede producir problemas y soluciones en formato estructurado para plataformas de práctica.
- Prototipado de sistemas de razonamiento multi-paso en entornos de investigación: el tamaño de 14B ofrece un equilibrio entre calidad y coste de inferencia para experimentos controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros, según el campo verified: false del model-index):

| Benchmark | Métrica | Valor |
|---|---|---|
| GSM8K (test, main) | pass@1 | 94,01 |
| MATH-500 (test) | pass@1 | 80,4 |
| IFEval (train) | prompt_level_strict_acc | 69,13 |
| IFEval (train) | inst_level_strict_acc | 76,86 |

Fuente: SLOS proof pack (directorio eval_results del repositorio). No se han publicado en la información disponible resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 30 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 40-48 GB de VRAM.
- En cuantización de 8 bits: aproximadamente 15-16 GB de VRAM; en 4 bits: en torno a 8-9 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas en la información proporcionada).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16; RTX 4090 (24 GB) viable con cuantización de 4 u 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización; no en BF16 completo.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles; vLLM, llama.cpp u Ollama no se mencionan explícitamente en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SLOS-Veda-14B | 14,77B | no disponible | slos-veda-eval-license (personalizada) | Gated en Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (base) | 14,77B | 32.768 tokens (según documentación pública de Qwen2.5) | Apache 2.0 (según documentación pública de Qwen2.5) | Pública |
| Qwen2.5-Math-7B/72B | 7B/72B | 4.096-32.768 tokens (según documentación pública) | Apache 2.0 (según documentación pública) | Pública |

La comparativa se limita a la familia base porque no se dispone en la información proporcionada de resultados de modelos alternativos evaluados con el mismo protocolo. El modelo base Qwen2.5-14B-Instruct es la referencia natural: SLOS-Veda-14B añade un ajuste educativo y bilingüe inglés-hindi, pero impone una licencia personalizada y acceso restringido que el modelo base no tiene.

## Limitaciones y advertencias

- Resultados de benchmarks no verificados por terceros (verified: false) y procedentes del propio autor; deben tratarse con cautela.
- Licencia personalizada (slos-veda-eval-license) de tipo "other": las condiciones de uso comercial no están detalladas en la información proporcionada y deben revisarse antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la integración automatizada en pipelines.
- Idiomas limitados a inglés y hindi; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada en la información proporcionada.
- Riesgo de alucinación inherente a los modelos de 14B en tareas de razonamiento matemático y educativo; conviene validar las respuestas en contextos de alto riesgo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Tracción muy baja (57 descargas, 0 likes): escasa validación comunitaria y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/vaishnav-kakade01/SLOS-Veda-14B
- Paquete de evaluación (eval_results): https://huggingface.co/vaishnav-kakade01/SLOS-Veda-14B/tree/main/eval_results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
