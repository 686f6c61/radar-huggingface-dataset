# Royalsonnn/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (image-text-to-text) de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba) y distribuido en el Hub bajo el perfil Royalsonnn. Combina un codificador de visión con un backbone de lenguaje de 35 000 millones de parámetros totales y 3 000 millones activos por token, más un módulo de n-gram embeddings de 20 000 millones de parámetros y un módulo MTP (Multi-Token Prediction) de 2 000 millones. El repositorio declara 56 823 261 843 parámetros totales en sus metadatos y un tamaño de 113,7 GB.

La propuesta técnica de la familia Qwen4 es una arquitectura híbrida que intercala capas Gated DeltaNet (atención lineal) con capas de Qwen Sparse Attention, lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1 048 576 tokens. Está orientado a cargas agénticas de larga duración, generación de código para entregables visuales (frontend, 3D, videojuegos) y despliegue local autoalojado, con licencia Apache 2.0 y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.

Su relevancia actual radica en que traslada a la serie abierta técnicas de la línea propietaria Qwen4-Max, con un diseño ultra-disperso pensado para reducir el coste por tarea: menos rondas de interacción, razonamiento más conciso por nivel de esfuerzo y una caché de contexto mucho menor que un transformer denso equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y n-gram embeddings |
| Parametros totales | 35B en el LM + 20B de n-gram embedding + 2B de MTP (56 823 261 843 según metadatos del Hub) |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens (nativo) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; compatibilidad con vLLM, SGLang y TokenSpeed) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo se estructura en 40 capas con un patrón de repetición explícito: 10 bloques compuestos por 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el vocabulario y la salida LM son 248 320 (con padding) y el MoE cuenta con 256 expertos de dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incluye además un Gated Residual con 4 ramas y rango de cuello de botella 256, y n-gram embeddings de 10 000 000 de bigramas/trigramas insertados en la capa 2.

El módulo MTP consta de una capa entrenada con múltiples pasos, lo que habilita decodificación especulativa para acelerar la generación; según la model card, fue actualizado el 7 de diciembre de 2026 para mejorar la velocidad sin tocar los pesos principales. El entrenamiento cubre preentrenamiento y postentrenamiento, y la documentación menciona mejoras en eficiencia de tokens y capacidades agénticas de largo horizonte, aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card no especifica detalles del Vision Encoder más allá de su existencia.

## Capacidades

- Generación de texto multimodal: pipeline image-text-to-text con codificador de visión integrado.
- Razonamiento de largo horizonte y tareas agénticas de varios pasos, con niveles de esfuerzo de razonamiento diferenciados.
- Generación de código orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Contexto extremo de 1 048 576 tokens nativo, con caché reducida gracias a la atención lineal.
- Decodificación especulativa mediante el módulo MTP.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no detallado en la model card; se menciona que la API oficial de Qwen Cloud añade herramientas integradas.
- Modo de razonamiento con etiquetas think: mencionado de forma implícita al hablar de niveles de esfuerzo de pensamiento, sin especificación formal.

## Casos de uso

- Asistentes agénticos de largo horizonte: el modelo puede mantener tareas de trabajo continuado durante muchas iteraciones gracias a su ventana de 1 048 576 tokens y a la caché KV reducida de la atención lineal, lo que abarata el coste de mantener el estado de la conversación.
- Desarrollo frontend asistido: generación de componentes y maquetación a partir de capturas o especificaciones visuales, aprovechando el codificador de visión y el contexto largo para arrastrar todo el repositorio en la ventana.
- Modelado 3D y prototipado de videojuegos: el modelo está entrenado específicamente para flujos con software y herramientas profesionales, por lo que encaja en pipelines de generación de assets y scripting de escenas.
- Automatización de flujos de trabajo industriales y profesionales: la model card cita Work360, su benchmark interno de flujos sectoriales, lo que indica uso previsto en tareas de conocimiento repetitivas y de varias etapas.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales de cientos de miles de tokens con figuras intercaladas, donde la ventana nativa evita troceado y pérdida de contexto.
- Despliegue autoalojado de bajo coste: al activar solo 3B parámetros por token, es viable servir el modelo en infraestructura propia con vLLM, SGLang o TokenSpeed, manteniendo calidad de un modelo de 35B.
- Evaluación comparativa de agentes: útil como referencia open weights frente a modelos propietarios en benchmarks agénticos como Terminal Bench, APEX-Agents o AutomationBench.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numéricos no están disponibles en el texto proporcionado. Los benchmarks citados son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis); APEX-Agents v1.1 (leaderboard de Mercor); Work360 (benchmark interno de Qwen); y ChartoGraphy (con min_pixels configurado a 4096×32×32).

No se han publicado resultados de benchmarks en la información disponible en formato textual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, el repositorio ocupa 113,7 GB en safetensors (precisión completa o casi completa); con cuantización a 8 bits el peso rondaría decenas de GB y a 4 bits aproximadamente la mitad del tamaño de los pesos del LM, pero no hay cifras oficiales en la información proporcionada.
- GPU recomendadas: no especificadas. Por el tamaño del repositorio, el despliegue en precisión nativa requiere nodos multi-GPU de clase A100/H100; el diseño MoE con 3B activos reduce el coste de cómputo por token pero no el de memoria de pesos.
- ¿Cabe en GPU de consumo? No disponible; los 113,7 GB de pesos descartan en principio una única RTX 4090 (24 GB) sin cuantización agresiva, que no está documentada.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1 048 576 | Apache 2.0 | Hugging Face (Royalsonnn/Qwen4-35B-A3B) |
| Qwen4-Max | No disponible | No disponible | No disponible | Propietario / blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Citado en la model card |
| Alternativas abiertas de tamaño comparable | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye parámetros, contexto ni licencia de los modelos comparables, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; se trata de un modelo de lenguaje generativo sin datos de evaluación de fidelidad en la documentación.
- Idiomas soportados: no declarados, lo que impide garantizar cobertura multilingüe en producción.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar las obligaciones de patentes y marcas del titular.
- El repositorio aparece bajo el perfil Royalsonnn con 0 descargas y 0 likes en el momento de la consulta, y la model card referencia la API oficial Qwen Cloud; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- El módulo MTP se actualizó el 7 de diciembre de 2026 sin cambiar los pesos principales; hay que asegurarse de usar versiones de framework compatibles con esa revisión.
- No hay datos publicados sobre cuantizaciones soportadas, latencia ni throughput, lo que dificulta planificar el dimensionamiento de infraestructura.
- El contexto de 1 048 576 tokens es nativo, pero el rendimiento efectivo en ventanas tan largas no está documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Royalsonnn/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
