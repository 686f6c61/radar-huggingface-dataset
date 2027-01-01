# Veyhabibah/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en el Hub de Hugging Face por el usuario Veyhabibah, con identificador `Veyhabibah/Qwen4-35B-A3B`. La model card lo presenta como parte de la serie abierta Qwen4 y describe una arquitectura híbrida de atención lineal y atención dispersa (sparse attention) orientada a la eficiencia en secuencias largas. El modelo combina un transformer de mezcla de expertos (MoE) con un codificador de visión, lo que le permite procesar entradas de imagen y texto.

El dato de configuración más relevante es su ventana de contexto nativa de 1.048.576 tokens (1M), conseguida mediante un diseño que reduce drásticamente la huella de la caché KV. El modelo declara 35B parámetros con 3B activos, más 20B parámetros de n-gram embedding y 2B de Multi-Token Prediction (MTP), lo que suma aproximadamente 56,8B parámetros totales según los metadatos del Hub.

Es relevante ahora porque propone un equilibrio poco habitual entre tamaño activo reducido, contexto extremo y capacidades agénticas de largo horizonte, con licencia Apache 2.0. No obstante, conviene señalar que la ficha se basa exclusivamente en la información pública disponible: el repositorio tiene 0 descargas y 0 likes, y no se han publicado resultados numéricos de benchmarks en formato tabular accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con codificador de visión |
| Parametros totales | 35B en el modelo de lenguaje + 20B de n-gram embedding + 2B de MTP; ~56,8B en los metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativa (1M) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); compatible con vLLM, SGLang y TokenSpeed |

## Arquitectura y entrenamiento

La arquitectura se describe como un modelo de lenguaje causal con codificador de visión, de 40 capas dispuestas en el patrón `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`. La dimensión oculta es de 2048 y el embedding de tokens está acolchado a 248.320 entradas. El bloque Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza de 128. La Qwen Sparse Attention usa 16 cabezas Q y 2 KV con dimensión de cabeza de 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 de clave compartida, con un presupuesto de 512 bloques (2048 tokens).

La capa MoE tiene 256 expertos con dimensión intermedia de 512, activando 8 enrutados y 1 compartido. Se añaden embeddings de n-gram (10 millones) en la capa 2, un residual con puerta de 4 ramas y rango de cuello de botella de 256, y un módulo MTP de 1 capa entrenado en varios pasos. La model card menciona preentrenamiento y postentrenamiento, pero no detalla el número de tokens, la composición del conjunto de datos ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1M tokens nativos).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Capacidades agénticas de largo horizonte, orientadas a flujos de trabajo profesionales sostenidos.
- Generación de código y desarrollo visual (frontend, modelado 3D, videojuegos con herramientas profesionales, según la model card).
- Multi-Token Prediction (MTP) para acelerar la decodificación especulativa.
- Compatibilidad con frameworks de servicio: Transformers, vLLM, SGLang y TokenSpeed.
- Nivel de esfuerzo de razonamiento ajustable (mencionado como "effort levels" con separación entre niveles).
- Soporte multilingüe: no disponible.
- Llamada a herramientas: no confirmada explícitamente en la model card.

## Casos de uso

- **Análisis de documentos extensos**: el modelo puede procesar contratos, informes o repositorios completos de hasta 1M tokens sin fragmentación, gracias a la cache reducida de su atención lineal y dispersa.
- **Agentes de flujos de trabajo profesionales**: con 3B parámetros activos, es viable mantener agentes multi-paso con coste por token bajo en despliegues propios.
- **Asistencia en desarrollo de código frontend**: la model card destaca su rendimiento en entregables visuales y creativos; puede integrarse en pipelines que generen y revisen componentes.
- **Aplicaciones multimodal de imagen a texto**: la cabecera `image-text-to-text` habilita tareas de descripción, análisis y pregunta-respuesta sobre imágenes.
- **Búsqueda de código o análisis de repositorios**: los embeddings de n-gram y la ventana de 1M permiten búsqueda semántica y resumen sobre bases de código grandes.
- **Generación de documentación técnica**: el razonamiento conciso y el MTP mejoran la latencia en tareas de redacción asistida.
- **Evaluación de modelos en contextos industriales**: la model card menciona benchmarks propios (Work360, ChartoGraphy, Terminal Bench 4.1, etc.) aplicables a escenarios reales de productividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en formato tabular. La model card incluye una imagen de resultados (`score.png`) y referencias a benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360, ChartoGraphy), pero los valores numéricos no se han podido extraer de la información proporcionada.

## Requisitos de hardware

- **VRAM estimada**: los pesos completos ocupan unos 113,7 GB en el repositorio. En fp16 se necesitan aproximadamente 114 GB para los pesos; con cuantización de 8 bits, unos 57 GB; en 4 bits, unos 29 GB (estimación basada en el tamaño del repo, no verificada).
- **GPU recomendadas**: para inferencia en producción con la ventana completa de 1M tokens son recomendables GPUs de 80 GB o superiores (H100, A100 80 GB, H200). Para contextos moderados y cuantización 4-bit, una RTX 4090 (24 GB) o una A6000 (48 GB) pueden resultar viables.
- **Consumer GPU**: es posible ejecutarlo en GPUs de consumo con cuantización 4-bit y ventanas de contexto reducidas; el tamaño activo de 3B lo hace menos dependiente de la memoria que otros MoE de su familia.
- **Despliegue**: la model card recomienda SGLang, vLLM y TokenSpeed para producción; Transformers también es compatible. No se menciona llama.cpp ni Ollama.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye tablas comparativas con modelos equivalentes de la misma familia ni de otros proveedores.

## Limitaciones y advertencias

- **Repositorio recién creado**: 0 descargas y 0 likes en el Hub; no existe validación comunitaria.
- **Riesgo de alucinación**: como todo modelo de lenguaje de gran tamaño, puede generar contenido plausible pero incorrecto; la model card no documenta tasas de alucinación.
- **Idiomas**: no se ha especificado la lista de idiomas soportados; no se puede garantizar el rendimiento multilingüe.
- **Licencia**: Apache 2.0 permite uso comercial con atribución, pero conviene revisar si el modelo se publica con artefactos adicionales sujetos a otras condiciones.
- **Without upstream provenance**: el autor del repositorio (`Veyhabibah`) no coincide con el perfil oficial de Qwen, por lo que conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- **Contexto de 1M**: la ventana real puede verse limitada por la cuantización y por la configuración del runtime; el uso de contexto extremo aumenta la latencia y la memoria de la cache KV.
- **Benchmarks no verificados**: los datos de rendimiento de la model card no se han podido comprobar numéricamente.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Veyhabibah/Qwen4-35B-A3B)
- [Qwen4-Max (blog)](https://qwen.ai/blog?id=qwen4-max)
- [Qwen Cloud](https://www.qwencloud.com)
- [Qwen4-35B-A3B en Qwen Cloud](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [SGLang](https://www.sglang.io/)
- [SGLang Qwen4-35B-A3B Cookbook](https://docs.sglang.io/cookb)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Mercor APEX Agents Leaderboard](https://www.mercor.com/apex/apex-agents-leaderboard/)
