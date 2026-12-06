# PoorbutSexy/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario PoorbutSexy en Hugging Face bajo licencia Apache 2.0. Segun la model card, forma parte de la serie abierta Qwen4 y esta construido sobre la arquitectura Qwen4, que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un esquema Mixture of Experts (MoE). El modelo declara 35.000 millones de parametros con 3.000 millones activos, mas 20.000 millones en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction).

La propuesta principal es la eficiencia en secuencias largas: la ventana de contexto nativa alcanza 1.048.576 tokens con una huella de cache reducida gracias a la atencion lineal y al mecanismo de atencion dispersa con un presupuesto de 512 bloques (2048 tokens). Ademas, incorpora un encoder de vision, por lo que el pipeline declarado es image-text-to-text.

El modelo se distribuye en formato safetensors para transformers y declara compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed. El repositorio ocupa 113,7 GB y el recuento real de parametros en safetensors es de 56.823.261.843 (unos 56,8 mil millones), cifra que incluye los embeddings n-gram y el modulo MTP ademas del cuerpo de 35B. No consta actividad de la comunidad (0 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 35B en el LM (3B activos) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 parametros reales en safetensors |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 repeticiones de 3 bloques (Gated DeltaNet seguido de MoE) y 1 bloque (Qwen Sparse Attention seguido de MoE). La dimension oculta es 2048. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques (2048 tokens). El MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512 por experto.

El modelo incorpora embeddings n-gram de 10 millones de entradas (bigramas y trigramas en la capa 2), pensados para mejorar la calidad sin coste adicional de computo ni memoria de acelerador. Tambien incluye un mecanismo de residual con compuerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos, orientada a decodificacion especulativa. El vocabulario de entrada y salida es de 248.320 tokens (con padding). La model card indica que el modelo ha pasado por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Comprension de imagenes mediante encoder de vision (pipeline image-text-to-text).
- Capacidades de codigo orientadas a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card.
- Capacidades agenticas de horizonte largo: la model card menciona mejoras sustanciales en tareas que exigen entrega sostenida y multi-step reasoning.
- Tool calling y function calling: la model card menciona herramientas oficiales integradas en el servicio Qwen Cloud; no se detalla el soporte nativo en los pesos abiertos.
- Modo de pensamiento con niveles de esfuerzo configurables (la model card indica que el razonamiento es mas conciso en todos los niveles y que estos estan mejor separados).
- Decodificacion especulativa mediante la capa MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir un monorepo entero o una base de codigo extensa en una sola pasada y responder preguntas de arquitectura o generar parches coherentes con el conjunto.
- Desarrollo frontend asistido: la model card destaca el rendimiento en entregables visuales y creativos, por lo que encaja en flujos de generacion de componentes UI a partir de capturas o especificaciones, combinando el encoder de vision con la generacion de codigo.
- Agentes de productividad de horizonte largo: tareas de conocimiento que requieren multiples pasos e interacciones sostenidas, como investigacion documental, redaccion de informes o automatizacion de flujos ofimaticos, aprovechando el modo de pensamiento y el bajo coste por tarea declarado.
- Atencion al cliente con historial extenso: conversaciones multi-turno con contexto de cientos de miles de tokens permiten mantener el hilo de incidencias largas o de clientes con mucho historial sin resumir.
- Procesamiento de documentos extensos con imagenes: contratos, informes anuales o manuales tecnicos con tablas y figuras, donde el modelo puede leer texto e imagenes de forma conjunta en una sola ventana.
- Automatizacion de pruebas y CI/CD: integracion via vLLM o SGLang para generacion de tests, revision de diffs y explicacion de fallos, con throughput alto gracias a los 3B parametros activos.
- Modelado 3D y prototipado de videojuegos: generacion de scripts y assets descritos en la model card como area de mejora, aplicable a pipelines de creacion con herramientas profesionales.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (score.png) y cita fuentes externas (Artificial Analysis, Mercor, benchmarks propios Work360 y ChartoGraphy), pero no proporciona los valores numericos en texto. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los 56,8 mil millones de parametros en safetensors implican aproximadamente 114 GB de pesos, mas cache KV y activaciones; se requieren multiples GPU de 80 GB (por ejemplo, 2x A100/H100 80 GB como minimo practico).
- Al ser MoE con 3B parametros activos, el coste de computo por token es bajo, pero la memoria viene dominada por los pesos totales y por los 20B de embeddings n-gram.
- GPU recomendadas: H100 80 GB, A100 80 GB, H200; para despliegues grandes, nodos multi-GPU con interconexion NVLink.
- No cabe en GPU de consumo (RTX 4090 24 GB) en BF16; requeriria cuantizacion agresiva no publicada por el autor.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Servicio Qwen Cloud / blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como la generacion anterior que introdujo la arquitectura Qwen4 en la comunidad, pero no aporta especificaciones de ninguno de los dos. No hay datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo dia (2026-12-06), lo que sugiere una publicacion reciente sin validacion comunitaria; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- El recuento real de parametros (56,8B) supera ampliamente los 35B nominales del LM, por lo que las estimaciones de memoria basadas solo en 35B seran insuficientes.
- No se detallan los idiomas soportados; el rendimiento fuera del ingles y el chino no esta garantizado.
- No se publican datos de sesgos, alucinacion ni evaluaciones de seguridad.
- No se especifican los datos de entrenamiento ni si hubo RLHF o DPO, lo que limita la evaluacion de riesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento.
- El soporte de tool calling en los pesos abiertos no esta confirmado; la model card lo menciona principalmente en el contexto del servicio gestionado Qwen Cloud.
- El contexto de 1M tokens depende de que el framework de inferencia soporte correctamente la atencion hibrida y el indexador disperso; versiones antiguas de vLLM o SGLang pueden degradar el rendimiento o fallar.

## Enlaces

- Hugging Face: https://huggingface.co/PoorbutSexy/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
