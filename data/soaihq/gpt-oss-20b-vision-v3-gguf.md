# SoAIHQ/gpt-oss-20b-VISION-v3-GGUF

## Resumen

SoAI V3 es un ajuste fino del modelo gpt-oss-20b de OpenAI, distribuido en formato GGUF cuantizado en MXFP4 y orientado a la generacion de salidas estructuradas fiables para agentes de IA. Lo desarrolla SoAI (SoAIHQ) y su principal aportacion es eliminar el envoltorio en bloques de codigo Markdown que el modelo base produce al devolver JSON, de modo que las respuestas se puedan parsear directamente sin postprocesado. Segun la model card, el ajuste se realizo editando unicamente 22 filas de la capa de salida del modelo base.

El modelo conserva las capacidades del gpt-oss-20b original: arquitectura Mixture of Experts con 21.000 millones de parametros totales y 3.600 millones activos (32 expertos, 4 activos), ventana de contexto de 131.072 tokens, razonamiento siempre activo con profundidad configurable mediante `reasoning_effort` y soporte de tool calling y function calling. Ademas, el autor declara capacidades de vision mediante un fichero proyector multimodal separado (mmproj en F16, 651,1 MB), aunque no se detalla la arquitectura del componente visual.

Es relevante ahora porque los pipelines de agentes que dependen de salida JSON estricta suelen fallar con modelos que envuelven el JSON en fences de Markdown o anaden texto conversacional. SoAI V3 reporta mejoras muy grandes en metricas de parseo directo (de 1% a 98% en JSONSchemaBench) manteniendo el mismo tamano de 13,8 GB y la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (32 expertos, 4 activos) sobre transformer; componente de vision via proyector mmproj separado |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | 3,6B |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | MXFP4 (pesos principales, 13,8 GB); proyector mmproj en F16 (651,1 MB) |
| Idiomas soportados | Principalmente ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 32 expertos y 4 activos por token, lo que da 21B parametros totales con solo 3,6B activos en cada paso de inferencia. El razonamiento esta siempre activo y su profundidad se controla con el parametro `reasoning_effort` en tres niveles: `low`, `medium` y `high`. El modelo base incorpora un formato de conversacion denominado harmony, orientado a tool calling y salida estructurada.

El ajuste de SoAI V3 no es un reentrenamiento completo: segun la model card, se selecciono entre 19 modelos candidatos construidos y evaluados por el autor, y el cambio final consistio en editar 22 filas de la capa de salida. El objetivo era que el modelo dejase de envolver el JSON valido en bloques de codigo Markdown. Segun los datos publicados, los fences de Markdown aparecian en 98 de 100 respuestas en SoAI V2 y en ninguna en SoAI V3. No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo RLHF o DPO en el modelo base.

La capacidad de vision se aporta mediante un fichero proyector multimodal independiente (`mmproj-gpt-oss-20b-VISION-v2-f16.gguf`, 651,1 MB) que se carga junto al modelo principal en llama.cpp. No se detalla que encoder visual utiliza ni como se entreno ese proyector.

## Capacidades

- Generacion de texto y razonamiento con profundidad configurable (`reasoning_effort`: low, medium, high).
- Salida estructurada en JSON, YAML, CSV, TOML y XML, con mejoras especificas para que el JSON sea parseable directamente sin fences de Markdown.
- Tool calling y function calling, con formato harmony del modelo base.
- Uso en agentes y razonamiento multi-paso.
- Entrada de imagenes (image-text-to-text) mediante el fichero mmproj separado.
- Capacidad multilingue limitada: principalmente ingles.
- No soporta audio.

## Casos de uso

- Pipelines de extraccion de datos estructurados: el modelo convierte documentos, mensajes y resultados de herramientas en registros JSON conformes a un esquema, y al no envolver la salida en fences de Markdown el parseo directo evita codigo de limpieza en produccion. Es adecuado porque la model card reporta 98% de respuestas JSON parseables directamente en JSONSchemaBench.
- Agentes con function calling: el soporte de tool calling y el formato harmony permiten integrar el modelo en bucles de agente donde las llamadas a herramientas deben devolver argumentos JSON validos; la mejora en fiabilidad de parseo reduce reintentos.
- Generacion de configuraciones y ficheros de infraestructura: con soporte de YAML, TOML y XML, el modelo puede generar ficheros de configuracion o manifiestos que se validan contra un esquema antes de aplicarse.
- Atencion al cliente automatizada: la ventana de 131.072 tokens permite mantener conversaciones multi-turno largas con historial extenso, y el razonamiento configurable permite ajustar coste y latencia segun el caso.
- Analisis de documentos con imagenes: cargando el mmproj F16, el modelo acepta imagenes junto a texto, lo que sirve para extraer informacion estructurada de capturas o documentos escaneados.
- Despliegue local en entornos con recursos limitados: al ser un MoE con 3,6B parametros activos y 13,8 GB en MXFP4, puede ejecutarse en llama.cpp en una sola GPU de consumo alto o en estaciones de trabajo, sin depender de APIs externas.
- Clasificacion y enrutamiento de tickets: con `reasoning_effort` en `low` y salida JSON estricta, el modelo puede asignar categorias y prioridades a tickets de forma rapida y parseable.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor miden salida estructurada, no capacidades generales como MMLU o HumanEval. Se ejecutaron localmente con temperatura 0, semilla 43 y limite de 3.072 tokens de salida.

