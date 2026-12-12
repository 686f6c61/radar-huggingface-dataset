# rariruluis/clef-2-NVFP4

## Resumen

Clef-2 NVFP4 es una cuantización independiente del modelo Cloudflare/clef-2, un modelo de decisión de arquitectura MoE (mezcla de expertos) que, en lugar de generar texto libre, recibe un estado y un esquema de preguntas y devuelve respuestas tipadas en un único paso forward. El autor de la cuantización es rariruluis, y el modelo base lo desarrolla Cloudflare. Resuelve el problema de clasificación estructurada y enrutamiento de decisiones con alta precisión, evitando la generación autoregresiva de texto.

La relevancia de esta versión radica en su compresión: solo los expertos enrutados se cuantizan a NVFP4 W4A4 (40 capas × 256 expertos en las proyecciones gate, up y down), mientras que los 1.386 tensores restantes del backbone y MTP se conservan en BF16 verificados byte a byte. El checkpoint total pasa de 113,87 GB a 67,58 GB, un 40,65% menos, con una pérdida media de solo 0,41 puntos en el índice de decisión pareado respecto a BF16.

El modelo tiene 56.823.261.843 parámetros totales y está pensado para ejecutarse con vLLM mediante un adaptador específico que conecta la cabeza de decisión conjunta al pooler `token_classify` de vLLM. No funciona con un endpoint estándar de chat-completions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con cabeza de decisión conjunta y torre de visión; base Qwen4 |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados; BF16 en backbone, MTP y tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 8-bit |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con 40 capas y 256 expertos por capa en las proyecciones gate, up y down. Incluye expertos compartidos, routers, atención, torre de visión, LM head y una tabla n-gram de 40,96 GB en BF16. Dispone además de una cabeza de decisión conjunta separada que produce respuestas tipadas (elección, puntuación, sí/no) en un solo paso forward, y de pesos MTP (multi-token prediction). La cuantización NVFP4 afecta únicamente a los expertos enrutados, que pasan a W4A4 con valores E2M1 y escalas UE4M3; el resto de tensores se mantiene en BF16 y fue verificado por dtype, forma y SHA-256 contra el modelo fuente.

El adaptador de vLLM selecciona `moe_backend="cutlass"` y utiliza el método `CompressedTensorsW4A4Nvfp4MoEMethod` con `CutlassExpertsFp4` y `use_a16=False`. El perfilado registra 40 llamadas a `_C::scaled_fp4_experts_quant`, 40 a `_C::silu_and_mul_scaled_fp4_experts_quant` y 80 a `_C::cutlass_fp4_group_mm`, con 80 lanzamientos `GemmUniversal` usando `MainloopSm120ArrayTmaWarpSpecializedBlockScaled`. Los GEMM agrupados usan entradas y pesos FP4, mientras que las salidas y el resto de capas permanecen en mayor precisión. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Toma de decisiones estructurada: recibe un estado y un esquema de preguntas y devuelve respuestas tipadas (elección entre criterios, puntuación en escala y sí/no) en un único paso forward.
- Clasificación y enrutamiento: asignación de mensajes a departamentos, estimación de urgencia y detección de incidencias.
- Procesamiento de texto y JSON como entradas del adaptador.
- Conservación de pesos de imagen y vídeo del modelo original, aunque el adaptador y la evaluación cubren solo texto.
- Cabeza de decisión conjunta conectada al pooler `token_classify` de vLLM.
- No soporta un endpoint estándar de chat-completions; requiere el adaptador `clef_vllm` y un proceso Python dedicado.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket como estado y un esquema con preguntas de departamento, urgencia y detección de caída de servicio, devolviendo respuestas tipadas en un solo paso. El ejemplo de la model card obtuvo `technical` con 0,9866 de confianza, urgencia 1,9336 sobre 2 y probabilidad de caída de 0,9724.
- Enrutamiento de correo entrante: clasificación automática de mensajes hacia equipos de facturación o técnico mediante preguntas de tipo elección con criterios definidos.
- Priorización de incidencias: uso de preguntas de tipo puntuación para ordenar colas de trabajo según urgencia en una escala configurable.
- Detección binaria de anomalías operativas: preguntas de tipo sí/no para identificar si un servicio está caído o si un pedido está bloqueado, con probabilidad asociada.
- Extracción de decisiones en pipelines de datos: integración en flujos que necesitan respuestas discretas y consistentes sobre estados de negocio, aprovechando que el modelo devuelve todas las respuestas en un único forward.
- Evaluación de consistencia en producción: al mantener el 99,12% de coincidencia en respuestas discretas respecto a BF16, es adecuado para sustituir la versión BF16 en entornos con restricciones de memoria sin reentrenar el esquema de preguntas.
- Despliegue en una sola GPU Blackwell: con 67,58 GB de checkpoint, cabe en una NVIDIA RTX PRO 6000 Blackwell Server Edition, lo que permite ejecutar el modelo de decisión en hardware de una sola tarjeta.

