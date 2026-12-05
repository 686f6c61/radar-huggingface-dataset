# nokkela-ai/Qwen3.8-Flash-Next-FP8

## Resumen

Qwen3.8-Flash-Next-FP8 es una cuantizacion en FP8 de Qwen3.8-Flash-Next, un modelo experimental de Qwen (Alibaba) que anticipa la arquitectura que sustentara la futura familia Qwen4. El modelo combina un transformer causal con codificador de vision y una arquitectura hibrida de atencion: Gated DeltaNet (atencion lineal) alternada con Qwen Sparse Attention (QSA), que opera a nivel de micro-bloque en lugar de token individual para reducir la latencia en contextos largos. Incorpora ademas Gated Residual, embeddings de n-gramas de alta eficiencia y un MoE de 512 expertos con 10 enrutados y 1 compartido activos.

El modelo declara 125.000 millones de parametros en el language model con 6.000 millones activados, mas 51.000 millones en embeddings de n-gramas y 4.000 millones en MTP (multi-token prediction), lo que da un total de 179.999.981.459 parametros segun los safetensors del repositorio. Soporta contexto nativo de 262.144 tokens, extensible hasta 1.000.000, y es multimodal (image-text-to-text) gracias a su codificador de vision.

Esta version FP8, publicada por nokkela-ai como fork independiente del repositorio oficial Qwen/Qwen3.8-Flash-Next-FP8, aplica cuantizacion fina por bloques de 128 y mantiene, segun el autor, metricas de rendimiento practicamente identicas al modelo original. Es relevante porque reduce el peso del repositorio a 185,6 GB y permite desplegar un modelo de casi 180.000 millones de parametros en infraestructura mas modesta, manteniendo compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrida Gated DeltaNet + Qwen Sparse Attention (QSA), MoE, Gated Residual y N-gram Embedding |
| Parametros totales | 179.999.981.459 (125B LM + 51B n-gram embedding + 4B MTP) |
| Parametros activos | 6B en el language model (10 expertos enrutados + 1 compartido de 512) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.000.000 |
| Tipos de cuantizacion | FP8 con cuantizacion fina por bloques de 128 (esta version); el modelo base admite otras segun herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (Transformers); compatible con vLLM, SGLang, TokenSpeed |

## Arquitectura y entrenamiento

La arquitectura se organiza en 48 capas con un layout de 12 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). Gated DeltaNet emplea 48 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128. QSA usa 24 cabezas para Q y 2 para KV con dimension 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida; su presupuesto es de 512 bloques o 2048 tokens. La dimension oculta es 2560 y el embedding de tokens 248.320 (con padding).

