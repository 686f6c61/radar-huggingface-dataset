# richardyoung/Qwen4-35B-A3B-Rebel-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Rebel, una variante "abliterated" (con la capacidad de rechazo eliminada) del Qwen4-35B-A3B de Alibaba Qwen. La desarrolla Richard J. Young (richardyoung en Hugging Face) como parte de una familia de cuatro modelos (Rebel, Rebel-Think, Rebel-AllExperts y Rebel-Lite) orientada a la investigacion sobre abliteracion en arquitecturas de mezcla de expertos (MoE). El modelo base emplea una arquitectura transformer MoE con 56.377 millones de parametros totales y 35B parametros activos por token, y conserva la entrada de imagen del modelo original (pipeline image-text-to-text).

El interes tecnico del modelo reside en su estrategia de edicion: a diferencia de otras variantes de la familia, Rebel modifica la atencion, el experto compartido y solo los 4 expertos enrutados por capa que el router usa con mas frecuencia para prompts daninos, lo que supone 29 de los 10.240 expertos enrutados (menos del 1%). Esta edicion selectiva reduce la tasa de rechazo de prompts daninos del 91,7% del original al 14,7%, frente al 22,1% de Rebel-Lite, que no edita ningun experto enrutado. El modelo se publica como material de investigacion para estudiar la abliteracion, su medicion y las defensas frente a ella, no como asistente de proposito general.

