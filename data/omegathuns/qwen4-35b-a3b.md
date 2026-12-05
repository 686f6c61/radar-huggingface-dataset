# omegathuns/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por el usuario omegathuns en Hugging Face, basado en la arquitectura Qwen4 de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales, de los cuales solo 3.000 millones se activan por token, lo que lo hace especialmente eficiente para inferencia. Incorpora ademas 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction).

La relevancia de este modelo radica en su arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), disenada para ofrecer una ventana de contexto nativa de 1.048.576 tokens con un coste de cache drasticamente reducido. El modelo esta orientado a tareas agenticas de largo horizonte, generacion de codigo, desarrollo frontend y flujos de trabajo profesionales que requieren entregas sostenidas en el tiempo.

El repositorio tiene un tamano de 113,7 GB y los pesos estan en formato safetensors, compatibles con Transformers, vLLM, SGLang y TokenSpeed. La licencia es Apache 2.0. Cabe senalar que los datos de parametros reales del safetensors (56.823.261.843) no coinciden con los declarados en la model card (35B activos + 20B n-gram + 2B MTP), lo que sugiere que el conteo del safetensors incluye todos los componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), MoE |
| Parametros totales | 35B (mas 20B en embeddings n-gram y 2B en MTP); safetensors reporta 56.823.261.843 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura causal con codificador de vision y un diseno de capas hibrido: 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE), lo que da un total de 40 capas. La Gated DeltaNet utiliza 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, con dimension de cabeza 256, dimension de RoPE de 64, un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, y un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512. Incorpora un mecanismo de residual con compuerta de 4 ramas y rango de cuello de botella de 256. Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad del modelo sin coste adicional de computo ni memoria. El modulo MTP consta de 1 capa entrenada con multiples pasos, lo que habilita decodificacion especulativa. La dimension oculta es 2048 y el embedding de tokens es de 248.320 (con padding). El modelo ha pasado por preentrenamiento y postentrenamiento, aunque no se detalla la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de vision: el modelo es de tipo image-text-to-text, con codificador de vision integrado.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Capacidades agenticas de largo horizonte: disenado para tareas que requieren entregas sostenidas y multiples pasos de razonamiento.
- Modo de pensamiento (thinking) con niveles de esfuerzo diferenciados y thinking mas conciso.
- Capacidades multilingues: no se especifican los idiomas soportados.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas breve por ronda.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de la conversacion sin perder informacion relevante de interacciones anteriores.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo, con un coste de inferencia bajo gracias a sus 3B parametros activos.
- Desarrollo frontend y creativo: la combinacion de vision y generacion de codigo permite crear interfaces a partir de bocetos o capturas, asi como generar entregables visuales.
- Agentes autonomos de largo horizonte: su arquitectura esta optimizada para tareas agenticas sostenidas, como automatizacion de flujos de trabajo profesionales que requieren multiples pasos y decisiones encadenadas.
- Procesamiento de documentos extensos con vision: al ser image-text-to-text, puede analizar documentos, graficos e imagenes junto con texto largo en una sola pasada.
- Asistente de conocimiento profesional: orientado a flujos de trabajo de conocimiento en industria y profesiones, con un benchmark propio (Work360) para evaluar estas capacidades.
- Despliegue local y autoalojado: su eficiencia (3B activos) y su compatibilidad con vLLM, SGLang y TokenSpeed lo hacen adecuado para infraestructura propia con requisitos moderados.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no se proporcionan los valores numericos en texto. Los benchmarks mencionados son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (citado del leaderboard de Mercor), Work360 (benchmark propio) y ChartoGraphy (con min_pixels de 4096×32×32). No se han publicado los valores numericos de estos resultados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 35B parametros totales en safetensors (113,7 GB en el repo), la inferencia en precision completa requeriria varios aceleradores. Con cuantizacion a 4 bits, el modelo podria ocupar aproximadamente 18-20 GB, aunque no se confirma oficialmente.
- GPU recomendadas: no disponible. Por el tamano, se requeririan GPUs de datacenter como A100 o H100 para precision completa; para cuantizaciones agresivas podria caber en RTX 4090 (24 GB), aunque no esta confirmado.
- Cabe en consumer GPU: posiblemente en RTX 4090 con cuantizacion, pero no confirmado.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed. La model card recomienda SGLang, vLLM y TokenSpeed para produccion y alto throughput.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numericos de este modelo ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, la model card menciona Qwen4-Max como el modelo insignia de la serie Qwen4, de tipo ultra-sparse y orientado a aplicaciones agenticas de largo horizonte, y Qwen3.8-Flash-Next como version anterior de la arquitectura. No se dispone de parametros, contexto ni licencia de estos modelos en la informacion disponible.

## Limitaciones y advertencias

- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otros idiomas distintos del ingles.
- No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, lo que limita la evaluacion de sesgos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- El conteo de parametros del safetensors (56.823.261.843) no coincide con el desglose de la model card (35B + 20B + 2B), lo que puede generar confusion sobre el tamano real del modelo.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se detallan restricciones adicionales de uso.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-05), lo que sugiere que no ha sido validado por la comunidad.
- No se proporcionan resultados numericos de benchmarks en texto, solo una imagen, lo que dificulta la verificacion independiente.
- El autor del repositorio (omegathuns) no coincide con el desarrollador oficial de la arquitectura Qwen4 (Alibaba), por lo que se trata de una publicacion de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omegathuns/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
