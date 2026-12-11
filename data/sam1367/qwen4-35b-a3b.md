# Sam1367/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo multimodal de lenguaje y vision publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo causal con codificador visual, construido sobre la arquitectura Qwen4, que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un diseno hibrido de 40 capas. El modelo pertenece a la familia Qwen4 y esta disenado para inferencia eficiente en escenarios de contexto largo y aplicaciones agenticas de horizonte extendido.

El modelo cuenta con 35.000 millones de parametros en el modelo de lenguaje, de los cuales solo 3.000 millones se activan por token gracias a una capa de mezcla de expertos (MoE) con 256 expertos y 8 enrutados mas 1 compartido. A esto se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP), lo que eleva el total real de parametros del checkpoint a 56.823.261.843. La longitud de contexto nativa es de 1.048.576 tokens.

La relevancia de este modelo radica en su combinacion de contexto de un millon de tokens, esparsidad extrema (3B activos de 35B) y capacidades multimodales (image-text-to-text), lo que lo posiciona como una opcion atractiva para despliegue autoalojado en tareas de agentes, codigo y flujos de trabajo profesionales que requieren ventanas de contexto muy largas sin un coste computacional proporcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, MoE, mas codificador visual |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 40 capas con un patron de disposicion oculta de 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La Gated DeltaNet utiliza 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimension de cabeza 256, dimension de RoPE de 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un modulo MTP de 1 capa entrenado con multiples pasos.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento. La model card menciona que la arquitectura Qwen4 incorpora embeddings n-gram (10.000.000 de bigramas y trigramas en la capa 2) para mejorar la calidad sin coste computacional adicional, y que el modulo MTP se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin alterar los pesos principales ni la calidad de salida. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas especificas de RLHF o DPO, aunque la model card indica que se trata de un modelo postentrenado.

## Capacidades

