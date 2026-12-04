# yeopeter1031/qwen3.5-0.8b-wikiir-sft-multisource-v2

## Resumen

qwen3.5-0.8b-wikiir-sft-multisource-v2 es un ajuste fino completo (full fine-tuning, sin LoRA) del modelo base Qwen/Qwen3.5-0.8B-Base, publicado por el usuario yeopeter1031. El modelo está especializado en una única tarea: recibir un documento en coreano y generar una salida estructurada en YAML para notas de tipo wiki (Wiki IR), con campos de título, resumen, secciones, hechos y conceptos. Se trata del modelo candidato final del proyecto de capstone de IA empresarial (LLM Wiki) de la Universidad de Hansung.

El modelo tiene 752.393.024 parámetros reales según los pesos en safetensors y un repositorio de 1,5 GB. La arquitectura es la del transformer qwen3_5_text del modelo base, con licencia Apache-2.0 heredada. El entrenamiento se hizo sobre 9.580 documentos coreanos de múltiples fuentes, con salidas generadas por un profesor (Qwen3.5-27B en modo 1-shot) y filtradas por un validador.

Su relevancia radica en que demuestra que un modelo de menos de 1.000 millones de parámetros puede alcanzar una tasa de parseo del 96,6% y un cumplimiento de reglas de formato y evidencia del 91,9% en una tarea de extracción de información estructurada, partiendo de un base con solo 47,4% y 24,8% respectivamente. No es un modelo de propósito general ni de conversación: está diseñado exclusivamente para el pipeline de notas wiki en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer qwen3_5_text (Qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con máximo 4.608 tokens) |
| Tipos de cuantizacion | no disponible en la model card; el autor reporta uso con Q8_0 en llama.cpp |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base, un transformer denso de la familia Qwen3.5. El ajuste fino fue completo (todos los pesos, sin LoRA) con pérdida de entropía cruzada sobre etiquetas duras (hard label), es decir, SFT estándar sin RLHF ni DPO. Los hiperparámetros fueron 2 épocas, tasa de aprendizaje 1e-5, batch efectivo de 16, optimizador AdamW, longitud máxima de 4.608 tokens y 1.198 pasos, con un tiempo de entrenamiento aproximado de 45 minutos.

Los datos de entrenamiento consisten en 9.580 documentos coreanos de múltiples fuentes (train) y 532 (val), cuyas salidas objetivo fueron generadas por un modelo profesor (Qwen3.5-27B en modo 1-shot) y filtradas mediante un validador. El dataset original no se publica por las condiciones de uso de AI Hub. La innovación técnica principal no está en la arquitectura, sino en el pipeline de destilación con verificación: solo se conservan las salidas del profesor que pasan las reglas de formato y evidencia, lo que explica la mejora drástica en parseo y cumplimiento de reglas frente al base.

## Capacidades

- Generación de salida estructurada en YAML para notas wiki (Wiki IR): título, resumen, secciones, hechos y conceptos.
- Extracción de información a partir de un documento coreano de entrada.
- Resumen extractivo y organizado por secciones.
- Cumplimiento de reglas de formato y de evidencia (los hechos deben aparecer en el texto original).
- Generación de texto en coreano.
- Modo conversacional declarado en los tags, pero el autor indica explícitamente que no es un modelo de conversación general.
- No se reporta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- El autor indica que se debe usar el chat template con el bloque think vacío (etiquetas think desactivadas), igual que en entrenamiento y evaluación.

## Casos de uso

- Construcción automatizada de notas wiki a partir de documentación coreana: el modelo transforma un documento en una entrada YAML estructurada con secciones y hechos, lista para ingestión en un sistema de gestión de conocimiento.
- Extracción de hechos verificables con trazabilidad: la métrica de evidencia (90,6% de hechos presentes en el original) lo hace adecuado para pipelines donde cada hecho debe poder rastrearse al texto fuente.
- Resumen por secciones de informes y artículos coreanos: genera resúmenes organizados jerárquicamente en lugar de texto plano.
- Preprocesado para RAG sobre corpus coreano: convierte documentos largos en unidades estructuradas (hechos, conceptos) que mejoran la recuperación y la citación.
- Catalogación y enriquecimiento de archivos documentales: genera metadatos estructurados (título, conceptos, secciones) para bases documentales en coreano.
- Despliegue en edge o en hardware de consumo: con 752 millones de parámetros y Q8_0 en llama.cpp, el autor reporta unos 280 tok/s en una RTX 5060, lo que permite procesar lotes de documentos en local sin GPU de datacenter.
- Filtrado y validación de contenido en pipelines de datos: la alta tasa de cumplimiento de reglas (91,9%) permite usarlo como primer paso de normalización antes de una revisión humana.

