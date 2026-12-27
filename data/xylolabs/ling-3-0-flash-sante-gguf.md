# Xylolabs/Ling-3.0-flash-Sante-GGUF

## Resumen

Ling-3.0-flash-Sante-GGUF es la version cuantizada en formato GGUF del modelo inclusionAI/Ling-3.0-flash-Sante, especializado en ambito sanitario y desarrollado por inclusionAI (Ant Group). Esta conversion la publica Xylolabs para su uso con llama.cpp, lo que permite ejecutar el modelo en entornos locales y servidores propios usando el ecosistema GGUF.

El modelo base es un MoE hibrido de 124.400 millones de parametros totales con 5,1 mil millones de parametros activos por token. Emplea Kimi Delta Attention (KDA), MLA con compuertas y capas MoE dispersas, con una ventana de contexto entrenada de hasta 256.000 tokens. Su nombre procede de la palabra francesa "sante" (salud) y esta orientado a razonamiento medico, investigacion sanitaria, investigacion profunda y flujos asistidos por herramientas.

La relevancia de esta ficha es practica: el repositorio ofrece pesos cuantizados en multiples precisiones, con un archivo MTP separado (4,13 GB en Q8_0) para decodificacion especulativa, y licencia MIT tanto en el modelo base como en la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Kimi Delta Attention (KDA) + MLA con compuertas + capas MoE dispersas |
| Parametros totales | 124.414.211.552 (124,4 B) |
| Parametros activos | 5,1 B por token |
| Longitud de contexto | 256.000 tokens (entrenamiento) |
| Tipos de cuantizacion | GGUF en varias precisiones; Q8_0 confirmado (132,36 GB); MTP en Q8_0; routers y normas en F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); variantes NVFP4 y MLX 3/4/6/8 bit en repos separados |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-flash-Sante pertenece a la familia Ling-3.0-flash y combina tres mecanismos: Kimi Delta Attention (KDA), una forma de atencion lineal por deltas; MLA con compuertas; y capas MoE dispersas. El resultado es un ratio de activacion de 5,1 B / 124,4 B por token, disenado para reducir coste de inferencia manteniendo capacidad de representacion. El contexto de entrenamiento alcanza 256.000 tokens.

La model card del modelo base indica que la evaluacion cubre tareas sanitarias profesionales, conocimiento y seguridad medicos, razonamiento complejo, investigacion profunda, colaboracion multiagente y agentes asistidos por herramientas. No se publican en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO.

La cuantizacion GGUF de Xylolabs mantiene routers y capas de normalizacion en F32, omite el modulo MTP en los archivos principales (`--no-mtp`) y lo distribuye aparte como `mtp-Ling-3.0-flash-Sante-Q8_0.gguf` (4,13 GB) para habilitar decodificacion especulativa en llama.cpp.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento medico y conocimiento sanitario profesional; el modelo es de investigacion y no un dispositivo medico.
- Modo de razonamiento (etiquetas think) activado por defecto; se desactiva con `--chat-template-kwargs '{"enable_thinking": false}'`.
- Uso de herramientas y function calling cuando se sirve en frameworks compatibles.
- Flujos multiagente y razonamiento multi-paso orientados a investigacion profunda.
- Analisis de documentos largos y sintesis de evidencia gracias a los 256K tokens de contexto.
- Formato de razonamiento compatible con llama.cpp mediante `--reasoning-format deepseek`.
- Decodificacion especulativa opcional con el archivo MTP separado.

## Casos de uso

- Sintesis de literatura medica: analizar decenas de articulos extensos en una sola ventana de 256K tokens para extraer hallazgos y comparar metodologias; el modelo esta afinado en tareas sanitarias y razonamiento complejo.
- Asistente de investigacion clinica interna: responder consultas sobre guias y protocolos con soporte de citas en documentos cargados por RAG, manteniendo trazas de razonamiento para revision humana.
- Apoyo a codificacion clinica: asistir en la revision de informes para extraer codigos y entidades con tool calling hacia sistemas de historia clinica, siempre con validacion por personal cualificado.
- Agente de investigacion profunda: encadenar busquedas, consultas a bases biomedicas y resumenes multi-paso en un flujo multiagente; el modo de razonamiento activado por defecto favorece planes intermedios verificables.
- Despliegue local en entornos con requisitos de privacidad: al estar en GGUF con llama.cpp, los datos sanitarios no salen del servidor; la licencia MIT simplifica la integracion interna.
- Prototipado en Apple Silicon: usar las variantes MLX 3/4/6/8 bit del mismo autor para pruebas de concepto y evaluacion de calidad frente a la version Q8_0.
- Evaluacion comparativa de precision de cuantizaciones: Xylolabs publica KL media y acuerdo Top-1 frente a BF16 en H200, util para decidir el tamano de fichero a desplegar.