## Benchmarks y rendimiento

| Metrica | BF16 | NVFP4 | Diferencia |
|---|---:|---:|---:|
| Media no ponderada del Paired Decision Index (41 métricas) | 84,50 | 84,09 | -0,41 (IC 95%: -0,80 a -0,01) |
| Solicitudes con respuesta válida | 6.000/6.000 | 6.000/6.000 | 0 |
| Coincidencia de respuestas discretas por campo | — | 99,12% (46.501 campos) | — |
| Solicitudes con todos los campos idénticos | — | 94,32% (5.659/6.000) | — |
| GPQA Diamond (receta inicial) | 92/120 | 85/120 | -5,83 (IC 95%: -10,00 a -1,67) |
| GPQA Diamond (selección por experto) | 92/120 | 83/120 | -7,50 (IC 95%: -13,33 a -2,50) |
| cfcolor (GPTQ solo) | 97/120 | 91/120 | -6 |
| Media con GPTQ solo | — | 83,99 | — |
| Media con receta inicial | — | 83,90 | — |

Las 6.000 solicitudes usadas en la comparación sirvieron también para seleccionar la receta de cuantización, por lo que no constituyen un conjunto de test independiente. En GPQA Diamond, BF16 acertó 10 preguntas que NVFP4 falló, y NVFP4 acertó una que BF16 falló.

## Requisitos de hardware

- Checkpoint NVFP4: 67,58 GB en total (frente a 113,87 GB en BF16); el payload de expertos enrutados con escalas ocupa 18,12 GB (frente a 64,42 GB).
- GPU probada: una NVIDIA RTX PRO 6000 Blackwell Server Edition (SM120), Linux x86-64.
- Entorno verificado: Python 3.12, CUDA 13.2, PyTorch 2.14.0+cu132 y vLLM build 47ef7350b.
- La tabla n-gram de 40,96 GB en BF16 se mantiene en memoria de CPU paginada en ambas ejecuciones, lo que reduce la VRAM necesaria en GPU.
- Despliegue mediante vLLM con el adaptador `clef_vllm` incluido; requiere un proceso Python dedicado y `VLLM_ENABLE_V1_MULTIPROCESSING=0`.
- Dependencias: `transformers==5.27.1`, `compressed-tensors==0.20.1`, `tiktoken` y `blobfile`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| rariruluis/clef-2-NVFP4 | 56.823.261.843 | no disponible | Apache 2.0 | safetensors NVFP4 | Cuantización W4A4 de expertos; 67,58 GB |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | no disponible | safetensors BF16 | Modelo base; 113,87 GB; media 84,50 en el índice |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos de decisión comparables en la información proporcionada |

## Limitaciones y advertencias

- No funciona con un endpoint estándar de chat-completions: la cabeza de decisión conjunta requiere el adaptador `clef_vllm` y un proceso Python dedicado.
- El adaptador usa internals de una build concreta de vLLM (47ef7350b) y registra un override de Qwen4 local al proceso; cambios de versión pueden romper la compatibilidad.
- La evaluación cubre solo texto; los pesos de imagen y vídeo se conservan pero no se han evaluado.
- Pérdida de precisión en tareas de razonamiento: GPQA Diamond cae de 92/120 a 83/120 con la selección por experto (-7,50 puntos), y cfcolor baja de 97/120 a 91/120 con GPTQ solo.
- Las 6.000 solicitudes de evaluación se usaron para seleccionar la receta de cuantización, por lo que no son un test independiente y los intervalos de confianza pueden estar optimistas.
- La comparación de coincidencia (99,12%) cuenta cada pregunta por separado y no compara las probabilidades subyacentes, solo las respuestas discretas.
- Idiomas soportados: no disponible.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Cloudflare/clef-2, que no se detalla.
- El checkpoint requiere verificación de integridad con `sha256sum -c model.sha256` antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rariruluis/clef-2-NVFP4
- README en japonés: https://huggingface.co/rariruluis/clef-2-NVFP4/blob/main/README_ja.md
- Modelo base: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Checksums de pesos: https://huggingface.co/rariruluis/clef-2-NVFP4/blob/main/model.sha256
- Perfilado de kernels: https://huggingface.co/rariruluis/clef-2-NVFP4/blob/main/evaluation/kernel.json
- Comparación inicial: https://huggingface.co/rariruluis/clef-2-NVFP4/blob/main/evaluation/initial-comparison.json
- Intervalos de la comparación inicial: https://huggingface.co/rariruluis/clef-2-NVFP4/blob/main/evaluation/initial-intervals.json
- Comparación GPTQ: https://huggingface.co/rariruluis/clef-2-NVFP4/blob/main/evaluation/gptq-comparison.json
- Intervalos de la selección por experto: https://huggingface.co/rariruluis/clef-2-NVFP4/blob/main/evaluation/intervals.json
- Build de vLLM utilizada: https://github.com/vllm-project/vllm/tree/47ef7350bbd28f5b15d2d269cf3ad5e8c94ed00b
