# Shiftedx/NemoChonk-Nano-95B-A7B-Preview-MLX-oQ3.5e-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-oQ3.5e-MTP es una cuantizacion en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Shiftedx. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con vision integrada y una cabeza MTP (Multi-Token Prediction) nativa para decodificacion especulativa, pensado para ejecutarse en Apple Silicon con el runtime oMLX. El nombre indica 95.000 millones de parametros totales y unos 7.000 millones activos por token, aunque el recuento de parametros no esta verificado.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~95B con capacidades multimodales y contexto muy largo (hasta 224K-229K tokens) en un Mac de 64 GB de memoria unificada, algo imposible con las versiones en precision completa. El autor reporta ~77 tok/s con MTP activado y una fidelidad KL frente a la referencia de 0.023-0.148 segun dominio.

El repo ocupa 54,2 GB y requiere oMLX >= 0.8.7, ya que mlx-lm y mlx-vlm no pueden cargar el `model_type: mistral_large5`. La licencia es Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision y cabeza MTP; `model_type: mistral_large5` |
| Parametros totales | 95B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~7B (A7B, segun nombre del modelo) |
| Longitud de contexto | 224K tokens (autor recomienda `max_context_window` de 229376); probado hasta 238.749 tokens con needle found |
| Tipos de cuantizacion | oQ3.5e (3-bit affine grupo 64 en expertos down; MXFP4 en expertos up; 8-bit affine en atencion, DeltaProduct, expertos compartidos, FFN denso, indexer, embeddings y lm_head) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | MLX safetensors (repo de 54,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo Mistral Large 5 con 95B parametros totales y ~7B activos, segun la nomenclatura del repo. Incluye un modulo de atencion denominado DeltaProduct, expertos compartidos, FFN denso, un indexer (`wq_b`) y una torre de vision, lo que lo convierte en un modelo image-text-to-text. Ademas incorpora una cabeza MTP (Multi-Token Prediction) nativa que actua como mecanismo de decodificacion especulativa.

La cuantizacion se realizo con oMLX 0.8.7 mediante `quantize_oq_streaming(level=3.5, enhanced=True, preserve_mtp=True)` a partir del checkpoint consolidado original de Mistral, con asignacion de bits guiada por imatrix (`oq_imatrix_report.json`). El autor mantiene las proyecciones up de los expertos enrutados en MXFP4 (pesos nativos de Mistral) porque, segun su barrido de sensibilidad en llama.cpp, las proyecciones up son aproximadamente 2x mas sensibles que las down. Las proyecciones down se cuantizan a 3-bit affine con grupo 64. La torre de vision, las normas y las compuertas se mantienen en precision original. El proceso de build tardo 24 minutos en un M4 Max.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto combinados (torre de vision integrada).
- Razonamiento multi-turno con contexto muy largo (hasta 224K-238K tokens verificados con needle-in-a-haystack).
- Decodificacion especulativa mediante cabeza MTP nativa, con tasa de aceptacion del 68-86%.
- Soporte de tool calling y transcripciones agenticas (el benchmark de fidelidad incluye dominio "Agentic (tool-call transcripts)").
- Capacidades multilingues (dominio "Multilingual" evaluado en la tabla de fidelidad).
- Capacidad de generacion de codigo y JSON estructurado (dominios evaluados en velocidad y fidelidad).
- Modo texto sin vision mediante `skip_vision_encoder: true`, que ahorra ~3,3 GB de memoria.

## Casos de uso

- Asistente conversacional local en Mac de 64 GB: el modelo gestiona conversaciones multi-turno con hasta 224K tokens de contexto, permitiendo mantener historiales largos sin truncado y con latencia de prefill de ~300-634 tok/s.
- Analisis de documentos extensos con imagenes: al combinar torre de vision y contexto largo, puede procesar informes, capturas o figuras junto a texto de decenas de miles de tokens en una sola pasada.
- Generacion de codigo asistida en local: el dominio Code obtiene KL de 0.037 y 94,5% top-1 frente a la referencia, adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Agentes con tool calling: el dominio Agentic (transcripciones de llamadas a herramientas) mantiene KL de 0.148 y 92,6% top-1, lo que permite construir agentes multi-paso que invocan funciones y APIs.
- Generacion de JSON estructurado de alta velocidad: con MTP activado alcanza 97,2 tok/s en dominio JSON, util para extraccion de datos y pipelines de validacion.
- Procesamiento multilingue: el dominio Multilingual obtiene KL de 0.063 y 88,3% top-1, apto para traduccion y atencion al cliente en varios idiomas.
- Recuperacion sobre corpus largos (RAG de contexto extendido): el needle-in-a-haystack se supera hasta 238.749 tokens, util para busqueda semantica sobre bases documentales extensas.

## Benchmarks y rendimiento

Fidelidad frente a la referencia (MXFP4 experts + BF16 trunk), metrica KL / mismo top-1:

| Dominio | Este modelo (MLX, 54,2 GB) | GGUF IQ3 (44,8 GB) |
|---|---:|---:|
| Code | 0,037 / 94,5% | 0,025 / 95,0% |
| Prose | 0,023 / 93,6% | 0,032 / 92,4% |
| Agentic (tool-call transcripts) | 0,148 / 92,6% | 0,164 / 92,1% |
| Multilingual | 0,063 / 88,3% | 0,095 / 85,6% |

Velocidad en M4 Max 64 GB, oMLX 0.8.7, 1 peticion, temp 0, 600 tokens (tok/s):

| Modo | Code | Prose | Agent | JSON |
|---|---:|---:|---:|---:|
| MTP off | 64,4 | 64,3 | 64,3 | 64,2 |
| MTP on | 74,7 | 75,9 | 86,2 | 97,2 |

Contexto (Mac 64 GB, vision cargada, 1 peticion):

| Tokens de prompt | Resultado | Prefill |
|---:|---|---:|
| 78.299 | needle found | 634 tok/s |
| 162.131 | needle found | 328 tok/s |
| 238.749 | needle found | 297 tok/s |
| ~315.000 | rechazado por memory guard (necesita 59,1 GB > limite Metal de 58 GiB) | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Repo de pesos: 54,2 GB en disco.
- Memoria unificada: ~58-59 GB para contexto muy largo con vision cargada; el autor ejecuta en Mac de 64 GB con `omlx serve --memory-guard-gb 60` (por debajo de `iogpu.wired_limit_mb`).
- Hardware recomendado: Apple Silicon con 64 GB o mas de memoria unificada (M4 Max validado por el autor).
- No cabe en GPUs consumer con menos de 64 GB de VRAM; no hay version CUDA en este repo (existe una variante GGUF IQ3 de 44,8 GB para llama.cpp).
- Despliegue: exclusivamente oMLX >= 0.8.7; mlx-lm y mlx-vlm no pueden cargar el `model_type: mistral_large5`. Alternativa GGUF con llama.cpp en el repo enlazado.
- Ahorro de memoria: `skip_vision_encoder: true` libera ~3,3 GB para uso solo de texto.
- Latencia y throughput estimados: 64-97 tok/s en M4 Max 64 GB segun dominio y si MTP esta activo; prefill de 297-634 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX oQ3.5e MTP) | 95B totales / ~7B activos | 224K-238K | MLX safetensors, 54,2 GB | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Shiftedx/NemoChonk-Nano-95B-A7B-Preview-GGUF-IQ3-MTP | 95B / ~7B | no disponible | GGUF IQ3, 44,8 GB | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / ~7B | no disponible | safetensors originales | Mistral 5 Ecosystem Open-Weight | Hugging Face |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria fuera de las dos variantes cuantizadas del mismo modelo base.

