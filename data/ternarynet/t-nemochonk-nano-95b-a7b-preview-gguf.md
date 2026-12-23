# TernaryNet/T-NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

T-NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantizacion ternaria del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, publicada por TernaryNet en formato GGUF para su uso con llama.cpp. El modelo base es un Mixture-of-Experts (MoE) de Mistral con 95.262.226.655 parametros totales y aproximadamente 7.000 millones de parametros activos por token (la nomenclatura A7B del identificador asi lo indica). La cuantizacion comprime los pesos de los expertos enrutados a formatos empaquetados ternarios y de nueve niveles, logrando un unico archivo de 24,65 GB (2,07 bits por peso), un 7,9 % mas pequeno que la cuantizacion UD-IQ2_XXS de Unsloth (26,76 GB) con una precision media practicamente equivalente en seis benchmarks (87,8 % frente a 88,3 %).

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un MoE de ~95B parametros en una sola GPU de gama profesional (RTX PRO 6000 Blackwell) con 147 tokens/s de decodificacion, manteniendo cerca del 95 % de la precision del modelo original (92,2 % de media). Requiere un fork especifico de llama.cpp mantenido por TernaryNet, ya que los formatos empaquetados ternarios no son compatibles con el llama.cpp upstream. La licencia es la mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, modelo base Mistral |
| Parametros totales | 95.262.226.655 (95,3B) |
| Parametros activos | ~7B (segun nomenclatura A7B; no confirmado en la model card) |
| Longitud de contexto | No disponible en la ficha; los benchmarks se corrieron hasta 131.072 tokens de salida |
| Tipos de cuantizacion | Ternaria y de nueve niveles para expertos enrutados, formatos empaquetados exactos (2,07 bits/peso) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (un unico archivo de 24,65 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral con 95,3B parametros totales y ~7B activos, disenado para razonamiento y generacion de codigo. La cuantizacion de TernaryNet almacena los expertos enrutados como pesos ternarios y de nueve niveles en formatos empaquetados exactos, lo que reduce el tamano a 2,07 bits por peso. Esta cuantizacion no es compatible con llama.cpp upstream: requiere el fork de TernaryNet (release `t-nemochonk-v1.0-ce0c72e`).

El modelo original de Mistral (63,3 GB) incluye un codificador de vision y una capa draft (para decodificacion especulativa) que no estan presentes en esta cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento avanzado: el modelo soporta modo de pensamiento (thinking mode) activado por defecto con esfuerzo de razonamiento alto en la plantilla de chat.
- Razonamiento matematico: evaluado en AIME 2025 y HMMT February 2026 con resultados superiores al 88 %.
- Generacion y comprension de codigo: evaluado en LiveCodeBench v6 con 82,7 %.
- Conocimiento general: evaluado en MMLU-Pro (subconjunto de 1.203 preguntas) con 83,8 %.
- Seguimiento de instrucciones: evaluado en IFEval con 92,8 % (prompt-level strict).
- Razonamiento cientifico: evaluado en GPQA Diamond con 85,0 %.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no incluida en esta cuantizacion (el modelo original de Mistral si la incluye, pero este archivo no).
- Decodificacion especulativa: no incluida en esta cuantizacion (el modelo original tiene una capa draft que no esta presente).

## Casos de uso

- Razonamiento matematico de alta precision en entornos con recursos limitados: el modelo obtiene un 94,0 % en AIME 2025 y un 88,6 % en HMMT, por lo que es adecuado para resolver problemas de competicion o asistencia matematica avanzada en una sola GPU RTX PRO 6000.
- Generacion de codigo en produccion: con un 82,7 % en LiveCodeBench v6 y soporte de contexto hasta 131.072 tokens, puede integrarse en pipelines de revision de codigo o generacion asistida en entornos con presupuesto de VRAM ajustado.
- Evaluacion de conocimiento cientifico: con un 85,0 % en GPQA Diamond, es util para tareas de preguntas y respuestas de nivel experto en fisica, quimica y biologia.
- Seguimiento estricto de instrucciones: con un 92,8 % en IFEval, es adecuado para aplicaciones donde se requiere que el modelo cumpla formatos y restricciones de salida de forma fiable.
- Despliegue en infraestructura de una sola GPU: al ocupar 24,65 GB, puede ejecutarse en una RTX PRO 6000 Blackwell con 147 tokens/s de decodificacion, lo que permite servir aplicaciones conversacionales con latencia aceptable.
- Prototipado y experimentacion con modelos MoE cuantizados: sirve como referencia para investigar el impacto de la cuantizacion ternaria en modelos de gran escala, dado que el autor publica comparativas detalladas frente a UD-IQ2_XXS y el modelo original.
- Analisis de documentos largos: aunque la longitud de contexto no esta confirmada en la ficha, los benchmarks se ejecutaron con hasta 131.072 tokens de salida, lo que sugiere capacidad para tareas de razonamiento prolongado.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentaje de acierto, limite de salida de 65.536 tokens, pensamiento activado con esfuerzo alto):

