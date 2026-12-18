# Qtensor/gemma-4-e2b-it-qtensor

## Resumen

`Qtensor/gemma-4-e2b-it-qtensor` es una versión cuantizada en FP8 del modelo `google/gemma-4-E2B-it`, publicada por el usuario Qtensor en Hugging Face. Se trata de una conversión de pesos a formato FP8 con kernels Triton para inferencia acelerada, orientada a despliegues en hardware de borde (edge AI) y entornos con memoria limitada. El repositorio emplea un código de modelado personalizado (`qtensor_gemma4`) que requiere `trust_remote_code=True` en `transformers`.

El modelo base pertenece a la familia Gemma 4 de Google, en su variante E2B (orientada a eficiencia, del orden de 2.000 millones de parámetros efectivos), ajustada para instrucciones (sufijo `-it`). La cuantización a FP8 reduce el tamaño de los pesos respecto al modelo original, manteniendo la estructura de la arquitectura transformer del modelo base.

La relevancia de esta ficha radica en que se trata de una publicación de terceros con acceso restringido (gated), licencia dual propia (`qtensor-dual-license`) y escasa documentación pública. Los datos disponibles en el Hub son limitados, por lo que muchos campos se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); código de modelado personalizado `qtensor_gemma4` |
| Parámetros totales | 3.498.106.147 (metadatos del Hub; el modelo base se denomina E2B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (cuantización de pesos) con kernels Triton |
| Idiomas soportados | inglés (`en` en tags); resto no disponible |
| Licencia | `qtensor-dual-license` (etiquetada como `license:other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 de Google ajustado para instrucciones. La versión publicada por Qtensor aplica cuantización FP8 a los pesos y utiliza kernels Triton para ejecutar las operaciones en precisión reducida, lo que reduce la huella de memoria y puede mejorar el rendimiento en GPUs compatibles con FP8.

No se dispone de información pública sobre el proceso de cuantización (calibración, capas cuantizadas, precisión de activaciones), los datos de entrenamiento del modelo base, ni sobre técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia cuantización FP8 y el uso de Triton.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, sufijo `-it` de ajuste a instrucciones).
- Razonamiento y tareas de lenguaje general, heredadas del modelo base Gemma 4 E2B-it.
- Capacidad de ejecución con kernels Triton y pesos FP8 para inferencia eficiente.
- Soporte de `custom_code`: requiere cargar el código de modelado incluido en el repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara inglés en los tags; resto no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Inferencia en dispositivos de borde: la cuantización FP8 reduce el tamaño de los pesos frente al modelo original, lo que permite desplegar el modelo en equipos con memoria limitada (edge AI, según los tags del repositorio).
- Asistentes conversacionales ligeros: al estar ajustado a instrucciones (`-it`), puede emplearse en chatbots de bajo consumo de recursos para tareas de diálogo general en inglés.
- Prototipado en GPUs con soporte FP8: los kernels Triton permiten aprovechar la aceleración de hardware en GPUs compatibles, útil para entornos de desarrollo e investigación.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia para estudiar el impacto de la cuantización FP8 sobre un modelo Gemma 4 E2B-it en tareas de generación de texto.
- Generación de texto en pipelines de `transformers`: integrable mediante `trust_remote_code=True` en aplicaciones existentes basadas en la librería `transformers`.
- Despliegue en entornos con restricciones de licencia dual: la licencia `qtensor-dual-license` debe revisarse antes de su uso comercial, por lo que es adecuado para proyectos que puedan cumplir sus términos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 10,4 GB; con pesos FP8 y ~3.500 millones de parámetros, la huella de pesos ronda los 3,5 GB en FP8, más overhead de activaciones y KV cache (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Los kernels Triton y FP8 sugieren GPUs con soporte FP8 (por ejemplo, serie H100 o Ada Lovelace), aunque no se documenta compatibilidad concreta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qtensor/gemma-4-e2b-it-qtensor | 3.498.106.147 (metadatos) | no disponible | qtensor-dual-license | Gated en Hugging Face |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | licencia de Gemma (no disponible en detalle) | Modelo base referenciado |
| Otras cuantizaciones de Gemma 4 E2B-it | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Licencia `qtensor-dual-license` (etiquetada como `license:other`): deben revisarse los términos antes de cualquier uso comercial; no se detallan en la información disponible.
- Requiere `trust_remote_code=True` y el código personalizado `qtensor_gemma4`, lo que implica ejecutar código de terceros.
- La cuantización FP8 puede degradar la calidad respecto al modelo base original; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas: solo se declara inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: no disponible (no hay evaluaciones publicadas).
- Sesgos conocidos: no disponible.
- Longitud de contexto no documentada, lo que limita la planificación de aplicaciones con ventanas largas.
- Repositorio con muy baja adopción (58 descargas, 0 likes) y sin documentación técnica detallada.

## Enlaces

- Hugging Face: https://huggingface.co/Qtensor/gemma-4-e2b-it-qtensor
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