## Limitaciones y advertencias

- El recuento de parametros (95B / A7B) proviene del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Requiere oMLX >= 0.8.7; mlx-lm y mlx-vlm no cargan el `model_type: mistral_large5`.
- Con MTP activado, la salida greedy puede diferir ligeramente de la version sin MTP; los resultados no son bit-exactos.
- El memory guard por defecto rechaza peticiones con vision cargada en Mac de 64 GB; es necesario fijar un techo manualmente (por ejemplo, 60 GB) y permanecer por debajo de `iogpu.wired_limit_mb`.
- El contexto maximo practico en 64 GB es ~238K tokens; ~315K tokens se rechaza por falta de memoria.
- La licencia Mistral 5 Ecosystem Open-Weight impone restricciones de uso comercial que deben consultarse en `LICENSE.md` antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no hay informacion disponible en la ficha proporcionada sobre evaluaciones de sesgo o tasas de alucinacion.
- Idiomas soportados: no disponibles; aunque se evalua un dominio multilingue, no se detallan los idiomas cubiertos.
- Cuantizacion agresiva (3-bit en expertos down): la fidelidad KL en dominios como Agentic (0,148) es notablemente mayor que en Prose (0,023), lo que puede afectar tareas sensibles a la precision.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/NemoChonk-Nano-95B-A7B-Preview-MLX-oQ3.5e-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version GGUF: https://huggingface.co/Shiftedx/NemoChonk-Nano-95B-A7B-Preview-GGUF-IQ3-MTP
- Licencia: LICENSE.md en el repositorio
