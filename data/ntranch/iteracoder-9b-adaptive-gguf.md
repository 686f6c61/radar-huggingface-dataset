# NTRanch/IteraCoder-9B-Adaptive-GGUF

## Resumen

IteraCoder-9B-Adaptive es un modelo de lenguaje de 9.197.093.888 parámetros (aproximadamente 9B) desarrollado por IteraCompute como un fine-tune de Qwen/Qwen3.5-9B, orientado a tareas de generación de código. El repositorio aquí descrito, NTRanch/IteraCoder-9B-Adaptive-GGUF, no es un modelo original de NTRanch, sino un espejo (mirror) de un único fichero cuantizado en formato GGUF publicado originalmente por prithivMLmods en el repositorio prithivMLmods/IteraCoder-9B-Adaptive-GGUF.

El fichero espejado es IteraCoder-9B-Adaptive.Q4_K_M.gguf, de 5.831.993.120 bytes, con hash sha256 595b6bb11affd5d0a441aaa0b51b8fbbf5a99e5de4cdc5cd1f7e60422cd36297, copiado sin modificaciones el 2026-12-13. El propósito declarado del repositorio es permitir la re-descarga del fichero sin mantener espacio en disco primario, no distribuir un modelo nuevo.

La relevancia de esta ficha es práctica: permite localizar una cuantización Q4_K_M lista para usar en entornos con recursos limitados, con licencia Apache-2.0 heredada del modelo base, aunque la información técnica publicada en el repositorio es mínima y se limita a los metadatos del Hub y a la procedencia del fichero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-9B, fine-tune de IteraCompute) |
| Parámetros totales | 9.197.093.888 (≈9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único fichero en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero IteraCoder-9B-Adaptive.Q4_K_M.gguf, 5.831.993.120 bytes) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la información disponible. El modelo base declarado es IteraCompute/IteraCoder-9B-Adaptive, descrito como un fine-tune de Qwen/Qwen3.5-9B. Por tanto, la arquitectura subyacente corresponde a la familia Qwen3.5, pero el repositorio no especifica capas, atención, tipo de transformer ni innovaciones concretas.

Tampoco se documentan datos de entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO o fases de ajuste. El repositorio es únicamente un espejo de una cuantización; el cuantizador de registro es prithivMLmods y el autor del fine-tune es IteraCompute. El fichero pasó un escaneo de admisión denominado gguf-radar con resultado CLEAN el 2026-12-13, y la copia local era byte-idéntica al fichero upstream.

## Capacidades

- Generación de texto y código: el nombre del modelo y su base (fine-tune de Qwen3.5-9B) apuntan a un uso orientado a programación, aunque no se detallan capacidades concretas en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el Hub no lista idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Conversacional: la etiqueta conversational aparece en los metadatos del Hub.

## Casos de uso

- Asistencia de código en local: el fichero Q4_K_M de 5,8 GB puede cargarse en estaciones de trabajo con GPU de consumo para autocompletado y generación de funciones, aprovechando el formato GGUF y su tamaño reducido frente a los pesos completos.
- Despliegue en entornos sin conexión: al ser un espejo con hash verificado, permite descargar una copia reproducible y usarla en sistemas aislados con llama.cpp u Ollama.
- Evaluación de cuantizaciones: útil para comparar la calidad de Q4_K_M frente a otras cuantizaciones del mismo modelo base en tareas de código.
- Prototipado de pipelines de CI/CD: integrable mediante llama.cpp para tareas de revisión o generación de parches en entornos con recursos limitados.
- Reproducibilidad de artefactos: el hash sha256 publicado permite verificar la integridad del fichero en despliegues de producción.
- Investigación sobre fine-tunes de Qwen3.5: sirve como punto de partida para estudiar el efecto del ajuste de IteraCompute sobre el modelo base en tareas de programación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB para el fichero Q4_K_M de 5,8 GB, más overhead de contexto y caché KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- ¿Cabe en GPU de consumo? Sí, en GPUs con al menos 8 GB de VRAM, dependiendo de la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; los metadatos indican endpoints_compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive (Q4_K_M) | ≈9B | no disponible | Apache-2.0 | GGUF | Espejo en NTRanch |
| Qwen/Qwen3.5-9B (base) | ≈9B | no disponible | no disponible en esta ficha | safetensors/GGUF | Hugging Face |
| Otras cuantizaciones de IteraCoder-9B-Adaptive | ≈9B | no disponible | Apache-2.0 | GGUF | prithivMLmods/IteraCoder-9B-Adaptive-GGUF |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Este repositorio no es un modelo original: es un espejo de un único fichero GGUF; no incluye pesos completos ni otros formatos.
- La información técnica publicada es mínima: no hay datos de contexto, idiomas, benchmarks ni detalles de entrenamiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos: no documentados en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B y del fine-tune original.
- El fichero fue verificado con hash sha256 y escaneo CLEAN, pero la responsabilidad de validación en producción recae en el usuario.
- No se garantiza soporte ni actualizaciones por parte de NTRanch.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/IteraCoder-9B-Adaptive-GGUF
- Repositorio upstream de la cuantización: https://huggingface.co/prithivMLmods/IteraCoder-9B-Adaptive-GGUF
- Modelo base del fine-tune: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
