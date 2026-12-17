# trinadin/DeepSeek-V4-Flash-Vision-TP3-3x-DGX-Spark

## Resumen

DeepSeek-V4-Flash-Vision-TP3-3x-DGX-Spark es una receta de despliegue (serving recipe) publicada por el usuario trinadin para servir el checkpoint DeepSeek-V4-Flash-Vision-Exp de DeepSeek en paralelo de tensores (TP=3) sobre tres nodos NVIDIA DGX Spark (GB10) conectados mediante una malla RoCE CX-7. No es un modelo nuevo: es un perfil de configuración de vLLM con parches propios que habilitan el despliegue tensor-parallel de este checkpoint con la torre de visión nativa activa, decodificación especulativa DSpark k=5 y una ruta de prefill con paralelismo de secuencia portada.

El problema que resuelve es de infraestructura: el checkpoint completo en pesos mixtos FP4+FP8 ocupa unos 170 GB, lo que exige repartirlo entre varias máquinas, y la partición TP=3 no divide limpiamente los grupos de atención del modelo original (o_group count 8). La receta aplica un kit de padding 8→9 y un runtime con clase de serving multimodal funcional. Con ello reporta cifras medidas de ~99 tok/s en flujo único, ~1K tok/s agregados con 32 streams, un pool de KV de ~4,1M tokens (≈3,9 sesiones simultáneas de 1M de contexto), hasta 8 imágenes por petición con ~0,7 s de TTFT de imagen y una ventana de contexto de 1M tokens.

