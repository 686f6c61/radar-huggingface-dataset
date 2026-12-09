# the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-GGUF

## Resumen

BUSTA-BB-Nemotron-3-Nano es un modelo de lenguaje especializado en ingeniería inversa de binarios, desarrollado por The MITRE Corporation. Concretamente, ha sido ajustado para predecir los valores de los registros de entrada de un bloque básico x86-64: dado el desensamblado del bloque y un estado de registro de salida deseado, el modelo devuelve predicciones estructuradas de los valores de registro de entrada y etiqueta cada registro como conocible o no conocible (cuando varios valores de entrada son compatibles con el mismo estado de salida).

Se trata de un ajuste fino del modelo NVIDIA Nemotron 3 Nano 30B-A3B (arquitectura MoE de 31.577.940.288 parámetros totales) mediante GRPO con LoRA. Esta ficha documenta la conversión a GGUF del modelo ajustado, publicada para su uso con llama.cpp y herramientas derivadas (Ollama, LM Studio, llama-cpp-python). El repositorio incluye cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q8_0 y BF16) y está orientado a tareas de análisis de binarios, razonamiento sobre programas y desensamblado.

La relevancia de este modelo radica en su enfoque de dominio muy específico: automatizar el razonamiento sobre semántica de bloques básicos, una tarea habitual en análisis de malware, auditoría de seguridad y reconstrucción de código. El modelo solo soporta inglés y su licencia es la NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según modelo base NVIDIA Nemotron 3 Nano 30B-A3B) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 30B-A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3 Nano 30B-A3B en BF16, una arquitectura MoE (mezcla de expertos) con aproximadamente 31.600 millones de parámetros totales y unos 3.000 millones activos por token. El ajuste fino se realizó mediante Group Relative Policy Optimization (GRPO) con adaptación de bajo rango (LoRA), según indica la model card. La model card menciona además proyecciones Mamba y proyecciones de expertos compartidos en la verificación de la conversión GGUF, lo que sugiere una arquitectura híbrida con componentes de estado (SSM) junto a atención transformer, aunque el detalle completo de la arquitectura no se especifica en la información disponible.

El entrenamiento utilizó ejecuciones emuladas de bloques básicos extraídos de binarios Portable Executable (PE) de Windows del corpus Assemblage. El objetivo de entrenamiento puntuaba las predicciones de registros de entrada y las etiquetas conocible/no conocible. Los conjuntos de entrenamiento, validación y test están disjuntos por función de origen. El dataset distribuido contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validación y 482 de test) procedentes de 31 binarios fuente con licencias permisivas.

La conversión a GGUF se realizó con llama.cpp (commit `0a59041`) mediante `convert_hf_to_gguf.py` y `llama-quantize`. La verificación comparó tensores contra los pesos originales: embeddings, proyección de salida, proyecciones de atención de salida y valor, proyecciones Mamba de entrada y salida, y proyecciones de expertos compartidos son idénticas bit a bit. Las proyecciones query y key solo difieren por el reordenamiento estándar de dimensión de cabeza de llama.cpp, que no altera los productos escalares query-key. Los pesos de normalización y router se promueven a F32 (sin pérdida desde bfloat16).

## Capacidades

- Predicción de valores de registro de entrada para bloques básicos x86-64 a partir de su desensamblado y un estado de registro de salida.
- Etiquetado de registros como conocibles o no conocibles (múltiples valores de entrada compatibles con el mismo estado de salida).
- Salida estructurada en formato de predicciones de registro.
- Razonamiento en modo thinking: las plantillas de chat activan por defecto un bloque de razonamiento (etiquetas think), que puede desactivarse con `enable_thinking=False` en transformers o la opción equivalente en llama.cpp.
- Capacidades heredadas del modelo base Nemotron 3 Nano (generación de texto conversacional en inglés).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión o audio para este ajuste específico.

## Casos de uso

- Ingeniería inversa de binarios: dado el desensamblado de un bloque básico y un estado de registro de salida observado, el modelo predice los valores de entrada plausibles, lo que ayuda a reconstruir flujos de datos y a entender transformaciones intermedias en binarios sin símbolos.
- Análisis de malware: permite inferir el estado de registros en puntos concretos de una muestra, facilitando la identificación de rutinas de descifrado o de comprobaciones de condiciones sin ejecutar el binario.
- Auditoría de seguridad y revisión de parches: el etiquetado conocible/no conocible ayuda a distinguir registros cuyo valor queda determinado por el bloque de los que dependen de contexto externo, útil para razonar sobre invariantes en código compilado.
- Docencia e investigación en análisis de programas: sirve como herramienta de apoyo para estudiar la semántica de bloques básicos x86-64 y validar hipótesis sobre el comportamiento de instrucciones.
- Despliegue local en estaciones de análisis: las cuantizaciones Q4_K_M (24,52 GB) y Q5_K_M (26,04 GB) permiten ejecutar el modelo con llama.cpp, Ollama o LM Studio en equipos con suficiente memoria, sin depender de servicios en la nube, algo relevante para muestras sensibles.
- Integración en pipelines de análisis automatizado: mediante llama-cpp-python o la CLI de llama.cpp, el modelo puede formar parte de flujos que procesan lotes de bloques básicos extraídos de binarios PE, generando predicciones estructuradas para su posterior validación.
- Reconstrucción de código y descompilación asistida: las predicciones de registros de entrada complementan herramientas de descompilación al aportar información sobre el estado previo a un bloque, ayudando a resolver variables y expresiones.