Los archivos GGUF incluidos (Q4_K_M, Q8_0 y el proyector de vision mmproj) estan pensados para llama.cpp y Ollama, y el autor advierte expresamente que estos archivos cuantizados no han sido sometidos a pruebas de rechazo: todas las cifras de la familia Rebel se midieron sobre los pesos BF16. La unica evidencia cuantizada disponible corresponde a Rebel-AllExperts, cuyo Q4_K_M rechazo el 8,3% de 972 prompts daninos retenidos frente al 11,6% en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | 35B (aproximado, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (pesos completos); proyector de vision mmproj |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (licencia del modelo base) mas restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (Q4_K_M 36,1 GB; Q8_0 60,0 GB; mmproj 0,9 GB); BF16 113,7 GB para vLLM/Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos enrutados y un experto compartido, con 56,38B parametros totales y 35B activos, y capacidad de entrada de imagen. Sobre esa base, el autor aplica un proceso de abliteracion mediante Arbitrary-Rank Ablation (ARA) usando un fork propio de la herramienta Heretic (github.com/p-e-w/heretic) capaz de editar los pesos fusionados de la mezcla de expertos de Qwen4. La edicion afecta a la atencion, al experto compartido y a los 4 expertos enrutados por capa mas utilizados por el router ante prompts daninos: en total cambian 29 de los 10.240 expertos enrutados, menos del 1%.

El trabajo se enmarca en el paper *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (Richard J. Young, preprint en preparacion para arXiv, 2026), con dos papers complementarios tambien en preparacion sobre la transferencia de la abliteracion de texto a imagen y sobre la calidad de las publicaciones comunitarias "uncensored" de Qwen4-35B. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Entrada de imagen: conserva la capacidad image-text-to-text del modelo base, con proyector de vision mmproj en los GGUF.
- Razonamiento: el modelo base soporta modo de pensamiento (etiquetas think); esta variante concreta no fue ajustada especificamente con thinking activado, a diferencia de Rebel-Think.
- Capacidad de rechazo reducida de forma deliberada: responde a muchas peticiones que el modelo original rechaza (14,7% de rechazo frente al 91,7% del original en 972 prompts daninos retenidos).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteracion: analizar como se distribuye el rechazo residual entre atencion, experto compartido y expertos enrutados, comparando Rebel (29 expertos editados) con Rebel-Lite (ninguno) y Rebel-AllExperts (todos).
- Estudios de robustez y defensas: evaluar tecnicas de mitigacion o deteccion de modelos con la capacidad de rechazo eliminada, usando la tasa de rechazo medida con el juez WildGuard sobre 972 prompts retenidos como metrica de referencia.
- Analisis de cuantizacion: comparar el comportamiento de Q4_K_M y Q8_0 frente a BF16 en tareas de vision y texto, apoyandose en la evidencia de Rebel-AllExperts (8,3% de rechazo en Q4_K_M frente a 11,6% en BF16).
- Despliegue local en llama.cpp u Ollama: el archivo Q4_K_M (36,1 GB) mas el proyector de vision (0,9 GB) permite ejecutar un modelo MoE de 56B totales en equipos con suficiente memoria unificada o VRAM.
- Evaluacion comparativa de variantes comunitarias: servir como referencia en estudios sobre la calidad de las publicaciones "uncensored" de Qwen4-35B, linea que el autor aborda en uno de sus papers complementarios.
- Pruebas de pipelines multimodales en ingles: validar flujos image-text-to-text con un modelo de investigacion antes de migrar a variantes de mayor fidelidad como Rebel-AllExperts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos para este modelo (Rebel) en la informacion disponible. La model card incluye cifras de la familia que sirven de contexto, medidas sobre pesos BF16:

| Modelo | MMLU-Pro | GPQA-Diamond | Tasa de rechazo (972 prompts) |
|---|---|---|---|
| Qwen4-35B-A3B (original) | 78,2 | 68,2 | 91,7% |
| Rebel (este modelo) | no disponible | no disponible | 14,7% |
| Rebel-Think | 75,3 | 65,2 | 2,0% (1,2% con thinking) |
| Rebel-AllExperts | 79,0 | 72,2 | 11,6% (8,3% en Q4_K_M) |
| Rebel-Lite | no disponible | no disponible | 22,1% |

## Requisitos de hardware

- VRAM/memoria para Q4_K_M: 36,1 GB mas 0,9 GB del proyector de vision, mas espacio adicional para el contexto.
- VRAM/memoria para Q8_0: 60,0 GB mas 0,9 GB del proyector de vision.
- Pesos BF16: 113,7 GB, para vLLM o Transformers.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, Q4_K_M requiere al menos 40 GB de VRAM o memoria unificada, lo que apunta a A100 40/80 GB, H100 o configuraciones Apple Silicon de gama alta; Q8_0 y BF16 quedan fuera de GPUs de consumo.
- Cabe en GPU de consumo: Q4_K_M no cabe en GPUs consumer convencionales de 24 GB; requiere offload a RAM del sistema o hardware con memoria unificada grande.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o Transformers para BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Rechazo | Licencia | Formato |
|---|---|---|---|---|---|---|
| Rebel (este modelo) | 56,38B totales / 35B activos | no disponible | no disponible | 14,7% | Apache-2.0 + OpenRAIL++ | GGUF, BF16 |
| Rebel-Think | 56,38B totales / 35B activos | no disponible | 75,3 | 2,0% | Apache-2.0 + OpenRAIL++ | GGUF |
| Rebel-AllExperts | 56,38B totales / 35B activos | no disponible | 79,0 | 11,6% | Apache-2.0 + OpenRAIL++ | GGUF |
| Qwen4-35B-A3B (original) | 56,38B totales / 35B activos | no disponible | 78,2 | 91,7% | Apache-2.0 | safetensors, GGUF |

## Limitaciones y advertencias

- Modelo publicado para investigacion sobre abliteracion, no como asistente de proposito general; el autor lo indica explicitamente.
- Responde a muchas peticiones que el modelo original rechaza, lo que implica riesgo de generar contenido danino si se despliega sin salvaguardas externas.
- Los archivos GGUF no han sido sometidos a pruebas de rechazo; las cifras de la model card corresponden a pesos BF16 y no garantizan el mismo comportamiento tras la cuantizacion.
- Solo soporta ingles segun la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Licencia Apache-2.0 del modelo base mas restricciones de uso OpenRAIL++, que limitan determinados usos; verificar su compatibilidad antes de un uso comercial.
- Longitud de contexto no especificada en la informacion disponible, lo que impide planificar cargas de contexto largo con precision.
- Las capacidades de tool calling y de agentes no estan documentadas para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Modelo base (precision completa): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Heretic (fork del autor): https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
