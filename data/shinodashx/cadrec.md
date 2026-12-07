# shinodashx/CADRec

## Resumen

CADRec es un modelo multimodal publicado en Hugging Face por el usuario shinodashx bajo licencia Apache 2.0. A partir de las etiquetas del repositorio y del campo `architectures` de los pesos, se trata de un modelo basado en la arquitectura Qwen2-VL, es decir, un transformer multimodal capaz de procesar imagen y texto. El repositorio contiene 2.365.527.486 parámetros en formato safetensors (aproximadamente 2,37 mil millones), lo que lo sitúa en la gama de modelos compactos aptos para inferencia en hardware de consumo moderado.

La model card publicada por el autor no incluye descripción funcional, datos de entrenamiento, idiomas soportados ni resultados de evaluación; únicamente declara la licencia Apache 2.0. Por tanto, la mayor parte de las especificaciones de esta ficha se derivan de la arquitectura base inferida (Qwen2-VL) y de los metadatos del repositorio, no de documentación explícita del autor. Cualquier dato no confirmado se marca como "no disponible".

El nombre "CADRec" sugiere un uso orientado al reconocimiento o procesamiento de dibujos asistidos por ordenador (CAD), aunque esta interpretación no está confirmada por el autor. El modelo resulta relevante por su tamaño contenido dentro de la familia Qwen2-VL y por su licencia permisiva, que facilita su uso comercial y su ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2-VL (visión-lenguaje) |
| Parámetros totales | 2.365.527.486 (≈2,37 mil millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la familia Qwen2-VL base soporta hasta 32k tokens, pero no confirmado para este modelo) |
| Tipos de cuantización | no disponible en el repositorio; al ser safetensors, admite cuantización posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los pesos declaran la arquitectura `qwen2_vl`, lo que implica un diseño compuesto por un codificador visual y un modelo de lenguaje Qwen2, unidos mediante un proyector multimodal. Este esquema permite el procesamiento conjunto de imágenes y texto, con atención causal estándar en el componente lingüístico y mecanismos de atención visual propios de Qwen2-VL. El tamaño de 2,37 mil millones de parámetros corresponde a una variante compacta de la familia.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de las inherentes a la arquitectura Qwen2-VL. El repositorio ocupa 11,3 GB, coherente con pesos en precisión de 16 bits para el número de parámetros indicado.

## Capacidades

- Procesamiento multimodal de imagen y texto, derivado de la arquitectura Qwen2-VL.
- Generación de texto y respuestas condicionadas a entradas visuales.
- Razonamiento sobre contenido gráfico, potencialmente aplicable a diagramas técnicos o planos.
- Capacidades multilingües: no confirmadas explícitamente para este modelo.
- Soporte de tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Reconocimiento de planos y dibujos técnicos: el modelo podría recibir imágenes de planos CAD y generar descripciones textuales de sus componentes, aprovechando su codificador visual.
- Extracción de información de diagramas: útil para convertir esquemas técnicos en texto estructurado en herramientas de documentación.
- Asistencia en tareas de descripción de imágenes técnicas: generación de metadatos o leyendas para catálogos de piezas.
- Prototipado de asistentes visuales: al ser un modelo compacto con licencia Apache 2.0, sirve como base para experimentos de visión-lenguaje sin restricciones comerciales.
- Ajuste fino específico de dominio: su tamaño de 2,37 mil millones permite fine-tuning en una sola GPU de gama alta, orientado a tareas de inspección visual.
- Despliegue en entornos con recursos limitados: su volumen permite cuantización a 8 o 4 bits para inferencia en GPU de consumo, adecuado para demos o servicios de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 6 y 8 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,5-3,5 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,5-2,5 GB.
- GPU recomendadas: A100 o H100 para mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: vLLM (si soporta la variante Qwen2-VL), TGI, llama.cpp/Ollama tras conversión a GGUF, o transformers con la clase correspondiente de Qwen2-VL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CADRec (este modelo) | ≈2,37 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2-VL-2B | ≈2 B | hasta 32k (según versión oficial) | Apache 2.0 | Hugging Face |
| InternVL2-2B | ≈2 B | hasta 8k (según versión) | MIT/Apache según variante | Hugging Face |
| SmolVLM-2B | ≈2 B | no disponible | Apache 2.0 | Hugging Face |

Los datos de contexto de los modelos comparables corresponden a sus versiones oficiales publicadas; para CADRec no se confirma el contexto efectivo. No se dispone de comparación de rendimiento por ausencia de benchmarks publicados para este modelo.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre datos de entrenamiento, sesgos ni evaluación, lo que dificulta valorar su fiabilidad.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de evaluación publicada.
- Idiomas soportados no confirmados; el rendimiento fuera del inglés o chino es incierto.
- Longitud de contexto efectiva no documentada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Al derivar de Qwen2-VL, puede heredar sesgos del corpus original de Qwen, no auditados en esta variante.
- No se recomienda su uso en producción crítica sin una evaluación previa propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinodashx/CADRec
- Repositorio oficial de Qwen2-VL (arquitectura base): https://github.com/QwenLM/Qwen2-VL
- Paper de Qwen2-VL: https://arxiv.org/abs/2409.12191
