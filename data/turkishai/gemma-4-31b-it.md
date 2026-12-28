# turkishai/gemma-4-31B-it

## Resumen
`turkishai/gemma-4-31B-it` es un repositorio de Hugging Face publicado por la cuenta turkishai que aloja una copia de los pesos del modelo `google/gemma-4-31B-it`. No es un desarrollo propio de turkishai: la propia model card aclara que su contribución se limita al ejemplo y las imágenes de demostración, y que los pesos pertenecen a Google DeepMind. Que esta ficha corresponda a un repo derivado importa, porque la licencia y las capacidades descritas apuntan a una adjudicación dudosa respecto al modelo de referencia.

El modelo base, Gemma 4 31B, es el mayor de la familia Gemma 4 de Google DeepMind, con arquitectura multimodal de entrada texto-imagen (audio en las variantes pequeñas) y salida de texto, ventana de contexto configurable de hasta 256K tokens, modos de razonamiento y soporte nativo de llamadas a funciones. Google lo publica oficialmente bajo su licencia propietaria de Gemma 4 en `google/gemma-4-31B-it`, con soporte en más de 140 idiomas. El repo tiene 31.273.088.876 parámetros de pesos, ocupa 62,6 GB y registra 46 descargas y 0 likes en el momento de la consulta.

La relevancia de esta ficha es práctica para ingeniería: sirve para evaluar un modelo grande (31B densos o equivalentes) de razón multimodal con despliegue local o en servidores de GPU, y para detectar una discrepancia importante de licencia entre el repo derivado (`apache-2.0`) y el modelo original de Google (`Gemma 4 license`). Cualquier uso en producción debería validarse directamente con el repositorio `google/gemma-4-31B-it`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (texto e imagen), con decodificación y modos de razonamiento configurables según la familia Gemma 4 |
| Parámetros totales | 31.273.088.876 (pesos) |
| Parámetros activos | No aplica (no se indica variante MoE en este repo) |
| Longitud de contexto | Hasta 256K tokens según el modelo base publicado por Google |
| Tipos de cuantización | No disponible en la información del repo; safetensors en `bfloat16`/equivalente por tamaño (62,6 GB) |
| Idiomas soportados | Más de 140 idiomas en el modelo base según la documentación de Gemma 4; no lista explícita en este repo |
| Licencia | `apache-2.0` declarada en el repo; el modelo base indica `Gemma 4 license` |
| Formato de pesos | `safetensors`, librería `transformers` |
| Pipeline | `image-text-to-text` |
| Modelo base | `google/gemma-4-31B` (finetune IT) |
| Repo en el Hub | 62,6 GB, 31.273.088.876 parámetros, 46 descargas, 0 likes |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Gemma 4 de Google DeepMind, formada por cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B) que combinan arquitecturas densas y Mixture-of-Experts. Gemma 4 introduce modos de razonamiento configurables, multimodalidad extendida (texto e imagen con soporte de aspect ratio y resolución variable en todos los modelos, además de vídeo y audio nativo en E2B, E4B y 12B), ventanas de contexto de 128K para modelos pequeños y 256K para medianos y grandes, soporte nativo para el rol de sistema y mejoras destacadas en benchmarks de código y capacidades de agentes con function calling nativo.

El repo `turkishai/gemma-4-31B-it` no publica datos propios sobre datos de entrenamiento, número de tokens, composición del dataset, proceso de ajuste fino de instrucciones o si se aplicó RLHF/DPO. La model card se limita a remitir al informe técnico de Gemma 4 (`arxiv:2607.02770`) y a mantener los pesos del modelo `google/gemma-4-31B-it` como fuente de autoridad. Tampoco documenta cuantizaciones oficiales ni longitudes de contexto efectivas verificadas para este repo derivado.

## Capacidades
- Generación de texto multimodal: entiende texto e imagen en la misma entrada y produce texto como salida (`image-text-to-text`).
- Razonamiento con modos de pensamiento configurables, según la documentación del modelo base.
- Resolución de preguntas sobre imágenes, lectura de diagramas y esquemas, tal como demuestra el ejemplo de la model card sobre esquemas de líneas de tranvía.
- Capacidades de codificación y de agentes autónomos mejoradas respecto a la versión anterior de la familia, con `function calling` nativo.
- Soporte de contexto largo de hasta 256K tokens en modelos medianos y grandes (según la familia).
- Multilingüismo amplio en el modelo base: más de 140 idiomas.
- Soporte nativo del rol `system` en la conversación.
- Vídeo y audio: soportado nativamente en las variantes E2B, E4B y 12B; no se indica soporte de audio en esta variante 31B.
- Modos de razonamiento con etiquetas think (según la model card del modelo base).

## Casos de uso
- Análisis de diagramas y planos técnicos: lectura de esquemas de transporte, planos de planta, diagramas de flujo y esquemas de red usando la entrada multimodal texto-imagen y el razonamiento multi-paso; el ejemplo de la propia model card resuelve qué línea y transbordo usar entre dos estaciones a partir de la imagen.
- Atención al cliente multimodal: conversaciones multi-turno con contexto largo (hasta 256K tokens) e inclusión de capturas o fotos enviadas por el usuario para resolución de incidencias.
- Automatización de agentes y pipelines: aprovechamiento de `function calling` nativo para que el modelo invoque herramientas y APIs en flujos multi-paso, útil en orquestadores tipo LangGraph, AutoGen o agentes de operaciones.
- Generación y revisión de código asistida: el modelo base presume mejoras notables en benchmarks de código y con soporte de system prompt nativo permite fijar roles técnicos y guías de estilo para pipelines de revisión de pull requests.
- Extracción y documentación de pantallas o documentos: el pipeline `image-text-to-text` permite tomar una captura de UI o una página escaneada y generar descripciones o resúmenes estructurados como primer paso de OCR asistido.
- Investigación en visión por computador: uso como base para preguntas visuales y evaluación con datasets turcos de razonamiento visual (la model card enlaza `Berkesule/Turkish-Visual-Reasoning-Dataset`), y como referencia de reproducción de un modelo de 31B en infraestructura de laboratorio.
- Asistente local de propósito general en servidor: con 62,6 GB de pesos en `bfloat16`, es factible desplegarlo en nodos GPU únicos para tareas internas de resumen, generación y razonamiento bilingüe.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repo no incluye tabla de resultados de MMLU, HumanEval, GSM8K ni similares; únicamente los tags del Hub marcan `eval-results`, sin datos numéricos en la model card consultada. Para cifras de la familia, habría que consultar el informe técnico de Gemma 4 (`arxiv:2607.02770`) y la página del modelo oficial `google/gemma-4-31B-it`.

