# Xylolabs/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-Uncensored-GGUF es una cuantización en formato GGUF de Qwen/Qwen3.5-2B, publicada por Xylolabs con un proceso de "abliteration" (eliminación de rechazos) para producir una variante sin censura. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con aproximadamente 1.942 millones de parámetros (2B) y una arquitectura transformer densa orientada a generación de texto conversacional.

La publicación se distribuye en cuantizaciones GGUF optimizadas con imatrix y compatibles con llama.cpp y endpoints de inferencia estándar. Su interés radica en ofrecer un modelo de 2B parámetros ligero, con licencia Apache 2.0 y comportamiento sin filtros de seguridad, apto para entornos locales con hardware modesto o para investigación sobre alineación y comportamiento de modelos abliterados.

El repositorio está restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de descargarlo. El repositorio ocupa 9,9 GB, lo que incluye múltiples variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura exacta no disponible en la información proporcionada; familia Qwen3.5) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una derivación del Qwen/Qwen3.5-2B de Alibaba, un transformer denso de ~1,94 mil millones de parámetros. No se dispone en la información proporcionada de detalles sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de atención o ventana de contexto nativa), ni de datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO).

La variante publicada por Xylolabs aplica un proceso de abliteration sobre el modelo base para reducir los rechazos, seguido de cuantización a GGUF optimizada con imatrix (matriz de importancia calculada sobre datos de calibración). Los pesos se publican en múltiples archivos GGUF, lo que permite ejecución local en llama.cpp y en endpoints compatibles.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline: text-generation, tag: conversational).
- Comportamiento sin filtros de rechazo derivado del proceso de abliteration.
- Compatible con llama.cpp y endpoints de inferencia estándar (tag: endpoints_compatible).
- Capacidades de código, razonamiento o matemáticas: no verificables con la información proporcionada; dependen del modelo base Qwen3.5-2B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Inferencia local en hardware de consumo: con ~2B parámetros y cuantizaciones GGUF, el modelo puede ejecutarse en portátiles con GPU dedicada o incluso en CPU mediante llama.cpp u Ollama, lo que permite prototipado sin infraestructura en la nube.
- Investigación sobre alineación y abliteration: sirve para estudiar cómo evoluciona el comportamiento del modelo base tras eliminar los mecanismos de rechazo, comparando salidas frente a Qwen/Qwen3.5-2B en prompts sensibles.
- Generación de texto creativo sin filtros: útil en entornos de escritura y juegos de rol donde el filtrado de seguridad del modelo base resulta restrictivo.
- Asistentes conversacionales embebidos: al ser ligero y conversacional, puede integrarse en aplicaciones de escritorio o móviles con presupuesto de memoria reducido.
- Pipelines de datos sintéticos: la generación sin rechazo es adecuada para producir datasets de instrucciones o conversaciones en procesos de destilación.
- Pruebas de estrés y red-teaming: usado como baseline para evaluar la eficacia de filtros en producción frente a modelos abliterados.
- Despliegue en endpoints compatibles: el tag endpoints_compatible facilita servirlo mediante APIs estándar (formato OpenAI) para integración con clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con ~1,94B parámetros, en cuantización Q4_K_M se estima en torno a 1,5-2 GB de VRAM (estimación orientativa; los niveles exactos de cuantización publicados no están detallados en la información disponible), más el consumo del contexto KV cache.
- GPU recomendadas: NVIDIA RTX 3060/4060 y superiores; cualquier GPU con ≥4 GB de VRAM es suficiente en cuantizaciones bajas.
- Cabe en consumer GPU: sí, en toda la gama RTX 3000/4000 y GPUs de portátil con 4 GB o más; también apta para CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints estándar (tag endpoints_compatible). vLLM y TGI requerirían pesos no GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Uncensored-GGUF | ~1,94B | no disponible | Apache 2.0 | Hugging Face (gated) | Abliterated, GGUF con imatrix |
| Qwen/Qwen3.5-2B (base) | ~1,94B | no disponible | Apache 2.0 | Hugging Face | Modelo de referencia original |
| Otras variantes abliteradas/Qwen2B | ~2B | no disponible | variable según autor | Hugging Face | No disponible en la información proporcionada |
| Modelos GGUF de 2B (Llama 3.2 1B/3B, Gemma 3 1B) | 1-3B | no disponible | Llama license / Gemma terms | Hugging Face | Comparativa no detallada en la información proporcionada |

No hay datos de benchmark disponibles para comparar rendimiento numérico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; el modelo base y el proceso de abliteration pueden introducir sesgos adicionales.
- Riesgo de alucinación: inherente a modelos de 2B parámetros, que tienen menor fidelidad factual que modelos grandes; la ausencia de rechazos puede agravar la generación de contenido dudoso.
- Limitaciones de contexto o idioma: longitud de contexto e idiomas soportados no disponibles; conviene tratar al modelo como de contexto corto hasta verificación.
- Restricciones de licencia: Apache 2.0 permitiría uso comercial, pero el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face; revisar los términos antes de uso comercial.
- La variante "uncensored" elimina filtros de seguridad: no recomendable en producción orientada a usuarios finales sin moderación externa.
- El repositorio ocupa 9,9 GB por las múltiples cuantizaciones; al descargar, seleccionar solo el archivo GGUF necesario.
- Modelo de 2B: no apto para tareas complejas de razonamiento, matemáticas avanzadas o código crítico sin supervisión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Otros enlaces relevantes (paper, blog, repos): no disponibles en la información proporcionada.
