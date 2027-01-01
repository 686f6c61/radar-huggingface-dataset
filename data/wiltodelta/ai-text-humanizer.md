# wiltodelta/ai-text-humanizer

## Resumen

AI Text Humanizer 12B es un modelo de reescritura de texto orientado a la transferencia de estilo factual ("factual style transfer"): reescribe textos generados por IA para que suenen mas naturales manteniendo intactos los datos verificables (nombres, fechas, cifras, listas y relaciones logicas). Lo publica wiltodelta (Victor Kuznetsov) como cuantizacion GGUF oficial del checkpoint `raiw-text-rewriter-12b` (etiqueta `gemma4-12b-v11-2-dpo`), construido sobre `google/gemma-4-12B-it` bajo licencia Apache-2.0.

El modelo tiene 11.907.350.576 parametros y una ventana de contexto que no se especifica en la documentacion disponible. Se distribuye en dos cuantizaciones (Q4_K_M y Q8_0) preparadas para Ollama, llama.cpp y LM Studio, e incluye un Modelfile listo para usar. Es relevante ahora porque cubre un nicho poco atendido: la reescritura multilingue (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) con preservacion estricta de entidades y numeros, un requisito habitual para publicar contenido tecnicamente fiel sin la marca estilistica de los generadores comerciales.

