# WarlaxZ/Qwen4-35B-A3B-NInfer-V100

## Resumen

Qwen4-35B-A3B-NInfer-V100 es un artefacto de inferencia publicado por WarlaxZ que empaqueta el modelo Qwen4-35B-A3B de Qwen (Alibaba) en el contenedor propietario `.ninfer` del motor NInfer-3090. No se trata de un checkpoint Transformers ni de un fichero GGUF convencional: es una reescritura del GGUF Q8_0 de Unsloth, junto con el drafter MTP y la torre de visión, optimizada para ejecutarse en una única Tesla V100 de 32 GB (sm_70) bajo Linux. El modelo base es un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, con una ventana de contexto de 1.048.576 tokens.

La relevancia de este artefacto radica en que demuestra la viabilidad de servir un MoE multimodal de 35B con contexto de un millón de tokens en hardware de 2017 (V100), algo que habitualmente requiere GPUs mucho más modernas. Para ello combina atención lineal Gated DeltaNet, atención dispersa QSA, decodificación especulativa (MTP + DFlash2) y una tabla de n-gramas (engram) de 21,8 GB que se mantiene fuera de la GPU. El resultado son velocidades de decodificación de hasta 163 tok/s en código y 345 tok/s en escenarios de copia n-gram.

El precio de esta optimización es una dependencia total del motor NInfer: los pesos no son cargables por vLLM, llama.cpp, Ollama ni Transformers, y la licencia Apache 2.0 del modelo base se mantiene, pero el formato y las herramientas de ejecución son específicos de este ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con Gated DeltaNet (atención lineal) + QSA (atención dispersa) y capa engram (per-layer embedding) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (256 expertos enrutados, top-8, más experto compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Q8_0 (expertos, proyecciones de atención y GDN, shared experts, embeddings, head); BF16 para tensores pequeños (~1% del modelo) y torre de visión |
| Idiomas soportados | No disponible (la model card menciona pruebas en inglés, chino y francés, pero no declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del motor NInfer-3090); derivado de GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 bloques con una proporción de tres bloques Gated DeltaNet (atención lineal con estado recurrente) por cada bloque QSA (atención dispersa que selecciona bloques KV equivalentes a 2.048 tokens). El tamaño oculto es 2.048 y el vocabulario de 248.320 tokens. La capa MoE contiene 256 expertos enrutados con dimensión intermedia 512, top-8 por token, más un experto compartido. Incorpora además cuatro flujos de hiper-conexión y una capa engram (per-layer embedding) cuya tabla de n-gramas ocupa 21,8 GB en un volumen separado. Dispone de un drafter MTP (NextN) de una capa para decodificación especulativa y de una torre de visión de la familia Qwen3.5 (27 bloques de anchura 1.152 con merger 2x2 a 2.048).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La conversión realizada por WarlaxZ preserva los bloques Q8_0 byte a byte para los tensores grandes, redondea una vez a BF16 los tensores pequeños (354M valores, ~1% del modelo) y mantiene la torre de visión íntegramente en BF16. El tokenizador y la plantilla de chat provienen del GGUF y se verificaron contra el `tokenizer.json` oficial de Qwen, resultando idénticos. La innovación técnica destacable es la integración de decodificación especulativa combinada (DFlash2 + MTP) y la gestión de la tabla engram y la torre de visión en RAM de host, liberando VRAM de GPU.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo de pensamiento (thinking mode), con velocidades medidas de 163,1 tok/s en esa modalidad.
- Generación de código: 163,2 tok/s en prompts de código y 345,6 tok/s en tareas de copia n-gram (devolver un fichero editado).
- Matemáticas en modo greedy: 253,6 tok/s.
- Procesamiento de imágenes (image-text-to-text): la torre de visión codifica una imagen en aproximadamente 0,3 s.
- Procesamiento de vídeo (según la model card, acepta texto, imágenes y vídeo).
- Capacidades multilingües: se reportan velocidades de 95,8 tok/s en chino y 108,5 tok/s en francés, lo que evidencia soporte funcional de esos idiomas.
- Decodificación especulativa integrada mediante drafter MTP y DFlash2.
- APIs compatibles con OpenAI y Anthropic a través del motor NInfer, lo que permite integrarlo con Claude Code, Codex, Cursor y Cline.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un proyecto entero y responder preguntas sobre él sin fragmentación; los tests de needle a 251K y 840K tokens confirman la recuperación de información en posiciones lejanas.
- Edición de ficheros en asistentes de código: la velocidad de 345,6 tok/s en escenarios de copia n-gram (devolver un fichero modificado) lo hace adecuado para integrarse en Cursor, Cline o Claude Code mediante las APIs compatibles del motor.
- Atención al cliente con historial largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con todo el histórico de tickets y documentación de producto en contexto, sin resúmenes intermedios.
- Procesamiento de documentación técnica con imágenes: al aceptar image-text-to-text, puede analizar diagramas, capturas de pantalla o figuras junto con el texto que las acompaña en manuales y papers.
- Inferencia en hardware legacy: organizaciones con Tesla V100 en sus racks pueden desplegar un MoE de 35B sin renovar GPU, con un rendimiento de 1,19x el mejor resultado single-card reportado para este modelo en V100 (llama.cpp, 103,8 tok/s).
- Razonamiento matemático en producción: los 253,6 tok/s en modo greedy sobre matemáticas permiten servir evaluaciones o tutoría interactiva con baja latencia.
- Análisis de vídeo y contenido multimodal: la torre de visión en RAM de host permite procesar imágenes y vídeo sin penalizar la decodificación de texto (medido igual con y sin torre).

## Benchmarks y rendimiento

Los datos disponibles son medidas de throughput de inferencia, no de calidad en benchmarks académicos.

| Metrica | Valor |
|---|---|
| Decodificación en código (200 W, DFlash2 + MTP) | 163,2 tok/s |
| Decodificación en thinking mode (temp. 0,6) | 163,1 tok/s |
| Decodificación en matemáticas (greedy) | 253,6 tok/s |
| Decodificación en relato | 105,2 tok/s |
| Decodificación en chino | 95,8 tok/s |
| Decodificación en francés | 108,5 tok/s |
| Decodificación en código (solo MTP) | 139,7 tok/s |
| Decodificación en relato (solo MTP) | 110,0 tok/s |
| Copia n-gram (greedy) | 345,6 tok/s |
| Prefill a 285K tokens | 1.269–1.342 tok/s |
| Prefill a 840K tokens | 842 tok/s (build anterior) |
| Codificación de imagen | ~0,3 s |
| Comparativa vs. llama.cpp en V100 32 GB | 1,19x de media (103,8 tok/s de referencia) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: una Tesla V100 de 32 GB es suficiente para el modelo completo con contexto de 1M tokens; la tabla engram (21,8 GB) y la torre de visión residen en RAM de host.
- RAM de host: aproximadamente 32 GiB libres.
- GPU recomendadas: Tesla V100 32 GB (sm_70, Linux, compilado desde fuente). La RTX 3090 no ha sido probada con este artefacto según la model card.
- No cabe en GPUs de consumo con menos de 32 GB de VRAM en esta configuración.
- Despliegue: exclusivamente mediante el motor NInfer-3090 (C++/CUDA, compilado desde fuente). No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: ver tabla de benchmarks; decodificación de 95,8 a 345,6 tok/s según tarea, prefill de 842 a 1.342 tok/s según longitud de contexto.
- El motor expone APIs compatibles con OpenAI y Anthropic.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en V100 32 GB | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer-V100 (este) | 35B (3B activos) | 1.048.576 | 163,2 tok/s (código, DFlash2+MTP) | Apache 2.0 | `.ninfer` (solo NInfer) |
| Qwen4-35B-A3B (GGUF Q8_0, llama.cpp) | 35B (3B activos) | 1.048.576 | 103,8 tok/s (referencia citada) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (checkpoint original) | 35B (3B activos) | 1.048.576 | No disponible en V100 | Apache 2.0 | Safetensors |

La comparativa se limita al mismo modelo base en distintos formatos y motores, ya que la información proporcionada no incluye datos de modelos alternativos de otros desarrolladores. No disponible para comparaciones con modelos de otros proveedores.

## Limitaciones y advertencias

- Dependencia total del motor NInfer-3090: los pesos no son cargables por herramientas estándar (vLLM, llama.cpp, Ollama, TGI, Transformers). Cualquier uso en producción requiere compilar y mantener ese motor.
- Solo probado en Tesla V100 32 GB; la RTX 3090, pese a dar nombre al repositorio del motor, no ha sido validada con este artefacto.
- El artefacto fue creado y actualizado en diciembre de 2026, con solo 2 likes y 1.900 descargas; es un proyecto de autor individual, no una distribución oficial de Qwen.
- La model card no declara lista oficial de idiomas soportados; las pruebas en chino y francés son medidas de velocidad, no evaluaciones de calidad.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) ni análisis de sesgos en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre tasas de alucinación de este artefacto.
- La licencia Apache 2.0 del modelo base se mantiene, pero conviene verificar la licencia del motor NInfer-3090 para uso comercial.
- El contexto de 1M tokens, aunque funcional, puede degradar la calidad en posiciones intermedias; los tests de needle solo confirman recuperación en 251K y 840K.
- El repo ocupa 68,8 GB, lo que implica requisitos de almacenamiento considerables.
- La información sobre tool calling y function calling no está confirmada en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-NInfer-V100
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer-3090 (GitHub): https://github.com/ashalliants/ninfer-3090
- Guía de compilación para V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md
- Issues del motor: https://github.com/ashalliants/ninfer-3090/issues
- Releases: https://github.com/ashalliants/ninfer-3090/releases/latest
- Hilo de Reddit sobre forks para V100: https://www.reddit.com/r/v100/comments/1yd216k/v100_forks/
