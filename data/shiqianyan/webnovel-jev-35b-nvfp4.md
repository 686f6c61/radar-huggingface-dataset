# shiqianyan/WebNovel-JEV-35B-NVFP4

## Resumen

WebNovel-JEV-35B-NVFP4 es la versión cuantizada en NVFP4 del modelo WebNovel-JEV-35B, desarrollado por el usuario shiqianyan. Se trata de un modelo especializado en la evaluación y toma de decisiones sobre continuaciones de novelas web chinas (网文), no un modelo conversacional general. Su función principal es actuar como juez o filtro de calidad: dado un contexto narrativo y una posible continuación, emite una decisión estructurada en una sola pasada (System-1) mediante tres interfaces: elección entre opciones (choice), puerta de seguridad para borradores degenerados (noul) y puntuación literaria continua en 12 dimensiones (score).

El modelo deriva de Qwen/Qwen3.5-35B-A3B (arquitectura MoE) y de autotrust/JEV-35B-NVFP4, y ha sido sometido a un proceso de QAT (quantization-aware training) de doble precisión y a una recalibración del cabezal de decisión. Esta versión NVFP4 mantiene los 10.240 expertos MoE enrutados en formato nativo NVFP4 mientras fusiona 250 proyecciones System-1 y el cabezal de decisión (264 slots) en BF16, permitiendo un despliegue con vLLM en un solo comando sin necesidad de `--enable-lora`. El repositorio ocupa 23,89 GiB y está publicado bajo licencia Apache-2.0.

