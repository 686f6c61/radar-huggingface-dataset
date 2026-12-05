# yeyuxx007/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario yeyuxx007 en Hugging Face bajo licencia Apache 2.0. Se presenta como parte de la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. El modelo combina un encoder de vision con un language model de tipo mixture of experts (MoE) de 35B parametros totales con 3B activos, al que se anaden 20B de embeddings n-gram y 2B de MTP (multi-token prediction).

La innovacion principal es su arquitectura hibrida de atencion: intercala capas de Gated DeltaNet (atencion lineal) con capas de Qwen Sparse Attention, lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Ademas incorpora embeddings n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de computo ni memoria.

El modelo esta orientado a tareas agenticas de largo horizonte, generacion de codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales. Esta disenado para despliegue eficiente en entornos autoalojados y es compatible con Transformers, vLLM, SGLang y TokenSpeed. El repositorio tiene un tamano de 113,7 GB y, segun el recuento real de safetensors, contiene 56.823.261.843 parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Qwen Sparse Attention) con MoE y encoder de vision |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo emplea una disposicion de 40 capas organizada como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimension de cabeza 256, dimension de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atencion dispersa es de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con 8 enrutados y 1 compartido activados, con dimension intermedia de experto 512. La dimension oculta es 2048, el embedding de tokens es 248320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2. Incorpora ademas un residual con puerta de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas especificas de RLHF o DPO. Las innovaciones tecnicas destacadas son la atencion lineal hibrida con atencion dispersa, los embeddings n-gram sin coste adicional de computo, la prediccion multi-token (MTP) para decodificacion especulativa y la eficiencia de tokens mejorada (menos rondas de interaccion y razonamiento mas conciso).

## Capacidades

- Generacion de texto y razonamiento de largo horizonte en tareas agenticas.
- Comprension de imagen y texto (pipeline image-text-to-text) mediante encoder de vision.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling (integrado en la API oficial de Qwen Cloud).
- Capacidades agenticas multi-paso con contexto de hasta 1.048.576 tokens.
- Modo de razonamiento con niveles de esfuerzo (thinking) claramente separados y mas concisos.
- Capacidades multilingues: no especificadas en la informacion disponible.
- Prediccion multi-token (MTP) para decodificacion especulativa.

## Casos de uso

- Agentes autonomos de largo horizonte: el modelo puede mantener tareas de multiples pasos durante sesiones extensas gracias a su contexto nativo de 1.048.576 tokens y a la reduccion de la huella de cache KV que permite la atencion lineal hibrida.
- Desarrollo frontend asistido: genera componentes y aplicaciones web completas, con soporte de tool calling para integrarse en pipelines de CI/CD y editores de codigo.
- Modelado 3D y desarrollo de videojuegos: la model card menciona explicitamente el uso con software y herramientas profesionales para entregables visuales y creativos.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo, reduciendo el numero de rondas necesarias y el coste por tarea gracias a la eficiencia de tokens.
- Analisis de documentos e imagenes: al combinar encoder de vision y contexto de un millon de tokens, puede procesar documentos extensos con imagenes intercaladas en una sola pasada.
- Automatizacion de flujos de trabajo profesionales: la model card cita benchmarks como Work360, orientados a flujos industriales y profesionales, lo que sugiere uso en asistentes de productividad empresarial.
- Despliegue autoalojado en produccion: compatible con vLLM, SGLang y TokenSpeed, adecuado para equipos que necesitan inferencia de alta concurrencia sin depender de la API oficial.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numericos no estan disponibles en formato textual. Los benchmarks citados son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis); APEX-Agents v1.1 (fuente: leaderboard de Mercor); Work360 (benchmark interno); y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado los valores numericos de estos benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parametros totales en safetensors, la inferencia en precision completa requiere del orden de 113 GB de VRAM; al ser un MoE con 3B parametros activos, el coste de computo por token es mucho menor que el de un modelo denso de 35B, pero el peso completo debe residir en memoria.
- GPU recomendadas: no especificadas en la model card. Por tamano, se requieren GPUs de clase A100 80 GB o H100 para despliegue en precision completa; configuraciones multi-GPU son necesarias para el peso completo en bf16.
- Cabe en GPU de consumo: no en su formato completo. La viabilidad en GPUs de consumo (RTX 4090, 24 GB) dependera de cuantizaciones no documentadas en la informacion disponible.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed y la API oficial de Qwen Cloud.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia y el throughput varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos numericos de benchmarks de este modelo ni de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan los datos estructurales conocidos.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud / blog |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de sus datos, pero no se aportan detalles.
- Riesgo de alucinacion: no cuantificado en la model card. En tareas agenticas de largo horizonte, los errores pueden acumularse a lo largo de multiples pasos.
- Limitaciones de contexto o idioma: la ventana nativa es de 1.048.576 tokens, pero no se especifica el rendimiento real en contextos cercanos al limite. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos de los componentes de vision y de los datos de entrenamiento, no detallados.
- Caveats para produccion: el repositorio tiene 113,7 GB y 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad. La autoria corresponde a un usuario individual (yeyuxx007) y no a un canal oficial verificado, por lo que se recomienda auditar los pesos antes de usarlos en produccion.
- Los resultados de benchmarks solo estan disponibles como imagen, sin valores numericos textuales, lo que dificulta la verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/yeyuxx007/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
