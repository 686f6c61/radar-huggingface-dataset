# wiltodelta/raiw-text-rewriter-4b

## Resumen

`raiw-text-rewriter-4b` (también denominado "AI Text Humanizer 4B") es un modelo de reescritura de texto en estilo humano desarrollado por wiltodelta, afiliado a partir de `google/gemma-4-E4B-it` mediante un proceso de ajuste fino con DPO. Su función es transformar borradores generados por IA en versiones con estilo más natural manteniendo invariantes factuales como cifras, fechas, nombres y elementos de lista, según se documenta en la model card del autor.

El modelo está empaquetado para transformers con pesos en bf16 en `safetensors` y se distribuye también en builds cuantizados para Apple Silicon (MLX 4-bit, 3.94 GiB) y GGUF (`Q4_K_M` 4.94 GiB, `Q8_0` 7.43 GiB). Soporta nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko) y licencia Apache-2.0.

Su relevancia actual se debe a que aborda una tarea concreta —eliminación de marcadores y patrones estilísticos de texto generado por IA conservando el contenido— en un formato compacto ejecutable en equipos de 8 GB de memoria, con métricas de evaluación publicadas sobre preservación de hechos y probabilidad de detección de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada (derivada de gemma-4-E4B; "gemma4", pipeline `text-generation`) |
| Parametros totales | 7.941.100.874 (metadatos del Hub; el autor lo etiqueta como "4B") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (original), 4-bit MLX, GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX, Ollama (Modelfile) |

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura interna en la model card más allá de indicar que deriva de `google/gemma-4-E4B-it` y se ejecuta con Transformers. El checkpoint final referenciado es `gemma4-e4b-v11-2-dpo`, lo que indica un ajuste fino con DPO sobre el modelo base instruct.

La model card menciona comparaciones entre versiones (`v7`, `v11-2`) y describe un modo de generación con "RAIW guards" (protecciones que supervisan el cumplimiento de hechos en la reescritura), parámetros `0.7 / 0.9` y detección de "candidate fact failures", "unrewritten spans" y validaciones de `doc_fact_ok`, `num_exact` y `list_preserved`. No se documentan número de tokens de entrenamiento, composición del dataset ni si se aplicaron otras técnicas de alineamiento adicionales.

## Capacidades

- Reescritura de texto para estilo humano ("factual style transfer") en nueve idiomas.
- Preservación de hechos, cifras, fechas, nombres y listas durante la reescritura, con métricas específicas (`doc_fact_ok`, `num_exact`, `list_preserved`).
- Eliminación de patrones y marcadores propios de texto generado por IA ("ai-watermark-removal").
- Generación de texto conversacional y pipeline `text-generation`.
- Etiquetado como `image-text-to-text`, lo que indica entrada que puede incluir imagen y texto.
- Ejecución en Apple Silicon vía MLX y despliegue local vía Ollama/GGUF según la documentación del autor.
- Soporte de cuantizaciones 4-bit y 8-bit para entornos con poca memoria.
- No se documentan capacidades explícitas de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Reescritura de borradores generados por IA en documentación técnica: el modelo puede tomar un borrador y devolver una versión con estilo más natural manteniendo cifras y nombres, verificable mediante las pruebas de `num_exact` y `doc_fact_ok` que el autor reporta.
- Edición editorial de resúmenes ejecutivos e informes: preservar listas y fechas permite integrar la reescritura en un flujo editorial sin revisión íntegra manual, con revisión puntual de las métricas de fidelidad.
- Localización a nueve idiomas de contenido generado: el modelo cubre en, ru, de, fr, es, pt, zh, ja y ko, adecuado para equipos de contenido internacional que necesitan unificar el estilo.
- Procesamiento en portátiles Apple Silicon: con el build MLX 4-bit (3.94 GiB) se puede ejecutar en un Mac de 8 GB para tareas de reescritura con borradores cortos, según la guía del autor.
- Despliegue local y sin red con Ollama o llama.cpp: los builds GGUF Q4_K_M (4.94 GiB) y Q8_0 (7.43 GiB) permiten uso en entornos sin conexión o con requisitos de privacidad.
- Integración en pipelines de postprocesado de texto: la licencia Apache-2.0 y el formato `safetensors` facilitan el uso con Transformers y su incrustación en herramientas CLI del autor (`remove-ai-watermarks text`).
- Evaluación y benchmarking comparativo de reescritura: el author publica un leaderboard interactivo y un dataset de referencia (`wiltodelta/ai-text-humanizer-bench`) útil para comparar modelos de humanización.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor, en evaluación 1-shot y en 9 idiomas:

