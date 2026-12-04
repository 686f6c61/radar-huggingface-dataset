# XiaofengAlg/MechVL-4B-SFT

## Resumen

MechVL-4B-SFT es un modelo multimodal vision-lenguaje especializado en la comprensión de planos de ingeniería mecánica, desarrollado por Xiaofeng Shi y colaboradores (XiaofengAlg) y presentado en el artículo "MechVQA: Benchmarking and Enhancing Multimodal LLMs on Comprehensive Mechanical Drawing Understanding" (ICML 2026). Se inicializa a partir de Qwen3-VL-4B-Instruct y se entrena mediante SFT de parámetros completos sobre el módulo LLM, manteniendo congelados el codificador visual y la proyección.

El modelo resuelve el problema del razonamiento visual sobre documentación técnica industrial: lectura de cotas, tolerancias, vistas, secciones y símbolos normalizados en planos mecánicos, una tarea donde los modelos generalistas rinden peor por la densidad de información y la terminología específica. Constituye la primera etapa (SFT) de un pipeline de dos fases, actuando como política de referencia para un posterior ajuste por refuerzo.

Con 4.437.815.808 parámetros y un repositorio de 8,9 GB en safetensors, es un modelo compacto orientado a despliegue en entornos de ingeniería. Su licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF de la comunidad lo hacen apto para inferencia local. Alcanza una puntuación total de 76,36 en el benchmark MechVQA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parámetros totales | 4.437.815.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (cuantizaciones de la comunidad, repo mradermacher/MechVL-4B-SFT-GGUF); bfloat16 en pesos originales |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3VLForConditionalGeneration, que combina un codificador visual con un módulo LLM y una proyección intermedia para alinear representaciones imagen-texto. El entrenamiento consistió en un SFT de parámetros completos únicamente sobre el módulo LLM, manteniendo congelados el vision tower y la proyección. Los datos de entrenamiento provienen del split de entrenamiento del dataset MechVQA (XiaofengAlg/MechVQA), con un esquema de respuesta unificado que combina una justificación (rationale) y una respuesta final concisa.

Este checkpoint representa la etapa 1 de 2 del pipeline MechVL y sirve como política de referencia (π_ref) para la posterior fase de RL, cuyo resultado se publica como XiaofengAlg/MechVL-4B-RL. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su orientación a planos mecánicos.

## Capacidades

- Comprensión de imágenes de planos de ingeniería mecánica y respuesta a preguntas visuales (VQA) sobre ellos.
- Interpretación de cotas, tolerancias, vistas, secciones y símbolos de normalización técnica.
- Generación de respuestas con razonamiento explícito (rationale) seguido de respuesta final concisa.
- Procesamiento multimodal imagen-texto mediante el pipeline visual-question-answering.
- Soporte bilingüe chino-inglés.
- Inferencia por lotes mediante vLLM (según scripts del repositorio del proyecto).
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo thinking explícito.

## Casos de uso

- Revisión automatizada de planos en fabricación: el modelo responde consultas sobre cotas y tolerancias de un plano cargado como imagen, reduciendo el tiempo de inspección manual en control de calidad.
- Asistencia a ingenieros noveles: un técnico puede preguntar en lenguaje natural por la interpretación de un símbolo o una vista de sección, y el modelo devuelve una justificación y una respuesta final.
- Extracción de especificaciones para ERP/MES: integrado en un pipeline que procesa lotes de planos, permite poblar bases de datos de piezas y medidas a partir de las respuestas del modelo.
- Documentación técnica multilingüe: al soportar chino e inglés, facilita la traducción y explicación de planos entre equipos de distintas regiones.
- Formación y onboarding industrial: generación de preguntas y respuestas explicadas sobre planos de ejemplo para materiales de capacitación interna.
- Verificación de consistencia de planos: comparar la información de varias vistas de un mismo plano mediante consultas VQA para detectar discrepancias en cotas.
- Despliegue en local: gracias a su tamaño de 4B y a las cuantizaciones GGUF, puede ejecutarse en estaciones de trabajo de ingeniería sin conexión a servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | MechVL-4B-SFT |
|---|---|
| MechVQA (total) | 76,36 |

No se han publicado en la información disponible resultados desglosados por subcategoría ni comparativas numéricas con otros modelos en otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 9 GB para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB.
- VRAM estimada con cuantización GGUF (Q4): aproximadamente 3-4 GB, apta para GPUs de consumo.
- GPU recomendadas: A100, H100 o L40S para inferencia por lotes con vLLM; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPUs de consumo: sí, especialmente con cuantizaciones GGUF de la comunidad (por ejemplo, RTX 3060 de 12 GB en cuantizaciones bajas).
- Opciones de despliegue: transformers (AutoModelForImageTextToText), vLLM para inferencia por lotes, llama.cpp/Ollama mediante los GGUF de mradermacher.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MechVL-4B-SFT | 4,44B | no disponible | Planos mecánicos (VQA) | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | Visión-lenguaje general | no disponible en la información | Hugging Face |
| MechVL-4B-RL | no disponible | no disponible | Planos mecánicos (VQA, tras RL) | no disponible en la información | Hugging Face |

El modelo base Qwen3-VL-4B-Instruct es la referencia directa de partida; el checkpoint RL de la misma familia representa la etapa siguiente del pipeline. No se dispone de datos numéricos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: su rendimiento fuera del dominio de planos mecánicos puede degradarse respecto al modelo base, ya que el SFT se realizó exclusivamente sobre MechVQA.
- Idiomas limitados a chino e inglés; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación en la lectura de cotas o símbolos poco legibles o de baja resolución; conviene validación humana en contextos críticos.
- No se documentan datos sobre sesgos demográficos o culturales; al entrenarse sobre documentación técnica, los sesgos relevantes serían de dominio (estilos de dibujo, normativas).
- Es la etapa SFT (política de referencia), no la versión final ajustada por RL; para producción podría ser preferible el checkpoint RL.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct tiene sus propias condiciones que deben verificarse.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de cargas con planos de gran resolución o múltiples imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaofengAlg/MechVL-4B-SFT
- Checkpoint RL: https://huggingface.co/XiaofengAlg/MechVL-4B-RL
- Dataset MechVQA: https://huggingface.co/datasets/XiaofengAlg/MechVQA
- Cuantizaciones GGUF: https://huggingface.co/mradermacher/MechVL-4B-SFT-GGUF
- Artículo en arXiv: https://arxiv.org/abs/2605.30794
- Página del paper en HF: https://huggingface.co/papers/2605.30794
- Proceedings ICML 2026 (PMLR v306): https://proceedings.mlr.press/v306/kou26c.html
- Código en GitHub: https://github.com/xiaofengShi/MechVQA
- Space del proyecto: https://huggingface.co/spaces/XiaofengAlg/mechvqa-project
- Homepage del autor: https://xiaofengshi.com/
- Perfil HF del autor: https://huggingface.co/XiaofengAlg
