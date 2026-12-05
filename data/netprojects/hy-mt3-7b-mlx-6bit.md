# netprojects/Hy-MT3-7B-MLX-6bit

## Resumen

Hy-MT3-7B-MLX-6bit es una conversión a formato MLX del modelo de traducción multilingüe tencent/Hy-MT3-7B, publicada por NetProjects (Internet Projects Ltd) para su ejecución nativa en Apple Silicon. El modelo original es la variante intermedia de la familia Hy-MT3 de Tencent, presentada el 24 de noviembre de 2026 junto a las versiones de 1,8B y 30B-A3B. Se trata de un transformer denso de 32 capas con 7.504.568.320 parámetros, especializado en traducción automática entre aproximadamente 100 idiomas y dialectos.

La relevancia de esta conversión concreta radica en que permite ejecutar un modelo de traducción de 7B en un Mac con 16 GB de memoria unificada, manteniendo una fidelidad del 100% en el siguiente token respecto al modelo bf16 original según las pruebas del autor de la conversión. El repositorio ocupa 6,1 GB y utiliza cuantización afina de 6 bits con grupo de tamaño 64.

Frente a la generación anterior (Hy-MT2), Tencent reporta mejoras del 43% en menos errores de traducción, 74% menos omisiones o adiciones y 40% menos errores de seguimiento de instrucciones sobre datos reales. El modelo está pensado tanto para despliegue en servidor como para uso local en hardware de consumo, y su licencia Apache-2.0 facilita la integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense), 32 capas |
| Parámetros totales | 7.504.568.320 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Entradas de hasta ~8K tokens; hasta 4096 tokens nuevos de salida (recomendación de Tencent) |
| Tipos de cuantización | 6 bits afina (grupo 64) en este repo; existen builds de 4 y 8 bits del mismo autor |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas minoritarias chinas, 64 nuevos como griego, rumano, húngaro, lenguas nórdicas y bálticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32 capas con arquitectura identificada como `hunyuan_v1_dense`, la misma familia técnica que los modelos Hunyuan de Tencent. La variante de 7B se sitúa entre el modelo on-device de 1,8B y el flagship 30B-A3B (este último con arquitectura MoE). No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; el informe técnico referenciado (arXiv 2611.27673) debería contener esos detalles.

La conversión a MLX se realizó con mlx-lm (versión 0.32.2 o superior) a partir de la revisión `f83bea8` del repositorio original. El autor verificó la integridad SHA-256 de todos los ficheros fuente y comparó la salida del modelo cuantizado con el bf16 posición a posición: el build de 6 bits coincide en el 100,0% de los 217 tokens generados en 10 prompts de prueba (griego, chino, japonés, alemán, francés, español, árabe, ruso, y griego/chino a inglés). El build de 8 bits alcanza el 99,5% y el de 4 bits el 97,7%.

## Capacidades

- Traducción automática multilingüe entre aproximadamente 100 idiomas y dialectos, incluyendo pares poco frecuentes (griego, rumano, húngaro, lenguas nórdicas y bálticas).
- Traducción con listas de terminología: plantillas de prompt que fijan equivalencias tipo "`term` translates to `translation`".
- Traducción con estilo requerido y preferencias personales especificadas en el prompt.
- Traducción preservando delimitadores y datos estructurados (JSON, XML).
- Seguimiento de instrucciones de formato: puede limitarse a emitir solo el resultado traducido sin explicaciones adicionales.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de generación con parámetros de muestreo recomendados (temperatura 0,7, top_p 0,6, top_k 20, repetition penalty 1,05).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Traducción de documentación técnica en local: un desarrollador puede traducir ficheros Markdown o README entre idiomas europeos y asiáticos sin enviar contenido a servicios en la nube, ejecutando el modelo en un Mac de 16 GB con `mlx_lm.generate`.
- Localización de aplicaciones con glosario fijo: usando las plantillas de terminología de Tencent, se puede forzar que términos de dominio (por ejemplo, nombres de API o conceptos de negocio) se traduzcan siempre igual, lo que reduce la posrevisión en pipelines de localización.
- Traducción de datos estructurados: el soporte de JSON y XML con preservación de delimitadores permite traducir ficheros de recursos i18n o respuestas de API sin romper el esquema.
- Asistencia a la traducción en editor: integrado mediante el servidor compatible con OpenAI (`mlx_lm.server`), se puede conectar a plugins de editores o herramientas CAT que consuman la API de chat completions.
- Procesamiento por lotes en estaciones de trabajo Apple: con 6,1 GB de pesos y memoria unificada de 16 GB o más, se pueden encadenar traducciones de documentos largos por fragmentos de hasta 8K tokens de entrada.
- Prototipado de productos de traducción: al ser Apache-2.0 y ejecutable en hardware de consumo, sirve para validar calidad de traducción en un idioma objetivo antes de escalar al modelo 30B-A3B o a infraestructura GPU.
- Traducción de correspondencia y textos administrativos: la reducción reportada del 74% en omisiones y adiciones respecto a Hy-MT2 es relevante en textos donde perder una frase cambia el significado legal o contractual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible. Los únicos datos cuantitativos aportados por el autor de la conversión son las pruebas de fidelidad de cuantización:

