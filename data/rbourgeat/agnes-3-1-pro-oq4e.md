# rbourgeat/Agnes-3.1-Pro-oQ4e

## Resumen

Agnes 3.1 Pro es un modelo multimodal de tipo mixture-of-experts con atención híbrida lineal y dispersa, desarrollado por Agnes AI. El paquete original declara unos 147B parámetros en el modelo de lenguaje con aproximadamente 8,3B activados por token, una tabla de embeddings de n-gramas de 51B parámetros que reside en memoria del host durante la inferencia y un codificador de visión de 0,45B, lo que suma alrededor de 198B parámetros. Soporta una ventana de contexto de 1.000.000 de tokens, entrada de imagen y vídeo, modo de razonamiento con esfuerzo seleccionable y llamada a herramientas nativa.

La ficha que nos ocupa, `rbourgeat/Agnes-3.1-Pro-oQ4e`, es una cuantización de 4 bits del modelo original producida con oMLX (imatrix, calibración con 128 muestras de 512 tokens, recorrido en streaming) que ocupa 172,4 GB repartidos en 35 shards. Es una build **solo texto**: no incluye la torre de visión, por lo que la comprensión de imagen y vídeo no funciona en este repositorio. Está pensada exclusivamente para servirse con oMLX, ya que la arquitectura `agnes_pro` incorpora un parche específico de ese runtime. Su relevancia práctica es que permite ejecutar un modelo de esta escala en hardware de Apple Silicon de gran memoria (se reportan ~37 tok/s de decodificación en un Apple M5 Ultra de 256 GB).

El modelo está orientado a coding agéntico, trabajo con documentos y ofimática, razonamiento científico, generación 3D y comprensión visual, con idiomas declarados inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal con atención híbrida lineal/dispersa; 56 capas de decodificador de texto; diseño de profundidad con bucle (looped depth) y actualización residual amortiguada; 512 expertos enrutados por bloque MoE, top-10, más un experto compartido |
| Parametros totales | ~198B en el paquete original (~147B modelo de lenguaje + 51B tabla de embeddings de n-gramas en memoria de host + 0,45B codificador de visión). No disponible el recuento exacto del paquete cuantizado |
| Parametros activos | ~8,3B por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | oQ4e (4 bits, imatrix) en este repositorio; el modelo original se publica en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other (ver LICENSE en el repositorio) |
| Formato de pesos | safetensors (35 shards, 172,4 GB) |

## Arquitectura y entrenamiento

El modelo emplea un diseño MoE con 512 expertos enrutados por bloque (top-10) más un experto compartido, sobre 56 capas de decodificador de texto. La atención es híbrida, combinando atención lineal y dispersa, y el modelo usa una diseño de profundidad con bucle en el que un grupo de capas intermedias se aplica más de una vez por token con una actualización residual amortiguada, aumentando la profundidad efectiva de cómputo sin añadir parámetros. El bucle está plegado en el checkpoint, de modo que cualquier runtime que cargue el modelo de 56 capas lo ejecuta sin modificaciones y cada pasada mantiene su propio estado de caché.

El entrenamiento incluyó específicamente tareas de generación 3D con trayectorias completas que cubren comprensión visual, generación de código, ejecución de herramientas, verificación de renders y autocorrección. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos se consideran no disponibles. El modelo se distribuye junto a su implementación, tokenizador, plantilla de chat y procesadores de imagen y vídeo. La cuantización oQ4e se realizó con oMLX 0.8.10.dev2 mediante calibración imatrix con 128 muestras de 512 tokens.

## Capacidades

- Generación de texto y razonamiento científico, con modo de pensamiento de esfuerzo seleccionable (`xhigh`, `medium`, `low`) y tokens de razonamiento reportados por separado.
- Generación de código y trabajo agéntico de programación.
- Llamada a herramientas y funciones nativa (tool calling), con soporte para razonamiento multi-paso y ejecución de agentes.
- Comprensión de imagen y vídeo en el modelo original (codificador de visión de 0,45B y pipeline `image-text-to-text`), **no disponible en esta build cuantizada**, que es solo texto.
- Generación 3D: a partir de una descripción en lenguaje natural, produce piezas 3D que se ejecutan en tiempo real en navegador; combinado con un harness puede manejar herramientas de modelado profesionales y verificar renders frente a referencias.
- Contexto largo de hasta 1.000.000 de tokens, apto para documentos extensos y conversaciones multi-turno muy largas.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Atención al cliente automatizada: con 1.000.000 de tokens de ventana, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar el contexto.
- Agentes de programación en producción: el soporte de tool calling nativo y el razonamiento seleccionable permiten integrarlo en pipelines de CI/CD y entornos de shell para tareas de edición de código y ejecución de comandos.
- Procesamiento de documentos y ofimática: razonamiento sobre hojas de cálculo, informes y documentos largos (el benchmark OfficeQA Pro v2 evalúa precisamente este escenario).
- Razonamiento científico y matemático: resolución de problemas de dominios STEM con modo de pensamiento activado a esfuerzo alto.
- Generación de activos 3D: creación de objetos y escenas tridimensionales a partir de descripciones en lenguaje natural para uso en navegador o en flujos de modelado asistido.
- Análisis de código en repositorios grandes: aprovechando el contexto de 1M tokens para indexar y razonar sobre bases de código completas.
- Clasificación y resumen de documentos financieros: el modelo muestra desempeño destacado en el benchmark τ³-Banking (54,2 en Pass@1), lo que lo hace adecuado para tareas de dominio bancario con herramientas.

