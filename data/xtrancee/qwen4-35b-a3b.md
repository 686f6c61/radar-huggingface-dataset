# xtrancee/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) y distribuido en el Hub a través de la cuenta xtrancee. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parámetros totales de los que solo se activan 3.000 millones por token, más 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP). Está pensado para inferencia eficiente en despliegues autoalojados y para cargas de trabajo agénticas de largo horizonte.

La innovación principal de la arquitectura Qwen4 es la combinación de atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo incorpora además embeddings n-gram de bigramas y trigramas en la capa 2, que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 (hasta hace poco disponible solo en modelos propietarios como Qwen4-Max) a la comunidad, con licencia Apache 2.0, soporte multimodal image-text-to-text y compatibilidad con los principales motores de servicio (vLLM, SGLang, TokenSpeed, Transformers). El repositorio ocupa 113,7 GB y los pesos suman 56.823.261.843 parámetros según los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parámetros totales | 35B (más 20B de embeddings n-gram y 2B de MTP); 56.823.261.843 según metadatos del Hub |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La columna vertebral combina dos mecanismos de atención: Gated DeltaNet, una atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128; y Qwen Sparse Attention, con 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión RoPE de 64 y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con dimensión 128. El presupuesto de atención dispersa es de 512 bloques o 2048 tokens. El layout oculto se organiza en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE), con 40 capas en total y dimensión oculta 2048.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El modelo incorpora además un mecanismo de residual con puerta (Gated Residual) de 4 ramas y rango de cuello de botella 256, embeddings n-gram de 10 millones de entradas (bigramas y trigramas) en la capa 2, y un módulo MTP de 1 capa entrenado con múltiples pasos que acelera la generación. El vocabulario de salida y de embedding es de 248.320 tokens (con padding). La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, aunque sí menciona que el post-entrenamiento incluye técnicas de alineación orientadas a eficiencia de tokens y capacidades agénticas.

## Capacidades

- Generación de texto y razonamiento multi-paso con modos de esfuerzo de pensamiento (thinking) claramente separados por nivel.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con codificador de visión integrado.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas con múltiples rondas de interacción y menor número de turnos por tarea.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos, repositorios completos y sesiones agénticas prolongadas.
- Soporte multilingüe: no especificado en la información disponible.
- Decodificación especulativa mediante el módulo MTP actualizado (2026/12/07) para mejorar la velocidad de generación.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, lo que permite arrastrar todo el historial de un cliente y documentación de producto sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores, con un coste de inferencia bajo al activar solo 3B de parámetros por token.
- Agentes autónomos de largo horizonte: tareas que requieren decenas de pasos (investigación, automatización de flujos de trabajo, operaciones sobre APIs) se benefician del menor número de rondas de interacción y de la eficiencia de tokens del modelo.
- Análisis de documentos extensos con imágenes: informes, planos, capturas de pantalla o PDF escaneados pueden procesarse combinando el codificador de visión con el contexto de un millón de tokens.
- Desarrollo frontend y creativo: generación de interfaces, modelado 3D y prototipado de videojuegos con herramientas profesionales, aprovechando el entrenamiento específico en entregables visuales.
- Despliegue autoalojado en infraestructura propia: al ser un MoE de 3B activos con licencia Apache 2.0, es viable servirlo con vLLM, SGLang o TokenSpeed en clústeres modestos para cargas internas.
- Procesamiento de repositorios completos: la ventana de contexto permite ingerir un repositorio entero para tareas de refactorización, auditoría de seguridad o documentación automática.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han podido extraer cifras concretas.

No se han publicado resultados de benchmarks en formato numérico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, los pesos en safetensors ocupan 113,7 GB en precisión original; una cuantización a 8 bits reduciría aproximadamente a la mitad y a 4 bits a una cuarta parte, aunque el fabricante no publica cifras oficiales.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del repositorio, se requiere al menos una GPU con 80 GB (A100, H100) para pesos sin cuantizar; para cuantizaciones agresivas podrían considerarse RTX 4090 (24 GB) o RTX 6000 Ada, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: no confirmado. Con cuantización de 4 bits y descarga parcial de capas a CPU podría ser viable en GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto throughput). También es compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida de atención lineal y dispersa reduce la huella de caché KV y acelera la inferencia en secuencias largas, pero no se publican métricas concretas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Modalidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B | 1.048.576 | Apache 2.0 | Texto + visión |
| Qwen4-Max | No disponible | No disponible | Propietaria | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos numéricos en la información proporcionada. Las alternativas de la misma categoría (MoE de ~30-40B con pocos parámetros activos) no están identificadas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; como todo modelo entrenado con datos web, es probable que herede sesgos de sus fuentes, pero el autor no los detalla.
- Riesgo de alucinación: no cuantificado. Los modelos con modo de pensamiento y capacidades agénticas pueden producir razonamientos plausibles pero incorrectos, especialmente en tareas de largo horizonte.
- Limitaciones de contexto o idioma: la ventana es de 1.048.576 tokens, pero el rendimiento en los extremos de esa ventana no está documentado. Los idiomas soportados no se especifican en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar los términos del servicio Qwen Cloud si se usa la API oficial.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es xtrancee, no el equipo oficial de Qwen; conviene verificar la procedencia de los pesos antes de desplegarlos. El módulo MTP se actualizó el 2026/12/07 sin cambiar los pesos principales, pero no se detallan los cambios exactos.
- El tamaño del repositorio (113,7 GB) exige planificación de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- [Hugging Face: xtrancee/Qwen4-35B-A3B](https://huggingface.co/xtrancee/Qwen4-35B-A3B)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Qwen Cloud](https://www.qwencloud.com)
- [SGLang](https://www.sglang.io/)
- [Cookbook de SGLang para Qwen4-35B-A3B](https://docs.sglang.io/cookb)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Leaderboard APEX-Agents de Mercor](https://www.mercor.com/apex/apex-agents-leaderboard/)
- [Imagen de resultados de benchmarks](https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png)