## Benchmarks y rendimiento

La model card cita la Tabla 1 del paper (arXiv:2610.36288) con resultados sobre 635 ejemplos reservados del split de test. La información disponible en la model card está truncada: solo se muestran las columnas de tasa de respuesta válida y cobertura, y el encabezado de las tres columnas de precisión (valor conocible, etiquetas y valor no conocible), pero no los valores numéricos de estas últimas. Los números reportados corresponden al modelo de precisión completa, no a las cuantizaciones GGUF.

| Modelo | Valid | Coverage | Knowable value | Labels | Unknowable value |
|---|---|---|---|---|---|
| BUSTA-BB-Nemotron-3-Nano | no disponible (truncado) | no disponible (truncado) | no disponible | no disponible | no disponible |

No se han publicado en la información disponible los valores numéricos completos de los benchmarks.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia según cuantización: Q4_K_M 24,52 GB; Q5_K_M 26,04 GB; Q8_0 33,59 GB; BF16 63,18 GB.
- GPU recomendadas: para BF16, GPU con 80 GB (A100, H100) o varias GPU; para Q8_0, GPU de 40-48 GB (A100 40GB, A6000, L40S) o reparto en varias; para Q4_K_M y Q5_K_M, GPU de 24-32 GB (RTX 3090, RTX 4090, A5000, L40).
- En GPU de consumo: Q4_K_M y Q5_K_M caben en una RTX 3090 o RTX 4090 de 24 GB, aunque Q5_K_M (26,04 GB) queda muy justa y puede requerir offload parcial a CPU; Q8_0 y BF16 no caben en GPU de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-completion), Ollama, LM Studio, llama-cpp-python y herramientas compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Nemotron-3-Nano | 31,58B totales (MoE ~3B activos) | no disponible | Predicción de registros en bloques básicos x86-64 | NVIDIA Nemotron Open Model License | GGUF en Hugging Face |
| BUSTA-BB-Qwen3-1.7B | 1,7B | no disponible | Misma tarea, ajuste con GRPO sobre Qwen3-1.7B | Apache-2.0 (según paper) | Modelo de la misma familia |
| NVIDIA Nemotron 3 Nano 30B-A3B | 31,58B totales (MoE) | no disponible | Modelo base generalista | NVIDIA Nemotron Open Model License | BF16 en Hugging Face |

El modelo comparable más directo es la variante BUSTA-BB-Qwen3-1.7B, mucho más pequeña y con licencia Apache-2.0, orientada a la misma tarea. No se dispone de datos de rendimiento comparativos completos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y está entrenado exclusivamente sobre bloques básicos x86-64 de binarios PE de Windows del corpus Assemblage; su generalización a otras arquitecturas, formatos o plataformas no está documentada.
- Riesgo de alucinación: el modelo genera predicciones estructuradas que pueden ser incorrectas; la etiqueta conocible/no conocible debe tratarse como una estimación, no como una garantía.
- La cuantización es con pérdida y los resultados de evaluación reportados corresponden al modelo de precisión completa, no a los archivos GGUF.
- La licencia NVIDIA Nemotron Open Model License impone condiciones para la redistribución de derivados; es necesario revisar los términos antes de uso comercial o redistribución.
- El modo de razonamiento está activado por defecto en las plantillas de chat; si se desea respuesta directa hay que desactivarlo explícitamente.
- En llama.cpp, `llama-cli` y `llama-completion` activan el modo conversación automáticamente cuando el modelo tiene plantilla de chat, lo que reaplica la plantilla a un prompt ya formateado; debe usarse `-no-cnv` en ese caso.
- No hay datos publicados en la información disponible sobre sesgos, latencia, throughput ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-GGUF
- Modelo base ajustado: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano
- Dataset BUSTA-BB-Execution: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Modelo base NVIDIA Nemotron 3 Nano 30B-A3B BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo base Qwen3-1.7B (variante BUSTA-BB-Qwen3-1.7B): https://huggingface.co/Qwen/Qwen3-1.7B
- Paper: https://arxiv.org/abs/2610.36288
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