| Metrica | Resultado |
|---|---|
| Bidirectional NLI (mDeBERTa-v3), 28 textos multilingües, modo nativo | 0.910 |
| NLI en idiomas no ingleses (Non-EN) | 0.998 |
| Acierto exacto de cifras (9/12) en posts y blogs reales largos en inglés | 75% (9/12) |
| Probabilidad media de IA (Desklib) | 0.077 |
| `doc_fact_ok` (modo API fact-masked, 18 documentos) | 18/18 (100%) |
| `num_exact` (modo API fact-masked) | 18/18 (100%) |
| `list_preserved` (modo API fact-masked) | 18/18 (100%) |
| Rechazos completos | 0 |
| Fallos de hechos en candidatos | 7 (frente a 21 en `v7`) |
| Spans sin reescribir | 25.0% |
| NLI en modo API fact-masked | 0.969 |

No hay comparativas publicadas con MMLU, HumanEval, GSM8K u otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos bf16 en `safetensors` ocupan aproximadamente 15.9 GiB (7.941.100.874 parámetros en bf16); el repo completo tiene 24.3 GB.
- Builds cuantizados: MLX 4-bit con 3.94 GiB indicados por el autor; GGUF `Q4_K_M` 4.94 GiB; GGUF `Q8_0` 7.43 GiB.
- Caber en GPU de consumo: el build MLX 4-bit cabe en un Mac de 8 GB según la guía del autor; los builds GGUF permiten ejecución en GPU de consumo y CPU con llama.cpp/Ollama, aunque no se publica la VRAM exacta por configuración.
- GPU recomendadas: no se indican GPU de datacenter específicas; el diseño está orientado a Apple Silicon y despliegue local.
- Opciones de despliegue: Transformers (bf16), MLX, GGUF con Ollama (Modelfile incluido) y llama.cpp; existen endpoints compatibles según los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Extraccion / enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-4b | 7.941.100.874 (etiquetado 4B) | No disponible | Reescritura de texto / humanización | Apache-2.0 | Hugging Face, Hugging Face (GGUF, MLX), Ollama |
| wiltodelta/raiw-text-rewriter-12b | No disponible | No disponible | Mismo enfoque en versión "flagship" | No disponible en la información | Hugging Face, Ollama |
| google/gemma-4-E4B-it | Modelo base del autor | No disponible | Instructivo generalista | No disponible en la información | Hugging Face |

Otras alternativas de humanización de texto no se mencionan en la información proporcionada; indicar "no disponible" para una comparativa más amplia.

## Limitaciones y advertencias

- La reescritura puede alterar significados aunque las cifras coincidan: la propia model card advierte que convertir "needed another review" en "already happened" cambiaría la semántica del texto; revisar manualmente o con validación automática.
- Tasa de acierto de cifras del 75% (9/12) en textos largos en inglés en modo nativo: no es perfecta en preservación de números fuera del modo de guardas.
- 25% de spans quedan sin reescribir en modo fact-masked: el resultado puede contener fragmentos sin cambios estilísticos.
- Riesgo de alucinación no cuantificado; no se aportan métricas sobre datos fuera de dominio.
- Idiomas cubiertos limitados a los nueve listados; el rendimiento en otros idiomas no está evaluado.
- El universo "remove AI-watermarks" puede entrar en conflicto con políticas de las plataformas o requisitos de transparencia sobre contenido generado por IA; valorar el marco legal y ético antes de uso en producción.
- Uso comercial permitido por la licencia Apache-2.0, pero la procedencia del modelo base (`google/gemma-4-E4B-it`) debe verificarse con los términos de Google Gemma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Versión 12B: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Dataset de benchmark: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Leaderboard: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer
- GitHub `ai-text-humanizer`: https://github.com/wiltodelta/ai-text-humanizer
- GitHub `remove-ai-watermarks`: https://github.com/wiltodelta/remove-ai-watermarks
- Página del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Herramienta web: https://raiw.cc
