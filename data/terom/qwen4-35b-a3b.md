# Terom/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) publicado bajo licencia Apache 2.0. Segun la model card, forma parte de la serie abierta Qwen4 y esta disenado para inferencia eficiente en entornos autoalojados, con 35.000 millones de parametros totales de los que solo se activan 3.000 millones por token, a los que se suman un modulo de embeddings n-gram de 20.000 millones de parametros y un modulo MTP (Multi-Token Prediction) de 2.000 millones.

La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce el coste de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Esta orientado a tareas agenticas de largo horizonte, generacion de codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales sostenidos.

El repositorio de Hugging Face (Terom/Qwen4-35B-A3B) tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 113,7 GB y pesos en formato safetensors compatibles con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) + atencion dispersa (Qwen Sparse Attention) + MoE + encoder de vision |
| Parametros totales | 35B (mas 20B de embeddings n-gram y 2B de MTP; 56.823.261.843 parametros de pesos completos en metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido con 40 capas organizadas en 10 bloques de la forma `3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)`. La dimension oculta es 2048, con embedding de tokens de 248.320 (padded) y un embedding n-gram de 10.000.000 entradas (bigramas/trigramas en la capa 2). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexer MQA con 4 cabezas de consulta y 1 compartida de clave (dimension 128), con un presupuesto de 512 bloques o 2048 tokens. El bloque MoE tiene 256 expertos, 8 enrutados + 1 compartido, con dimension intermedia de 512. Incluye Gated Residual con 4 ramas y rango de cuello de botella 256. El modulo MTP tiene 1 capa y se entreno con multiples pasos.

El entrenamiento paso por pre-entrenamiento y post-entrenamiento, segun la model card. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset. La model card menciona mejoras en eficiencia de tokens y en capacidad agentica de largo horizonte, asi como un encoder de vision para tareas imagen-texto. La actualizacion del 7 de diciembre de 2026 modifico el modulo MTP para mejorar la velocidad de generacion sin cambiar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte y razonamiento multi-paso.
- Eficiencia de tokens mejorada: menos rondas de interaccion y modo de pensamiento mas conciso en todos los niveles de esfuerzo.
- Compatible con tool calling y function calling a traves de frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud, que incluye herramientas integradas.
- Ventana de contexto de 1.048.576 tokens para tareas de secuencia larga.
- Decodificacion especulativa mediante el modulo MTP.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.048.576 tokens, manteniendo el historial completo sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revisar, generar y corregir codigo, con enfasis declarado en frontend y herramientas de desarrollo.
- Agentes autonomos de largo horizonte: adecuado para tareas que requieren multiples pasos y sesiones prolongadas, como automatizacion de flujos de trabajo profesionales, gracias a sus capacidades agenticas y a la eficiencia de tokens.
- Analisis de documentos extensos y multimodal: al aceptar imagen y texto con contexto de un millon de tokens, puede procesar informes, contratos o capturas de pantalla junto con texto largo.
- Desarrollo de videojuegos y modelado 3D: la model card destaca mejoras especificas en entregables creativos y visuales con software profesional.
- Despliegue local autoalojado: con 3B parametros activos y soporte en vLLM, SGLang y TokenSpeed, es viable para inferencia en infraestructura propia con coste reducido por token.
- Asistente de conocimiento profesional: orientado a flujos de trabajo de conocimiento intensivo en industrias y profesiones, segun la model card.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no se proporcionan valores numericos en texto. Los benchmarks mencionados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35B parametros totales y 3B activos, el peso completo en safetensors ocupa aproximadamente 113,7 GB en el repositorio; en cuantizacion de 4 bits el peso rondaria los 18-20 GB, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible en la model card. Por tamano, se requieren GPUs de centro de datos (A100, H100) para pesos completos en precision alta; el uso en consumer GPU depende de la cuantizacion, no confirmada.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed. La model card recomienda SGLang, vLLM y TokenSpeed para produccion y alto rendimiento.
- Latencia y throughput: no disponible. La model card indica que la eficiencia y el throughput varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numericos ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria MoE de ~35B totales / ~3B activos con ventana de contexto de ~1M tokens, pero no se puede establecer una comparativa cuantitativa con alternativas concretas sin datos verificados.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo, existe riesgo inherente en tareas de conocimiento abierto.
- Limitaciones de contexto o idioma: la ventana de contexto es amplia (1.048.576 tokens), pero no se especifican idiomas soportados ni limitaciones por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos de los componentes de terceros y de la API Qwen Cloud si se usa el servicio gestionado.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; el autor del repositorio (Terom) no coincide con el nombre oficial Qwen, por lo que se recomienda verificar la procedencia de los pesos antes de usarlos en produccion.
- El modulo MTP se actualizo el 7 de diciembre de 2026; la model card indica que los pesos principales no cambiaron, pero cualquier integracion debe usar versiones recientes de los frameworks de inferencia.
- La model card no detalla datos de entrenamiento ni evaluaciones de seguridad, lo que limita la evaluacion de riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Terom/Qwen4-35B-A3B
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
