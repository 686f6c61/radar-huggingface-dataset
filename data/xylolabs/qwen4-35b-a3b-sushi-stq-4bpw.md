# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4bpw) del modelo multimodal Qwen4-35B-A3B, desarrollado por el laboratorio Xylolabs mediante su formato propietario Sushi STQ (Tensix BFP-GPTQ). El modelo base pertenece a la serie Qwen4 de Alibaba, una arquitectura hibrida de atencion lineal y atencion dispersa con mezcla de expertos (MoE) disenada para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. Esta version cuantizada conserva el backbone de lenguaje completo, la torre de vision, el drafter MTP y una tabla n-gram por capa, sin omitir modulos.

El interes de esta ficha radica en que permite ejecutar un modelo de categoria frontera en hardware de consumo Apple Silicon con 32 GB o mas de memoria unificada, manteniendo una divergencia KL media de 0,044 frente al modelo BF16. Es una opcion relevante para desarrolladores que necesitan desplegar localmente un modelo multimodal con capacidades agenticas de largo horizonte sin acceso a GPUs de datacenter.

La cuantizacion esta pensada exclusivamente para el runtime `sushi` en macOS sobre Apple Silicon, lo que limita su portabilidad frente a formatos mas extendidos como GGUF o los pesos safetensors originales compatibles con vLLM, SGLang o Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa con MoE (serie Qwen4) |
| Parametros totales | 35B (segun nombre del modelo base; no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nombre del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun model card del base) |
| Tipos de cuantizacion | 4bpw (PAIR1 K=4.0 en expertos enrutados; SPEC1 K=6.0 en trunk; 8-bit group_size=64 affine en embeddings, LM head, router y proyecciones pequenas; BF16 en tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-trunk, trunk-stq, layer-0..39, mtp-0, ngram-00000..00010) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, optimizada para reducir la huella de cache KV y acelerar la inferencia en secuencias largas. Incorpora embeddings n-gram que mejoran la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador. Es un modelo MoE con aproximadamente 35B parametros totales y unos 3B activos por token, lo que permite un throughput alto con un coste de computo reducido. La model card del base menciona que ha sido post-entrenado y que esta optimizado para aplicaciones agenticas de largo horizonte.

La cuantizacion de Xylolabs aplica precision diferenciada por clase de tensor: los expertos enrutados usan PAIR1 con K=4.0 y ventana 16; las capas densas de atencion, DeltaNet, expertos compartidos y proyecciones PLE usan SPEC1 con K=6.0; embeddings, LM head, router y proyecciones pequenas se cuantizan a 8 bits con group_size=64 affine (OBS); las normas, conv1d y la torre de vision se mantienen en BF16/FP32. La tabla n-gram por capa se conserva en BF16 sin perdida. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida.
- Razonamiento de largo horizonte y tareas agenticas sostenidas, segun las capacidades declaradas del modelo base.
- Decodificacion especulativa mediante el drafter MTP incluido (mtp-0.safetensors).
- Soporte de tool calling y function calling, heredado del modelo base Qwen4.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido: no confirmado en la informacion disponible para esta cuantizacion.

## Casos de uso

- Asistente local en Mac con 32 GB o mas de memoria unificada: el modelo cabe en 18,7 GiB de pesos GPU residentes y permite conversaciones multimodales sin conexion a servicios en la nube, usando el runtime `sushi`.
- Analisis de documentos extensos con imagenes: la ventana de 1M tokens permite procesar contratos, informes o libros completos junto con figuras y tablas en una sola pasada.
- Agentes autonomos de larga duracion: el modelo base esta disenado para tareas que requieren multiples pasos y contexto sostenido, y el drafter MTP acelera la generacion en esos bucles.
- Generacion de codigo asistida en local: el soporte de tool calling permite integrar el modelo en editores o terminales para autocompletado, refactorizacion y explicacion de codigo.
- Prototipado de pipelines RAG multimodales: al ejecutarse en Apple Silicon, sirve para validar recuperacion aumentada con imagenes antes de migrar a infraestructura mayor.
- Investigacion en cuantizacion: el repositorio incluye variantes de 2,25bpw, 3bpw y 4bpw con metricas KL comparadas, util para estudiar el compromiso entre tamano y fidelidad.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas estandar:

| Pack | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| Xylolabs 2.25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 32 GB o mas en Apple Silicon (18,671 GiB de pesos GPU residentes y 40,6 GiB de tabla n-gram transmitida por streaming).
- Almacenamiento: 56,82 GiB para el repositorio completo.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el runtime `sushi`, que es exclusivo de Apple Silicon macOS.
- Cabe en GPU de consumo Apple Silicon (M-series con 32 GB o mas); no esta pensado para GPUs NVIDIA consumer.
- Despliegue: exclusivamente mediante `sushi serve` (beamivalice/sushi con soporte Qwen4 STQ PAIR1/SPEC1). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B totales / ~3B activos | 1.000.000 | safetensors STQ / sushi (Apple Silicon) | apache-2.0 | Hugging Face, 116 descargas |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1.000.000 | safetensors / Transformers, vLLM, SGLang, TokenSpeed | apache-2.0 | Hugging Face oficial |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B totales / ~3B activos | 1.000.000 | safetensors STQ / sushi | apache-2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B totales / ~3B activos | 1.000.000 | safetensors STQ / sushi | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a alternativas de otros laboratorios.

## Limitaciones y advertencias

- Dependencia exclusiva del runtime `sushi` en macOS sobre Apple Silicon; no es portable a ecosistemas NVIDIA ni a frameworks estandar.
- La cuantizacion introduce divergencia respecto a BF16 (KL media 0,044 y acuerdo top-1 del 88,8% en held-out), lo que puede degradar tareas sensibles a la precision.
- El rendimiento depende del streaming de 40,6 GiB de tabla n-gram, lo que exige almacenamiento rapido y puede afectar la latencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados no declarados; se desconoce la cobertura multilingue efectiva de esta cuantizacion.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y del runtime `sushi`.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM ni tamano de pesos.
- Repositorio con 0 likes y 116 descargas: ecosistema pequeno, menor soporte comunitario y menor validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 2.25bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
