# Qwen/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es la version cuantizada a FP8 del modelo multimodal Qwen4-35B-A3B, desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal con codificador de vision, construido sobre la arquitectura Qwen4, que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos con 8 activados mas uno compartido. El modelo declara 35.000 millones de parametros con 3.000 millones activos, mas 20.000 millones de embeddings n-gram y 2.000 millones correspondientes al modulo MTP; el recuento real de pesos en safetensors asciende a 56.823.261.843 parametros.

La propuesta central de esta version es ofrecer inferencia eficiente en contextos muy largos: la ventana nativa alcanza 1.048.576 tokens, con una huella de cache reducida gracias a la atencion lineal y a un presupuesto de atencion dispersa de 2048 tokens. La cuantizacion FP8 reduce el peso del repositorio a 68,3 GB y mantiene compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, lo que facilita su despliegue en infraestructura propia.

Es relevante ahora porque la familia Qwen4 esta orientada explicitamente a tareas agenticas de horizonte largo y a flujos de trabajo profesionales (desarrollo frontend, modelado 3D, desarrollo de videojuegos), y esta variante FP8 acerca esas capacidades a entornos autoalojados con licencia Apache 2.0. El modelo se publico el 3 de diciembre de 2026 y se actualizo el 7 de diciembre de 2026 con una mejora del modulo MTP para acelerar la generacion sin alterar los pesos principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 35B (3B activos) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 pesos reales en safetensors |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 (esta version); el modelo base Qwen4-35B-A3B esta disponible en otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), compatible con Transformers, vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

La arquitectura Qwen4 emplea un diseno hibrido poco habitual: 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet aporta 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128, lo que reduce el coste de cache en secuencias largas. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimension 256, embedding rotatorio de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con dimension 128; el presupuesto de atencion es de 512 bloques o 2048 tokens. La dimension oculta es 2048 y el embedding de tokens es de 248.320 entradas (con padding).

La capa MoE contiene 256 expertos con 8 enrutados mas 1 compartido activados por token, con dimension intermedia de 512 por experto. Se anaden embeddings n-gram de 10 millones de entradas (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de computo ni memoria de acelerador, y un mecanismo de residual con puerta de 4 ramas y rango de cuello de botella 256. El modulo MTP (Multi-Token Prediction) consta de una capa entrenada con multiples pasos y se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion. El modelo se entreno en dos fases, preentrenamiento y postentrenamiento; la model card no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo de pensamiento claramente separados y mas concisos que en generaciones anteriores.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de vision integrado.
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: ejecucion sostenida de tareas multipaso y entrega de resultados a lo largo de periodos prolongados.
- Soporte de tool calling y function calling, reforzado por las herramientas integradas del servicio Qwen Cloud.
- Eficiencia de tokens mejorada: menos rondas de interaccion por tarea y razonamiento mas breve en cada ronda.
- Contexto nativo de 1.048.576 tokens, adecuado para documentos y bases de codigo extensas.
- Decodificacion acelerada mediante el modulo MTP.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multipaso arrastrando historial completo, documentacion de producto y transcripciones previas sin truncamiento.
- Generacion de codigo en produccion: su soporte de tool calling y su enfasis en frontend permiten integrarlo en pipelines de CI/CD para generar componentes, revisar cambios y ejecutar tareas de refactorizacion con contexto de repositorio completo.
- Agentes autonomos de larga duracion: la ventana de contexto y las capacidades agenticas declaradas lo hacen apto para tareas que requieren multiples pasos, como investigacion documental, extraccion de datos y generacion de informes.
- Analisis de documentos extensos con imagenes: al combinar vision y contexto largo, puede procesar informes anuales, contratos o papers con figuras y tablas en una sola pasada.
- Desarrollo de videojuegos y modelado 3D: la model card menciona explicitamente mejoras en estos flujos con software profesional, por lo que encaja en asistentes de generacion de assets y scripts.
- Despliegue autoalojado con FP8: gracias a la cuantizacion y a la compatibilidad con vLLM, SGLang y TokenSpeed, es viable servir el modelo en infraestructura propia para cargas de alto rendimiento.
- Procesamiento por lotes de documentacion tecnica: la atencion lineal reduce la cache y permite procesar muchos documentos largos con menor coste de memoria.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 68,3 GB, por lo que se necesita al menos esa cifra mas overhead de cache y activaciones; con contexto de 1M tokens la cache, aunque reducida por la atencion lineal, sigue siendo significativa.
- GPU recomendadas: H100 o H200 para produccion con contexto largo; A100 80 GB como minimo practico para FP8; multiples GPU para contextos de 1M tokens.
- Cabe en GPU de consumo: no de forma directa en una sola GPU de 24 GB; seria necesario repartir el modelo entre varias GPU o recurrir a cuantizaciones adicionales no publicadas en este repositorio.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed, Qwen Cloud |
| Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen (blog oficial) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado tasas de error en la informacion disponible.
- Idiomas soportados no especificados: no hay confirmacion oficial de cobertura multilingue mas alla del ingles y el chino habituales en la familia Qwen.
- La cuantizacion FP8 puede introducir degradacion de calidad respecto al modelo base; la model card no cuantifica esa perdida.
- El contexto de 1M tokens es nativo, pero el rendimiento efectivo en el extremo de la ventana no esta documentado con numeros.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del servicio Qwen Cloud si se usa la API gestionada en produccion.
- El modulo MTP se actualizo el 7 de diciembre de 2026; versiones antiguas de frameworks pueden no ser compatibles con la configuracion nueva.
- El uso de herramientas integradas de Qwen Cloud implica dependencia de un servicio externo si se opta por la via gestionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, ficha del modelo: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
- Chat oficial de Qwen: https://chat.qwen.ai/
- Portal de Qwen: https://qwen.ai/home
- Wikipedia (Qwen): https://en.wikipedia.org/wiki/Qwen