Su relevancia actual es doble: por un lado permite ejecutar un modelo de visión y contexto millón en hardware de escritorio o de laboratorio (tres DGX Spark) en lugar de un clúster de GPUs de centro de datos; por otro, documenta una metodología de medición reproducible y un registro de retractaciones (docs/FIXLOG.md) que resulta útil como referencia para cualquiera que valide despliegues similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (checkpoint base DeepSeek-V4-Flash-Vision-Exp; el README menciona "hybrid models with recurrent-s..." truncado y un árbol "V4.0-vision" en el runtime) |
| Parametros totales | No disponible (pesos nativos mixtos FP4+FP8 de ~170 GB en total) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Pesos nativos mixtos FP4+FP8 (no se documentan otras cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (se sirve con vLLM; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La ficha corresponde a un perfil de serving, no a un entrenamiento. El checkpoint base es DeepSeek-V4-Flash-Vision-Exp, con pesos nativos mixtos FP4+FP8 (~170 GB), una torre de visión ViT + Aligner incluida en el checkpoint (solo procesa imágenes adjuntas en mensajes de usuario; el límite de imágenes por petición lo fija el flag mm-limit del motor, con valor por defecto 8 y validado muy por encima) y un módulo draft DSpark entrenado para decodificación especulativa con k=5.

El despliegue se hace con vLLM sobre tres DGX Spark (GB10) en TP=3, gracias a tres piezas: un kit de padding de grupos de atención de 8 a 9 (heads-per-group constante) que hace divisible por 3 el número de grupos, procedente del repositorio localaiguyy/DeepSeek-V4-Flash-DSpark-3x-DGX-Spark (MIT); una imagen de runtime con clase de serving multimodal operativa (dspark-vllm-gx10, ya que la mayoría de forks de esta línea solo sirven texto); y cuatro appliers propios en patches/ (prefill con paralelismo de secuencia, cadencia de diferimiento prefill-decode N=2, admisión interactiva prioritaria y cierre del wedge de JIT por geometría de chunk). La configuración de referencia incluye 32 secuencias (captura 192), MNBT 8192, umbral de prefill largo 1024, chunk adaptativo activado, política de scheduling priority y gmu 0.80 (0.78 si hay tenants de GPU/CPU junto a los ranks).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con ventana de contexto de hasta 1M tokens, con recall instruido verificado palabra por palabra hasta ~950K tokens.
- Comprensión de imágenes mediante torre ViT + Aligner nativa: hasta 8 imágenes por petición por defecto (ampliable por flag del motor), con ~0,7 s de TTFT de imagen.
- Decodificación especulativa DSpark k=5 para reducir latencia en generación.
- Serving multi-stream: hasta 32 secuencias concurrentes con ~1K tok/s agregados.
- Reutilización de prefijos en caliente: ~14× de mejora efectiva de TTFT sobre prefijos reproducidos.
- Paralelismo de secuencia en prefill para prompts profundos (chunks de ~8K en modo solo).
- Admisión interactiva prioritaria: las conversaciones entrantes se protegen durante cargas masivas (requiere el flag --scheduling-policy priority).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingües específicas en la información disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar hasta 1M tokens de contexto con recall verificado a ~950K y adjuntar hasta 8 imágenes por petición, lo que permite resumir o extraer datos de informes extensos con figuras sin trocear el documento.
- Asistencia sobre repositorios de código: con ~99 tok/s en flujo único en streams de tipo código, es viable un asistente que reciba ficheros completos y contexto de proyecto dentro de la ventana de 1M tokens.
- Atención al cliente multi-turno: el pool de KV de ~4,1M tokens soporta ~3,9 sesiones simultáneas de contexto completo de 1M, suficiente para conversaciones muy largas con historial íntegro.
- Procesamiento por lotes de imágenes y texto: con 32 streams concurrentes y ~1K tok/s agregados, se pueden clasificar o describir lotes de documentos escaneados con imágenes adjuntas.
- Evaluación de modelos en laboratorio: el perfil permite servir el checkpoint oficial o derivados (el autor validó sobre una abliteración con proyección de dirección de rechazo rank-1) y comparar comportamiento con la misma configuración de motor.
- Investigación sobre serving distribuido: la receta documenta una metodología de medición (regla de aguja de recall instruido, etiquetado frío/caliente y solo/mixto, disciplina A/B en el mismo arranque, puerta de inactividad) reutilizable para validar otros despliegues TP.
- Despliegue en hardware de laboratorio: tres DGX Spark con enlace RoCE CX-7 sustituyen a un clúster de GPUs de centro de datos para servir un modelo de ~170 GB con visión y contexto millón.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El README sí reporta métricas de serving medidas por el autor:

| Metrica | Valor |
|---|---|
| Throughput en flujo único (streams de código) | ~99 tok/s |
| Throughput agregado a 32 streams | ~1K tok/s |
| Pool de KV | ~4,1M tokens (≈3,9 sesiones de 1M simultáneas) |
| Recall instruido verificado | Palabra exacta hasta ~950K tokens |
| Imágenes por petición | 8/8 a ~0,7 s de TTFT de imagen |
| Mejora de TTFT en prefijos calientes reproducidos | ~14× efectiva |
| Tiempo de arranque | ~5 min con ~110 clases de formas precalentadas (C=1–32 + combinaciones de sampler) |
| Headroom por nodo | ~8–11 GiB (gmu 0.80 sin tenants; 0.78 con tenants) |

## Requisitos de hardware

- VRAM: el checkpoint completo ocupa ~170 GB en FP4+FP8, repartidos en TP=3 sobre tres nodos DGX Spark (GB10); no se indica el reparto exacto por nodo.
- GPU: tres NVIDIA DGX Spark (GB10) conectados por una malla RoCE CX-7; no se documentan otras GPU compatibles.
- Consumer GPU: no cabe en una GPU de consumo individual; el diseño exige los tres nodos.
- Despliegue: vLLM con la imagen dspark-vllm-gx10 y los parches del repositorio; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~99 tok/s en flujo único, ~1K tok/s agregados a 32 streams, ~0,7 s de TTFT de imagen, arranque de ~5 min.
- Memoria: gmu 0.80 por defecto (0.78 si hay tenants de GPU/CPU junto a los ranks), con ~8–11 GiB de headroom por nodo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación más directa sería con el checkpoint base deepseek-ai/DeepSeek-V4-Flash-Vision-Exp servido de forma no distribuida, pero no se aportan cifras de ese despliegue. Otras alternativas de la misma categoría (modelos de visión con contexto millón servidos en TP) no están documentadas aquí.

## Limitaciones y advertencias

- El repositorio es una receta de serving, no un modelo: los pesos provienen de deepseek-ai/DeepSeek-V4-Flash-Vision-Exp y pueden cambiar sin aviso; la receta hereda el árbol del motor de la imagen de terceros y hay que revalidar los parches si se re-pinnea la imagen.
- Dos issues abiertos de vLLM afectan a este stack como clases heredadas, no confirmadas en este checkpoint: el misdispatch de uniform-decode (issue #53051), por el que un prefill puede despacharse a un grafo CUDA capturado para decodificación especulativa cuando el número de tokens programados coincide con uniform_decode_query_len × num_reqs, y un segundo issue sobre modelos híbridos con componentes recurrentes (texto truncado en la información disponible).
- La validación se hizo sobre una abliteración derivada (proyección de dirección de rechazo rank-1), no sobre el checkpoint oficial; el autor recomienda repetir la sonda de rechazo y cordura con los pesos elegidos.
- El límite de imágenes por petición lo impone el flag del motor (por defecto 8), no el modelo.
- Los valores de gmu asumen ausencia de tenants; con tenants hay que bajar a 0.78.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos; al ser una receta, estas propiedades dependen del checkpoint base.
- Licencia MIT en el repositorio de la receta; la licencia y restricciones del checkpoint base no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/trinadin/DeepSeek-V4-Flash-Vision-TP3-3x-DGX-Spark
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp
- Kit de padding TP=3 (localaiguyy): https://github.com/localaiguyy/DeepSeek-V4-Flash-DSpark-3x-DGX-Spark
- Issue upstream de vLLM #53051: https://github.com/vllm-project/vllm/issues/53051
