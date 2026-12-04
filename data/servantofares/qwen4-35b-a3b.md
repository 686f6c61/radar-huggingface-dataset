# servantofares/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) dentro de la familia Qwen4, distribuido en el repositorio de Hugging Face `servantofares/Qwen4-35B-A3B` bajo licencia Apache 2.0. Se trata de un modelo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activados por token, al que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones correspondientes a una cabeza MTP (multi-token prediction). El checkpoint en safetensors suma 56.823.261.843 parámetros reales, coherente con esa suma de componentes.

Su rasgo diferencial es la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un layout híbrido de 40 capas, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Está orientado a cargas de trabajo agénticas de largo horizonte: tareas que requieren muchos turnos de interacción, uso sostenido de herramientas y generación de entregables de código, frontend, modelado 3D o desarrollo de videojuegos.

El modelo se distribuye en formato Transformers (safetensors) y es compatible con motores de servicio como vLLM, SGLang y TokenSpeed. El pipeline declarado es `image-text-to-text`, por lo que acepta entradas multimodales de imagen y texto. La relevancia actual radica en que traslada a pesos abiertos las técnicas del modelo insignia Qwen4-Max (ultraesparso, orientado a agentes) y añade eficiencia de tokens mediante un modo de razonamiento más conciso y niveles de esfuerzo mejor separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con MoE |
| Parametros totales | 35B en el LM (3B activados) + 20B de embeddings n-gram + 2B de MTP; 56.823.261.843 en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas con un patrón repetido 10 veces de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048 y el embedding de tokens tiene 248.320 entradas (con padding). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido.

Sobre esa base se añaden dos mecanismos de eficiencia: embeddings n-gram (bigramas y trigramas en la capa 2, con 10 millones de entradas) que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador, y un bloque de residual con puerta de 4 ramas y rango de cuello de botella 256. La cabeza MTP de 1 capa, entrenada con múltiples pasos, habilita decodificación especulativa. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens ni la composición del dataset, ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana nativa de 1.048.576 tokens.
- Entrada multimodal imagen-texto mediante codificador de visión (pipeline `image-text-to-text`).
- Codificación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas sostenidas: cadenas largas de interacción con herramientas y ejecución de tareas multipaso.
- Modo de razonamiento con niveles de esfuerzo diferenciados y thinking más conciso por nivel.
- Eficiencia de tokens: menos rondas de interacción por tarea completada.
- Compatibilidad con tool calling y function calling a través de los motores de servicio soportados (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud.
- Decodificación especulativa mediante la cabeza MTP.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Agentes de productividad de largo horizonte: el modelo puede mantener una tarea durante cientos de turnos dentro de su contexto de 1M tokens, lo que encaja en flujos de trabajo de conocimiento que requieren seguimiento sostenido de estado y objetivos.
- Automatización de desarrollo frontend: con entrada de imagen y texto, puede recibir un mockup y generar componentes y estilos, integrándose en pipelines de CI/CD mediante tool calling.
- Asistencia en modelado 3D y desarrollo de videojuegos: la model card destaca explícitamente el rendimiento en estas áreas con software y herramientas profesionales, útil para generar scripts de escena, assets procedurales o lógica de juego.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M tokens y codificador de visión permite procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Agentes de automatización de oficina: benchmarks propios como Work360 y AutomationBench-AA apuntan a flujos industriales y profesionales donde el modelo encadena acciones sobre herramientas.
- Servicio de inferencia autohospedado de alto rendimiento: al activar solo 3B parámetros por token, es adecuado para despliegues en vLLM o SGLang con throughput elevado por GPU frente a modelos densos del mismo tamaño total.
- Integración vía API gestionada: para equipos que no quieren mantener infraestructura, Qwen Cloud sirve el modelo como `qwen4-35b-a3b` con herramientas oficiales integradas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numéricos en texto. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark propio de Qwen) y ChartoGraphy (evaluado con min_pixels de 4096×32×32). No se han publicado los valores numéricos en la información disponible, por lo que no se presentan cifras.

## Requisitos de hardware

- El repositorio pesa 113,7 GB en safetensors, lo que fija un mínimo de memoria de acelerador en el entorno de 114 GB solo para pesos en precisión original; con cuantización a 8 bits bajaría a unos 57 GB y a 4 bits a unos 28-29 GB, aunque la model card no confirma formatos de cuantización disponibles.
- GPU recomendadas para precisión original: A100 80 GB en configuración multi-GPU, H100 80 GB, o nodos con varias GPU. No cabe en una única GPU de 80 GB en BF16.
- En consumer GPU: con cuantización de 4 bits podría encajar en una RTX 4090 de 24 GB solo si el peso efectivo se reduce por debajo de ese umbral, algo que no está confirmado; en cualquier caso el contexto de 1M tokens exige memoria adicional para caché KV, aunque la atención lineal y la dispersa reducen mucho esa huella.
- Motores de despliegue soportados: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, con cookbooks y recetas específicas publicadas por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Pesos abiertos en HF y API Qwen Cloud |
| Qwen4-Max | no disponible | no disponible (ultraesparso) | no disponible | no disponible | Blog oficial de Qwen; no se indica distribución abierta |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada más allá de la referencia a Qwen4-Max como modelo insignia de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado con datos web, es previsible que herede sesgos de esos corpus, pero no hay documentación al respecto en la model card.
- Riesgo de alucinación: no cuantificado; el modo de razonamiento más conciso y la eficiencia de tokens no eliminan el riesgo de afirmaciones incorrectas, especialmente en tareas agénticas largas.
- Idiomas soportados: no declarados; conviene validar el rendimiento en castellano antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye desde un repositorio de un tercero (`servantofares`) y no desde el espacio oficial de Qwen; conviene verificar la procedencia e integridad de los pesos antes de desplegarlos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha pasado por una validación comunitaria amplia.
- El contexto de 1M tokens es nativo, pero el rendimiento efectivo en ventanas tan largas no está documentado con cifras en la información disponible.
- Los benchmarks se presentan solo como imagen sin valores numéricos, lo que impide verificar resultados de forma independiente.
- Para producción se recomienda usar los motores SGLang, vLLM o TokenSpeed en versiones recientes; la model card advierte que la eficiencia varía significativamente entre frameworks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/servantofares/Qwen4-35B-A3B
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
