# the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-GGUF

## Resumen

BUSTA-BB-Nemotron-3-Nano-GGUF es la conversión a formato GGUF del modelo BUSTA-BB-Nemotron-3-Nano, un ajuste fino de NVIDIA Nemotron 3 Nano 30B-A3B (BF16) desarrollado por The MITRE Corporation para el análisis de binarios y la ingeniería inversa. El modelo resuelve una tarea muy concreta: predecir los valores de los registros de entrada de un bloque básico x86-64 a partir de su desensamblado y de un estado de registro de salida deseado, etiquetando además cada registro como conocible o no conocible. Es relevante para investigadores en seguridad que necesitan razonar sobre la semántica de fragmentos de código máquina sin ejecutarlos.

El modelo parte de una arquitectura híbrida de tipo MoE (Nemotron 3 Nano 30B-A3B, con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones activos por token) y se post-entrena con GRPO combinado con LoRA. El resultado es un modelo especializado en razonamiento de programas a nivel de bloque básico, distribuido en cuatro cuantizaciones GGUF para su uso con llama.cpp y herramientas derivadas.

Esta ficha cubre la variante GGUF, que conserva los pesos sin cambios más allá del formato numérico. La licencia es la NVIDIA Nemotron Open Model License, no Apache-2.0, lo que condiciona la redistribución de derivados. El modelo está pensado exclusivamente para inglés y para la tarea de análisis de bloques básicos x86-64.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE) y capas Mamba (según proyecciones Mamba input/output mencionadas en la model card) |
| Parámetros totales | 31.577.940.288 |
| Parámetros activos | Aproximadamente 3.000 millones (denominación 30B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (24,52 GB), Q5_K_M (26,04 GB), Q8_0 (33,59 GB), BF16 (63,18 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | NVIDIA Nemotron Open Model License (nvidia-open-model-license) |
| Formato de pesos | GGUF (conversión desde safetensors BF16) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3 Nano 30B-A3B en BF16, una arquitectura híbrida que combina atención con capas Mamba y una mezcla de expertos con unos 31.580 millones de parámetros totales y alrededor de 3.000 millones activos por token. Sobre esa base, MITRE aplicó un post-entrenamiento con Group Relative Policy Optimization (GRPO) utilizando adaptadores de bajo rango (LoRA). El objetivo de entrenamiento puntúa tanto las predicciones de valores de registro de entrada como las etiquetas de conocible/no conocible.

Los datos de entrenamiento proceden de ejecuciones emuladas de bloques básicos extraídos de binarios PE de Windows del corpus Assemblage. Los conjuntos de entrenamiento, validación y prueba del artículo están disjuntos por función de origen. El conjunto preparado para distribución contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validación y 482 de prueba) procedentes de 31 binarios fuente con licencias permisivas. La conversión a GGUF se realizó con llama.cpp en el commit `0a59041` mediante `convert_hf_to_gguf.py` y `llama-quantize`. La verificación de la conversión confirma que embeddings, proyección de salida, proyecciones de atención (salida y valor), proyecciones Mamba (entrada y salida) y proyecciones de expertos compartidos son idénticas bit a bit; las proyecciones query y key solo difieren por el reordenamiento estándar de dimensión de cabeza de llama.cpp, que preserva los productos escalares query-key. Los pesos de normalización y router se promueven a F32 sin pérdida desde bfloat16, y la tokenización coincide exactamente con la del tokenizer original.

## Capacidades

- Predicción de valores de registro de entrada para un bloque básico x86-64 a partir de su desensamblado y de un estado de registro de salida deseado.
- Etiquetado de cada registro devuelto como conocible o no conocible, reconociendo que varios valores de entrada pueden ser consistentes con el mismo estado de salida.
- Salida estructurada de predicciones de registros.
- Modo de razonamiento activado por defecto mediante etiquetas think; puede desactivarse con `enable_thinking=False` en `transformers` o con la opción equivalente de llama.cpp.
- Conversación multi-turno (pipeline text-generation, tag conversational).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Análisis de binarios en ingeniería inversa: dado el desensamblado de un bloque básico y un estado de salida objetivo, el modelo estima qué valores de entrada lo producen, lo que ayuda a reconstruir la semántica de fragmentos de código máquina sin ejecutarlos.
- Triaje de malware: para bloques básicos de muestras PE de Windows, el modelo puede señalar qué registros son conocibles y cuáles no, orientando al analista sobre qué partes del flujo de datos requieren inspección manual.
- Análisis de flujo de datos a nivel de bloque: integrado en pipelines de desensamblado, permite anotar bloques con predicciones de registros de entrada y etiquetas de conocibilidad para construir grafos de dependencia.
- Verificación de parches y diferencias de binarios: comparar las predicciones de registros entre dos versiones de un mismo bloque ayuda a detectar cambios semánticos introducidos por una modificación.
- Docencia y formación en seguridad: el modelo sirve como herramienta de apoyo para explicar cómo se propaga el estado de registros en fragmentos x86-64, con la salvedad de que sus predicciones deben validarse.
- Investigación en razonamiento de programas: el modelo y su dataset (BUSTA-BB-Execution) permiten reproducir y extender experimentos de predicción de estado de registros con GRPO y LoRA.
- Despliegue local en estaciones de análisis: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp, Ollama o LM Studio en equipos con suficiente memoria, sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card cita la Tabla 1 del artículo con resultados sobre 635 ejemplos reservados del split de prueba. La tasa de respuesta válida mide la frecuencia con la que la salida se parsea correctamente; la cobertura es el porcentaje de registros esperados que el modelo predice; las tres últimas columnas miden la precisión en valores de registro conocibles, en etiquetas conocible/no conocible y en valores de registro no conocibles. La información proporcionada solo incluye el encabezado de la tabla, sin las cifras numéricas.

| Modelo | Válido | Cobertura | Valor conocible | Etiquetas | Valor no conocible |
|---|---|---|---|---|---|
| BUSTA-BB-Nemotron-3-Nano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible las cifras numéricas de esta tabla ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Las cifras de evaluación se midieron sobre el modelo en precisión completa, no sobre los archivos GGUF, y la cuantización es con pérdida.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: Q4_K_M requiere unos 24,52 GB de pesos; Q5_K_M unos 26,04 GB; Q8_0 unos 33,59 GB; BF16 unos 63,18 GB. Hay que añadir memoria para el contexto y el estado de inferencia.
- GPU recomendadas: para BF16, GPU de 80 GB (A100, H100) o varias GPU; para Q8_0, GPU de 40-48 GB (A6000, L40S, A100 40 GB); para Q4_K_M y Q5_K_M, GPU de 24-32 GB (RTX 4090, RTX 5090, A10G 24 GB con margen ajustado).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M, aunque con margen muy limitado para contexto; Q5_K_M y superiores requieren más memoria o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-completion`), Ollama, LM Studio, llama-cpp-python y herramientas compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponible. Al ser un MoE con unos 3.000 millones de parámetros activos, el coste por token es inferior al de un modelo denso de 31.580 millones, pero no se han publicado cifras.
- Advertencia de uso: `llama-cli` y `llama-completion` activan el modo conversación automáticamente cuando el modelo lleva plantilla de chat, reaplicando la plantilla a un prompt ya formateado; debe pasarse `-no-cnv` si se entrega un prompt completamente formateado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Nemotron-3-Nano (esta ficha) | 31,58 B totales / ~3 B activos | no disponible | Predicción de registros de entrada en bloques básicos x86-64 | NVIDIA Nemotron Open Model License | GGUF en Hugging Face |
| BUSTA-BB-Qwen3-1.7B | 1,7 B | no disponible | Misma tarea | Apache-2.0 (según el artículo) | Pesos en Hugging Face |
| NVIDIA Nemotron 3 Nano 30B-A3B (base) | 30 B totales / ~3 B activos | no disponible | Modelo generalista de texto | NVIDIA Nemotron Open Model License | BF16 en Hugging Face |

La comparativa con modelos de propósito general no es significativa porque BUSTA-BB está especializado en una única tarea de análisis de binarios. El competidor directo dentro de la familia es BUSTA-BB-Qwen3-1.7B, mucho más pequeño y con licencia Apache-2.0, aunque no se dispone de sus cifras de evaluación en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para predecir registros de entrada de bloques básicos x86-64; no es un asistente generalista y su uso fuera de esa tarea no está validado.
- Solo inglés: la model card declara únicamente el idioma inglés.
- Riesgo de alucinación: las predicciones de registros y las etiquetas de conocibilidad pueden ser incorrectas; deben validarse con ejecución emulada o herramientas de análisis antes de usarse en producción.
- Los datos de entrenamiento provienen de binarios PE de Windows del corpus Assemblage; el rendimiento en otros formatos (ELF, Mach-O) u otras arquitecturas no está documentado.
- La cuantización es con pérdida y las evaluaciones publicadas se midieron sobre el modelo en precisión completa, no sobre los GGUF; el rendimiento de las cuantizaciones puede diferir.
- Restricciones de licencia: la licencia es la NVIDIA Nemotron Open Model License, no Apache-2.0; incluye condiciones para redistribuir derivados. El artículo menciona Apache-2.0 para los ajustes finos y Qwen lo declara para su base, pero la licencia de NVIDIA prevalece sobre los derivados de Nemotron. Debe consultarse el texto de la licencia antes de un uso comercial.
- El modelo se distribuye con aviso de aprobación para publicación pública (Public Release Case Number 26-2613) de The MITRE Corporation.
- El modo de razonamiento está activado por defecto y produce respuestas en prosa dentro de etiquetas think; si se requiere salida estructurada directa, debe desactivarse explícitamente.
- No se dispone de datos sobre longitud de contexto, latencia ni throughput, lo que dificulta planificar despliegues de producción.
- El repositorio ocupa 147,3 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-GGUF
- Modelo base del ajuste fino: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Dataset BUSTA-BB-Execution: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Modelo BUSTA-BB-Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Artículo (arXiv 2610.36288): https://arxiv.org/abs/2610.36288
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Archivo Q4_K_M: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-GGUF/blob/main/BUSTA-BB-Nemotron-3-Nano-Q4_K_M.gguf
- Archivo Q5_K_M: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-GGUF/blob/main/BUSTA-BB-Nemotron-3-Nano-Q5_K_M.gguf
- Archivo Q8_0: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-GGUF/blob/main/BUSTA-BB-Nemotron-3-Nano-Q8_0.gguf
- Archivo BF16: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-GGUF/blob/main/BUSTA-BB-Nemotron-3-Nano-BF16.gguf
