# qwegnai/Apex-35B-V1.0-hq4g32

## Resumen

Apex-35B-V1.0-hq4g32 es un pack de pesos cuantizados del modelo Apexintelligence-AI/Apex-35B-V1.0, un modelo multimodal de tipo image-text-to-text post-entrenado sobre Qwen/Qwen3.6-35B-A3B. Lo publica el usuario qwegnai en Hugging Face y esta disenado exclusivamente para el motor de inferencia Qwegn (v0.27.1+), un runtime escrito en Swift 6.2 con Metal 4 orientado a Apple Silicon. No se trata de un checkpoint safetensors, GGUF ni MLX: usa el contenedor propietario QWP1 y solo carga en Qwegn.

El modelo base es un MoE hibrido de 40 capas con 35.950 millones de parametros totales y aproximadamente 3.000 millones activos por token, combinando 30 capas Gated-DeltaNet con 10 capas de atencion completa. Incorpora 256 expertos (8 enrutados mas 1 compartido), cabeza MTP nativa, torre de vision de 27 capas y etiquetas think dinamicas. El contexto nativo es de 262.144 tokens, cualificado hasta 1.048.576 tokens mediante YaRN, KV en q4 y Latent Sparse Attention.

La relevancia de este pack radica en su enfoque: cuantizacion HQ4_G32_M5 (5.30 bits por parametro) con sidecar LSA que reduce el coste de atencion en contextos largos, alcanzando velocidades de prefill de 6.415,7 tok/s a 4K y decodificacion especulativa de 213,8 tok/s en un Apple M5 Max. Es un ejemplo de optimizacion vertical hardware-runtime-modelo para inferencia local de gran escala en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe hibrida: 40 capas (30 Gated-DeltaNet + 10 full-attention), 16Q/2KV GQA, head_dim 256, 256 expertos (8 routed + 1 shared), MTP nativo, torre de vision de 27 capas |
| Parametros totales | 35,95 B (1.045 tensores) |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 262.144 tokens nativos; cualificado a 1.048.576 tokens con YaRN + q4 KV + LSA |
| Tipos de cuantizacion | HQ4_G32_M5 (401 tensores) + BF16 (644 tensores), 5,30 bits/parametro |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (model.qwp, 22,18 GiB) + sidecar QLSA0001 (model.qlsa, 963,6 KiB); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido de 40 capas que alterna 30 capas Gated-DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion completa con GQA de 16 cabezas de query y 2 de key/value, head_dim de 256. El enrutamiento usa 256 expertos con 8 enrutados mas 1 compartido por token, lo que explica los ~3 B parametros activos sobre 35,95 B totales. Incluye una cabeza MTP (multi-token prediction) de una capa oculta que habilita decodificacion especulativa, y una torre de vision de 27 capas para entrada multimodal. El modo de razonamiento se activa mediante etiquetas think dinamicas.

El pack anade un sidecar de Latent Sparse Attention (QLSA0001) generado por SVD sin datos, con index_dim de 64, presupuesto de 2.048 y aplicado en las capas [3, 7, 11, 15, 19, 23, 27, 31, 35, 39]. La cuantizacion HQ4_G32_M5 usa grupos de 32 con escala M5 y mantiene en BF16 embeddings, norms, conv1d, router gates y la torre de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo think dinamico (etiquetas think).
- Generacion de codigo (HumanEval 82%, MBPP 62% segun la model card).
- Capacidades matematicas y de resolucion de problemas (evaluadas en el conjunto capability de llmprobe).
- Vision multimodal: entrada image-text-to-text con torre de vision de 27 capas.
- Contexto largo: recall de aguja 3/3 en todos los niveles de 64K a 1M.
- Decodificacion especulativa via cabeza MTP (drafts d=1, d=3, d=5).
- Soporte de API compatible con OpenAI (chat, responses, messages, completions, count-tokens) y endpoints Ollama (/api/chat, /api/tags), con 295/295 pruebas de conformidad.
- Capacidad agentica multi-paso (72,7% en el conjunto agentic de llmprobe).
- Multilingue limitado a ingles y chino.

## Casos de uso

