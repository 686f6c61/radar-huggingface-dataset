# primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8

## Resumen

Qwen4-35B-A3B-mixed-NVFP4-FP8 es una cuantización mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por primitive-ai. Se trata de un transformer MoE multimodal (image-text-to-text) en el que los expertos enrutados se almacenan en dos formatos según la capa: FP8 W8A8 en las capas 10-29 y NVFP4 W4A16 en las capas 0-9 y 30-39. El resto de componentes (atención, expertos compartidos, routers, hyper-connections, capa MTP, embeddings, LM head y codificador de visión) permanece en BF16 byte a byte idéntico al release original.

El objetivo del build es reducir el peso en disco y en VRAM de 113,65 GB (BF16) a 53,98 GB manteniendo una deriva mínima respecto al original: +11,37×10⁻³ nats por token y un 95,1% de acuerdo top-1. Es relevante porque permite servir un modelo MoE de gran tamaño con ventana de 32.768 tokens en una única GPU de 96 GB (RTX PRO 6000 Blackwell), con un pool KV de 3.933.884 tokens frente a los 1.331.415 que deja el BF16.

El modelo declara 48.770.198.163 parámetros totales en safetensors y una tabla de embeddings n-gram de 20.000 millones de parámetros copiada en FP8 desde Qwen4-35B-A3B-FP8. La licencia es Apache 2.0 y la librería de referencia es vLLM con la imagen dedicada `vllm/vllm-openai:qwen4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con hyper-connections y capa MTP; expertos enrutados en FP8 W8A8 (capas 10-29) y NVFP4 W4A16 (capas 0-9 y 30-39) |
| Parametros totales | 48.770.198.163 (safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio documentada |
| Tipos de cuantizacion | FP8 W8A8 (expertos capas 10-29, escalas por canal), NVFP4 W4A16 (expertos capas 0-9 y 30-39, E2M1 con escala E4M3 por cada 16 valores y escala global FP32), tabla n-gram en FP8, resto BF16; KV cache NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de tipo multimodal, con atención, expertos compartidos, routers, hyper-connections, una capa MTP (multi-token prediction) para decodificación especulativa y un codificador de visión. Esta cuantización no reentrena ni modifica esos componentes: los conserva en BF16 idénticos al release de Qwen, y solo altera el almacenamiento de los expertos enrutados y de la tabla de embeddings n-gram.

La innovación del build es el esquema mixto por capas: las capas intermedias (10-29), presumiblemente las más sensibles, mantienen precisión FP8 con activaciones FP8 dinámicas por token, mientras que las capas periféricas usan NVFP4 con activaciones BF16. La tabla n-gram de 20B parámetros se copia byte a byte desde Qwen4-35B-A3B-FP8. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las etapas de RLHF/DPO del modelo base en la información proporcionada. La actualización del 2026-12-08 sustituye únicamente `rest-001.safetensors` para incorporar los pesos MTP revisados por Qwen el 2026-12-07, orientados a mejorar la velocidad de generación.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y separación de razonamiento (reasoning parser `qwen4`).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Tool calling y function calling nativos, con parser `qwen4` y auto-tool-choice en vLLM.
- Razonamiento multi-paso y flujos de agente con contexto de hasta 32.768 tokens.
- Decodificación especulativa MTP con 3 tokens borrador, que eleva los tokens aceptados por paso de 2,5 a 2,8-2,9.
- Capacidades multilingües: no disponible en la información proporcionada.
- Scores medidos en la suite del autor: conocimiento 92,4, tool calls 82,7, abstención 63,3 sobre 1.170 y 200 ítems respectivamente.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto y un pool KV de casi 4 millones de tokens en una sola tarjeta de 96 GB, puede mantener conversaciones multi-turno largas y muchas sesiones concurrentes (hasta 64 secuencias configuradas) sin degradar el throughput.
- Agentes con tool calling en producción: el soporte nativo de function calling con parser dedicado y auto-tool-choice permite integrarlo en orquestadores de agentes que consulten APIs, bases de datos o sistemas internos, con una tasa de acierto de tool calls de 82,7 en la suite del autor.
- Asistentes sobre documentación con imágenes: al ser image-text-to-text, puede responder preguntas sobre capturas, diagramas o documentos escaneados combinados con texto largo en la misma ventana.
- Generación de código asistida en IDE: el modo thinking y la ventana de 32K permiten incluir varios ficheros de contexto; el despliegue en vLLM con OpenAI-compatible API facilita la integración en plugins y pipelines de CI/CD.
- Razonamiento con abstención controlada: el score de abstención de 63,3 lo hace utilizable en flujos donde debe declinar responder ante información insuficiente, aunque conviene calibrar el umbral por dominio.
- Servicio self-hosted en una sola GPU: con 53,98 GB de pesos y 961 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, es viable montar un endpoint interno para un equipo pequeño sin clúster multi-GPU.
- Procesamiento por lotes de documentos multimodales: la caché KV en NVFP4 y la decodificación especulativa MTP reducen el coste por token en cargas de extracción y resumen a gran escala.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB), con thinking activado, presupuesto de 16.384 tokens y concurrencia 32 para precisión; throughput con 8K de entrada y 512 de salida, sin prefix cache.

| Build | Formato | Tamano | Drift (×10⁻³ nats/token) | Acuerdo top-1 | Conocimiento | Tool calls | Abstención | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (referencia) | BF16 | 113,65 GB | 0 | 100% | 92,1 | 83,1 | 66,7 | 139,0 | 700 |
| NVFP4 | NVFP4 W4A4 expertos, tabla n-gram FP8 | 46,88 GB | +35,61 | 93,5% | 92,7 | 81,9 | 65,0 | 148,1 | 1.077 |
| NVFP4A16 | NVFP4 W4A16 expertos, tabla n-gram FP8 | 46,87 GB | +20,49 | 94,5% | 92,3 | 84,0 | 64,2 | 157,7 | 1.004 |
| Este repo | FP8 W8A8 (capas 10-29) + NVFP4 W4A16 (resto) | 53,98 GB | +11,37 | 95,1% | 92,4 | 82,7 | 63,3 | 157,6 | 961 |

Con los pesos MTP actualizados del 2026-12-07 y 3 tokens borrador, el build NVFP4A16 pasó de 249 a 295 tok/s en un solo stream y de 2.509 a 2.871 tok/s a concurrencia 32, con tokens aceptados por paso de 2,5 a 2,8-2,9. El autor indica que las cifras de la tabla se tomaron sin MTP y siguen siendo válidas.

## Requisitos de hardware

- VRAM estimada: 53,98 GB de pesos; con `--gpu-memory-utilization 0.92` y ventana de 32.768 tokens cabe en una GPU de 96 GB. La tabla n-gram puede mantenerse en memoria de host (unos 20,5 GB) según la imagen de vLLM.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma medida; cabría en A100 80 GB o H100 80 GB con margen menor para KV cache; no se han publicado medidas en esas tarjetas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en esta configuración; requeriría variantes más agresivas (NVFP4 de 46,87 GB tampoco cabe en 32 GB sin offload).
- Despliegue: imagen `vllm/vllm-openai:qwen4` con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, parsers `qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 157,6 tok/s en un solo stream y 961 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, con 8K de entrada y 512 de salida.
- Parámetros de muestreo recomendados por Qwen: thinking on con temperature 1.0, top_p 0.95, top_k 20; thinking off con temperature 0.7, top_p 0.8, top_k 20 y presence_penalty 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Este repo (mixed NVFP4/FP8) | 48,77B totales, 3B activos | 32.768 | 53,98 GB | Apache 2.0 | Drift +11,37; 961 tok/s @32 |
| primitive-ai/Qwen4-35B-A3B-NVFP4A16 | 48,77B totales, 3B activos | 32.768 | 46,87 GB | Apache 2.0 | Drift +20,49; 1.004 tok/s @32 |
| primitive-ai/Qwen4-35B-A3B-NVFP4 | 48,77B totales, 3B activos | 32.768 | 46,88 GB | Apache 2.0 | Drift +35,61; 1.077 tok/s @32 |
| Qwen/Qwen4-35B-A3B (BF16) | 48,77B totales, 3B activos | 32.768 | 113,65 GB | Apache 2.0 | Referencia; 700 tok/s @32 |

