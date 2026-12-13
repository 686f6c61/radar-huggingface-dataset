# TheSAOProject/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por TheSAOProject en Hugging Face bajo licencia Apache 2.0. Segun la model card, se enmarca en la familia Qwen4 y emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), combinada con un Mixture of Experts (MoE) de 256 expertos. El modelo declara 35B de parametros con 3B activos, a los que se suman 20B de embeddings n-gram y 2B del modulo MTP (Multi-Token Prediction), lo que explica que el recuento real de pesos en safetensors ascienda a 56.823.261.843 parametros.

El modelo esta disenado para inferencia eficiente en contextos largos, con una ventana nativa de 1.048.576 tokens y una huella de cache reducida gracias a la atencion lineal. La model card destaca capacidades orientadas a agentes de largo horizonte, generacion de codigo para entregables visuales (desarrollo frontend, modelado 3D, videojuegos) y eficiencia de tokens en tareas multi-paso.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad, con pesos compatibles con transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks en formato numerico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision y modulo MTP |
| Parametros totales | 56.823.261.843 (pesos reales en safetensors); segun model card: 35B del LM + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura combina 40 capas organizadas en un patron de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048, el embedding de tokens es 248320 (con padding) y el MoE cuenta con 256 expertos de dimension intermedia 512. Ademas incorpora un residual con compuerta de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de 10 millones de bigramas/trigramas en la capa 2.

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento. La model card menciona que el modulo MTP de una capa se entreno con multiples pasos y se actualizo el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable por niveles de esfuerzo, segun la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante encoder de vision.
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte, con soporte para tareas sostenidas y multiples rondas de interaccion.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso en cada nivel de esfuerzo.
- Contexto ultralargo de hasta 1.048.576 tokens, adecuado para documentos extensos y sesiones prolongadas.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed, y con la API oficial de Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque la orientacion agentica y las herramientas integradas de la API oficial lo sugieren.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1.048.576 tokens, manteniendo el contexto de toda la relacion con el cliente sin truncar.
- Analisis de documentos extensos: informes anuales, expedientes legales o bases de conocimiento completas pueden procesarse en una sola pasada, aprovechando la atencion lineal para reducir la huella de cache.
- Generacion de codigo en produccion: su enfasis en frontend y herramientas profesionales permite integrarlo en pipelines de CI/CD para generar componentes, revisar parches o producir entregables visuales.
- Agentes autonomos de largo horizonte: tareas que requieren decenas de pasos, como automatizacion de flujos de trabajo administrativos o investigacion web, se benefician de la eficiencia de tokens y del razonamiento conciso por nivel de esfuerzo.
- Asistentes multimodales: al aceptar imagen y texto, puede emplearse en soporte tecnico con capturas de pantalla, extraccion de datos de documentos escaneados o descripcion de interfaces.
- Desarrollo de videojuegos y modelado 3D: la model card menciona explicitamente estos escenarios, donde el modelo puede generar scripts, describir escenas o asistir en la configuracion de herramientas profesionales.
- Despliegue autoalojado en local: con 3B de parametros activos y compatibilidad con vLLM y SGLang, es apto para entornos con requisitos de privacidad que no pueden usar APIs externas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los 56.823.261.843 parametros en safetensors implican aproximadamente 113,7 GB en precision de 16 bits; en cuantizaciones de 8 bits o 4 bits la huella se reduciria, pero no se han publicado tipos de cuantizacion compatibles.
- GPU recomendadas: no disponible. Para servir los pesos completos en BF16 se necesitarian nodos multi-GPU de clase A100/H100; con 3B de parametros activos el coste de computo por token es bajo, pero la memoria total requerida sigue siendo elevada.
- Cabe en GPU de consumo: no de forma directa con los pesos completos; requeriria cuantizacion agresiva o descarga de expertos a CPU, sin datos publicados que lo confirmen.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card; tambien disponible via Qwen Cloud.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales (3B activos) | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma familia o categoria en la documentacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con datos verificables.

## Limitaciones y advertencias

- El repositorio presenta cero descargas y cero likes, y fue creado y actualizado el mismo dia (2026-12-12), lo que impide validar su procedencia o calidad mediante uso comunitario.
- El autor del repositorio es TheSAOProject, no el equipo oficial de Qwen; la model card referencia la familia Qwen4, pero no se confirma la autoria oficial de los pesos.
- No se han publicado resultados numericos de benchmarks en la informacion disponible, solo una imagen sin valores textuales.
- No hay informacion sobre idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano.
- No se detallan los tipos de cuantizacion disponibles, lo que limita la planificacion de despliegues con recursos ajustados.
- Riesgo de alucinacion inherente a los modelos de lenguaje generativos; no se documentan medidas especificas de mitigacion.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero al no confirmarse la autoria oficial de los pesos conviene verificar la procedencia antes de usarlos en produccion.
- El contexto de 1 millon de tokens puede degradar la calidad en tareas de recuperacion precisa si no se gestiona adecuadamente la atencion dispersa.
- La model card menciona la API oficial de Qwen Cloud, pero no se aportan detalles sobre terminos de servicio o costes.

## Enlaces

- [Hugging Face: TheSAOProject/Qwen4-35B-A3B](https://huggingface.co/TheSAOProject/Qwen4-35B-A3B)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Blog Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [SGLang](https://www.sglang.io/)
- [Cookbook de SGLang para Qwen4-35B-A3B](https://docs.sglang.io/cookb)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Mercor APEX Agents Leaderboard](https://www.mercor.com/apex/apex-agents-leaderboard/)
- [Imagen de benchmarks](https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png)