El autor declara en su model-index resultados como 99,1% de exactitud NLI bidireccional en idiomas distintos del ingles, 100% de preservacion exacta de numeros y listas en modo API, y una tasa de deteccion humana del 50% en GPTZero 5.0b sobre 12 piezas largas reales: falsos positivos y deteccion automatica no son equivalentes, y esas cifras estan marcadas como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B-it`; solo se indica transformer generativo en pipeline text-generation) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) y Q8_0 (8 bits); MLX 4-bit como publicacion separada |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`raiw-text-rewriter-12b-v11-Q4_K_M.gguf`, `raiw-text-rewriter-12b-v11-Q8_0.gguf`); bf16 y MLX publicados en repos derivados |

## Arquitectura y entrenamiento

No se publican detalles de la arquitectura del backbone ni del pre-entrenamiento en la informacion disponible. El etiquetado como "gemma4" y la referencia al checkpoint `gemma4-12b-v11-2-dpo` indican un transformer generativo derivado de `google/gemma-4-12B-it` afinado para transferencia de estilo factual. El sufijo `dpo` sugiere una fase de optimizacion de preferencias (DPO) posterior al ajuste supervisado, aunque no se describen datasets, numero de tokens ni composicion del conjunto de datos.

La innovacion principal es el objetivo de entrenamiento: reescribir forma linguistica sin alterar contenido factual. La model card ejemplifica la tarea con un par de reescritura de "conducted a review" a "reviewed" y advierte de que la evaluacion comprueba roles, numeros y relaciones, no solo la coincidencia de cifras. La version del checkpoint (`v11`) revela al menos once iteraciones, probadas sobre suites propias (`RAIW 28-Text H2H + 18-Doc Multilingual API Suite`). Se distribuyen tambien variantes de 4B (basada en Gemma) y un modelo legacy de 9B basado en Qwen3.5-9B.

## Capacidades

- Reescritura de texto generado por IA para reducir marcas estilisticas reconocibles, con el objetivo declarado de eliminar marcas de agua de IA textuales.
- Transferencia de estilo factual: modifica vocabulario, sintaxis y ritmo preservando nombres, fechas, porcentajes, listas y relaciones logicas.
- Multilingue: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Modo API orientado a preservacion exacta de numeros y listas en textos estructurados (documentos y listas, N=18 en la evaluacion del autor).
- Generacion de texto conversacional, compatible con endpoints de inferencia en Hugging Face.
- Formato GGUF con Modelfile incluido para Ollama y llama.cpp, y soporte de LM Studio.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Edicion de contenido editorial: redactar borradores con un modelo grande y pasarlos por AI Text Humanizer 12B para eliminar el registro generico antes de publicacion, manteniendo cifras y citas intactas mediante el modo con preservacion de datos.
- Reescritura de informes tecnicos en varios idiomas: un mismo documento en espanol, frances, aleman o portugues puede homogeneizarse estilisticamente con un unico modelo de 11,9B, al estar cubiertos esos idiomas de forma nativa.
- Limpieza de documentacion interna generada por LLM: reduces la deteccion como contenido sintetico en wikis y portales internos sin recortar informacion factual, una alternativa cuando la plantilla corporativa penaliza textos sospechosos de autoria automatizada.
- Procesado de listas y tablas descriptivas en pipelines API: con la preservacion exacta de numeros y listas (100% declarado en N=18), es adecuado para reescribir descripciones de inventario, fichas de producto o extrasjeros sin riesgo de alterar identificadores numericos.
- Herramientas de escritura asistida integradas en productos: el GGUF Q4_K_M de 6,9 GiB cabe en una GPU de consumo de 10-12 GB y se inserta via Ollama o llama.cpp en una API local que reescribe las respuestas de un modelo comercial antes de mostrarlas al usuario.
- Investigacion sobre deteccion y evasion de marcas de agua: el repositorio y el dataset `ai-text-humanizer-bench` permiten medir tasas de deteccion de clasificadores como GPTZero sobre textos reescritos, util para estudiar robustez de detectores.
- Normalizacion de estilo en datasets de entrenamiento: homogeneizar la voz de miles de documentos antes de construir un corpus de afinamiento multilingue.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (todos con `verified: false`, es decir, resultados autoevaluados):

| Metrica | Dataset / configuracion | Valor |
|---|---|---:|
| Non-EN Bidirectional NLI (mDeBERTa-v3), exactitud | RAIW 28-Text H2H + 18-Doc Multilingual API Suite (v11) | 99,1 % |
| API-Mode Exact Numeric & List Preservation (N=18), exactitud | RAIW ... (v11), modo API | 100,0 % |
| Live GPTZero 5.0b Human Rate (real long posts & blogs, N=12), exactitud | GPTZero 5.0b en produccion | 50,0 % |

La tasa de deteccion humana del 50% en GPTZero 5.0b es el dato mas relevante y el mas limitado: la mitad de los textos largos seguia clasificandose como generados por IA. No hay comparaciones publicadas con MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- Q4_K_M (4 bits, 6,9 GiB en disco): 10 GB o mas de RAM o VRAM segun el autor; cabe con holgura en GPU de consumo de 12 GB (RTX 3060 12GB, RTX 4070, RTX 4070 Ti) y queda justo en GPU de 8 GB, donde el autor recomienda la variante de 4B.
- Q8_0 (8 bits, 11,8 GiB en disco): 16 GB o mas de RAM o VRAM; cabe en RTX 4080, RTX 4090, RTX 5080 y tarjetas de 16-24 GB.
- Para lotes o contextos largos conviene ademas el presupuesto de KV cache, cuyo tamano no puede calcularse porque el contexto maximo no se documenta.
- GPU de mayor tamano (A100 40/80GB, H100) solo aportan throughput, no son necesarias en inferencia a un usuario.
- Despliegue: Ollama (`ollama run wiltodelta/ai-text-humanizer` o `hf.co/wiltodelta/ai-text-humanizer:Q4_K_M`), llama.cpp, LM Studio y, en Mac Apple Silicon, la publicacion MLX 4-bit; en Hugging Face Space con ZeroGPU hay demo.
- Tambien puede ejecutarse en CPU por memoria (10-16 GB), con una latencia por token sustancialmente mayor; no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| wiltodelta/ai-text-humanizer (este modelo) | 11,9B | no disponible | Apache-2.0 | GGUF en HF, Ollama, LM Studio, demo Space | Especializado en reescritura/humanizacion factual multilingue |
| wiltodelta/raiw-text-rewriter-4b | ~4B (no detallado) | no disponible | no disponible | HF (variante compacta del mismo autor) | Pensado para equipos con 8 GB; menos capacidad de reescritura, segun el autor usar con borradores cortos |
| wiltodelta/raiw-text-rewriter-9b | ~9B (basado en Qwen3.5-9B) | no disponible | no disponible | HF (variante legacy) | Se mantiene solo para reproducir evaluaciones antiguas |
| Gemma-4-12B-it (base) | 12B | no disponible | Apache-2.0 | HF | Modelo general; ninguna documentacion disponible sobre transferencia de estilo |

No se han identificado comparativas publicadas frente a otras familias dedicadas a humanizacion de texto, por lo que la comparacion con modelos generales no es aplicable con datos.

## Limitaciones y advertencias

- Todos los resultados de benchmark son autoevaluados (`verified: false`) y proceden de suites propias del autor; no hay evaluacion independiente.
- La tasa de evasion de GPTZero 5.0b fue del 50% en 12 piezas largas: la mitad siguio siendo detectada, de modo que no garantiza pasar detectores.
- La reescritura puede alterar el significado aunque se conserven los numeros, tal como advierte la propia model card: el ejemplo de "required a second review" frente a "already had the second review" ilustra un cambio de significancia.
- Uso dual: la etiqueta `ai-watermark-removal` y el objetivo declarado de eliminar marcas de agua pueden entrar en conflicto con politicas de plataformas y con normativas de transparencia sobre contenido generado por IA (por ejemplo, obligaciones de etiquetado del AI Act). El uso responsable del modelo exige cumplir con estas obligaciones.
- No hay informacion sobre sesgos, toxicidad, temperatura recomendada ni contextos maximos; el contexto es un parametro critico que no esta documentado, lo que dificulta planificar textos largos.
- La cuantizacion Q4_K_M reduce la precision; para tareas sensibles a fidelidad de datos conviene validar salidas o usar Q8_0.
- La licencia Apache-2.0 permite uso comercial, pero las licencias de los repos derivados (4B, 9B y MLX) no aparecen en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/ai-text-humanizer
- Pesos completos bf16 y benchmarks: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Variante 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Variante legacy 9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Version MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Demo en browser (ZeroGPU): https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Leaderboard interactivo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Dataset de benchmark: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Repositorio principal en GitHub: https://github.com/wiltodelta/ai-text-humanizer
- Herramienta relacionada: https://github.com/wiltodelta/remove-ai-watermarks
- Registro en Ollama: https://ollama.com/wiltodelta/ai-text-humanizer
- Pagina del proyecto: https://wiltodelta.com/projects/ai-text-humanizer/
- Sitio del proyecto: https://raiw.cc
- Autor: https://wiltodelta.com/