- Generacion de texto y razonamiento multimodal: el modelo acepta entradas de imagen y texto (pipeline image-text-to-text) y genera texto, lo que permite tareas de comprension visual, descripcion y razonamiento sobre imagenes.
- Razonamiento de horizonte largo y agentes multi-paso: la model card destaca mejoras sustanciales en capacidades agenticas de horizonte extendido, con soporte para tareas que requieren entrega sostenida a lo largo del tiempo.
- Generacion de codigo: incluye mejoras especificas en codigo para entregables visuales y creativos, como desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: el modelo reduce el numero de rondas de interaccion y produce razonamiento mas conciso en todos los niveles de esfuerzo, con niveles claramente diferenciados.
- Modo de pensamiento (thinking): la model card menciona niveles de esfuerzo de pensamiento, lo que implica un modo de razonamiento configurable con etiquetas think.
- Soporte de tool calling y function calling: la model card menciona herramientas integradas en el servicio Qwen Cloud y compatibilidad con endpoints, lo que sugiere soporte de llamadas a herramientas.
- Capacidades multilingues: no se detallan los idiomas soportados en la informacion disponible.
- Prediccion multi-token (MTP): modulo de 1 capa que acelera la generacion mediante decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno con historiales de hasta 1.048.576 tokens, lo que permite mantener el contexto completo de interacciones prolongadas o de multiples sesiones sin truncamiento, gracias a la ventana nativa de un millon de tokens y al reducido footprint de cache de la atencion lineal.
- Generacion de codigo en produccion: con soporte de tool calling y compatibilidad con vLLM, SGLang y TokenSpeed, puede integrarse en pipelines de CI/CD para generacion de codigo, revision automatizada y tareas de refactorizacion, aprovechando su especializacion en codigo para entregables visuales y creativos.
- Agentes autonomos de horizonte extendido: el modelo esta disenado para aplicaciones agenticas de largo plazo, como automatizacion de flujos de trabajo profesionales que requieren multiples pasos, uso de herramientas y entrega sostenida de tareas, con menor numero de rondas de interaccion gracias a la eficiencia de tokens.
- Analisis de documentos e imagenes extensas: al ser un modelo image-text-to-text con contexto de un millon de tokens, puede procesar documentos escaneados, capturas de pantalla, diagramas tecnicos o imagenes de alta resolucion junto con texto largo, util para auditoria documental o extraccion de informacion.
- Desarrollo frontend y prototipado visual: la model card menciona mejoras en codigo para entregables visuales como frontend, modelado 3D y desarrollo de videojuegos, por lo que puede emplearse para generar componentes de interfaz, scripts de modelado o logica de juego a partir de descripciones e imagenes de referencia.
- Despliegue autoalojado en local: con solo 3B parametros activos y soporte para transformers, vLLM y SGLang, es adecuado para entornos autoalojados que requieren privacidad de datos y control de infraestructura, aunque el tamano total del checkpoint (113,7 GB) exige planificacion de almacenamiento y memoria.
- Asistente de conocimiento profesional: la model card menciona el benchmark Work360 para flujos industriales y profesionales, lo que sugiere su uso como asistente en tareas de conocimiento especializado que requieren contexto largo y razonamiento sostenido.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no proporciona los valores numericos en texto. Los benchmarks mencionados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (citado del leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels configurado a 4096x32x32). No se han publicado los valores numericos de estos benchmarks en la informacion disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en safetensors ocupa 113,7 GB, por lo que en precision completa (BF16) se requiere al menos esa cantidad de memoria, mas overhead de activaciones y cache KV. Con cuantizacion a 8 bits se estima alrededor de 57 GB, y a 4 bits alrededor de 29 GB, aunque no se dispone de datos oficiales de cuantizacion para este modelo.
- GPU recomendadas: para precision completa se recomiendan GPU de数据中心 como A100 80GB (multiples unidades), H100 80GB o H200. Para cuantizacion a 4-8 bits, una RTX 4090 (24 GB) podria ser insuficiente para el checkpoint completo pero viable con cuantizacion agresiva y offloading.
- Cabe en consumer GPU: con cuantizacion a 4 bits (aproximadamente 29 GB) no cabe en una RTX 4090 de 24 GB sin offloading; seria necesario usar varias GPU consumer o tecnicas de offloading a CPU. En configuraciones multi-GPU consumer (por ejemplo, 2x RTX 4090) podria ser viable con cuantizacion.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed. La model card recomienda SGLang, vLLM y TokenSpeed para cargas de produccion y alto throughput.
- Latencia y throughput estimados: no disponible. La model card menciona que la eficiencia de inferencia y el throughput varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numericos ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La model card menciona Qwen4-Max como modelo insignia de la serie Qwen4 (ultra-esparso, orientado a aplicaciones agenticas de horizonte largo) y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no se proporcionan parametros, contexto ni resultados de benchmarks de estos modelos para establecer una comparacion cuantitativa. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. Como todo modelo entrenado con datos a gran escala, es probable que herede sesgos presentes en los datos de entrenamiento.
- Riesgo de alucinacion: no se documenta explicitamente, pero es inherente a los modelos de lenguaje de gran escala, especialmente en tareas de razonamiento abierto y generacion de codigo.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 1.048.576 tokens, el rendimiento en ventanas extremas puede degradarse. No se detallan los idiomas soportados, lo que impide evaluar su cobertura multilingue.
- Restricciones de licencia: la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas, pero se recomienda verificar los terminos exactos del repositorio y de los componentes de terceros.
- Caveat para produccion: el checkpoint ocupa 113,7 GB y requiere infraestructura de GPU de alta gama o cuantizacion agresiva. La model card advierte que la eficiencia de inferencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes de SGLang, vLLM o TokenSpeed para cargas de produccion.
- El modulo MTP se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion; los pesos principales no cambiaron, pero se recomienda verificar la version del modulo MTP al desplegar.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que sugiere que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sam1367/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