| Benchmark | Muestras | T-NemoChonk-Nano | UD-IQ2_XXS | Original |
|---|---|---|---|---|
| AIME 2025 | 16 | 94,0 | 95,0 | 100,0 |
| HMMT February 2026 | 16 | 88,6 | 90,3 | 93,9 |
| GPQA Diamond | 4 | 85,0 | 83,6 | 90,4 |
| LiveCodeBench v6 | 4 | 82,7 | 85,1 | 88,6 |
| IFEval (prompt-level strict) | 1 | 92,8 | 92,8 | 93,0 |
| MMLU-Pro (subconjunto 1.203) | 1 | 83,8 | 83,1 | 87,1 |
| **Media de 6** | | **87,8** | **88,3** | **92,2** |

Diferencias pareadas frente a UD-IQ2_XXS: -0,5 (0,6) de media; ninguna diferencia supera dos errores estandar. Frente al original: -5,5 (1,5) de media.

Porcentaje de respuestas cortadas a 65.536 tokens (contadas como incorrectas):

| | AIME 2025 | HMMT | GPQA | LiveCodeBench | IFEval | MMLU-Pro |
|---|---|---|---|---|---|---|
| T-NemoChonk-Nano | 1,7 | 7,8 | 3,2 | 6,1 | 0,0 | 0,7 |
| UD-IQ2_XXS | 1,3 | 5,1 | 0,8 | 4,7 | 0,2 | 0,0 |

A 131.072 tokens los resultados estan pendientes para este archivo; con los datos parciales la media es 88,1 frente a 89,4 de UD-IQ2_XXS (-1,3 (0,7)), subestimada porque el 2,8 % de las respuestas de este archivo siguen cortadas.

Rendimiento de decodificacion (llama-batched-bench, 1 peticion, 2 x RTX PRO 6000): 147 tokens/s para T-NemoChonk-Nano frente a 175 tokens/s de UD-IQ2_XXS. El original no tiene dato publicado en esa configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: ~24,65 GB de pesos mas overhead de contexto y KV cache; con contexto largo (131.072 tokens) el consumo adicional de KV cache puede ser significativo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (1 GPU por servidor en los benchmarks). El modelo original se ejecuto en 1 x NVIDIA H100.
- Cabe en GPU consumer: no confirmado; 24,65 GB de pesos no caben en GPUs consumer de 24 GB (RTX 4090) sin offloading a RAM, y no hay datos de rendimiento en ese escenario.
- Opciones de despliegue: llama-server del fork TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e`), que tambien lee archivos de llama.cpp upstream. No compatible con vLLM ni con llama.cpp upstream para estos formatos empaquetados.
- Latencia y throughput: 147 tokens/s de decodificacion con 1 peticion en 2 x RTX PRO 6000 (llama-batched-bench, prompt de 512 tokens y 256 generados; datos de 1, 4, 16 y 32 peticiones truncados en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (6 benchmarks) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| T-NemoChonk-Nano-95B (esta ficha) | 95,3B totales, ~7B activos | No disponible (hasta 131.072 tokens de salida en benchmarks) | 87,8 % | 24,65 GB (2,07 bits/peso) | mistral-5-ecosystem-open-weight-license | GGUF, fork TernaryNet llama.cpp |
| UD-IQ2_XXS (Unsloth) | 95,3B totales, ~7B activos | No disponible | 88,3 % | 26,76 GB | no disponible | GGUF, llama.cpp |
| NemoChonk-Nano-95B-A7B-Preview (original Mistral) | 95,3B totales, ~7B activos | No disponible | 92,2 % | 63,3 GB (expertos a 4 bits, incluye vision y draft) | mistral-5-ecosystem-open-weight-license | vLLM (build de Mistral) |

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp (TernaryNet) para leer los formatos empaquetados ternarios; no funciona con llama.cpp upstream ni con vLLM.
- No incluye el codificador de vision ni la capa draft del modelo original, por lo que no soporta entrada de imagenes ni decodificacion especulativa.
- Perdida de precision frente al original: -5,5 puntos de media en los seis benchmarks, con brechas superiores a dos errores estandar en GPQA, LiveCodeBench y MMLU-Pro.
- Mayor proporcion de respuestas cortadas a 65.536 tokens que UD-IQ2_XXS (especialmente en HMMT, 7,8 % frente a 5,1 %), lo que penaliza tareas de razonamiento largo.
- Los resultados a 131.072 tokens estan pendientes para este archivo; las cifras actuales subestiman su rendimiento.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (23 de diciembre de 2026) sin validacion comunitaria amplia.
- La longitud de contexto no esta confirmada en la ficha; los 131.072 tokens mencionados corresponden al limite de salida de los benchmarks, no necesariamente a la ventana de contexto del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de llama.cpp de TernaryNet: no disponible como URL en la informacion proporcionada (release `t-nemochonk-v1.0-ce0c72e`)
- Cuantizacion UD-IQ2_XXS de Unsloth: no disponible como URL en la informacion proporcionada
- Licencia (LICENSE.md): referenciada en el repositorio de Hugging Face del modelo
