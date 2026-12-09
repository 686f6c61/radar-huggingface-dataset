# UraionLabs/K2-Horizon-7B-oQ8e

## Resumen

K2-Horizon-7B-oQ8e es una cuantización de 8 bits en formato MLX del modelo denso IFM/K2-Horizon-7B, publicada por Uraion Labs para inferencia local en Macs con Apple Silicon. El checkpoint conserva la arquitectura, el formato de chat, el comportamiento de razonamiento y la interfaz de tool calling del modelo original, y mantiene su ventana de contexto nativa de 524.288 tokens. Está pensado para ejecutarse con oMLX y runtimes compatibles con MLX, no con vLLM ni llama.cpp.

El modelo base es un decoder-only denso de clase 7B (8.999.178.240 parámetros reales según los safetensors) desarrollado por IFM como miembro medio de la familia K2-Horizon. IFM lo evalúa en cargas de razonamiento, código, contexto largo, ciencia, búsqueda y agentes, y publica datos de entrenamiento, checkpoints, recetas y logs de la familia. La relevancia de esta variante concreta es práctica: permite desplegar ese perfil de capacidades en un Mac sin depender de GPUs de centro de datos, a cambio de atarse al ecosistema MLX.

La licencia Apache-2.0 facilita el uso comercial, pero conviene tener presente que la cuantización oQ8e no incluye en la model card la asignación exacta de precisión mixta por capa, el tamaño de grupo, el dataset de calibración ni el bits-por-peso efectivo; el propio autor indica que esos datos deben tomarse de la salida real del proceso de cuantización. Los benchmarks publicados corresponden al modelo original de IFM, no a esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parámetros totales | 8.999.178.240 (≈9B, clase 7B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens nativos |
| Tipos de cuantización | oQ8e (8 bits, flujo oMLX oQe); precisión mixta por capa no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 9,6 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un decoder-only denso de clase 7B, sin mezcla de expertos. La ventana de 524.288 tokens se alcanza mediante entrenamiento de extensión progresiva de contexto, según indica IFM. El checkpoint cuantizado preserva la arquitectura upstream, el formato de chat, el formato de razonamiento K2-Horizon y el formato de tool-call propio del modelo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron RLHF o DPO; la model card solo menciona que IFM publica artefactos de entrenamiento (datos, checkpoints, recetas, logs y recursos de evaluación) para la familia K2-Horizon. En cuanto a la cuantización, Uraion Labs aplicó el flujo oMLX oQe sobre el checkpoint original, pero no documenta la asignación de precisión por capa, el group size, el dataset de calibración ni el bits-por-peso efectivo. Tampoco se detalla ninguna innovación de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con soporte de conversaciones multi-turno.
- Razonamiento con control de esfuerzo a nivel de petición mediante argumentos de la plantilla de chat de K2-Horizon.
- Generación y edición de código, con evaluación reportada en SWE-bench Verified y SciCode.
- Razonamiento matemático, con resultados reportados en HMMT Feb 2026.
- Tool calling estructurado con parser dedicado de K2-Horizon.
- Capacidades agénticas: uso de herramientas, uso de terminal, ingeniería de software y navegación web.
- Contexto largo nativo de 524.288 tokens, adecuado para documentos extensos y sesiones agénticas prolongadas.
- Formato de razonamiento K2-Horizon preservado desde el modelo upstream.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar parches sobre repositorios dentro de un Mac con Apple Silicon, apoyándose en su resultado de 70,6 en SWE-bench Verified (modelo base) y en el soporte de tool calling para invocar el sistema de ficheros o el intérprete de comandos.
- Automatización de terminal y tareas de sistema: con Terminal-Bench 2.1 reportado en 39,1, encaja en flujos donde el modelo propone comandos, interpreta la salida y corrige errores de forma iterativa.
- Agentes de atención al cliente con documentación extensa: la ventana de 524.288 tokens permite cargar manuales, históricos de tickets y políticas completas sin trocear, manteniendo coherencia entre turnos.
- Análisis de repositorios y documentación técnica de gran tamaño: útil para auditar codebases o contratos largos en una sola pasada de contexto, con resúmenes y extracción de referencias cruzadas.
- Búsqueda y síntesis web asistida: su resultado de 59,0 en BrowseComp (protocolo Discard-all@95k) lo hace apto para pipelines de investigación que navegan, extraen y consolidan información de varias fuentes.
- Automatización bancaria y de back office: tau3-Banking reportado en 25,8 sugiere utilidad en flujos con herramientas estructuradas sobre sistemas internos, siempre con validación humana en operaciones sensibles.
- Prototipado e investigación en razonamiento matemático: HMMT Feb 2026 en 73,3 permite usarlo como banco de pruebas local para experimentos de prompting y control de esfuerzo de razonamiento.

## Benchmarks y rendimiento

Resultados reportados por IFM para el checkpoint original K2-Horizon-7B. No deben asumirse reproducidos por esta cuantización oQ8e sin evaluación independiente.

| Benchmark | K2-Horizon-7B | Referencia: Gemma 4-12B | Referencia: Qwen3.5-9B | Referencia: Granite 4.2-8B |
|---|---:|---:|---:|---:|
| HMMT Feb 2026 | 73,3 | 63,1 | 65,7 | 66,5 |
| SWE-bench Verified | 70,6 | 30,6 | 50,8 | 47,7 |
| HLE | 18,6 | 15,7 | 14,9 | 9,7 |
| SciCode | 31,6 | no disponible | 27,5 | 30,4 |
| LCR | 68,0 | 61,7 | 65,3 | 43,3 |
| Terminal-Bench 2.1 | 39,1 | 27,3 | 29,2 | 18,4 |
| tau3-Banking | 25,8 | no disponible | 7,0 | 7,6 |
| BrowseComp | 59,0 | no disponible | no disponible | no disponible |

Otras referencias citadas en la model card: Mistral Small 4 obtiene 28,0 en SciCode; Muse Glimmer-30B obtiene 24,0 en tau3-Banking; DeepSeek V4 Flash-0423 obtiene 53,5, GPT-5 54,9 y LongCat Flash Thinking-2601 56,6 en BrowseComp. Para BrowseComp, IFM emplea el protocolo Discard-all@95k y advierte que los modelos de comparación pueden usar arneses de evaluación distintos.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 9,6 GB en disco; en ejecución se necesita al menos ese espacio en memoria unificada, más overhead de KV cache. Con contexto de 524.288 tokens la KV cache crece de forma significativa y puede superar con holgura el peso del modelo.
- GPU recomendadas: no aplica en el sentido habitual; el target es Apple Silicon (M1/M2/M3/M4 y variantes Pro, Max y Ultra) bajo macOS.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente (16 GB es el mínimo ajustado para contexto corto; 32 GB o más es recomendable para contexto largo). No está pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx) y runtimes compatibles con MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| K2-Horizon-7B-oQ8e | ≈9B densos | 524.288 | Apache-2.0 | MLX, Apple Silicon | Cuantización oQ8e de Uraion Labs |
| Qwen3.5-9B | 9B (clase) | no disponible | no disponible | no disponible | Referencia de IFM; SWE-bench 50,8, HMMT 65,7 |
| Gemma 4-12B | 12B (clase) | no disponible | no disponible | no disponible | Referencia de IFM; SWE-bench 30,6, LCR 61,7 |
| Granite 4.2-8B | 8B (clase) | no disponible | no disponible | no disponible | Referencia de IFM; Terminal-Bench 18,4, LCR 43,3 |

