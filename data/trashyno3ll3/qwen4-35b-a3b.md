# Trashyno3ll3/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) desarrollado dentro de la serie Qwen4 de Alibaba. Segun la model card, combina un codificador de vision con un backbone de 35.000 millones de parametros totales y 3.000 millones activos por token, al que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de Multi-Token Prediction (MTP). El repositorio lo publica el usuario Trashyno3ll3 bajo licencia Apache 2.0.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens y por una arquitectura hibrida que alterna capas de Gated DeltaNet (atencion lineal) con capas de Qwen Sparse Attention, lo que reduce el coste de cache KV en secuencias largas. Esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo y tareas profesionales que requieren muchas interacciones consecutivas.

Su relevancia actual radica en que traslada a un modelo abierto de tamano medio-alto las tecnicas de eficiencia y agentica de la serie Qwen4, con soporte declarado para Transformers, vLLM, SGLang y TokenSpeed. No obstante, el repositorio presenta 0 descargas y 0 likes, y los datos de benchmarks solo aparecen como imagen sin cifras textuales, lo que limita la verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 56.823.261.843 (metadatos del Hub); segun model card: 35B LM + 20B embeddings n-gram + 2B MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimension oculta es 2048 y el vocabulario de tokens es 248.320 (con padding). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de consulta y 1 compartida de clave (dimension 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Ademas incorpora un Gated Residual de 4 ramas con rango de cuello de botella 256 y un modulo MTP de 1 capa entrenado con multi-steps.

La model card indica que el entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. Como innovaciones tecnicas destacables, se mencionan los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de computo o memoria, la atencion lineal y dispersa para reducir la huella de cache KV en secuencias largas, y la actualizacion del modulo MTP en diciembre de 2026 para acelerar la generacion sin modificar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento en contexto largo gracias a la ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder de vision.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card.
- Capacidades agenticas de largo horizonte: ejecucion de tareas sostenidas en multiples pasos e interacciones.
- Razonamiento con niveles de esfuerzo (effort levels) diferenciados y thinking mas conciso, segun la documentacion del autor.
- Soporte de tool calling y function calling implicito en el uso agentico descrito, aunque no se detalla la interfaz exacta.
- Capacidades multilingues: no disponibles en los metadatos.
- Modulo MTP para decodificacion especulativa y aceleracion de la generacion.

## Casos de uso

- Asistentes agenticos de largo horizonte: el modelo puede mantener tareas de multiples pasos con hasta 1.048.576 tokens de contexto, lo que permite conservar el historial completo de una sesion de trabajo prolongada sin truncar.
- Generacion de codigo en produccion: su soporte para SGLang, vLLM y TokenSpeed y su capacidad de tool calling lo hacen adecuado para integrarse en pipelines de CI/CD y agentes de programacion que editan repositorios.
- Desarrollo frontend y de videojuegos: la model card menciona explicitamente mejoras en entregables visuales y creativos con herramientas profesionales, por lo que encaja en flujos de generacion de interfaz y prototipado 3D.
- Analisis de documentos extensos con imagenes: al ser un modelo image-text-to-text, puede procesar informes, capturas o diagramas junto a texto largo dentro de la misma ventana de contexto.
- Atencion al cliente automatizada: la combinacion de contexto largo y razonamiento multi-turno permite gestionar conversaciones con historial extenso y derivar a herramientas externas mediante function calling.
- Automatizacion de flujos de trabajo profesionales: la model card cita benchmarks como Work360 y AutomationBench-AA orientados a flujos industriales y de conocimiento, lo que sugiere uso en automatizacion de tareas de oficina y analisis.
- Despliegue local autoalojado: con 3B parametros activos por token, el modelo es candidato a inferencia en infraestructura propia, aunque el tamano total de pesos (113,7 GB en el repo) condiciona el hardware necesario.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no presenta cifras en texto. Los benchmarks mencionados en las notas al pie son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (Mercor) y Work360 (benchmark propio), ademas de ChartoGraphy con `min_pixels` fijado a 4096×32×32. No se han publicado resultados numericos de benchmarks en la informacion disponible, por lo que no se pueden tabular valores concretos ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, con 56.823.261.843 parametros totales en safetensors, los pesos en precision completa rondarian los 113 GB (coincide con el tamano del repo de 113,7 GB); en cuantizacion de 8 bits serian aproximadamente 57 GB y en 4 bits unos 28 GB, siempre que el framework soporte cuantizacion de esta arquitectura.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por volumen de pesos, el despliegue en precision nativa requiere GPUs de centro de datos con 80 GB o mas (A100, H100, H200) o configuraciones multi-GPU.
- Cabe en consumer GPU: no en precision completa; potencialmente en GPUs de 24-48 GB solo con cuantizacion agresiva, dato no confirmado por el autor.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face (repo con 0 descargas) |
| Qwen4-Max | no disponible | no disponible | no disponible | Citado en la model card como flagship de la serie |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Mencionado como predecesor de la arquitectura Qwen4 |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto, rendimiento o licencia de Qwen4-35B-A3B frente a alternativas concretas de la misma categoria. Los unicos modelos citados (Qwen4-Max y Qwen3.8-Flash-Next) aparecen sin especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo generativo de gran escala, es esperable, pero no hay evaluaciones publicadas en el repositorio.
- Limitaciones de contexto o idioma: la ventana es de 1.048.576 tokens, pero no se documentan los idiomas soportados ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el origen de los pesos, ya que el repositorio lo publica un usuario individual (Trashyno3ll3) con 0 descargas y 0 likes, sin evidencia de publicacion oficial por parte de Alibaba.
- El repositorio no incluye resultados de benchmarks en texto, solo una imagen, lo que impide verificar el rendimiento declarado.
- El tamano del repo (113,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.
- La model card recomienda frameworks concretos (SGLang, vLLM, TokenSpeed) y advierte de variaciones de rendimiento entre ellos; no se documenta soporte para llama.cpp, Ollama o TGI.
- La actualizacion del modulo MTP de diciembre de 2026 modifica la velocidad de generacion; no hay datos de impacto medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trashyno3ll3/Qwen4-35B-A3B
- Qwen Cloud (servicio API oficial citado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang (URL truncada en la model card): https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard de APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
