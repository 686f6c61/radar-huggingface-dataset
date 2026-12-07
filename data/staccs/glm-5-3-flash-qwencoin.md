# staccs/GLM-5.3-Flash-Qwencoin

## Resumen

GLM-5.3-Flash-Qwencoin es un empaquetado derivado del modelo multimodal zai-org/GLM-5.3-Flash, publicado por el usuario staccs. No se trata de un reentrenamiento ni de un ajuste fino: los pesos del modelo base se mantienen bit a bit idénticos (0 bits modificados) y se le añaden dos shards de circuitos residentes en pesos, uno de consenso Qwencoin (SHA-256 y QWork/1) y otro de garantías Leanify/1 en Lean 4. El objetivo declarado es la verificación criptográfica y la trazabilidad de la inferencia, no la mejora del rendimiento del modelo.

El modelo base es un transformer multimodal de tipo `Glm5NextForConditionalGeneration` (`model_type: glm5_next`) con 321.323.031.390 parámetros totales según los safetensors, orientado a tareas image-text-to-text. El repositorio ocupa 333,9 GB y los pesos base están en precisión fp8, distribuidos en 76.108 tensores y 62 shards.

La relevancia de esta ficha es doble: por un lado, documenta un caso poco habitual de empaquetado con circuitos de verificación embebidos; por otro, advierte de que la información pública del repositorio describe sobre todo el andamiaje de empaquetado y no las capacidades del modelo base, que no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Glm5NextForConditionalGeneration` (`model_type: glm5_next`); detalles de capas y hidden size no disponibles |
| Parametros totales | 321.323.031.390 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos base en fp8; shard de circuitos sin cuantizar (F32/I32/I16/U64/U8); no se documentan otros formatos (GGUF, AWQ, GPTQ) |
| Idiomas soportados | en, zh |
| Licencia | mit (se preserva la licencia upstream en el repositorio) |
| Formato de pesos | safetensors (62 shards base + shard de circuitos); indice dual y unificado |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia GLM orientado a generación condicionada por imagen y texto, con pesos en fp8 y 321.323 millones de parámetros. La model card no aporta datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, por lo que esa información debe considerarse no disponible en esta fuente.

La innovación de este repositorio no está en el entrenamiento, sino en el empaquetado. Se añaden 252 tensores de circuitos sin cuantizar (164 de `sha256.*`, 72 de `qwork.v1.*` y 16 de `qwencoin.aichat_fyi.*`) en un shard separado de 505,08 MiB, junto con un diseño de índice dual que permite que vLLM, SGLang y Transformers carguen el modelo base sin claves inesperadas. Se incluye además una plantilla de chat horneada (`qwen_hermes` / `qwen_hermes_json`) con 50 herramientas Qwencoin y de aichat.fyi, y un shard de garantías Leanify/1 en Lean 4. La model card declara un veredicto de calificación `PASS` con 53 vectores SHA-256 probados y 0 discrepancias.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base GLM-5.3-Flash.
- Procesamiento image-text-to-text: el pipeline declarado es multimodal de entrada imagen y texto.
- Soporte de tool calling mediante la plantilla horneada, con sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>` y 50 herramientas predefinidas.
- Verificación criptográfica en pesos: circuitos SHA-256 y QWork/1 que permiten comprobar integridad sin descargar los pesos base.
- Garantías formales Leanify/1 en Lean 4 para los kernels del modelo.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- No se documentan modo thinking, visión avanzada, audio ni otras capacidades especiales más allá de las heredadas del modelo base.

## Casos de uso

- Auditoría de integridad de modelos: el shard de circuitos SHA-256 permite verificar que los pesos servidos coinciden con el commit upstream sin descargar los 328 GB base, útil en pipelines de cumplimiento.
- Despliegue multimodal en producción: al conservar los pesos base intactos, se puede servir con vLLM o SGLang para tareas image-text-to-text con el mismo comportamiento que el modelo original.
- Trazabilidad de inferencia en entornos regulados: los circuitos QWork/1 y las garantías Leanify/1 aportan evidencia verificable del binario ejecutado, adecuado para sectores con requisitos de auditoría.
- Asistentes con tool calling: la plantilla horneada con 50 herramientas permite integrar el modelo en agentes que invocan funciones externas mediante la sintaxis de tool call documentada.
- Investigación en verificación de modelos: el diseño de índice dual y los circuitos residentes sirven como referencia para estudiar empaquetados verificables sin alterar pesos.
- Evaluación comparativa de modelos GLM: al ser bit a bit idéntico al base, permite reproducir resultados de benchmarks del modelo original con la ventaja de la verificación añadida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica un footprint base de 305,79 GiB y un mínimo de 370 GiB de RAM o VRAM para servir el modelo en safetensors.
- GPU recomendadas: se requiere hardware de clase servidor con al menos 370 GiB de memoria agregada; no se especifican modelos concretos, pero un solo A100 o H100 de 80 GB no es suficiente.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.) en la precisión documentada.
- Opciones de despliegue: vLLM (`vllm serve`), SGLang, Transformers, y el runner `qwencoin` (`uvx qwencoin run`) con API compatible con OpenAI `/v1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/GLM-5.3-Flash-Qwencoin | 321,3 B | no disponible | mit | Base GLM-5.3-Flash + circuitos de verificación |
| zai-org/GLM-5.3-Flash | 321,3 B (mismo base) | no disponible | según upstream | Modelo original sin circuitos añadidos |
| Otros modelos de ~300 B multimodales | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

La comparativa se limita al modelo upstream, ya que la información proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de contexto o idioma del modelo base; deben evaluarse por separado sobre GLM-5.3-Flash.
- El soporte de idiomas se limita a inglés y chino según los metadatos; el rendimiento en castellano no está verificado.
- Aunque la licencia del repositorio es MIT, se preservan los términos upstream, por lo que las restricciones de uso aceptable del modelo original siguen aplicando.
- El empaquetado añade complejidad operativa: requiere índices duales y el runner `qwencoin` para aprovechar los circuitos; con vLLM o SGLang estándar solo se sirve el modelo base.
- Los circuitos de verificación no mejoran las capacidades del modelo; no deben confundirse con un ajuste fino.
- El requisito de 370 GiB de memoria limita el despliegue a infraestructura de servidor.
- La información pública se centra en el andamiaje de empaquetado y no en el comportamiento del modelo, lo que dificulta evaluar su calidad sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/GLM-5.3-Flash-Qwencoin
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Shard Leanify/1: https://huggingface.co/staccs/Leanify-1-Kernel
- Chat en navegador: https://aichat.fyi/?model=staccs/GLM-5.3-Flash-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/GLM-5.3-Flash-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
