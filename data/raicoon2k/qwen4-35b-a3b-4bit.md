# raicoon2k/Qwen4-35B-A3B-4BIT

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision perteneciente a la familia Qwen4 de Alibaba (Qwen). Se trata de un modelo Mixture of Experts (MoE) de 35.000 millones de parametros totales con solo 3.000 millones activados por token, lo que lo situa en la categoria de modelos ultra-dispersos orientados a inferencia eficiente. Incorpora ademas 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction), lo que eleva el recuento real de parametros almacenados a 57.267.285.139 segun los safetensors del repositorio.

La innovacion principal reside en su arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que permite una ventana de contexto nativa de 1.048.576 tokens con una huella de cache drasticamente reducida. Esta disenado para aplicaciones agenticas de largo horizonte, generacion de codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales que requieren entregas sostenidas de tareas.

El repositorio concreto que nos ocupa, `raicoon2k/Qwen4-35B-A3B-4BIT`, es una cuantizacion de 4 bits (int4 agrupada) publicada por un tercero (raicoon2k) sobre los pesos originales de Qwen, con licencia Apache 2.0 y un tamano de repositorio de 29,3 GB. Es relevante porque permite ejecutar un modelo de 35B con contexto de un millon de tokens en hardware mas modesto que la version en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de vision; hibrido Gated DeltaNet (atencion lineal) + Qwen Sparse Attention; MoE con 256 expertos |
| Parametros totales | 35B (LM) + 20B n-gram embedding + 2B MTP; 57.267.285.139 almacenados en safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | 4 bits int4 agrupada (esta version); pesos originales presumiblemente BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimension oculta es 2048, con embedding de tokens de 248.320 (con padding) y un embedding n-gram de 10 millones de entradas (bigramas/trigramas en la capa 2). Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, RoPE de dimension 64 y un indexador MQA (4 cabezas de query, 1 cabeza de key compartida) con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimension intermedia 512, activando 8 enrutados mas 1 compartido. Incluye gated residual con 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos.

El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento (la model card no detalla el numero de tokens ni la composicion del dataset ni si se uso RLHF/DPO). Las innovaciones tecnicas destacadas son la combinacion de atencion lineal y dispersa para reducir la huella de cache en secuencias largas, los embeddings n-gram que mejoran la calidad sin coste adicional de computo o memoria, y la decodificacion multi-token (MTP) que acelera la generacion. La cuantizacion a 4 bits de este repositorio reduce el peso a 29,3 GB.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte con ventana de 1M tokens.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Comprension de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision.
- Capacidades agenticas multi-paso sostenidas, orientadas a flujos de trabajo profesionales.
- Modo de razonamiento con niveles de esfuerzo (thinking) y mayor eficiencia de tokens.
- Soporte de tool calling / function calling (integrado en la API oficial; en local depende del framework).
- Capacidades multilingues: no disponible el detalle de idiomas.
- Compatibilidad con transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto puede mantener conversaciones multi-turno muy largas y arrastrar historial completo sin truncar, reduciendo perdida de informacion en soporte prolongado.
- Generacion de codigo en produccion: su soporte de tool calling y su rendimiento en codigo permiten integrarlo en pipelines de CI/CD para revision, generacion y correccion de parches.
- Desarrollo frontend y creativo: la combinacion de vision y generacion de codigo permite iterar sobre interfaces a partir de capturas o mockups.
- Agentes autonomos de largo horizonte: la arquitectura hibrida y el contexto de 1M tokens lo hacen adecuado para tareas que requieren muchos pasos y memoria persistente.
- Analisis de documentos extensos con imagenes: al ser image-text-to-text puede procesar informes, graficos y tablas en un unico contexto largo.
- Despliegue local autoalojado: la version 4 bits de 29,3 GB permite servirlo en una sola GPU de gama alta o en configuraciones multi-GPU consumer, con vLLM o SGLang para alto throughput.
- Asistente de investigacion: resumir y relacionar grandes corpus manteniendo coherencia gracias a la ventana nativa de un millon de tokens.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (score.png) y referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no se proporcionan los valores numericos en texto. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: la version 4 bits ocupa 29,3 GB de pesos; con cache KV para contexto largo se recomienda al menos 40-48 GB para uso comodo, y bastante mas para aprovechar el contexto de 1M tokens.
- GPU recomendadas: A100 80 GB, H100 80 GB para produccion; en consumer, RTX 4090 (24 GB) resulta justa para los pesos de 29,3 GB y requeriria offload o cuantizacion adicional; configuraciones multi-GPU (2 × RTX 4090/5090) son mas realistas.
- Cabe en consumer GPU: parcialmente; una sola GPU de 24 GB no aloja los 29,3 GB de pesos, por lo que se necesita offload a CPU/RAM o varias GPU.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed (recomendados para produccion); llama.cpp/Ollama no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles; la model card indica que varian significativamente segun el framework y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta version 4 bits) | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Qwen4-Max | no disponible (ultra-disperso) | no disponible | no disponible | API/cloud Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | comunidad |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits realizada por un tercero (raicoon2k), no por el equipo oficial de Qwen; puede degradar la calidad respecto a los pesos originales y no hay garantia de soporte.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de largo horizonte y contextos muy extensos.
- No se detallan los idiomas soportados, por lo que el rendimiento multilingue no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base original de Qwen.
- El repositorio tiene 0 descargas y 0 likes, lo que indica falta de validacion por la comunidad.
- El uso del contexto completo de 1M tokens incrementa mucho el consumo de memoria y latencia; no es practico en hardware consumer.
- La model card original esta en ingles y no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/raicoon2k/Qwen4-35B-A3B-4BIT
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Cookbook SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