La comparación se limita a los datos citados en la model card; no se dispone de información sobre contexto, licencia ni formatos de despliegue de los modelos de referencia.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma en, sin datos de rendimiento en castellano ni en otros idiomas.
- Los benchmarks publicados corresponden al modelo base de IFM, no a esta cuantización; la pérdida de precisión de oQ8e no está cuantificada.
- No se documentan sesgos conocidos, pero al no haber información sobre la composición del dataset de entrenamiento no es posible evaluar sesgos de dominio.
- Riesgo de alucinación inherente a los modelos generativos; en tareas agénticas con acceso a terminal o herramientas externas, un error puede tener efectos reales, por lo que se requiere sandboxing y validación.
- Contexto largo: aunque la ventana nativa es de 524.288 tokens, la calidad efectiva en los extremos de la ventana no está documentada para esta cuantización, y la KV cache a esa longitud exige mucha memoria unificada.
- Dependencia de plataforma: solo MLX y Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPUs NVIDIA, lo que limita su portabilidad a producción en servidores.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base IFM/K2-Horizon-7B y de las herramientas oMLX por separado.
- La model card no especifica group size, calibración ni bits-por-peso efectivos, lo que dificulta reproducir o auditar la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/K2-Horizon-7B-oQ8e
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Runtime oMLX: https://github.com/jundot/omlx
- Sitio de Uraion Labs: https://www.uraionlabs.com