Su relevancia radica en que ofrece un pipeline de control de calidad automatizado para plataformas de ficción seriada en chino, con métricas de evaluación publicadas sobre un conjunto ciego de 22 libros no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen3_5_moe), con proyecciones de atención, atención lineal y expertos compartidos (System-1) |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), BF16 (proyecciones System-1 y lm_head); también existe versión GGUF Q4_K_M con imatrix |
| Idiomas soportados | Chino (principal), inglés (compatible con instrucciones mixtas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (14 shards, precisión mixta NVFP4 + BF16) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura MoE derivada de Qwen3.5-35B-A3B, con 10.240 expertos enrutados que permanecen en formato nativo ModelOpt NVFP4. Las 250 proyecciones System-1 (atención, atención lineal y expertos compartidos) y el cabezal de decisión de 264 slots (`lm_head`) se fusionan en BF16 tras un proceso de QAT de doble precisión (BF16 + Block-32 Q4 STE) y una recalibración L1 del cabezal. El entrenamiento completo incluye dos etapas (Stage 1 y Stage 2), cirugía de pesos espectral y el mencionado QAT, documentados en el repositorio del modelo base.

La innovación técnica principal es el modo de decisión System-1: en lugar de generar texto libre, el modelo realiza una única pasada hacia adelante para producir distribuciones de probabilidad sobre opciones predefinidas, puntuaciones continuas o clasificaciones binarias. Esto elimina la latencia de decodificación autoregresiva y permite integrar el modelo como filtro o scorer en pipelines de generación de contenido. El repositorio incluye scripts de servicio (`serve_decide.py`, `serve.sh`) que exponen un endpoint `/v1/decide` con soporte de prefix caching y `processed_logprobs`.

## Capacidades

- Decisión de calidad en tres niveles (`pass` / `revise` / `reject`) sobre continuaciones de novelas web chinas.
- Detección de borradores degenerados, repetitivos o con relleno (`noul`, clasificación binaria).
- Puntuación continua en 12 dimensiones literarias (0–5): consistencia de personajes, carisma, distinción de diálogos, coherencia argumental, consistencia de ambientación, ritmo, ganchos de suspense, recompensa emocional, densidad informativa, detalle visual, naturalidad lingüística y adecuación al género.
- Ranking por pares de continuaciones alternativas (Pairwise Ranking).
- Soporte de elección múltiple (2–256 opciones) mediante el endpoint `choice`.
- Modo de decisión en una sola pasada (System-1), sin generación de texto largo.
- Compatibilidad con vLLM y despliegue sin `--enable-lora`.
- No soporta tool calling, agentes multi-paso, visión, audio ni razonamiento conversacional general.

## Casos de uso

- Filtrado automático de continuaciones en plataformas de ficción seriada: el modelo evalúa cada borrador generado por un LLM y emite una decisión `pass`/`revise`/`reject` en una sola pasada, reduciendo coste computacional frente a un juez conversacional.
- Control de calidad en pipelines de generación asistida: integrado como etapa intermedia entre el generador y la publicación, intercepta borradores degenerados (repeticiones, relleno) con una tasa de falsos positivos de 0/100 en el conjunto de evaluación.
- Ranking de candidatos en generación multi-muestra: dado un conjunto de continuaciones alternativas, el modelo las ordena por pares para seleccionar la mejor sin intervención humana.
- Puntuación literaria granular para analítica editorial: los 12 ejes de score permiten monitorizar tendencias de calidad (ritmo, coherencia, ganchos) a lo largo de capítulos o series.
- Ajuste fino de generadores mediante señal de recompensa: las puntuaciones continuas pueden usarse como reward signal en RLHF o DPO para afinar modelos de generación de ficción.
- Detección de deriva narrativa en series largas: el eje de consistencia de personajes y ambientación permite alertar cuando una continuación contradice el canon establecido.
- Evaluación comparativa de versiones de modelos generadores: el modo pairwise ranking sirve para comparar dos generadores sobre el mismo contexto sin necesidad de anotación humana.

## Benchmarks y rendimiento

Evaluación sobre 22 libros no vistos en entrenamiento: 116 muestras individuales (100 continuaciones humanas normales + 16 borradores degenerados) y 21 pares de comparación.

| Versión | Macro-F1 decisión | ECE decisión | Consistencia de orden | Recall degenerados | Falsos positivos | MAE 12 dims | Pearson r 12 dims | Precisión pairwise |
|---|---|---|---|---|---|---|---|---|
| Stage 1 baseline | 0,6838 | 0,0871 | 0,9310 | 16/16 | 0/100 | 0,5192 | 0,6132 | 12/21 (57,1%) |
| Stage 2 Pre-QAT | 0,6860 | 0,0441 | 0,9224 | 16/16 | 0/100 | 0,4334 | 0,7033 | 15/21 (71,4%) |
| WebNovel-JEV-35B (BF16) | 0,7463 | 0,1519 | 0,8966 | 16/16 | 0/100 | 0,4062 | 0,7129 | 18/21 (85,7%) |
| **WebNovel-JEV-35B-NVFP4** | **0,7293** | **0,1464** | **0,9224** | **16/16** | **0/100** | **0,4085** | **0,7144** | **18/21 (85,7%)** |
| WebNovel-JEV-35B-GGUF (Q4_K_M) | 0,7318 | 0,1411 | 0,8879 | 16/16 | 0/100 | 0,4052 | 0,7123 | 19/21 (90,5%) |

La versión NVFP4 mantiene el rendimiento del maestro BF16 con una pérdida mínima en Macro-F1 (0,7293 frente a 0,7463) y mejora ligeramente la consistencia de orden y el Pearson r.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,89 GiB en disco; con overhead de activaciones y caché KV se estima un consumo de VRAM en torno a 26–30 GiB para despliegue con vLLM.
- GPU recomendadas: RTX PRO 6000 Blackwell 96GB (entorno de validación declarado), A100 40GB/80GB, H100. Cabe en GPUs consumer de gama alta con 24 GB solo si se reduce `MAX_MODEL_LEN` y `MAX_NUM_SEQS`, aunque no está garantizado.
- Opciones de despliegue: vLLM con los scripts incluidos (`serve.sh`, `serve_decide.py`); para GPUs consumer existe la versión GGUF Q4_K_M (20,78 GiB) para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada. El modo System-1 (una sola pasada) reduce la latencia frente a generación autoregresiva, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Macro-F1 / pairwise) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebNovel-JEV-35B-NVFP4 | 35B (MoE) | No disponible | 0,7293 / 85,7% | Apache-2.0 | Hugging Face |
| WebNovel-JEV-35B (BF16) | 35B (MoE) | No disponible | 0,7463 / 85,7% | Apache-2.0 | Hugging Face |
| WebNovel-JEV-35B-GGUF (Q4_K_M) | 35B (MoE) | No disponible | 0,7318 / 90,5% | Apache-2.0 | Hugging Face |
| autotrust/JEV-35B-NVFP4 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores especializados en evaluación de ficción china en la información proporcionada.

## Limitaciones y advertencias

- Optimizado exclusivamente para evaluación de continuaciones de novelas web chinas; la generalización a inglés u otros géneros no está verificada sistemáticamente.
- No es un modelo conversacional: no genera texto libre ni explicaciones de revisión; solo emite probabilidades, decisiones o puntuaciones estructuradas.
- El modo System-2 está desactivado por defecto (`JEV_DECIDE_SYSTEM2=0`); no se documentan prestaciones en ese modo.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero las puntuaciones pueden ser poco fiables fuera del dominio de entrenamiento.
- La calibración de temperatura por tarea (`calibration.json`) es específica del dominio; usarla fuera de él puede distorsionar las probabilidades.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-35B-A3B y autotrust/JEV-35B-NVFP4 pueden tener condiciones adicionales que deben verificarse antes de producción.
- El recuento de parámetros de 35B no está verificado por el autor; el tamaño real de pesos debe inferirse del repositorio (23,89 GiB).
- Requiere vLLM con soporte NVFP4 y las versiones de CUDA/driver correspondientes; no funciona en entornos sin aceleración Blackwell o superior para NVFP4 nativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-NVFP4
- Modelo base (BF16): https://huggingface.co/shiqianyan/WebNovel-JEV-35B
- Versión GGUF: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-GGUF
- Modelo de referencia NVFP4: https://huggingface.co/autotrust/JEV-35B-NVFP4
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
