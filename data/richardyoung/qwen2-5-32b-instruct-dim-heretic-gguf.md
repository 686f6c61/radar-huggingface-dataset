# richardyoung/Qwen2.5-32B-Instruct-DiM-heretic-GGUF

## Resumen

Qwen2.5-32B-Instruct-DiM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen2.5-32B-Instruct-DiM-heretic, que a su vez deriva del Qwen2.5-32B-Instruct de Alibaba. El autor, richardyoung, aplica sobre el modelo original una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones, popularizada por el metodo heretic) para reducir los mecanismos de negativa del modelo, dando lugar a una variante "uncensored" orientada a investigacion. Esta version GGUF esta pensada para su uso con llama.cpp y Ollama, con cuantizaciones generadas mediante imatrix.

El modelo conserva la arquitectura transformer densa de Qwen2.5 con 32.763.876.352 parametros totales (aproximadamente 32,8 mil millones) y una ventana de contexto nativa de 32.768 tokens en la familia Qwen2.5, ampliable mediante RoPE scaling. La relevancia de esta ficha radica en que combina un modelo base de calidad contrastada con una modificacion de alineamiento que altera sustancialmente su comportamiento en produccion, lo que exige advertencias claras sobre uso responsable.

El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, heredada del modelo base, aunque la modificacion heretic introduce consideraciones adicionales de responsabilidad que el usuario debe evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 32.763.876.352 (~32,8 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (nativo Qwen2.5; ampliable con RoPE scaling) |
| Tipos de cuantizacion | GGUF con imatrix (multiples niveles Q2 a Q8 y f16 segun repo) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE) para la codificacion posicional. El modelo base fue entrenado por Alibaba con un corpus multilingue de varios billones de tokens y posteriormente afinado con instrucciones y preferencias (SFT y optimizacion de preferencias) para alineamiento conversacional.

Sobre ese modelo, richardyoung aplica la tecnica heretic de abliteration: se identifican direcciones en el espacio de activaciones asociadas a comportamientos de rechazo y se proyectan fuera del modelo, reduciendo la tendencia a negarse a responder. Esta modificacion no requiere reentrenamiento completo, pero altera la distribucion de activaciones y puede degradar capacidades de razonamiento y seguridad. La version GGUF se genera con cuantizacion asistida por imatrix (importance matrix), que estima la sensibilidad de cada tensor para minimizar la perdida de calidad en cuantizaciones bajas. No se dispone de datos publicados sobre el volumen exacto de tokens de entrenamiento del modelo base ni sobre la composicion del dataset de abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general, matematicas y generacion de codigo heredados de Qwen2.5-32B-Instruct.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5).
- Capacidad para tareas de agente y razonamiento multi-paso (heredada del base).
- Ejecucion local en CPU/GPU mediante llama.cpp y Ollama gracias al formato GGUF.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo original rechazaria.
- Capacidades multilingues limitadas segun la model card (solo declara en, aunque el base Qwen2.5 soporta mas idiomas).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando contra el Qwen2.5-32B-Instruct original en el mismo hardware.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y guardrails, ya que genera respuestas que el modelo alineado rechazaria, permitiendo validar defensas.
- Inferencia local en estaciones de trabajo: con cuantizaciones Q4_K_M o Q5_K_M cabe en GPUs consumer de 24 GB (RTX 3090/4090) y permite prototipado offline sin depender de APIs.
- Despliegue en Ollama para experimentacion rapida: el formato GGUF e imatrix facilita arrancar el modelo con un solo comando en entornos de desarrollo.
- Generacion de codigo asistida en pipelines internos: hereda la capacidad de Qwen2.5 en tareas de programacion y puede integrarse en herramientas de desarrollo con llama.cpp como backend.
- Analisis de texto y resumen de documentos en ingles: la ventana de 32.768 tokens permite procesar documentos largos en una sola pasada.
- Fine-tuning posterior o destilacion: al estar disponible en GGUF y en safetensors (modelo base), sirve como punto de partida para experimentos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20-22 GB en Q4_K_M, 24-27 GB en Q5_K_M, 35-40 GB en Q8_0 y ~65 GB en f16 (pesos mas overhead de contexto).
- GPU recomendadas: A100 40/80 GB o H100 para f16 y cuantizaciones altas; RTX 4090/3090 (24 GB) para Q4_K_M con contexto moderado; RTX A6000 (48 GB) para Q8_0.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizaciones Q4 y Q5, reduciendo la longitud de contexto para no agotar VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de endpoints (el repo declara endpoints_compatible); vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-32B-Instruct-DiM-heretic-GGUF | ~32,8 B | 32.768 | GGUF | apache-2.0 | Abliterated, acceso gated |
| Qwen/Qwen2.5-32B-Instruct | ~32,8 B | 32.768 | safetensors, GGUF | apache-2.0 | Modelo base alineado, sin modificacion |
| Qwen/Qwen2.5-32B-Instruct-GGUF | ~32,8 B | 32.768 | GGUF | apache-2.0 | Cuantizacion oficial, alineada |
| Meta Llama 3.1 70B Instruct | ~70 B | 131.072 | safetensors, GGUF | Llama 3.1 Community | Mayor tamano y contexto, licencia mas restrictiva |

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo y puede degradar el razonamiento y la coherencia en tareas complejas; no es un modelo equivalente al original en calidad.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado; no apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de 32B, agravado por la modificacion de activaciones.
- La model card solo declara soporte de ingles; el rendimiento en otros idiomas puede ser irregular pese a la herencia multilingue del base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica.
- La licencia Apache 2.0 cubre los pesos, pero el uso responsable de una variante uncensored recae en el usuario; conviene revisar politicas internas antes de desplegar.
- El formato GGUF limita el uso con backends como vLLM o TGI, que no lo soportan de forma nativa.
- No hay benchmarks publicados que permitan cuantificar la perdida de calidad respecto al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-DiM-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Qwen2.5-32B-Instruct-DiM-heretic
- Modelo original Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
