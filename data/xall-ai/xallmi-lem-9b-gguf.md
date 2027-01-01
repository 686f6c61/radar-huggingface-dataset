# Xall-AI/XaLLmi-LeM-9B-GGUF

## Resumen

XaLLmi-LeM-9B-GGUF es una cuantización en formato GGUF de un modelo de lenguaje de 9.000 millones de parámetros derivado de Qwen/Qwen3.5-9B. Lo publica el usuario Xall-AI en Hugging Face bajo licencia Apache 2.0, con soporte para inglés y ruso, y está pensado para su uso con llama.cpp y entornos compatibles con la API de OpenAI.

El modelo se distribuye como pesos cuantizados de tipo denso, con un repositorio de 11,3 GB que incluye varias cuantizaciones (la model card menciona explícitamente una variante Q4_K_M de 5,64 GB). La model card también describe un perfil extendido con escalado YaRN 2× sobre una ventana original de 262.144 tokens y un objetivo de 524.288 tokens, aunque advierte que dicha configuración no garantiza la precisión de recuperación ni la velocidad de generación a esas longitudes.

Su relevancia actual radica en que permite ejecutar localmente un modelo de 9B en hardware de consumo mediante cuantización GGUF, con compatibilidad con endpoints OpenAI, herramienta habitual en pipelines de inferencia local. No obstante, la propia model card reconoce que las evaluaciones históricas (41/48 en un conjunto de preguntas) no están verificadas contra el GGUF público actual, por lo que no debe asumirse un rendimiento validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Original 262.144 tokens; perfil extendido con YaRN 2× hasta 524.288 tokens (no verificado en recuperación) |
| Tipos de cuantizacion | GGUF; se menciona Q4_K_M (5,64 GB); el resto no disponible. Uso de imatrix |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros. Según la model card, la adaptación fue realizada por Aperfold a partir de una derivada de Huihui (huihui-ai/Huihui-Qwen3.5-9B-abliterated), lo que sugiere que el modelo base ha pasado por un proceso de "abliteration" (eliminación de mecanismos de rechazo) antes de la cuantización. El resultado se exporta en formato GGUF con cuantización Q4_K_M.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. La model card menciona el uso de escalado YaRN 2× para extender el contexto, pero no detalla innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento de múltiples pasos y modo "thinking" (la model card menciona modos de razonamiento y "checked mode" en evaluaciones históricas).
- Soporte de la API compatible con OpenAI mediante llama-server, lo que facilita la integración en aplicaciones existentes.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Cuantización GGUF para ejecución local con llama.cpp.
- Capacidad de contexto extendido mediante YaRN (hasta 524.288 tokens en configuración nominal, sin garantía de precisión).
- No se documentan capacidades de visión, audio ni tool calling/function calling en la información disponible.

## Casos de uso

- **Inferencia local en estación de trabajo**: ejecutar un modelo de 9B en GPU de consumo (por ejemplo, RTX 4090) mediante llama.cpp con cuantización Q4_K_M (5,64 GB), manteniendo los datos en local y sin depender de APIs externas.
- **Asistente conversacional multilingüe inglés-ruso**: desplegar un chat con llama-server exponiendo un endpoint OpenAI-compatible (`http://127.0.0.1:11435/v1`) para integrarlo en aplicaciones web o clientes existentes.
- **Procesamiento de documentos largos con contexto extendido**: usar el perfil YaRN 2× para tareas de resumen o extracción sobre textos muy largos, asumiendo que la precisión de recuperación a 524.288 tokens no está verificada y debe validarse empíricamente.
- **Prototipado de pipelines de IA generativa**: aprovechar la compatibilidad con la API de OpenAI para sustituir llamadas a servicios en la nube por inferencia local durante el desarrollo, reduciendo costes y latencia de red.
- **Evaluación de modelos "abliterated"**: investigar el comportamiento de un modelo sin mecanismos de rechazo para estudiar sesgos, seguridad y utilidad en tareas de red teaming controlado.
- **Despliegue en entornos con restricciones de red**: servir el modelo en infraestructura aislada (on-premise) gracias a la distribución GGUF y a la licencia Apache 2.0, sin necesidad de conexión a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks verificados en la información disponible. La model card menciona evaluaciones históricas (21/24 + 20/24 = 41/48 en un conjunto de 48 preguntas, y 12/24 de una variante "Fast"), pero explícitamente advierte que esos registros no tienen un vínculo verificado con el GGUF público actual y no pueden sustentar una puntuación de la versión actual. Tampoco se publican resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- **VRAM estimada**: para la cuantización Q4_K_M (5,64 GB), se requiere aproximadamente 6-7 GB de VRAM para cargar los pesos, más memoria para la caché KV según la longitud de contexto.
- **GPU recomendadas**: RTX 4090 (24 GB) permite cargar el modelo con contexto amplio; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) son suficientes para contexto moderado. Para contextos muy largos (cientos de miles de tokens) se necesitarían GPUs de datacenter como A100 80 GB o H100.
- **Consumer GPU**: sí, cabe en GPUs de consumo con 8 GB o más de VRAM usando Q4_K_M y contexto reducido (el ejemplo de la model card usa `-c 8192`).
- **Opciones de despliegue**: llama.cpp (llama-server), y por compatibilidad GGUF, herramientas como Ollama o LM Studio (no confirmadas explícitamente en la información). El repositorio incluye un manifiesto SHA256SUMS para verificar integridad.
- **Latencia y throughput**: no disponibles. La model card advierte que las configuraciones de contexto máximo no establecen la velocidad de generación a esas longitudes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XaLLmi-LeM-9B-GGUF | 8,95B | 262.144 (524.288 con YaRN 2×) | Apache 2.0 | GGUF | Derivado abliterado de Qwen3.5-9B |
| Qwen/Qwen3.5-9B | aprox. 9B | no disponible | no disponible | no disponible | Modelo base original |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | aprox. 9B | no disponible | no disponible | no disponible | Derivada abliterada intermedia |

No se dispone de datos de rendimiento comparativo ni de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Alucinación**: como todo modelo de lenguaje de 9B, existe riesgo de generar contenido incorrecto; no hay evaluación publicada de fiabilidad.
- **Contexto extendido no verificado**: la model card advierte explícitamente que el perfil YaRN 2× (524.288 tokens) no garantiza precisión de recuperación ni velocidad de generación a esas longitudes.
- **Benchmarks no verificados**: las puntuaciones históricas (41/48) no están vinculadas al GGUF público actual; no deben usarse como referencia de rendimiento.
- **Modelo abliterado**: al derivar de una versión abliterated, puede carecer de mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o dañino en producción.
- **Idiomas limitados**: solo inglés y ruso; el rendimiento en castellano u otros idiomas no está documentado.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribución y el NOTICE.md del repositorio.
- **Integridad de archivos**: la model card recomienda verificar el SHA-256 del GGUF contra el manifiesto antes de usarlo.
- **Contexto por defecto**: el ejemplo oficial usa `-c 8192`; usar contextos mayores requiere configuración manual y validación.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Derivada Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Aplicaciones Tavi (Aperfold): https://aperfold.vercel.app/#ecosystem
- Manifiesto SHA-256: ./SHA256SUMS.txt (en el repositorio)
- Procedencia del modelo: ./NOTICE.md (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
