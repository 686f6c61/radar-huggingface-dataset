# thecsguy/Muse-Distill-1.7B-GGUF

## Resumen

Muse-Distill-1.7B-GGUF es una versión destilada y cuantizada del modelo Qwen3-1.7B de Qwen, publicada por el usuario thecsguy. Consiste en un proceso de destilación en el espacio de pesos («weight-space programming», con alpha=0.85) desde el modelo profesor Muse-Glimmer-1.5-30B de meta-models sobre la arquitectura Qwen3-1.7B, orientado a generar un modelo pequeño de razonamiento con decodificación especulativa incorporada.

El paquete incluye dos artefactos GGUF de formato: el modelo principal en cuantización Q4_K (976 MiB) y un borrador especulativo DFlash-2 de 2 capas y 50 MiB en cuantización Q3_K-MIX. Este borrador permite acelerar la inferencia mediante decodificación especulativa sobre el modelo principal.

Es relevante porque demuestra un flujo de destilación de un modelo de 30B a un modelo de 1.7B combinado con decodificación especulativa nativa, alcanzando rendimientos de hasta 173.5 tok/s en Apple M6 con Metal 4 NAX y un consumo de apenas 1.15 GiB de VRAM. El modelo conserva la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (modelo principal), Q3_K-MIX (borrador especulativo DFlash-2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Qwen3-1.7B y se obtiene mediante «weight-space programming» con un coeficiente alpha=0.85, destilando conocimiento desde Muse-Glimmer-1.5-30B (modelo profesor de 30B). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Incluye un innovador componente de decodificación especulativa: un borrador DFlash-2 de 2 capas y 50 MiB entrenado con pérdida KL, cuantizado a Q3_K-MIX, que permite alcanzar hasta 2.82 tokens por paso y acelerar la generación. El modelo principal se ha cuantizado a Q4_K usando calibración imatrix.

## Capacidades

- Generación de texto y razonamiento (etiqueta «reasoning» en los metadatos, heredada de Qwen3).
- Generación conversacional multi-turno («conversational»).
- Incluye etiquetas think compatibles con Qwen3 para modo de razonamiento explícito.
- Decodificación especulativa con el borrador DFlash-2 incluido.
- Soporte de tool calling y function calling: no disponible en la información.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local en portátiles con GPU integrada: con 1.15 GiB de GPU RAM y cuantización Q4_K, el modelo se ejecuta en equipos Apple M-series, siendo una opción para asistentes conversacionales offline.
- Aplicaciones de razonamiento ligero en dispositivos: el modelo destilado de un profesor de 30B permite razonamiento de cadena de pensamiento en un formato compacto, útil para tareas de razonamiento cotidianas sin depender de la nube.
- Prototipado rápido de agentes conversacionales: la inclusión del drafter especulativo permite latencias bajas en pruebas con contextos moderados.
- Despliegue en entornos con recursos limitados: modelos GGUF con Q4_K y 976 MiB son compatibles con llama.cpp, Ollama y otros motores que soportan GGUF.
- Investigación en destilación de modelos: sirve como ejemplo reproducible de destilación en el espacio de pesos desde un modelo grande a uno pequeño, útil para estudios de eficiencia.
- Benchmarking de decodificación especulativa: la combinación de modelo base + borrador DFlash-2 ofrece un caso de estudio controlado sobre el impacto de especulación en latencia y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento disponibles son de velocidad de inferencia (no son benchmarks de calidad):

| Metrica | Valor |
|---|---|
| Throughput (sin DFlash-2) | 117-126 tok/s en Apple M6 Metal 4 NAX |
| Throughput (con DFlash-2) | hasta 173.5 tok/s (2.82 tok/step) |
| VRAM en inferencia | 1.15 GiB |
| Tiempo de carga en caliente | 0.2 s |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1.15 GiB en Q4_K con el drafter DFlash-2 cargado.
- GPU recomendadas: Apple M-series (medido en M6 con Metal 4 NAX). Cualquier GPU con ≥2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (incluida RTX 4050/4060 y GPUs integradas con memoria compartida suficiente).
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; compatible con endpoints («endpoints_compatible» en los tags). El drafter DFlash-2 requiere un runtime que soporte su formato específico.
- Latencia y throughput: 117-126 tok/s base y hasta 173.5 tok/s con DFlash-2 en Apple M6 (medido por el autor).
- Tamaño en disco: 976 MiB (modelo principal) + 50 MiB (drafter) ≈ 1.03 GB; repo total 1.1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Distill-1.7B-GGUF | 1.72B | no disponible | Apache 2.0 | Destilado de 30B + drafter especulativo |
| Qwen/Qwen3-1.7B (base) | 1.72B | (Qwen3-1.7B declara 32K en su card, no verificado en esta ficha) | Apache 2.0 | Modelo origen del que se destila |
| Muse-Glimmer-1.5-30B (profesor) | 30B | no disponible | no disponible | Modelo profesor de la destilación |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad de Muse-Distill frente a sus modelos base o profesor.

## Limitaciones y advertencias

- Es un modelo derivado publicado por un usuario individual: la calidad de la destilación no está validada con benchmarks públicos, por lo que la fiabilidad en producción debe verificarse.
- Al ser un GGUF cuantizado a Q4_K, existe pérdida de precisión respecto al modelo Qwen3-1.7B original; puede degradar tareas sensibles como matemáticas o código.
- Contexto máximo no documentado: no se indica si se conserva la ventana de contexto nativa de Qwen3-1.7B.
- Idiomas soportados no documentados: se desconoce si conserva el soporte multilingüe de Qwen3.
- La decodificación especulativa DFlash-2 requiere soporte específico en el runtime; sin él, solo se dispone de la decodificación base.
- Sesgos conocidos y riesgo de alucinación: heredados de Qwen3-1.7B; no documentados en la ficha del autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de los componentes derivados (drafter DFlash-2) por si tienen condiciones adicionales (no disponibles).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: proyecto muy reciente, sin validación de la comunidad.
- Metadatos incompletos: sin pipeline, idiomas ni benchmarks oficiales.

## Enlaces

- https://huggingface.co/thecsguy/Muse-Distill-1.7B-GGUF
- https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio, paper o demos del drafter DFlash-2: no disponibles en la información.
- Página del modelo profesor Muse-Glimmer-1.5-30B: no disponible en la información.