## Benchmarks y rendimiento

Los datos siguientes provienen de la evaluación interna de Agnes AI para el modelo original; los valores de la comparativa corresponden a las publicaciones oficiales de cada tercero. Las puntuaciones son porcentajes.

| Benchmark | Agnes 3.1 Pro | Kimi K3.1 Pro | MiniMax M4 | DeepSeek V4.1 Flash | GPT-6.3 Astra | Claude Opus 5.5 | Rank |
|:--|--:|--:|--:|--:|--:|--:|:-:|
| DeepSWE 1.1 | **79,6** | 75,5 | — | — | — | 74,2 | 1/3 |
| OfficeQA Pro v2 | **64,44** | 64,4 | 50 | 48 | — | 62,2 | 1/5 |
| GPQA-Diamond | 94,42 | 94,2 | 91 | 92,2 | **96,6** | 94,1 | 2/6 |
| τ³-Banking | 54,2 | **59,8** | — | 47,1 | 52,6 | 55,0 | 3/5 |
| AA-Omniscience v1.1 · tasa de no alucinación | 50,4 | **58,2** | 57,4 | 37,7 | 33,3 | 48,5 | 3/6 |
| AA-Omniscience v1.1 · precisión | 52,3 | 47,3 | 41,3 | 41,7 | 66,0 | **66,3** | 3/6 |
| HLE-Diamond | 40,7 | 39,4 | 43,7 | 33,1 | **73,9** | 67,9 | 4/6 |
| Terminal-Bench 4.1 | 50,8 | **68,2** | 56,6 | 61,1 | 66,2 | 66,4 | 6/6 |

Nota: AA-Omniscience v1.1 se calcula sobre el split Public 300. Las configuraciones de herramientas y evaluación difieren entre proveedores, por lo que las posiciones son una comparación de puntuaciones y no una comparación homogénea.

## Requisitos de hardware

- El repositorio pesa 172,4 GB en pesos safetensors, por lo que se necesita al menos esa cantidad de almacenamiento y una cantidad de memoria unificada o VRAM comparable.
- Se midió en un Apple M5 Ultra con 256 GB de memoria unificada, con ~37 tokens/s de decodificación, TTFT de 0,17 s sobre un prompt de 297 tokens y aciertos de caché de prefijo en prompts repetidos.
- No se dispone de mediciones en GPU discreta (A100, H100, RTX 4090, etc.) en la información proporcionada.
- No cabe en GPUs de consumo típicas; el tamaño de 172,4 GB supera la VRAM de cualquier GPU consumer actual.
- El único runtime soportado es oMLX (la arquitectura `agnes_pro` requiere el parche de oMLX). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- La arquitectura no incluye capa MTP/draft, por lo que no hay decodificación especulativa nativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Agnes 3.1 Pro (original, BF16) | ~198B totales, ~8,3B activos | 1.000.000 | other | Incluye torre de visión, servido en oMLX |
| Agnes 3.1 Pro oQ4e (esta build) | no disponible (cuantizado 4 bits) | 1.000.000 | other | Solo texto, solo oMLX, 172,4 GB |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | Supera a Agnes en Terminal-Bench 4.1 y τ³-Banking |
| MiniMax M4 | no disponible | no disponible | no disponible | Inferior en OfficeQA Pro v2 |
| DeepSeek V4.1 Flash | no disponible | no disponible | no disponible | Inferior en la mayoría de benchmarks reportados |
| GPT-6.3 Astra | no disponible | no disponible | no disponible | Lidera GPQA-Diamond y HLE-Diamond |
| Claude Opus 5.5 | no disponible | no disponible | no disponible | Lidera precisión en AA-Omniscience v1.1 |

Los datos de parámetros, contexto y licencia de los modelos de la comparativa no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Esta build cuantizada no incluye la torre de visión: la comprensión de imagen y vídeo **no funciona**. Cualquier caso de uso multimodal debe usar el modelo original.
- Solo se soporta en oMLX; no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI. La integración en producción queda restringida a ese runtime.
- El modelo solo declara inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: la tasa de no alucinación en AA-Omniscience v1.1 es del 50,4%, por debajo de Kimi K3.1 Pro (58,2%) y MiniMax M4 (57,4%). Debe validarse la salida en tareas de recuperación de conocimiento.
- La licencia es `other` con un archivo `LICENSE` propio; no se especifican en la información disponible las restricciones para uso comercial, por lo que deben revisarse antes de desplegar en producción.
- En Terminal-Bench 4.1 el modelo queda último del grupo comparado (50,8 frente a 68,2 de Kimi K3.1 Pro), lo que sugiere menor robustez en tareas terminales de varios pasos.
- La cuantización oQ4e introduce pérdida de precisión respecto al BF16 original; no se han publicado métricas del impacto de la cuantización en los benchmarks.
- La tabla de embeddings de n-gramas de 51B parámetros reside en memoria del host, lo que incrementa el consumo de RAM más allá de lo que sugiere el número de parámetros activos.
- No hay decodificación especulativa ni capa MTP, por lo que la latencia depende íntegramente del hardware.

## Enlaces

- Repositorio Hugging Face (esta build): https://huggingface.co/rbourgeat/Agnes-3.1-Pro-oQ4e
- Modelo original: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Licencia: LICENSE (referenciado en el repositorio)
- README en chino: README_zh.md (referenciado en el repositorio)
- Puntuaciones de benchmarks (JSON): assets/benchmarks.json
- Puntuaciones de benchmarks (CSV): assets/benchmarks.csv