| Build | Tamaño | Coincidencia de siguiente token con bf16 | Smoke test de traducción | Memoria Mac sugerida |
|---|---|---|---|---|
| 4 bits | 4,2 GB | 97,7% | 10/10 | 16 GB+ |
| 6 bits (este repo) | 6,1 GB | 100,0% | 10/10 | 16 GB+ |
| 8 bits | 8,0 GB | 99,5% | 10/10 | 16 GB+ |

Las métricas de coincidencia se calcularon sobre 217 posiciones generadas en 10 prompts (greedy, hasta 128 tokens). El smoke test considera superado un prompt cuando la salida no está vacía y está en el idioma o escritura de destino. Tencent reporta, frente a Hy-MT2, un 43% menos de errores de traducción, un 74% menos de omisiones o adiciones y un 40% menos de errores de seguimiento de instrucciones, pero sin cifras absolutas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 6,1 GB de pesos; el autor sugiere un Mac con 16 GB o más para dejar margen a macOS y a prompts largos. Documentos extensos requieren más memoria.
- GPU Apple Silicon: probado en un MacBook Pro M5 Max de 128 GB; cualquier Mac con 16 GB de memoria unificada debería poder ejecutarlo según la tabla del autor (Mac de 16 GB → build de 6 bits).
- GPU dedicadas: al ser un formato MLX, no está pensado para CUDA. Para GPUs NVIDIA habría que usar los pesos originales de Tencent en safetensors con vLLM o TGI.
- Despliegue: `mlx_lm.generate` (CLI), API Python con `mlx_lm.load`/`generate`, y servidor compatible con OpenAI mediante `mlx_lm.server --port 8000`. Requiere mlx-lm >= 0.32.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-MLX-6bit (este) | 7,5B denso | ~8K entrada | ~100 | Apache-2.0 | MLX, Apple Silicon |
| tencent/Hy-MT3-7B (original) | 7,5B denso | ~8K entrada | ~100 | Apache-2.0 | safetensors, GPU |
| Hy-MT3-30B-A3B (flagship) | 30B MoE (A3B) | no disponible | ~100 | Apache-2.0 | MLX (4/6/8 bits) y original |
| Hy-MT3-1.8B (on-device) | 1,8B | no disponible | ~100 | Apache-2.0 | MLX (4/8 bits) |

La comparación con modelos de traducción de otros fabricantes (NLLB, SeamlessM4T, Tower, etc.) no está disponible en la información proporcionada, por lo que no se ofrecen cifras de rendimiento cruzadas.

## Limitaciones y advertencias

- Modelo especializado en traducción: no está diseñado como modelo generalista de razonamiento, código o matemáticas; su uso fuera de tareas de traducción puede dar resultados pobres.
- Ventana de contexto limitada: entradas de hasta ~8K tokens y hasta 4096 tokens nuevos de salida según la recomendación de Tencent; documentos más largos deben fragmentarse.
- Riesgo de alucinación y de omisiones en textos muy largos o con terminología muy específica; las métricas de mejora son relativas a Hy-MT2, no garantías absolutas.
- Sesgos: no se documentan en la información disponible sesgos específicos por idioma, género o dominio; conviene auditar la calidad en los pares de idiomas de interés antes de producción.
- Idiomas: aunque se anuncian ~100 idiomas, la calidad puede variar mucho entre pares; los 64 idiomas nuevos no tienen métricas públicas en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el fichero LICENSE.txt es el de Tencent sin modificar y el NOTICE describe la conversión; se debe citar el trabajo original de Tencent.
- Formato MLX: este repo no es portable a CUDA ni a llama.cpp directamente; para GPUs NVIDIA hay que usar los pesos originales.
- No afiliado a Tencent: la conversión la publica NetProjects (Internet Projects Ltd), que no tiene relación con Tencent.
- Sin system prompt por defecto: Tencent indica que no hay system prompt predeterminado, por lo que las instrucciones de formato deben incluirse en el mensaje de usuario.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Modelo base original: https://huggingface.co/tencent/Hy-MT3-7B
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build de 1,8B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build de 1,8B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Build de 30B-A3B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build de 30B-A3B en 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 30B-A3B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Perfil del autor de las conversiones: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
- Informe técnico de Tencent: arXiv 2611.27673
