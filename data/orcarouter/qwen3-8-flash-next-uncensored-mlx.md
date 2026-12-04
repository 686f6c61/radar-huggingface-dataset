# orcarouter/Qwen3.8-Flash-Next-Uncensored-MLX

## Resumen

Qwen3.8-Flash-Next-Uncensored-MLX es una versión cuantizada a 4 bits en formato MLX del modelo Qwen3.8-Flash-Next, publicada por orcarouter. Se trata de un modelo de lenguaje y visión de tipo Mixture-of-Experts con 177.392.830.611 parámetros totales, derivado del modelo base Qwen/Qwen3.8-Flash-Next mediante un proceso de "abliteration" (eliminación de las capas de rechazo alineadas) que da lugar a una variante sin censura orientada a red-teaming y evaluación de seguridad.

La ficha del repositorio lo etiqueta como image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, con soporte declarado de function calling, razonamiento y multi-token prediction (MTP). La cuantización MLX y la orientación a Apple Silicon lo hacen relevante para desarrolladores que quieren ejecutar localmente en hardware de Apple un modelo de gran tamaño que de otro modo requeriría infraestructura de servidor.

El acceso está restringido en Hugging Face: es necesario aceptar condiciones antes de descargar los pesos. La licencia declarada es Apache 2.0, aunque la naturaleza "uncensored" del modelo implica consideraciones adicionales de uso responsable que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capacidades de visión; etiquetado qwen4_exp en el repo |
| Parametros totales | 177.392.830.611 (~177,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base se sirve con 262K contexto según la página de Ollama de orcarouter, pero no se confirma para esta variante) |
| Tipos de cuantizacion | 4 bits en formato MLX (etiqueta 4-bit); no se detallan otras variantes en la información disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers), cuantización MLX |
| Modelo base | Qwen/Qwen3.8-Flash-Next (variante cuantizada del mismo) |
| Tamaño del repositorio | 621,7 GB |
| Acceso | restringido (gated) |
| Descargas / likes | 365 / 90 |
| Fecha de creación | 2026-08-26 |
| Última actualización | 2026-12-02 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un Mixture-of-Experts con capacidades de visión (pipeline image-text-to-text) y que incorpora multi-token prediction (MTP), una técnica de decodificación especulativa que permite predecir varios tokens por paso para acelerar la inferencia. El tag qwen4_exp sugiere una arquitectura experimental de la familia Qwen 4, aunque no se dispone de detalles sobre el número de expertos, el ratio de activación ni la composición del dataset de entrenamiento.

No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF o DPO. La variante "Uncensored" se ha obtenido presumiblemente mediante abliteration sobre el modelo base Qwen3.8-Flash-Next, un proceso que modifica los pesos para eliminar la dirección de rechazo aprendida durante el alineamiento; no se detalla la metodología exacta ni el impacto en las capacidades originales. La cuantización a 4 bits en MLX es una conversión posterior para ejecución en Apple Silicon.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imágenes (image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Razonamiento multi-paso, con soporte declarado de modo de razonamiento (reasoning) y etiquetas think.
- Function calling / tool calling, lo que permite integración con APIs y agentes.
- Razonamiento agéntico multi-paso.
- Multi-token prediction (MTP) para acelerar la generación.
- Comportamiento sin censura: ausencia de rechazos alineados, orientado a red-teaming y pruebas de seguridad.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al carecer de capas de rechazo, sirve para generar prompts adversarios y estudiar cómo responden sistemas alineados frente a entradas maliciosas, así como para construir datasets de ataques.
- Investigación sobre alineamiento y abliteration: comparar las respuestas de esta variante con las del modelo base Qwen3.8-Flash-Next permite medir cuantitativamente qué capacidades y salvaguardas se pierden o modifican tras el proceso.
- Inferencia local en Apple Silicon: la cuantización MLX de 4 bits permite ejecutar un MoE de ~177 mil millones de parámetros en equipos Mac con memoria unificada amplia, sin depender de GPUs de centro de datos.
- Asistente multimodal en escritorio: al aceptar imágenes y texto, puede usarse para tareas de análisis de capturas, documentos escaneados o gráficos dentro de flujos locales.
- Automatización con tool calling: integración en pipelines donde el modelo decida qué función invocar (consultas a bases de datos, llamadas a APIs internas) gracias a su soporte de function calling.
- Generación de contenido sin restricciones editoriales: para investigación creativa o periodística donde los filtros de rechazo interfieren con temas sensibles legítimos, siempre con revisión humana.
- Evaluación comparativa de gateways: la página de orcarouter indica que los mismos pesos se sirven en OrcaRouter tras un endpoint compatible con OpenAI, útil para comparar latencia y calidad entre despliegue local y servicio gestionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: con 177,4 mil millones de parámetros en 4 bits, el peso ronda los 88-90 GB, más overhead de contexto y activaciones; se recomienda un mínimo de ~100-110 GB de memoria disponible.
- Hardware objetivo: Apple Silicon con memoria unificada grande (Mac Studio M2/M3 Ultra con 128 GB o 192 GB, o MacBook Pro con 128 GB). La etiqueta mlx y apple-silicon confirman esta orientación.
- GPUs NVIDIA: no es el formato nativo; para A100/H100 sería necesario reconvertir a otro formato (por ejemplo, GGUF o pesos transformers en bf16/fp16), lo que multiplicaría los requisitos de memoria (unos 355 GB en bf16).
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) ni en GPUs consumer convencionales; solo en configuraciones con memoria unificada muy alta.
- Opciones de despliegue: MLX (mlx-lm / mlx-vlm) para Apple Silicon; el repo declara compatibilidad con endpoints (endpoints_compatible) y librería transformers. Para otras plataformas, llama.cpp, vLLM o TGI requerirían conversión previa de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-MLX (este) | ~177,4 B (MoE) | no disponible | Apache 2.0 | Hugging Face, acceso restringido |
| Qwen/Qwen3.8-Flash-Next (base) | ~177,4 B (MoE) | 262K según referencia de orcarouter | Apache 2.0 | Hugging Face |
| orcarouter/Qwen3.8-27B-Uncensored | 27 B | 262K | no disponible | Ollama y OrcaRouter |

La comparación se limita a variantes de la misma familia porque no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de terceros en la información proporcionada. El modelo base ofrece el mismo tamaño con alineamiento intacto y contexto de 262K; la variante de 27B es una opción mucho más ligera para despliegue en hardware modesto.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido dañino, ilegal o explícitamente violento; no debe desplegarse en producción orientada a usuarios finales sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser una variante modificada, la fiabilidad factual puede diferir de la del modelo base.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado.
- Contexto: no se confirma la longitud de contexto efectiva de esta variante cuantizada; la referencia de 262K corresponde al modelo servido en OrcaRouter, no necesariamente a esta conversión MLX.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador; conviene revisar las condiciones de acceso restringido del repo.
- Cuantización 4-bit: degradación esperada de calidad frente a los pesos originales, especialmente en tareas de razonamiento y código.
- Formato MLX: no es directamente portable a ecosistemas CUDA sin reconversión.
- Sin datos de benchmarks: no es posible comparar su rendimiento de forma objetiva con alternativas.
- El repositorio ocupa 621,7 GB, lo que exige espacio en disco considerable incluso para descargar la variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- Documentación de OrcaRouter: https://docs.orcarouter.ai/introduction
- Obtención de API key de OrcaRouter: https://docs.orcarouter.ai/getting-started/get-api-key
- Variante relacionada en Ollama: https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