## Benchmarks y rendimiento

La model card del GGUF solo publica una tabla de fidelidad de la cuantizacion frente a BF16, medida en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 132,36 GB | 0,0000 | 100,00% | 7/7 |

El modelo base indica que se evalua en benchmarks sanitarios, de razonamiento, investigacion profunda y agentes, pero los resultados numericos no estan disponibles en la informacion proporcionada.

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: el fichero ocupa 132,36 GB y el MTP anade 4,13 GB; con routers en F32 el total en memoria ronda los 137 GB, por lo que se requiere una GPU con 192 GB (H200) o repartir entre varias.
- GPU recomendadas: NVIDIA H200 (usada por el autor para medir precision), H100 80 GB x2 en tensor parallel o configuraciones A100 80 GB x2 para precisiones menores; el Q8_0 no cabe en una H100 de 80 GB.
- Consumer GPU: el Q8_0 no cabe en RTX 4090 (24 GB). La informacion disponible no confirma tamanos de otros ficheros GGUF, pero dado el total de parametros, una cuantizacion 4 bit rondaria los 65-70 GB, todavia fuera de una unica GPU de consumo.
- Despliegue: llama.cpp y llama-server (ejemplo oficial con `--jinja --reasoning-format deepseek -ngl 99 -fa on -c 32768`); variantes NVFP4 para vLLM/TensorRT cuando aplica; variantes MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.0-flash-Sante-GGUF (este) | 124,4 B totales / 5,1 B activos | 256K | MIT | Hugging Face (GGUF, NVFP4, MLX) | Especializado en salud, modo razonamiento activado |
| inclusionAI/Ling-3.0-flash-Sante | 124,4 B / 5,1 B | 256K | MIT | Hugging Face, ModelScope, Vercel AI Gateway | Original BF16 del que deriva esta cuantizacion |
| inclusionAI/Ling-3.0-flash | no disponible | no disponible | MIT | Hugging Face | Modelo generalista base de la familia |

No se dispone de datos de otros modelos comparables en la misma categoria con los que contrastar rendimiento.

## Limitaciones y advertencias

- El modelo es de investigacion, no un dispositivo medico; sus salidas pueden ser incompletas o incorrectas y no sustituyen consejo, diagnostico o tratamiento profesional.
- Cualquier uso de alto riesgo exige revision humana cualificada, verificacion independiente y cumplimiento de normativa sanitaria, de privacidad y de seguridad.
- Riesgo de alucinacion inherente a modelos generativos, agravado en dominio clinico si no hay verificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura multilingue.
- El modo de razonamiento etiquetas think esta activo por defecto; puede aumentar la latencia y el consumo de tokens si no se desactiva.
- La cuantizacion Q8_0 ocupa 132 GB; desplegarla exige hardware de gran memoria y no es viable en GPU de consumo.
- Restricciones de licencia: MIT, sin limitaciones adicionales indicadas; la atribucion corresponde al aviso de copyright de Xylolabs (2026) y al modelo upstream de inclusionAI.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Version concreta del base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante/tree/f74bd27bd26ffc71a50dd847805f8f7666ff0b43
- Ling-3.0-flash (familia): https://huggingface.co/inclusionAI/Ling-3.0-flash
- Variante NVFP4: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-NVFP4
- Variantes MLX: https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-3bit · https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-4bit · https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-6bit · https://huggingface.co/Xylolabs/Ling-3.0-flash-Sante-MLX-8bit
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.0-flash-Sante
- Vercel AI Gateway: https://vercel.com/ai-gateway/models/ling-3.0-flash-sante
- Repositorio de herramientas Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (relativo al repo): BENCHMARKS.md
- CSV de precision por tamano (relativo al repo): accuracy-by-size.csv
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
