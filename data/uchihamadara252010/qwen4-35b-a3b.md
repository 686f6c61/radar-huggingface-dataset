# uchihamadara252010/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el usuario uchihamadara252010 en Hugging Face, presumiblemente una réplica o redistribución de los pesos de la serie abierta Qwen4 de Alibaba. Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos, con 35B de parámetros en el modelo base, 3B activados por token, más 20B de embeddings n-gram y 2B adicionales del módulo MTP. El repositorio ocupa 113,7 GB y declara 56.823.261.843 parámetros totales reales en safetensors, coherente con la suma de las tres partes.

El modelo resuelve el problema de la inferencia eficiente en contextos extremadamente largos: declara una ventana nativa de 1.048.576 tokens gracias a la combinación de atención lineal y atención dispersa con un presupuesto de 512 bloques (2048 tokens) por capa de atención dispersa. Está orientado a cargas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo profesionales que requieren múltiples rondas de interacción.

Es relevante ahora porque forma parte de la ola de modelos abiertos Qwen4 que trasladan las técnicas del modelo insignia Qwen4-Max a pesos descargables, y porque su diseño de caché reducido y decodificación multi-token (MTP) apunta directamente a reducir el coste por tarea en despliegues autoalojados. La licencia Apache 2.0 facilita su adopción comercial, aunque la ficha del autor no aporta información sobre idiomas soportados ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y módulo MTP |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un patrón repetido de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas ellas intercaladas con capas MoE. La dimensión oculta es 2048, el embedding de tokens tiene 248.320 entradas (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas inyectados en la capa 2. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida. La MoE tiene 256 expertos con dimensión intermedia 512 y activa 8 enrutados más 1 compartido. El residual con compuerta usa 4 ramas y rango de cuello de botella 256. El módulo MTP consta de 1 capa entrenada con múltiples pasos.

El modelo se ha sometido a preentrenamiento y postentrenamiento, según la model card, pero no se especifican el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. La innovación técnica destacable es la combinación de atención lineal con atención dispersa de presupuesto fijo, que reduce drásticamente la huella de caché KV en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. La actualización del 7 de diciembre de 2026 mejoró el módulo MTP para aumentar la velocidad de generación sin tocar los pesos principales.

## Capacidades

- Generación de texto y razonamiento de largo horizonte con ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Generación de código, incluido código para entregables visuales: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso sostenidas en el tiempo, con menor número de rondas de interacción por tarea.
- Modos de esfuerzo de razonamiento con niveles claramente separados y pensamiento más conciso por ronda (etiquetas think).
- Decodificación multi-token (MTP) para acelerar la generación.
- Compatibilidad con motores de servicio de alto rendimiento: vLLM, SGLang y TokenSpeed.
- Soporte de herramientas y funciones integradas en el servicio gestionado Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener una tarea de trabajo durante horas o días gracias a su contexto de 1M tokens y a su diseño para reducir rondas de interacción, lo que encaja en flujos de automatización de conocimiento profesional.
- Análisis de repositorios completos: con 1.048.576 tokens de contexto puede ingerir un monorepo mediano y responder preguntas de arquitectura, refactorización o auditoría sin trocear el código.
- Desarrollo de frontend y prototipado visual: la combinación de codificador de visión y generación de código permite convertir capturas o maquetas en componentes funcionales, caso que la model card destaca explícitamente.
- Modelado 3D y desarrollo de videojuegos: el modelo declara capacidades mejoradas para interactuar con software profesional y herramientas de creación, útil en pipelines de generación de assets y scripting.
- Automatización de flujos de trabajo con herramientas: el soporte de tool calling y agentes multi-paso permite orquestar APIs, hojas de cálculo y sistemas internos en tareas de back office.
- Procesamiento de documentos extensos con imagen: al ser image-text-to-text, puede extraer información de informes escaneados, gráficos y tablas dentro de un mismo contexto largo.
- Servicio de inferencia autoalojado de bajo coste: con solo 3B parámetros activos y caché KV reducida, es adecuado para desplegar en clústeres moderados con vLLM o SGLang y atender cargas concurrentes.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks y cita fuentes externas (Artificial Analysis, Mercor, Work360, ChartoGraphy) para pruebas como Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no reproduce los valores numéricos en texto. No se han publicado resultados de benchmarks en la información disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio en safetensors ocupa 113,7 GB, por lo que en precisión completa se necesita al menos un nodo con 128 GB de VRAM; con cuantización a 8 bits bajaría a unos 57 GB y a 4 bits a unos 29 GB, aunque los tipos de cuantización no están confirmados por el autor.
- GPU recomendadas: H100 80 GB o A100 80 GB para FP16/BF16; para cuantizaciones de 8 y 4 bits podrían servir A100 40 GB o RTX 6000 Ada.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en precisión completa; con cuantización agresiva a 4 bits podría intentarse en RTX 4090 (24 GB), aunque el autor no lo confirma.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card; llama.cpp y Ollama no se mencionan.
- Latencia y throughput: no disponibles; la model card solo indica que el rendimiento varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog oficial Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Comunidad Qwen |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos, sin datos de mitigación publicados por el autor.
- Idiomas soportados no declarados: no hay garantía de calidad fuera de los idiomas usados en el entrenamiento, que no se especifican.
- La información de entrenamiento (tokens, composición del dataset, RLHF/DPO) no está disponible, lo que dificulta evaluar la procedencia y las restricciones de los datos.
- El repositorio es una publicación de un usuario individual (uchihamadara252010) con 0 descargas y 0 likes: no hay verificación de que los pesos coincidan con los oficiales de Qwen, por lo que conviene validar la integridad antes de usarlos en producción.
- La licencia Apache 2.0 permite uso comercial, pero al no poder confirmarse la autoría original de los pesos, el cumplimiento de licencia de terceros queda en duda.
- El contexto de 1M tokens exige una gestión cuidadosa de la memoria; aunque la arquitectura reduce la caché, el coste de prefill en secuencias muy largas sigue siendo elevado.
- El módulo MTP se actualizó en diciembre de 2026; versiones antiguas del repositorio podrían ofrecer menor velocidad de generación.

## Enlaces

- Hugging Face: https://huggingface.co/uchihamadara252010/Qwen4-35B-A3B
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