## Requisitos de hardware
- VRAM para inferencia: pesos de 31,27B en `bfloat16` ocupan aproximadamente 62,6 GB (el tamaño exacto del repo). La inferencia en `float16`/`bfloat16` requiere un mínimo de 64-70 GB de VRAM con overhead de KV cache; con cuantización de 8 bits, en torno a 32-35 GB; con cuantización de 4 bits, aproximadamente 18-20 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB y A100 40 GB con cuantización 8 bits o inferencia con KV cache muy reducida. Para `bfloat16` completo, una sola H100 80 GB es la opción directa; multi-GPU con tensor parallelism vía vLLM o TGI si se quiere contexto largo.
- GPUs de consumo: en RTX 4090 (24 GB) solo cabría con cuantización de 4 bits y contexto reducido; con 8 bits no cabe. En GPUs consumer de 16 GB no es razonable para uso estable.
- Despliegue: `transformers` (librería del repo), vLLM, TGI, llama.cpp/GGUF (si se generan cuantizaciones propias, no publicadas en el repo), Ollama (mediante GGUF derivado). El tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles. No hay mediciones publicadas en la información proporcionada; para 31B en H100 80 GB es habitual esperar decenas de tokens por segundo por petición, pero no es un dato del repo y no debe tomarse como cifra oficial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/gemma-4-31B-it` | 31,27B | Hasta 256K (base) | Texto + imagen | `apache-2.0` en repo / `Gemma 4 license` en el base | Hugging Face (46 descargas) |
| `google/gemma-4-31B-it` | 31,27B | Hasta 256K | Texto + imagen | Gemma 4 license (Google) | Hugging Face, fuente oficial |
| `google/gemma-4-26B-A4B` | 26B totales / 4B activos (MoE) | 256K | Texto + imagen (+ vídeo/audio en variantes pequeñas) | Gemma 4 license | Hugging Face |
| `google/gemma-4-12B` | 12B | 256K | Texto + imagen, vídeo y audio | Gemma 4 license | Hugging Face |

Nota: las variantes 26B-A4B y 12B son de la misma familia y comparten licencia y documentación de Google. Alternativas de otros proveedores (Llama, Qwen, Mistral) en el rango 30B requieren datos que no se han consultado aquí, por lo que se indican como no disponibles.

## Limitaciones y advertencias
- Discrepancia de licencia: el repo declara `apache-2.0` y enlaza a `ai.google.dev/gemma/docs/gemma_4_license`. El modelo base es de Google DeepMind y su licencia es la de Gemma 4. Cualquier uso comercial debe basarse en la licencia del modelo oficial, no en la del repo derivado.
- Repo derivado de terceros: la model card indica que los pesos son los de `google/gemma-4-31B-it` y que turkishai solo aportó ejemplos e imágenes. No hay garantía de verificación de integridad de los pesos desde el repo.
- Riesgo de alucinación: como todo modelo de lenguaje de 31B sin datos de benchmarks publicados en este repo, no hay evidencia específica de fiabilidad en dominios sensibles; en tareas críticas requiere validación humana y RAG.
- Sin resultados de benchmarks en la información disponible; no se puede comparar rendimiento real frente a versiones anteriores sin acudir al informe técnico de Gemma 4.
- Idiomas: el modelo base soporta más de 140 idiomas, pero este repo no publica la lista ni métricas por idioma; no hay datos propios para turco o castellano.
- Capacidades de vídeo y audio: según la documentación de la familia, el audio nativo está solo en E2B, E4B y 12B; esta variante 31B no se describe con audio.
- Requisitos de hardware elevados para uso en local: 62,6 GB en pesos a precisión completa excluye GPUs de consumo sin cuantización.
- Información de entrenamiento y datos de ajuste ausente en el repo: no se documenta si hubo RLHF, DPO ni composición del corpus.
- Baja actividad del repo (0 likes, 46 descargas en 3 días desde su creación): uso en producción muy arriesgado sin validación exhaustiva.

## Enlaces
- Repo Hugging Face: https://huggingface.co/turkishai/gemma-4-31B-it
- Modelo base oficial: https://huggingface.co/google/gemma-4-31B-it
- Modelo preentrenado base: https://huggingface.co/google/gemma-4-31B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Página de Google DeepMind sobre Gemma: https://deepmind.google/models/gemma/
- Tarjeta de demostración de turkishai: https://turkishai-blog.static.hf.space/kartlar/gemma-4-31b-it.html
- Artículo relacionado de turkishai: https://turkishai-blog.static.hf.space/posts/belge-ocr-sablon.html
- Todos los modelos de turkishai: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de razonamiento visual turco: https://huggingface.co/datasets/Berkesule/Turkish-Visual-Reasoning-Dataset
- Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