El MoE cuenta con 512 expertos de dimension intermedia 640. El Gated Residual tiene 4 ramas con rango de cuello de botella 320. El N-gram Embedding indexa bigramas y trigramas en la capa 2 con 20 millones de entradas, un eje de escalado de parametros mas economico en computo y facil de descargar a memoria que el MoE. El MTP consta de 1 capa entrenada con multiples pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento, con una receta que aplica Muon y AdamW a categorias de pesos especificas, elimina los warmups tradicionales de batch size comenzando directamente en el tamano objetivo y utiliza learning rates mas altos. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text con codificador de vision).
- Razonamiento de multiples pasos y cargas de trabajo agenticas, favorecidas por QSA y el contexto largo.
- Procesamiento de contexto muy largo: 262.144 tokens nativos, hasta 1.000.000 extendidos.
- Decodificacion multi-token mediante la cabeza MTP.
- Compatibilidad con tool calling y function calling a traves de los frameworks de despliegue soportados (vLLM, SGLang, TokenSpeed), aunque la model card no detalla un esquema nativo propio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo puede mantener historiales de conversacion muy largos y documentos de soporte completos en una sola ventana, reduciendo la perdida de informacion entre turnos.
- Analisis de documentos extensos con imagenes: al combinar codificador de vision y contexto largo, permite procesar informes, contratos o manuales con figuras y tablas en una unica pasada.
- Agentes autonomos de multiples pasos: la atencion dispersa QSA reduce la latencia en contextos largos, lo que lo hace adecuado para bucles de razonamiento y uso de herramientas donde cada paso acumula contexto.
- Generacion de codigo en pipelines de CI/CD: su compatibilidad con vLLM y SGLang permite integrarlo como servicio de inferencia para revision de codigo, generacion de tests o explicacion de diffs, con tool calling para consultar repositorios.
- Investigacion sobre arquitecturas post-transformer: al ser un preview experimental de la arquitectura Qwen4, sirve para estudiar el comportamiento de Gated DeltaNet, QSA y N-gram Embedding en cargas reales.
- Procesamiento de imagenes medicas o tecnicas con texto asociado: el pipeline image-text-to-text permite describir, clasificar o resumir imagenes acompanadas de informes textuales largos.
- Despliegue en infraestructura con memoria limitada: la cuantizacion FP8 reduce el peso a 185,6 GB, lo que facilita servir un modelo de 180.000 millones de parametros en nodos con menos VRAM que la version en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de resultados de benchmarks, pero su contenido no se ha proporcionado en su totalidad y no se detallan cifras concretas de MMLU, HumanEval, GSM8K ni otras pruebas. El autor afirma que las metricas de rendimiento de la version FP8 son practicamente identicas a las del modelo original, sin aportar numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 185,6 GB en FP8, por lo que se necesita al menos esa cantidad de memoria agregada; con overhead de activaciones y cache KV conviene prever 200-220 GB o mas segun la longitud de contexto.
- GPU recomendadas: nodos multi-GPU con H100 80 GB (3-4 unidades), H200 141 GB (2 unidades) o A100 80 GB (3-4 unidades). Para contexto de 1M tokens la cache KV crece de forma significativa y exige mas memoria.
- Cabe en consumer GPU: no en una sola unidad. Una RTX 4090 con 24 GB no puede alojar el modelo completo; seria necesario un despliegue distribuido o una cuantizacion adicional mas agresiva no incluida en este repositorio.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que QSA reduce significativamente la latencia en contextos largos en comparacion con la seleccion de tokens individuales.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (nokkela-ai) | ~180B (125B LM + 51B n-gram + 4B MTP) | 6B | 262.144 nativo, hasta 1M | qwen-community-1.0 | Hugging Face, fork independiente |
| Qwen/Qwen3.8-Flash-Next-FP8 (oficial) | ~180B | 6B | 262.144 nativo, hasta 1M | qwen-community-1.0 | Hugging Face, repositorio oficial |
| Qwen3.8-Flash (API) | no disponible | no disponible | 1M por defecto | servicio gestionado | Qwen Cloud |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre el fork de nokkela-ai y el repositorio oficial es la procedencia del artefacto: el fork es una copia independiente con la misma cuantizacion FP8 y la misma licencia.

## Limitaciones y advertencias

- Es un preview experimental de arquitectura, no un modelo de produccion consolidado; el propio autor lo presenta como paso hacia Qwen4.
- La model card no detalla sesgos conocidos, composicion del dataset ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan tasas de error ni evaluaciones de fidelidad.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento uniforme fuera del ingles y el chino sin evaluacion propia.
- La licencia qwen-community-1.0 impone condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- El fork lo publica un tercero (nokkela-ai), no Qwen; conviene verificar la integridad de los pesos frente al repositorio oficial antes de usarlo en entornos criticos.
- El contexto de 1M tokens es una extension sobre los 262.144 nativos y puede degradar la calidad o disparar el consumo de memoria KV si no se gestiona adecuadamente.
- No hay soporte documentado para llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue en entornos ligeros.
- El tamano de 185,6 GB en FP8 sigue exigiendo infraestructura multi-GPU; no es apto para estaciones de trabajo con una sola GPU de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nokkela-ai/Qwen3.8-Flash-Next-FP8
- Repositorio oficial del que deriva: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Blog de Qwen sobre Qwen3.8-Flash-Next: https://qwen.ai/blog?id=qwen3.8-flash-next
- Informe tecnico: https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf
- Repositorio GitHub de Qwen3.8-Flash-Next: https://github.com/QwenLM/Qwen3.8-Flash-Next
- Servicio gestionado Qwen3.8-Flash: https://www.qwencloud.com/models/qwen3.8-flash
- Qwen Cloud: https://www.qwencloud.com