- Asistencia conversacional local en Apple Silicon: el pack permite ejecutar un modelo de 35 B en un Mac con memoria unificada de 128 GB, gestionando conversaciones multi-turno con contexto de hasta 1M tokens y TTFT en caliente de 28 ms gracias a la cache de prefijo.
- Analisis de documentos largos: con contexto cualificado a 1M tokens y recall 3/3 en pruebas de aguja, es adecuado para resumir o consultar manuales, expedientes o bases de codigo extensas en una sola pasada.
- Generacion de codigo en flujos de desarrollo local: con HumanEval al 82% y soporte de API compatible con OpenAI, puede integrarse en editores o scripts que consuman el endpoint local de Qwegn sin salir a la nube.
- Procesamiento multimodal de imagenes y texto: la torre de vision con 3.218,8 tok/s de prefill permite tareas de descripcion, extraccion de informacion de capturas o analisis de diagramas en local.
- Agentes autonomos multi-paso: la capacidad agentica del 72,7% y las etiquetas think permiten construir pipelines de razonamiento encadenado con llamadas a herramientas sobre la API local.
- Prototipado de investigacion en eficiencia de inferencia: el sidecar LSA y la decodificacion especulativa MTP ofrecen un banco de pruebas reproducible para estudiar atencion dispersa y speculative decoding en hardware Apple.
- Despliegue de servicio privado en macOS: `qwg serve` expone una API compatible con OpenAI y Ollama con 5.810 tok/s de prefill y 178 tok/s de decode, util para entornos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Medidos en un Apple M5 Max (18 nucleos CPU, GPU Apple10 NAX de 40 nucleos, 128 GB memoria unificada, 585 GB/s DRAM) con llmprobe v0.6.16, KV q4, LSA auto y temperatura 0.

| Metrica | Resultado |
|---|---|
| Prefill CLI @4K / @16K | 6.415,7 tok/s / 6.261,8 tok/s |
| Prefill servidor (prompt 10.406 tok) | 5.810,2 tok/s (mediana) |
| TTFT en frio / cache caliente | 89 ms / 28 ms (11,5x) |
| Decode CLI serial / d=3 Var-MTP | 148,54 tok/s / 174,93 tok/s |
| Decode servidor mediana / especulativo | 178,0 tok/s / 213,8 tok/s |
| Speedup vs atencion densa @256K | 9,79x prefill / 3,16x decode |
| Contexto 1M | 5.491,2 tok/s prefill / 100,90 tok/s decode, TTFT 189,40 s, 28,96 GiB RSS |
| Recall aguja 64K-1M | 3/3 |
| Conformidad API (llmprobe --full) | 295/295 (100%) |
| Fidelidad de motor | 100% (correctness 36/36, determinismo 3/3) |
| Capacidad / agentico / code-100 | 91,9% / 72,7% / 72% (HumanEval 82%, MBPP 62%) |
| Vision multimodal | 3.218,8 tok/s prefill / 134,57 tok/s decode |

No se han publicado resultados de benchmarks academicos estandar (MMLU, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el pack ocupa 22,18 GiB en disco; decodificacion serial reporta 21,45 GiB y vision 22,23 GiB en RAM; contexto 1M consume 28,96 GiB RSS.
- GPU recomendadas: Apple M5 Max (medido); requiere Apple Silicon con Metal 4 y suficiente memoria unificada (128 GB en la configuracion de referencia).
- No cabe en GPU consumer NVIDIA/AMD: el formato QWP1 solo carga en el motor Qwegn para Apple Silicon.
- Despliegue: exclusivamente mediante Qwegn v0.27.1+ (CLI `qwg` y servidor `qwg serve`); no compatible con vLLM, llama.cpp, Ollama nativo, TGI ni MLX.
- Latencia y throughput: TTFT en frio de 89 ms, 28 ms en caliente; prefill de 5.810-6.415 tok/s; decode de 148-214 tok/s segun modo; 0 asignaciones en estado estacionario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Apex-35B-V1.0-hq4g32 | 35,95 B totales / ~3 B activos | 262K nativo, 1M cualificado | Apache 2.0 | QWP1 (solo Qwegn) | Hugging Face, 12 descargas |
| Apexintelligence-AI/Apex-35B-V1.0 | 35,95 B totales / ~3 B activos | 262K nativo | Apache 2.0 | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.6-35B-A3B | ~35 B totales / ~3 B activos | no disponible | no disponible | no disponible | Hugging Face (modelo previo) |

No se dispone de datos de rendimiento comparables de los modelos base en la informacion proporcionada.

## Limitaciones y advertencias

- Solo carga en el motor Qwegn v0.27.1+ sobre Apple Silicon; no es portable a otros runtimes ni a GPUs NVIDIA/AMD.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- La cuantizacion HQ4 a 5,30 bits/parametro puede degradar ligeramente la fidelidad respecto al modelo base en BF16, aunque la model card reporta 100% de fidelidad de motor.
- La decodificacion especulativa variacional puede divergir de la decodificacion greedy serial; los resultados no son identicos entre modos.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan mitigaciones especificas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El contexto de 1M requiere YaRN, KV q4 y LSA, con TTFT de 189,40 s y 28,96 GiB RSS; no es un modo de bajas prestaciones.
- Licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia del runtime Qwegn condicionan el despliegue en produccion.
- El modelo tiene solo 12 descargas y 0 likes; madurez y soporte comunitario muy limitados.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/Apex-35B-V1.0-hq4g32
- Modelo base: https://huggingface.co/Apexintelligence-AI/Apex-35B-V1.0
- Modelo previo (Qwen3.6-35B-A3B): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