## Benchmarks y rendimiento

Evaluación sobre 532 casos de test separados de train y val, decodificación greedy, mismo prompt para base y modelo ajustado. La referencia de "fact F1" son las notas del profesor, por lo que la métrica es circular.

| Metrica | Base 0.8B | Este modelo |
|---|---|---|
| Tasa de parseo correcto | 47,4% | 96,6% |
| Fact F1 (frente a notas del profesor) | 16,5% | 69,5% |
| Evidencia (hechos presentes en el original, sobre parseos correctos) | 56,3% | 90,6% |
| Tasa de paso de validacion (formato + reglas de evidencia) | 24,8% | 91,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 752 millones de parámetros, en FP16 ocuparía aproximadamente 1,5 GB de pesos, y en Q8_0 alrededor de 0,8 GB, a lo que hay que sumar la caché KV según la longitud de contexto.
- GPU recomendadas: el autor reporta funcionamiento en una RTX 5060 con Q8_0 en llama.cpp a unos 280 tok/s. Por tamaño, cabe en cualquier GPU consumer con al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 5060 y superiores; también en GPUs integradas o CPU con llama.cpp en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (verificado por el autor con Q8_0), y por formato safetensors es compatible con frameworks que soporten la arquitectura qwen3_5_text (vLLM, TGI, Transformers), aunque no se confirma en la información disponible.
- Latencia y throughput: aproximadamente 280 tok/s en RTX 5060 con Q8_0 según el autor. No hay datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-wikiir-sft-multisource-v2 | 752 M | no disponible (entrenado a 4.608 tokens) | Extracción estructurada wiki en coreano | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8 B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| qwen3.5-0.8b-wikiir-sft-v1 | 0,8 B | no disponible | Versión previa de la misma tarea | Apache-2.0 | Hugging Face |

La comparación con modelos de la misma categoría (extracción de información estructurada en coreano de menos de 1.000 millones de parámetros) no está disponible en la información proporcionada. Frente al base, la mejora en parseo (47,4% a 96,6%) y en cumplimiento de reglas (24,8% a 91,9%) es el dato comparativo más relevante.

## Limitaciones y advertencias

- Las métricas miden cumplimiento de formato y reglas de evidencia, no calidad de resumen ni exactitud factual; el fact F1 es circular porque toma las salidas del profesor como referencia.
- Alrededor de la mitad de las frases de hechos copian literalmente frases del original (54,2% en test, frente a 51,2% del profesor), lo que limita la abstracción.
- El ámbito de entrenamiento es exclusivamente coreano; con documentos en inglés el modelo copia frases en inglés y falla la validación, según el autor.
- Persiste un 3,4% de salidas que no se pueden parsear.
- Al ser un modelo de 0,8 B, puede mezclar contenido no presente en la entrada; en la versión v1 se observó fuga de tokens multilingües (por ejemplo, cadenas en chino) en entradas fuera de dominio.
- No es un modelo de conversación general; su uso previsto es la extracción estructurada.
- El dataset de entrenamiento no se publica por las condiciones de AI Hub, lo que limita la reproducibilidad.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y no cubre los datos originales, que no se distribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeopeter1031/qwen3.5-0.8b-wikiir-sft-multisource-v2
- Versión previa v1: https://huggingface.co/yeopeter1031/qwen3.5-0.8b-wikiir-sft-v1
- Discusiones de la v1: https://huggingface.co/yeopeter1031/qwen3.5-0.8b-wikiir-sft-v1/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Qwen3.5 0.8B en Ollama: https://ollama.com/library/qwen3.5:0.8b
- Qwen3.5-0.8B en Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen3_5_0_8b
- Ficha de Qwen 3.5 0.8B en Inferbase: https://inferbase.ai/models/qwen3-5-0-8b