No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Deriva medible respecto al BF16: +11,37×10⁻³ nats por token y 95,1% de acuerdo top-1; en tareas sensibles a la precisión conviene validar contra el release original.
- La abstención baja de 66,7 (BF16) a 63,3, por lo que el modelo cuantizado tiende algo más a responder cuando debería declinar.
- El soporte depende de la imagen `vllm/vllm-openai:qwen4` y de `--trust-remote-code`; no hay evidencia de funcionamiento en otros runtimes.
- La ventana documentada es de 32.768 tokens; no se indica si el modelo base soporta contextos mayores ni cómo se comporta esta cuantización más allá de esa longitud.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe sin evaluación propia.
- Sesgos conocidos del modelo base no documentados en la información proporcionada; se aplican los riesgos habituales de alucinación de un LLM, agravados por el modo thinking largo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la imagen de vLLM deben cumplir sus propias condiciones; verificar la procedencia de los pesos MTP actualizados.
- Si se descargó el repo antes del 2026-12-08, hay que volver a bajar `rest-001.safetensors` para obtener los pesos MTP revisados.
- El rendimiento medido corresponde a una RTX PRO 6000 Blackwell; en A100/H100 las cifras pueden diferir y no están publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del base (origen de la tabla n-gram): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Variante NVFP4 del mismo autor: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Variante NVFP4A16 del mismo autor: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Sitio del autor: https://primitive.com
