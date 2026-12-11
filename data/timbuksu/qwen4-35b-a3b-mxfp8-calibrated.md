# timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated

## Resumen

Qwen4-35B-A3B-MXFP8-Calibrated es una cuantizacion de precision mixta MXFP8 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario timbuksu en Hugging Face. Se trata de un derivado, no de un modelo original: aplica GPTQ con informacion de Hessiana y una busqueda optima de escalas E8M0 por bloque de 32 elementos sobre los expertos enrutados y las proyecciones densas del transformer MoE original. El objetivo es reducir el peso en memoria y el coste de inferencia manteniendo una divergencia KL baja frente al modelo maestro en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con atencion dispersa QSA, recurrencia GDN y una tabla de embeddings por capa (PLE) en formato FP8_E4M3_GLOBAL de 19,07 GiB. El repositorio contiene 56.823.261.863 parametros totales en safetensors (63,3 GB), con 256 expertos por capa en las capas 0 a 39 y capacidades multimodales de imagen-texto segun el pipeline declarado. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion calibrada (Hessian-GPTQ con escalas E8M0 optimas) aplicada a un MoE grande con atencion dispersa, un escenario donde la cuantizacion naive suele degradar mucho la calidad. El autor publica dos ramas (main y bf16-dense) con distinto compromiso entre tamano y fidelidad, y ofrece metricas de divergencia KL frente al maestro en un panel de seis dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa QSA, recurrencia GDN y tabla PLE; pipeline image-text-to-text |
| Parametros totales | 56.823.261.863 |
| Parametros activos | no disponible (MoE con 256 expertos por capa en L0-L39; numero de expertos activos no indicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (E4M3 + E8M0, grupo 32) calibrado; FP8_E4M3_GLOBAL para la tabla PLE; BF16 en capas L0-L3, indexers, embeddings, lm_head, vision y MTP |
| Idiomas soportados | no disponible (la calibracion incluye ingles, codigo multilingue y chino/CJK) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato ModelOpt MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa en las capas 0 a 39, atencion dispersa QSA (con escalas KV en FP8 calibradas) y recurrencia GDN que se calibra especificamente con documentos largos. Incluye una tabla de embeddings por capa (PLE) en FP8_E4M3_GLOBAL de 19,07 GiB, ademas de componentes multimodales (vision) y MTP. Esta ficha describe la cuantizacion, no el entrenamiento original del modelo base, cuyos datos de preentrenamiento y alineacion (RLHF/DPO) no se detallan en la informacion disponible.

La cuantizacion se realizo con calibracion secuencial capa a capa (L0-L39), propagando las salidas cuantizadas de los expertos para que las capas posteriores se adapten al error acumulado. Se uso GPTQ con Cholesky por bloques de 32 en FP64 con amortiguamiento diagonal del 1%, combinado con una busqueda optima del exponente E8M0 por fila y por bloque de 32 elementos sobre {e_ceil, e_ceil-1, e_ceil-2}, minimizando la perdida cuadratica exacta intra-bloque de la Hessiana. Las Hessianas se ponderaron por el cuadrado del peso de enrutamiento (r^2 * x x^T) sobre activaciones MXFP8 cuantizadas en linea para los 10.240 expertos enrutados, con contraccion Empirical-Bayes de H1 hacia la Hessiana agrupada por capa (tau = 32) y contraccion fuera de diagonal en H2 para expertos con pocos impactos (10.237 de 10.240 observados directamente; 3 regularizados por el prior agrupado). El corpus de calibracion fue de 1.048.576 tokens en 384 secuencias y cuatro cubos de longitud (32 x 8.192, 96 x 4.096, 128 x 2.048, 128 x 1.024), con composicion de chat general en ingles (30,2%), codigo multilingue (29,6%), razonamiento STEM/CoT (21,3%), prosa tecnica de contexto largo (10,1%), function calling multiturno (6,7%) y razonamiento chino/CJK (2,1%), excluyendo WikiText-2. La reduccion media de perdida Hessiana frente a RTN MXFP8 fue del -62,58% en gate_proj, -61,95% en up_proj y -35,28% en down_proj.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo de razonamiento (xhigh, high, low) y modo no-thinking, segun la plantilla de chat nativa del modelo base.
- Razonamiento multi-paso con etiquetas think, presentes en el corpus de calibracion (2.063 pares).
- Function calling y tool calling con etiquetas tool_call, presentes en el corpus de calibracion (459 pares).
- Generacion de codigo multilingue, calibrada con CodeFeedback y Magicoder.
- Razonamiento matematico y STEM/CoT, calibrado con OpenThoughts.
- Capacidades multimodales imagen-texto segun el pipeline declarado (image-text-to-text) y los componentes de vision conservados en BF16.
- Procesamiento de contexto largo, con calibracion especifica de la recurrencia GDN y la atencion QSA en documentos largos.
- Capacidades multilingues parciales (ingles, codigo multilingue y chino/CJK en calibracion); el conjunto completo de idiomas soportados no esta disponible.

## Casos de uso

- Despliegue de inferencia en produccion con menor huella de memoria: la cuantizacion MXFP8 reduce el peso de los expertos y las proyecciones densas frente a BF16, lo que permite servir el modelo en GPUs con menos VRAM manteniendo una divergencia KL baja (0,14348 de media en seis dominios en la rama main).
- Atencion al cliente automatizada: el modelo conserva la plantilla de chat nativa y el modo no-thinking, adecuado para conversaciones multiturno; la calibracion incluye chat general en ingles.
- Generacion de codigo en pipelines de CI/CD: la calibracion con codigo multilingue y el soporte de tool calling permiten integrarlo en flujos de asistencia a desarrollo y revision automatizada.
- Agentes con function calling: los pares tool_call del corpus de calibracion y la conservacion de los componentes de indexacion en BF16 facilitan el uso en agentes que invocan herramientas externas.
- Analisis de documentos tecnicos largos: la calibracion especifica de GDN y QSA en contexto largo (cubos de 8K y 4K) lo hace adecuado para resumen y extraccion sobre prosa tecnica y articulos cientificos.
- Razonamiento STEM y matematicas con modo thinking: los modos de esfuerzo de razonamiento y la calibracion con OpenThoughts permiten usarlo en tareas de resolucion de problemas paso a paso.
- Evaluacion y comparacion de tecnicas de cuantizacion: las dos ramas (main y bf16-dense) y las metricas de KLD frente al maestro lo convierten en un caso de referencia para estudiar el impacto de MXFP8 calibrado en MoE.

## Benchmarks y rendimiento

El autor publica una evaluacion de calidad frente al maestro exacto en BF16 sobre un panel retenido y disjunto de 65.536 tokens en seis dominios (wikitext2, general, code, reasoning, tools y long_arxiv), con divergencia KL de vocabulario completo (248.320), acuerdo Top-1% y perplejidad, medida en una NVIDIA RTX PRO 6000 Blackwell (SM120) con aritmetica W8A8 MXFP8 exacta.

| Metrica (↓ KLD, ↑ Top-1%) | RTN MXFP8 | main (calibrado) | bf16-dense (calibrado + densas BF16) |
|---|---|---|---|
| KLD media 6 dominios | 0,15482 | 0,14348 (-7,3%) | 0,12957 (-16,3%) |
| KLD mediana 6 dominios | 0,00999 | 0,00834 (-16,5%) | 0,00638 (-36,1%) |
| KLD P95 6 dominios | 0,6112 | 0,5616 (-8,1%) | 0,4931 (-19,3%) |
| Top-1% 6 dominios | 90,52% | 91,05% (+0,53 pp) | 91,74% (+1,22 pp) |
| WikiText-2 KLD media | 0,04546 | 0,04302 (-5,4%) | 0,03531 (-22,3%) |
| WikiText-2 KLD mediana / Top-1% | 0,01447 / 91,85% | 0,01264 / 92,24% | 0,00987 / 92,92% |
| WikiText-2 PPL (BF16: 6,0288) | 6,0385 (+0,0096) | 6,0244 (variacion no disponible en el texto) | no disponible en el texto |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 63,3 GB en safetensors; la rama main en MXFP8 requiere aproximadamente esa cifra de memoria para cargar los pesos completos, mas overhead de activaciones y KV cache.
- La tabla PLE en FP8_E4M3_GLOBAL ocupa 19,07 GiB y se comparte entre ambas ramas.
- GPU recomendadas: el autor evalua en NVIDIA RTX PRO 6000 Blackwell (SM120); para servir el modelo completo se requieren GPUs de alta capacidad (A100 80 GB, H100 80 GB o equivalentes con suficiente memoria agregada).
- Cabe en GPU de consumo solo con cuantizaciones adicionales o descarga por capas; no se dispone de datos de VRAM para configuraciones consumer en la informacion proporcionada.
- Opciones de despliegue: el formato es ModelOpt MIXED_PRECISION en safetensors, orientado a frameworks que soporten MXFP8/W8A8; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8-Calibrated (este) | 56.823.261.863 | no disponible | MXFP8 calibrado + PLE FP8 | apache-2.0 | Dos ramas; KLD media 0,14348 (main) |
| eidonix/Qwen4-35B-A3B-MXFP8 | mismo base | no disponible | MXFP8 RTN | no disponible | Referencia de comparacion del autor; KLD media 0,15482 |
| Qwen/Qwen4-35B-A3B (maestro) | mismo base | no disponible | BF16 | no disponible | Modelo original en BF16; PPL WikiText-2 6,0288 |

No se dispone de datos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado cuantizado, no un modelo entrenado: hereda los sesgos y limitaciones del modelo base Qwen/Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- La cuantizacion introduce divergencia frente al maestro (KLD media de 0,14348 en la rama main y 0,12957 en bf16-dense en seis dominios); en dominios con colas de error (P95 de 0,5616 y 0,4931) la degradacion puede ser mayor.
- La calibracion se realizo con un corpus concreto (1,05M tokens, mayoritariamente ingles, codigo y STEM); el rendimiento en otros idiomas o dominios puede diferir.
- El conjunto de idiomas soportados no esta declarado en la model card.
- La licencia Apache 2.0 se aplica al artefacto publicado; conviene verificar las condiciones del modelo base antes de uso comercial.
- El formato ModelOpt MIXED_PRECISION puede requerir toolchains especificos; no se documentan integraciones con frameworks de inferencia habituales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- El repositorio tiene 55 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama FLARE gb202-fast: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE/tree/gb202-fast
- Rama WARMIND DUO gb202-fast: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE/tree/gb202-fast
- Rama FLARE gb202: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE/tree/gb202
- Rama WARMIND DUO gb202: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE/tree/gb202
- Referencia RTN: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