| Benchmark | Medicion | Casos | Original (V1/V2) | Bartowski Q8_0 | Unsloth Q8_0 | SoAI V3 | V3 vs original |
|---|---|---:|---:|---:|---:|---:|---:|
| JSONSchemaBench | JSON parseable directamente | 100 | 1,00% | 1,00% | 1,00% | 98,00% | +97,00 pp |
| JSONSchemaBench | Cumplimiento directo del esquema JSON | 100 | 1,00% | 1,00% | 1,00% | 94,00% | +93,00 pp |
| StructEval-Text | JSON parseable directamente | 250 | 0,00% | 0,00% | 0,00% | 66,00% | +66,00 pp |
| StructEval-Text | JSON directo con todas las rutas requeridas | 250 | 0,00% | 0,00% | 0,00% | 59,60% | +59,60 pp |
| StructEval-Text | Cumplimiento estructural directo en cinco formatos | 950 | 18,74% | 20,00% | 18,95% | 34,63% | +15,89 pp |
| StructEval-Text | Puntuacion upstream JSON | 250 | 80,16% | 78,86% | 79,16% | 80,72% | +0,56 pp |
| StructEval-Text | Puntuacion upstream YAML | 250 | 83,54% | 85,17% | 87,50% | 85,50% | +1,96 pp |
| StructEval-Text | Puntuacion upstream global | 950 | 78,33% | 79,50% | 78,77% | 78,99% | +0,66 pp |

Nota: las puntuaciones upstream de StructEval extraen contenido estructurado de respuestas mas largas, por lo que no reflejan la ventaja de parseo directo. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14 GB para el fichero MXFP4 (13,8 GB) mas memoria para el contexto, que crece con la longitud configurada; con contexto de 128K el consumo adicional puede ser considerable.
- Vision: anadir 651,1 MB del proyector mmproj en F16 si se requiere entrada de imagenes.
- GPU recomendadas: no se especifican en la model card. Por tamano, el modelo cabe en GPU de consumo de gama alta (24 GB o mas) y en GPUs de datacenter como A100 o H100 con amplio margen.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM para contexto moderado; con contextos muy largos puede requerir mas memoria o offloading.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detallan otros motores como vLLM u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida estructurada directa (JSONSchemaBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoAI V3 (este modelo) | 21B totales, 3,6B activos (MoE) | 128K | 98% parseable, 94% esquema | Apache 2.0 | GGUF en Hugging Face |
| OpenAI gpt-oss-20b original | 21B totales, 3,6B activos (MoE) | 128K | 1% parseable | Apache 2.0 | Hugging Face |
| Bartowski Q8_0 (gpt-oss-20b) | 21B totales, 3,6B activos (MoE) | 128K | 1% parseable | Apache 2.0 | GGUF en Hugging Face |
| Unsloth Q8_0 (gpt-oss-20b) | 21B totales, 3,6B activos (MoE) | 128K | 1% parseable | Apache 2.0 | GGUF en Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la model card solo proporciona datos frente a esas variantes. No hay datos comparativos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Idiomas: principalmente ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; el modelo base gpt-oss-20b tiene los sesgos y riesgos habituales de un LLM.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La capacidad de vision depende de un proyector mmproj separado y no se documenta su calidad ni su entrenamiento; la model card no presenta benchmarks de vision.
- Los benchmarks publicados son del propio autor y se centran exclusivamente en salida estructurada; no hay evaluacion independiente de razonamiento, codigo o matematicas.
- El ajuste se realizo editando 22 filas de la capa de salida; no hay informacion sobre posibles efectos secundarios en otras capacidades del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base y los terminos de uso de OpenAI para gpt-oss-20b.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.
- El contexto de 128K consume memoria adicional significativa en llama.cpp; en GPUs de consumo puede requerir reducir la longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoAIHQ/gpt-oss-20b-VISION-v3-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Web del autor: https://soai.to
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset JSONSchemaBench: https://huggingface.co/datasets/epfl-dlab/JSONSchemaBench
- StructEval: https://github.com/TIGER-AI-Lab/StructEval
- Bartowski Q8_0 (gpt-oss-20b): https://huggingface.co/bartowski/openai_gpt-oss-20b-GGUF
- Unsloth Q8_0 (gpt-oss-20b): https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- Fichero MXFP4: https://huggingface.co/SoAIHQ/gpt-oss-20b-VISION-v3-GGUF/resolve/main/gpt-oss-20b-VISION-v3-MXFP4.gguf
- Fichero mmproj F16: https://huggingface.co/SoAIHQ/gpt-oss-20b-VISION-v3-GGUF/resolve/main/mmproj-gpt-oss-20b-VISION-v2-f16.gguf
