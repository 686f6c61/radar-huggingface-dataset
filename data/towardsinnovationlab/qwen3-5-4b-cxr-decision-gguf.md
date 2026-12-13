# towardsinnovationlab/Qwen3.5-4B-cxr-decision-gguf

## Resumen

Qwen3.5-4B-cxr-decision es un modelo de decisión derivado de `unsloth/Qwen3.5-4B`, desarrollado por towardsinnovationlab. No es un modelo generativo de propósito general, sino un clasificador calibrado que recibe una radiografía de tórax pediátrica y devuelve probabilidades para tres clases: normal, neumonía bacteriana y neumonía viral. Se ha entrenado con Unsloth `FastDecisionModel` sobre una base Qwen3.5-4B cuantizada en 4 bits, añadiendo adaptadores LoRA de rango 16 y una cabeza de decisión con temperaturas calibradas.

El modelo parte de una arquitectura transformer multimodal (Qwen3.5-4B, con capacidades de visión) y reutiliza su torre visual para procesar imágenes de 512 píxeles. El repositorio publicado es una conversión a GGUF Q8_0 que incluye el proyector multimodal (`mmproj`) y las temperaturas de calibración, pensada para builds de llama.cpp con soporte de decision model (b11443 o superior).

Su relevancia es acotada y experimental: demuestra un flujo de trabajo de fine-tuning con Unsloth sobre un modelo base reciente para tareas de clasificación médica, pero el propio autor lo restringe a investigación y educación. No es un dispositivo médico y no debe usarse para diagnóstico ni decisiones de tratamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con cabeza de decisión y adaptadores LoRA |
| Parámetros totales | 4.237.797.892 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q8_0 (publicado); base entrenada en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj`); adaptadores LoRA en el repo hermano |

## Arquitectura y entrenamiento

El modelo se construye sobre `unsloth/Qwen3.5-4B`, un transformer multimodal con torre visual. Sobre esa base se aplica un fine-tuning con LoRA de rango 16 manteniendo el modelo base en 4 bits, y se añade una cabeza de decisión con temperaturas calibradas que produce probabilidades por clase en lugar de texto libre. La inferencia se realiza mediante `FastDecisionModel.predict(..., images=[image])` en el repo de adaptadores, o mediante llama.cpp en la versión GGUF.

Los datos de entrenamiento provienen del dataset de Kaggle `paultimothymooney/chest-xray-pneumonia`, con radiografías pediátricas anteroposteriores de niños de 1 a 5 años. Las etiquetas se derivan de los nombres de fichero, la validación se separa por paciente, la muestra de entrenamiento se balancea a 900 imágenes y las imágenes se redimensionan a 512 píxeles. No se documentan en la información disponible el número de tokens, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de radiografías de tórax pediátricas en tres clases: normal, neumonía bacteriana y neumonía viral.
- Salida de probabilidades calibradas por clase (no generación de texto libre).
- Procesamiento de imágenes mediante la torre visual del modelo base, con entrada redimensionada a 512 píxeles.
- Integración con llama.cpp a través del formato GGUF con `mmproj`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Investigación en clasificación de neumonía pediátrica: el modelo sirve como referencia reproducible para comparar técnicas de fine-tuning con Unsloth sobre modelos multimodales en datasets públicos de radiografías.
- Docencia y formación en IA médica: permite ilustrar el flujo completo de un decision model, desde el dataset de Kaggle hasta la calibración de probabilidades y la exportación a GGUF.
- Prototipado de pipelines de triaje experimental: en entornos de laboratorio, se puede encadenar la salida de probabilidades con umbrales configurables para estudiar curvas de sensibilidad y especificidad.
- Evaluación de calibración: las temperaturas calibradas permiten estudiar cómo se comportan las probabilidades del modelo frente a las etiquetas en distintos subconjuntos del dataset.
- Benchmarking de despliegue en llama.cpp: el GGUF Q8_0 con `mmproj` sirve para medir latencia y throughput de modelos multimodales pequeños en hardware de consumo.
- Reproducción de experimentos: el repo hermano de adaptadores LoRA permite reentrenar o ajustar la cabeza de decisión sobre el mismo dataset con fines de validación metodológica.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 624 imágenes de la carpeta de test oficial:

| Métrica | Plain | Adjusted |
|---|---|---|
| Accuracy | 0.803 | 0.803 |
| Balanced accuracy | 0.801 | 0.801 |
| Pneumonia sensitivity | 0.964 | 0.964 |
| Specificity | 0.812 | 0.812 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 4,9 GB, por lo que la inferencia en Q8_0 requiere aproximadamente 5-6 GB de VRAM, incluyendo el proyector multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp con soporte de decision model (build b11443 o superior); el repo de adaptadores usa `FastDecisionModel` de Unsloth.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de clasificación de radiografías ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor indica explícitamente que solo debe usarse para investigación y educación, y que no debe emplearse para diagnóstico ni decisiones de tratamiento.
- Entrenado con un único dataset pediátrico de un solo centro, por lo que puede no generalizar a otras poblaciones, dispositivos o vistas radiológicas.
- Las etiquetas se derivan de nombres de fichero, lo que puede introducir ruido o errores sistemáticos.
- La muestra de entrenamiento es pequeña (900 imágenes balanceadas) y las imágenes se reducen a 512 píxeles, lo que limita la sensibilidad a hallazgos finos.
- Riesgo de sesgo por la composición demográfica del dataset original (niños de 1 a 5 años de un único centro).
- Licencia Apache 2.0 para el modelo, pero el dataset de Kaggle tiene su propia licencia que debe verificarse antes de cualquier reutilización.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- El uso en producción requeriría validación externa, auditoría clínica y cumplimiento normativo, ninguno de los cuales está cubierto por este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/towardsinnovationlab/Qwen3.5-4B-cxr-decision-gguf
- Repo de adaptadores LoRA y cabeza de decisión: https://huggingface.co/towardsinnovationlab/Qwen3.5-4B-cxr-decision
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de entrenamiento: https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia
