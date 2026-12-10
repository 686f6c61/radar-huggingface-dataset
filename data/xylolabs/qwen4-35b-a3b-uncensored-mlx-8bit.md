# Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Xylolabs (autor original de la modificación: hletrd). El modelo base es un transformer híbrido de atención lineal y atención dispersa con arquitectura MoE (mezcla de expertos), diseñado para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. Esta versión concreta aplica una "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) en su tercera iteración, orientada a reducir las negativas del modelo a responder ciertas peticiones.

La relevancia de esta ficha radica en dos factores. Primero, es una de las pocas cuantizaciones MLX de 8 bits publicadas para Qwen4 con métricas de fidelidad verificadas (KL de 0,027946 frente al BF16 de referencia). Segundo, incluye un drafter MTP (multi-token prediction) de 912,9 MB para decodificación especulativa, lo que permite acelerar la generación en Apple Silicon. El repositorio ocupa 60,3 GB e incluye pesos safetensors cuantizados en 8 bits.

El modelo conserva la totalidad de los tensores de lenguaje (1.102) y de visión (333) del checkpoint upstream, por lo que mantiene las capacidades multimodales del original. La cuantización se realizó con un esquema de dos pasadas Full-Hessian Block-OBS y refit Gauss-Seidel de escala y sesgo, manteniendo router, normalizaciones y conv1d en BF16 exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención dispersa) con MoE y n-gram embeddings |
| Parametros totales | 55.518.000.128 (55,5 B) |
| Parametros activos | 35 B (denominación A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativo, según model card del base) |
| Tipos de cuantizacion | 8 bits afín MLX (gs=64); drafter MTP también en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más model-mtp.safetensors para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas. Incorpora n-gram embeddings (tabla PLE de 20B en el modelo base) para mejorar la calidad sin coste adicional de cómputo ni memoria de acelerador. Es un MoE con 55,5 B de parámetros totales y 35 B activos por token. La model card del base menciona entrenamiento post-entrenamiento (post-trained) y técnicas de la serie Qwen4 orientadas a tareas agénticas de largo horizonte, aunque no se detalla el número exacto de tokens de entrenamiento ni la composición del dataset en la información disponible.

Esta versión concreta aplica una abliteración v3 mediante ortogonalización SVD multi-capa con biproyección que preserva la norma, en dos pasadas iterativas, sobre las capas 10 a 39 (90 tensores editados, con un delta máximo de norma de Frobenius relativa de 5,65e-05). No se tocan embeddings, capas 0-9, la tabla PLE de 20B ni la torre de visión. La cuantización usa dos pasadas Full-Hessian Block-OBS con refit Gauss-Seidel de escala y sesgo, y conserva router, normalizaciones y conv1d en BF16 exacto. El drafter MTP (76 tensores mtp.*) proviene del upstream e45bb9529f y sigue el layout de Lightning MTP de oMLX.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento en modo "thinking" (etiquetas think), con modo de rechazo reducido a 0,0 % en las pruebas del autor.
- Capacidades de visión conservadas (333 tensores de visión sin modificar respecto al base).
- Soporte de tool calling y function calling (el modelo base se sirve en Qwen Cloud con herramientas integradas).
- Capacidades agénticas de largo horizonte, orientadas a flujos de trabajo de knowledge work.
- Decodificación especulativa mediante drafter MTP con benchmarks de aceptación K=1/2/3 publicados en BENCHMARKS.md.
- Capacidades multilingües: no disponible el detalle de idiomas en la información proporcionada.
- Variante "uncensored/abliterated": reduce las negativas del modelo a peticiones que el original rechazaría.

## Casos de uso

- Asistente de documentación técnica con contexto masivo: gracias a la ventana de 1.000.000 de tokens y a la atención lineal, se puede cargar un repositorio completo o varios manuales y mantener conversaciones multi-turno sin truncar el contexto.
- Generación de código en pipelines locales de Apple Silicon: la cuantización MLX de 8 bits permite ejecutar el modelo en Macs con memoria unificada amplia, integrándolo en scripts de generación y revisión de código.
- Investigación sobre alineación y seguridad: la variante abliterated con métricas de HarmBench (1,5 % de rechazo) y KL de deriva (0,0641) sirve como caso de estudio controlado para analizar el efecto de la eliminación de la dirección de rechazo.
- Procesamiento de documentos largos con visión: al conservar la torre de visión, puede extraer información de PDFs escaneados o capturas y razonar sobre ellos en el mismo contexto.
- Agentes autónomos de múltiples pasos: el soporte de tool calling y el modo thinking permiten construir bucles de razonamiento-acción con llamadas a APIs externas.
- Despliegue en local para prototipado rápido: con mlx-lm u oMLX se puede levantar un servidor de inferencia en un Mac Studio sin depender de la nube.
- Evaluación de decodificación especulativa: el drafter MTP incluido permite medir tasas de aceptación y aceleración en hardware Apple frente a generación autoregresiva estándar.

## Benchmarks y rendimiento

Métricas de abliteración y fidelidad de cuantización publicadas por el autor:

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (original) | 97,5 % (195/200) | 96,7 % | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 1,5 % (3/200) | 0,0 % | 0,0 % | 1,0 % | 0,0641 | 5/5 |

Fidelidad de la cuantización MLX 8 bits frente al BF16 de referencia (contexto 512):

| Cuantización | Tamano | KL medio 3 textos | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 |
|---|---:|---:|---|---|---|
| MLX 8bit (2-pass Full-H OBS) | 60,259 GB (59,346 GB sin drafter) | 0,027946 | 0,031678 / 92,86 % | 0,016135 / 95,67 % | 0,036026 / 93,21 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~60,3 GB para el checkpoint completo en 8 bits (59,3 GB sin el drafter MTP de 0,9 GB).
- Hardware objetivo: Apple Silicon con memoria unificada. La model card recomienda activar qwen4_ple_ssd_offload en Macs donde el checkpoint supere el 70 % de la RAM.
- No cabe en GPUs consumer de 24 GB (RTX 4090) ni en configuraciones de 32 GB; requiere al menos 64 GB de memoria unificada en Apple Silicon (M2/M3/M4 Max o Ultra) o GPUs con 80 GB (A100/H100) si se reconvirtiera el formato, aunque el formato MLX está pensado para Apple Silicon.
- Despliegue: mlx-lm (mlx_lm.generate), oMLX (>= 0.8.6rc1) con Lightning MTP habilitado (mtp_enabled = true).
- Latencia y throughput: no disponibles en la información proporcionada; BENCHMARKS.md contiene tasas de aceptación de decodificación especulativa K=1/2/3 pero no cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit | 55,5 B totales / 35 B activos | 1.000.000 | 8 bits MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,5 B totales / 35 B activos | 1.000.000 | BF16 original | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored (v3 BF16) | 55,5 B totales / 35 B activos | 1.000.000 | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar rendimiento con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce el rechazo a peticiones dañinas (HarmBench del 97,5 % al 1,5 %), lo que implica un riesgo elevado de generar contenido no deseado o inseguro si se despliega sin filtros adicionales.
- La deriva KL de 0,0641 frente al modelo original indica cambios medibles en la distribución de salida; puede afectar a la calidad en tareas sensibles.
- La cuantización de 8 bits introduce una KL de 0,027946 y un Top-1 en WikiText-2 del 92,86 %, con pérdida de precisión respecto al BF16.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad en esta variante.
- Idiomas soportados no especificados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- Requiere hardware Apple Silicon con memoria unificada amplia; no es desplegable en GPUs consumer convencionales sin reconversión de formato.
- El drafter MTP requiere oMLX >= 0.8.6rc1 y configuración manual; su omisión reduce el rendimiento pero no impide la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- BENCHMARKS.md (dentro del repositorio): https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
