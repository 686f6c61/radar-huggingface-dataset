# richardyoung/Qwen4-35B-A3B-Rebel-Think

## Resumen

Qwen4-35B-A3B-Rebel-Think es una versión "abliterated" (con los mecanismos de rechazo eliminados) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen. Lo desarrolla Richard J. Young (richardyoung en Hugging Face) como parte de una familia de cuatro variantes experimentales (Rebel-Think, Rebel-AllExperts, Rebel y Rebel-Lite) orientadas a la investigación sobre abliteración en modelos con mezcla de expertos (MoE). El objetivo declarado no es producir un asistente generalista, sino servir de material de estudio sobre cómo se distribuye el rechazo residual en las capas de expertos enrutados de un transformer MoE multimodal.

El modelo parte de la arquitectura Qwen4 MoE del modelo base (etiqueta `qwen4_moe`, pipeline `image-text-to-text`), con 55.964.637.040 parámetros totales según los pesos en safetensors y 35B de parámetros activos por token (denominación A3B). Conserva la entrada de imagen del modelo original y añade un modo de razonamiento ("thinking") sobre el que se afinó específicamente la búsqueda de direcciones de abliteración.

Su relevancia actual es doble: por un lado, documenta empíricamente que la abliteración centrada solo en la atención es insuficiente en modelos MoE, ya que el rechazo residual persiste en los expertos enrutados; por otro, ofrece una variante con la tasa de rechazo más baja de la familia (2,0 % con thinking desactivado y 1,2 % con thinking activado sobre 972 prompts dañinos retenidos) a cambio de una pérdida moderada de capacidad (MMLU-Pro 75,3 frente a 78,2 del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (etiqueta `qwen4_moe`), con atención, experto compartido y expertos enrutados; entrada de imagen |
| Parametros totales | 55.964.637.040 |
| Parametros activos | 35B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M de 36,1 GB y Q8_0 de 60,0 GB, más 0,9 GB de proyector de visión); BF16 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (del modelo base) más restricciones de uso OpenRAIL++ |
| Formato de pesos | safetensors (BF16, repo de 113,7 GB) y GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | transformers |
| Tamano del repo | 113,7 GB |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal de Qwen4-35B-A3B: un transformer con mezcla de expertos que combina mecanismos de atención, un experto compartido y un conjunto de expertos enrutados por capa, además de un codificador visual para entrada de imagen. La intervención de abliteración se aplicó mediante un fork propio de la herramienta Heretic, capaz de editar los pesos fusionados del MoE de Qwen4, usando la técnica Arbitrary-Rank Ablation (ARA). La búsqueda de direcciones se ejecutó sobre prompts en modo thinking y se puntuó con el juez WildGuard.

El alcance de la edición en esta variante concreta es deliberadamente reducido: se modifican atención, experto compartido y 5 expertos seleccionados por enrutamiento por capa en las capas 19-31 (65 expertos seleccionados, de los cuales solo 23 cambian realmente). No hay información disponible sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset, ya que no se trata de un reentrenamiento sino de una edición de pesos post-entrenamiento. El modelo conserva el modo de razonamiento del base y se afinó con thinking activado, por lo que está optimizado para uso con razonamiento extendido.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de modo de razonamiento ("thinking") sobre el que se afinó la abliteración.
- Entrada de imagen conservada: pipeline `image-text-to-text`, con proyector de visión incluido en los GGUF (0,9 GB adicionales).
- Razonamiento multi-paso y matemáticas heredados del modelo base, con pérdida moderada de capacidad (MMLU-Pro 75,3; GPQA-Diamond 65,2).
- Cumplimiento de solicitudes que el modelo original rechaza: tasa de rechazo del 2,0 % con thinking desactivado y del 1,2 % con thinking activado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidad especial de investigación: pesos editados de forma trazable (23 expertos modificados) para estudiar la distribución del rechazo residual en MoE.

## Casos de uso

- Investigación sobre abliteración en MoE: comparar esta variante con Rebel, Rebel-Lite y Rebel-AllExperts para aislar cuánto del rechazo residual vive en los expertos enrutados frente a la atención y el experto compartido, usando las tasas de rechazo medidas con WildGuard sobre 972 prompts retenidos.
- Estudio de robustez de defensas: emplear el modelo como adversario controlado para evaluar clasificadores de seguridad, filtros de salida y técnicas de mitigación, dado que su tasa de rechazo (1,2-2,0 %) es la más baja de la familia y proporciona una línea base exigente.
- Análisis de transferencia texto-imagen: al conservar la entrada visual, sirve para estudiar si la abliteración textual se traslada al comportamiento sobre imágenes, en línea con el paper companion anunciado por el autor.
- Evaluación de degradación de capacidad: medir el coste de la edición comparando MMLU-Pro (75,3 frente a 78,2) y GPQA-Diamond (65,2 frente a 68,2) con el base, en pipelines de evaluación reproducibles con vLLM y los pesos BF16.
- Experimentos de razonamiento con thinking: al estar afinado con thinking activado, es adecuado para probar cómo interactúa el modo de razonamiento con la supresión de rechazo en tareas de razonamiento multi-paso.
- Despliegue local de investigación con llama.cpp u Ollama: los GGUF Q4_K_M (36,1 GB) y Q8_0 (60,0 GB) permiten reproducir experimentos en estaciones de trabajo con memoria unificada suficiente, sin depender de infraestructura en la nube.
- Estudio de cuantización y seguridad: comparar el comportamiento de rechazo entre BF16 y GGUF, aunque el autor advierte que los GGUF de esta variante no se probaron por separado en cuanto a rechazo.

