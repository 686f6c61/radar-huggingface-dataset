# Xylolabs/Qwen3.8-27B-MLX-3bit

## Resumen

Qwen3.8-27B-MLX-3bit es una cuantizacion de 3 bits del modelo denso Qwen3.8-27B de Alibaba Qwen, convertida al formato MLX por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo original es un transformer denso de 26.900 millones de parametros, nativamente multimodal (imagenes y video), con control flexible del modo de razonamiento y orientado a tareas agénticas de largo horizonte. Esta version concreta es solo texto: se han omitido la torre de vision y la capa MTP presentes en el modelo base.

La relevancia de esta ficha esta en su naturaleza de build extrema: con 3,99 bits por peso y 13,4 GB en disco, es la unica variante de la familia que cabe con holgura en un Mac con 24 GB de memoria unificada, a costa de una perdida de calidad medible frente a BF16 (KL de 0,071 en WikiText-2, top-1 del 88,8 %). Xylolabs la presenta explicitamente como opcion para entornos con memoria limitada, no como sustituto del modelo completo.

El autor aplica una cuantizacion calibrada por clase de tensor (embeddings y `lm_head` en 8 bits, proyecciones de atencion lineal y `v_proj` en 6 bits, resto en 3 bits) con OBS de Hessiano completo y reconstruccion por bloques, una tecnica mas agresiva que la cuantizacion afín estandar de `mlx-lm`. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5), hibrido entre atencion completa y atencion lineal; sin torre de vision ni capa MTP en esta build |
| Parametros totales | 26.895.993.856 (26,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens segun la tabla de hardware del autor para esta variante de 3 bits |
| Tipos de cuantizacion | 3 bits afín con `group_size=64` y escalas/sesgos en float16; clases mixtas: 8 bits (embeddings, `lm_head`), 6 bits (`v_proj` en 16 capas, `in_proj_a`/`in_proj_b` en 48 capas), 3 bits (resto de proyecciones), float16 para normas y parametros sin cuantizar (`A_log` en bfloat16). 3,99 bits por peso efectivos |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, compatible con `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso construido sobre la base arquitectonica de Qwen3.5, con una mezcla de capas de atencion completa y capas de atencion lineal (los tensores `linear_attn.in_proj_qkv`, `in_proj_z`, `out_proj` aparecen en 48 capas, frente a 16 capas con `v_proj` de atencion completa). Es nativamente vision-language en su forma original, con torre de vision y capa MTP (multi-token prediction); esta build MLX elimina ambas, por lo que el resultado es exclusivamente de texto.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base en la informacion proporcionada. Lo que si documenta el autor de la cuantizacion es el proceso de compresion: cuantizacion afín por clase de tensor con `group_size=64`, escalas y sesgos en float16, calibracion mediante OBS (Optimal Brain Surgeon) con Hessiano completo y reconstruccion por bloques. Esta calibracion es la que explica que la build de 3 bits obtenga un KL de WikiText-2 de 0,071 frente a la cuantizacion estandar de 3 bits de `mlx-lm`, que el autor afirma que duplica ese valor.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia de Qwen.
- Modo de razonamiento activado por defecto; se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Razonamiento multi-paso y tareas agénticas de largo horizonte (herencia del modelo base Qwen3.8).
- Codigo y trabajo profesional, segun los puntos destacados del modelo base.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Vision y video: **no disponibles en esta build**, ya que la torre de vision fue omitida en la conversion a MLX.
- Tool calling / function calling: no confirmado para esta build en la informacion proporcionada; el modelo base lo soporta a traves de la API de Qwen Cloud, pero no se detalla en el repositorio MLX.
- Decodificacion especulativa mediante capa MTP: no disponible, la capa MTP fue eliminada.

## Casos de uso

- Asistente local en Mac de 24 GB: el modelo cabe en 13,4 GB y permite conversaciones multi-turno con hasta 32K tokens de contexto en un Apple Silicon de gama media, sin depender de la nube.
- Prototipado de agentes en portatil: util para desarrollar y depurar flujos agénticos multi-paso en local antes de desplegarlos contra el modelo completo en GPU o en la API de Qwen Cloud.
- Generacion de codigo en entornos con memoria restringida: adecuado para autocompletado y explicacion de fragmentos en un Mac de desarrollo, aceptando la perdida de calidad frente a las variantes de 4, 6 u 8 bits.
- Procesamiento por lotes de texto en local: clasificacion, resumen y extraccion de informacion sobre documentos de hasta 32K tokens en un unico equipo Apple Silicon, sin coste de API.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye curvas de KL y top-1 frente a BF16, lo que lo convierte en un banco de pruebas util para medir el impacto real de la cuantizacion de 3 bits en tareas propias.
- Educacion e investigacion: reproducir experimentos de razonamiento y prompting en hardware de consumo, con la posibilidad de alternar el modo thinking y comparar resultados.
- Uso offline y privacidad: al ejecutarse integramente en local con `mlx-lm`, es apto para datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

El autor publica metricas de divergencia frente a la referencia BF16 en GPU completa (KL y top-1 en WikiText-2, chat y conjunto held-out), no benchmarks estandar de tareas:

| Variante | Tamano | KL WikiText-2 | Top-1 | KL chat | Top-1 | KL held-out | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % | 7/7 |
| MLX 6-bit | 21,856 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % | 7/7 |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % | 7/7 |
| **MLX 3-bit** | **13,401 GB** | **0,071032** | **88,755 %** | **0,134871** | **88,892 %** | **0,124342** | **88,147 %** | **6/7** |
| GGUF Q4_K_M (referencia) | 16,564 GB | 0,007451 | 96,123 % | 0,014151 | 96,510 % | 0,018714 | 95,804 % | 7/7 |

La build de 3 bits falla uno de los siete items de la prueba de respuestas (el acertijo de hermanos), mientras que el resto de variantes aciertan los siete. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,4 GB de pesos; con overhead de ejecucion, encaja en equipos de 24 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M-series) con al menos 24 GB de memoria unificada; el autor la situa como opcion para Mac de 24 GB.
- Contexto recomendado por el autor para esta variante: 32K tokens (frente a 64K-147K de la 4 bits o 256K de la 8 bits en equipos grandes).
- GPU CUDA: no aplicable; el formato MLX solo se ejecuta en Apple Silicon. Para A100, H100 o RTX 4090 habria que usar los pesos originales en Transformers, vLLM, SGLang o TokenSpeed.
- Despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate` y `mlx_lm.chat`; no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Calidad relativa a BF16 | Licencia | Plataforma |
|---|---|---:|---:|---|---|---|
| Xylolabs MLX 3-bit (este) | 26,9 mil M | 32K | 13,4 GB | Top-1 88,8 %, 6/7 respuestas | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs MLX 4-bit | 26,9 mil M | 64K-147K | 15,1 GB | Top-1 92,2 %, 7/7 | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs MLX 6-bit | 26,9 mil M | 64K-128K | 21,9 GB | Top-1 97,3 %, 7/7 | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs GGUF Q4_K_M | 26,9 mil M | no disponible | 16,6 GB | Top-1 96,1 %, 7/7 | Apache 2.0 | llama.cpp y derivados |

La alternativa practica mas cercana es la propia 4 bits de Xylolabs: solo 1,7 GB mas y una mejora sustancial de calidad (3,5 puntos de top-1 y todas las respuestas correctas), por lo que la 3 bits solo se justifica cuando el limite de memoria es estricto.

## Limitaciones y advertencias

- Perdida de calidad medible: KL de 0,071 en WikiText-2 y top-1 del 88,8 % frente a BF16; falla 1 de cada 7 items en la prueba de respuestas del autor.
- Sin vision: la torre de vision fue eliminada, por lo que no procesa imagenes ni video pese a que el modelo base es multimodal.
- Sin capa MTP: se pierde la decodificacion especulativa del modelo original, lo que reduce el throughput frente a otras builds.
- Contexto reducido a 32K en esta variante, muy por debajo de los 256K que alcanza la 8 bits en equipos de 64-512 GB.
- Exclusivo de Apple Silicon: el formato MLX no se ejecuta en CUDA ni en CPU x86; para produccion en servidores hay que recurrir al modelo base.
- Idiomas soportados no documentados en la informacion disponible; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva en tareas de razonamiento fino.
- Tool calling no confirmado en esta build; no asumir compatibilidad con pipelines agénticos que dependan de function calling hasta validarlo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio por las condiciones de la conversion.
- Modelo con fecha de publicacion de diciembre de 2026 y solo 547 descargas: ecosistema de validacion externa muy limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
