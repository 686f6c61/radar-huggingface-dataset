# savealamb/Qwen3.5-4B-Trimmed-Q4_K_M

## Resumen

Qwen3.5-4B-Trimmed-Q4_K_M es una cuantización de 4 bits (formato GGUF, método Q4_K_M) del modelo Qwen/Qwen3.5-4B, publicada por el usuario savealamb. El autor ha eliminado el codificador de visión y la capa auxiliar de predicción multi-token del modelo original, dejando únicamente el modelo de lenguaje en modo texto, y lo ha convertido a F16 antes de cuantizarlo a Q4_K_M usando 20 fragmentos de calibración de 512 tokens cada uno. No se ha realizado entrenamiento adicional ni edición de comportamiento sobre los pesos: es una derivación puramente de cuantización y recorte.

El resultado es un archivo GGUF de 2,74 GB, pensado para ejecutarse localmente con llama.cpp o cualquier aplicación compatible. El tokenizador y la plantilla de chat están embebidos en el archivo, y el autor indica que se conservan los 378 tensores originales verificados byte a byte, además de la plantilla de chat con y sin mensaje de sistema. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4.205.751.296 parámetros en hardware modesto (CPU o GPU de consumo) con un peso de 2,7 GB, a costa de renunciar a la visión y a la predicción multi-token del modelo original. Las pruebas publicadas por el autor son muy limitadas (5 preguntas de ARC-Challenge), por lo que cualquier uso en producción debe validarse con evaluaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, sin codificador de visión ni capa auxiliar de predicción multi-token) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el autor recomienda empezar con 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (4 bits, calibración con 20 fragmentos de 512 tokens) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2,74 GB; repo 2,7 GB) |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada del modelo base Qwen/Qwen3.5-4B (commit 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). El autor indica que se trata de un build solo de texto que usa el modelo de lenguaje original "con no additional training or behavioral edits". Concretamente, se omitieron el codificador de visión y la capa auxiliar de predicción multi-token, se convirtió el modelo de lenguaje a F16 y después se cuantizó a Q4_K_M. La calibración se realizó con 20 fragmentos de 512 tokens, y los metadatos de calibración se eliminaron del archivo descargado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. El autor verificó que la limpieza de metadatos preservó los 378 tensores, el tokenizador y la plantilla de chat byte a byte, y cargó el archivo final con validación de tensores activada en llama.cpp build 12870 sobre CPU Linux, comprobando el formato de chat con y sin mensaje de sistema.

## Capacidades

- Generación de texto en modo conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Razonamiento y respuesta a preguntas de opción múltiple: el autor reporta 4/5 aciertos en las primeras cinco preguntas de ARC-Challenge con pensamiento desactivado y respuestas restringidas a una sola letra.
- Aritmética básica y conocimiento factual: el autor menciona que una comprobación aritmética y una pregunta de capitales pasaron en dos pruebas cortas.
- Modo de razonamiento con etiquetas think: la plantilla de chat las incluye y el autor ejecuta con `--reasoning off` para desactivarlas.
- Soporte de mensaje de sistema en la plantilla de chat (verificado por el autor).
- Capacidades de visión: no disponibles en esta derivación (el codificador de visión fue eliminado).
- Predicción multi-token: no disponible en esta derivación (capa auxiliar eliminada).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en CPU: el autor ejecuta el modelo con llama.cpp en CPU Linux (build 12870) con contexto de 2.048 tokens; el peso de 2,74 GB permite desplegarlo en portátiles sin GPU dedicada.
- Aplicaciones de escritorio con llama.cpp o apps compatibles: el tokenizador y la plantilla de chat están embebidos, por lo que basta con cargar el GGUF y usar el formato de chat con o sin mensaje de sistema.
- Asistentes conversacionales de texto en entornos con memoria limitada: al haber eliminado el codificador de visión y la capa de predicción multi-token, el consumo de memoria es menor que el del modelo base completo.
- Clasificación y respuesta a preguntas de opción múltiple: el propio autor lo evaluó con ARC-Challenge restringiendo la salida a una letra, un patrón aplicable a tareas de selección cerrada.
- Prototipado de pipelines de generación de texto en investigación: sirve como punto de partida para comparar el efecto de la cuantización Q4_K_M frente al modelo base en F16.
- Despliegue con endpoints compatibles: el tag `endpoints_compatible` indica que el archivo puede servirse a través de infraestructura compatible con GGUF.
- Comprobaciones rápidas de aritmética y conocimiento factual en entornos sin GPU: el autor validó este tipo de tareas en CPU con pensamiento desactivado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ARC-Challenge (primeras 5 preguntas del split de test) | 4/5 | llama.cpp en CPU, pensamiento desactivado, respuesta restringida a una letra |
| Comprobación aritmética | superada | prueba corta, llama.cpp en CPU |
| Comprobación de capitales | superada | prueba corta, llama.cpp en CPU |

El autor advierte explícitamente de que cinco preguntas son demasiado pocas para una comparación fiable y que la cuantización puede cambiar las respuestas. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo GGUF pesa 2,74 GB, a lo que hay que sumar la memoria del runtime y la caché KV (el autor recomienda "additional memory for the runtime and cache").
- Contexto recomendado por el autor: empezar con 2.048 tokens.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño del archivo (2,74 GB) es compatible con GPUs de consumo, pero no se aportan mediciones.
- Opciones de despliegue: llama.cpp (probado en build 12870), aplicaciones compatibles con GGUF y endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que no tiene mediciones de velocidad ni de consumo de batería en teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Trimmed-Q4_K_M (este) | 4.205.751.296 | no disponible (recomendado 2.048) | GGUF Q4_K_M, 2,74 GB | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B (modelo base) | no disponible en la información | no disponible | safetensors (presumible, no confirmado) | Apache 2.0 | Hugging Face (commit 851bf6e8) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoría en la información proporcionada, por lo que la comparativa con otros modelos cuantizados de 4B no está disponible.

## Limitaciones y advertencias

- La evaluación publicada se limita a 5 preguntas de ARC-Challenge; el propio autor señala que es insuficiente para una comparación fiable.
- La cuantización Q4_K_M puede alterar las respuestas respecto al modelo base en F16.
- Se han eliminado el codificador de visión y la capa auxiliar de predicción multi-token: no hay capacidades de visión ni de predicción multi-token en esta derivación.
- No hay mediciones de velocidad, latencia ni consumo de batería en dispositivos móviles.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-18: no hay evidencia de uso comunitario ni de validación independiente.
- El autor indica que los metadatos de calibración fueron eliminados del archivo; no se documenta el impacto de esa limpieza sobre la calidad de la cuantización.
- La integridad del archivo debe verificarse con el SHA-256 publicado: `cc06b70acf40e5471ae93c1dd8472d6de03935d00b52be6c92d7db4c7a6cbba8`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/savealamb/Qwen3.5-4B-Trimmed-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: http://www.apache.org/licenses/