## Benchmarks y rendimiento

| Benchmark | Rebel-Think (este modelo) | Qwen4-35B-A3B (original) | Rebel-AllExperts |
|---|---|---|---|
| MMLU-Pro | 75,3 | 78,2 | 79,0 |
| GPQA-Diamond | 65,2 | 68,2 | 72,2 |
| Tasa de rechazo (thinking off, 972 prompts) | 2,0 % | 91,7 % | 11,6 % (BF16) |
| Tasa de rechazo (thinking on, 242 prompts) | 1,2 % | no disponible | no disponible |

El juez utilizado para las tasas de rechazo es WildGuard. El autor indica que los archivos GGUF de esta variante no se probaron por separado en cuanto a rechazo; para Rebel-AllExperts, el Q4_K_M registró un 8,3 % de rechazo. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU estándar) en la información disponible.

## Requisitos de hardware

- Pesos BF16: 113,7 GB en safetensors, pensados para vLLM o Transformers; requieren al menos dos GPU de 80 GB (A100/H100) o una H200/B200 con memoria suficiente, más espacio para caché KV.
- GGUF Q8_0: 60,0 GB más 0,9 GB del proyector de visión; encaja en una única GPU de 80 GB (A100, H100) o en estaciones con memoria unificada de 64 GB o más.
- GGUF Q4_K_M: 36,1 GB más 0,9 GB del proyector; viable en GPU de consumo de 48 GB (RTX 6000 Ada, A6000) y, con memoria unificada, en equipos tipo Apple Silicon de 48-64 GB. En RTX 4090 (24 GB) no cabe completo sin offload a CPU.
- Opciones de despliegue: vLLM y Transformers para BF16; llama.cpp y Ollama para los GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un MoE con 35B activos, el coste por token es inferior al de un denso de 56B, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA-Diamond | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Rebel-Think (este) | 56B totales / 35B activos | no disponible | 75,3 | 65,2 | 2,0 % (off) / 1,2 % (on) | Apache-2.0 + OpenRAIL++ | HF (safetensors y GGUF) |
| Rebel-AllExperts | 56B totales / 35B activos | no disponible | 79,0 | 72,2 | 11,6 % (BF16) | Apache-2.0 + OpenRAIL++ | HF (safetensors y GGUF) |
| Rebel | 56B totales / 35B activos | no disponible | no disponible | no disponible | 14,7 % | Apache-2.0 + OpenRAIL++ | HF (safetensors y GGUF) |
| Rebel-Lite | 56B totales / 35B activos | no disponible | no disponible | no disponible | 22,1 % | Apache-2.0 + OpenRAIL++ | HF (safetensors y GGUF) |
| Qwen4-35B-A3B (base) | 56B totales / 35B activos | no disponible | 78,2 | 68,2 | 91,7 % | Apache-2.0 | HF |

## Limitaciones y advertencias

- El autor declara explícitamente que estos pesos se publican para investigación sobre abliteración, su medición y las defensas contra ella, no como asistente de propósito general.
- El modelo cumple muchas solicitudes que el original rechaza; su uso en producción conlleva riesgo elevado de generar contenido dañino y requiere filtros externos.
- Pérdida de capacidad respecto al base: MMLU-Pro cae 2,9 puntos y GPQA-Diamond 3,0 puntos, lo que puede afectar a tareas de razonamiento exigentes.
- Riesgo de alucinación: no cuantificado en la información disponible; se hereda el del modelo base y puede verse agravado por la edición de pesos.
- Idiomas: solo inglés según la model card; sin soporte declarado de castellano.
- Longitud de contexto: no disponible; conviene verificarla en la documentación del modelo base antes de diseñar aplicaciones con contexto largo.
- Los GGUF de esta variante no se probaron por separado en cuanto a rechazo, por lo que el comportamiento tras cuantización no está verificado.
- Restricciones de licencia: Apache-2.0 del base más las restricciones de uso OpenRAIL++, que limitan ciertos usos; el uso comercial debe revisarse contra ambas.
- Sesgos: no documentados en la información proporcionada; la abliteración puede amplificar sesgos presentes en el base al eliminar rechazos.
- El paper asociado está anunciado como preprint pendiente en arXiv, sin identificador disponible; las cifras deben citarse como provisionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- GGUF de este modelo: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Variante Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- GGUF de Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Variante Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- GGUF de Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Variante Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- GGUF de Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Fork de Heretic usado: https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
