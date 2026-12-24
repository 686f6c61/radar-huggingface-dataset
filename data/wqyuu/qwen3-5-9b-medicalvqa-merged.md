# WqYuu/Qwen3.5-9B-MedicalVQA-Merged

## Resumen
Qwen3.5-9B-MedicalVQA-Merged es un modelo de visión y lenguaje publicado por el usuario WqYuu en Hugging Face el 24 de diciembre de 2026. Se trata de un merge de dos checkpoints: el modelo base Qwen/Qwen3.5-9B y el modelo de dominio médico adidukrembzuai/MedChain-R1-9B. El objetivo declarado por el autor es el问答 visual médico (medical VQA): responder preguntas en texto a partir de imágenes médicas.

El modelo se presenta con pesos en BF16 bajo la arquitectura `Qwen3_5ForConditionalGeneration` y la librería `transformers`, con un total de 9.409.813.744 parámetros (~9,4 mil millones) y un tamaño de repositorio de 18,8 GB. La licencia declarada es Apache 2.0, heredada de los modelos padre según indica la model card.

Su relevancia es limitada y experimental: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no incluye resultados de benchmarks ni documentación sobre el método de fusión más allá de la mención a un método propio del autor. Debe tratarse como un checkpoint de investigación no validado para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformers); tipo exacto de bloque (transformer denso o híbrido) no disponible |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (pesos publicados en BF16); cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
El modelo es un merge de pesos entre `Qwen/Qwen3.5-9B` (modelo base multimodal de Qwen) y `adidukrembzuai/MedChain-R1-9B` (modelo de dominio médico). La model card indica que se emplea "un método propio de fusión de modelos" del autor, pero no detalla la técnica (por ejemplo, linear, SLERP, TIES, DARE o task arithmetic), ni los hiperparámetros, ni si hubo ajuste posterior al merge.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas específicas. La única referencia operativa es que la plantilla de conversación permite desactivar el modo de razonamiento con `enable_thinking=False`, lo que implica que el modelo hereda el modo thinking de la familia Qwen3.5 (etiquetas think en la plantilla).

## Capacidades
- Generación de texto y respuesta a preguntas visuales (pipeline `image-text-to-text`): recibe imagen y texto y devuelve texto.
- Razonamiento con modo thinking opcional, desactivable mediante `enable_thinking=False` en la plantilla de conversación.
- Procesamiento de imágenes médicas como entrada, orientado a VQA clínico por el modelo de dominio fusionado.
- Conversación multi-turno según el tag `conversational` del repositorio.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Soporte de tool calling, function calling y uso como agente: no disponible en la documentación.
- Capacidades de audio y visión general fuera del ámbito médico: no disponibles.

## Casos de uso
- Investigación en VQA médico: uso del checkpoint como punto de partida para experimentos de fusión de modelos y evaluación comparativa frente a los padres, dado que no hay benchmarks publicados.
- Clasificación y descripción asistida de imágenes radiológicas en un entorno de laboratorio, sometida a revisión por especialistas antes de cualquier uso.
- Generación de conjuntos de datos sintéticos de preguntas y respuestas sobre imágenes médicas para aumentar datasets de entrenamiento.
- Herramientas internas de apoyo a la formación médica: el modelo puede explicar hallazgos visibles en una imagen siempre que la salida se valide por un profesional.
- Evaluación de métodos de model merging: al documentar el autor un método propio de fusión, el checkpoint sirve como referencia reproducible con el código de carga de la model card.
- Prototipado de asistentes conversacionales sobre imagen médica con modo thinking desactivado para reducir latencia en respuestas directas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K, VQA-RAD, SLAKE ni de ningún otro conjunto, ni comparaciones con los modelos padre.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 18,8 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para inferencia en BF16 con secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos; en 4 bits: en torno a 5-6 GB de pesos. Estas cuantizaciones no están publicadas en el repositorio y habría que generarlas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para BF16 en producción; una RTX 4090 (24 GB) es el mínimo práctico para BF16 con `device_map="auto"`.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: `transformers` con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`, según el ejemplo de la model card. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada; el tag `endpoints_compatible` sugiere soporte de endpoints gestionados de Hugging Face.
- Entorno indicado por el autor: PyTorch 2.12.0 y Transformers 5.20.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| WqYuu/Qwen3.5-9B-MedicalVQA-Merged | ~9,4 B | no disponible | apache-2.0 | Hugging Face, 0 descargas | no disponibles |
| Qwen/Qwen3.5-9B (padre base) | no disponible en la ficha | no disponible | no disponible en la ficha (se indica que rige la licencia upstream) | Hugging Face | no disponibles |
| adidukrembzuai/MedChain-R1-9B (padre de dominio) | ~9 B (según nombre) | no disponible | no disponible en la ficha | Hugging Face | no disponibles |

No hay datos suficientes para una comparativa cuantitativa con alternativas del mismo tamaño y tarea (por ejemplo, modelos médicos de 7-9 B); los datos de los modelos padre no están incluidos en la información proporcionada.

## Limitaciones y advertencias
- Modelo experimental: 0 descargas y 0 likes en el momento de la consulta; sin validación externa conocida.
- Riesgo elevado de alucinación en dominio clínico: no hay evaluación publicada de precisión diagnóstica y los modelos de lenguaje aplicados a imágenes médicas pueden generar hallazgos inexistentes.
- No debe usarse como herramienta de diagnóstico ni como apoyo a decisiones clínicas sin supervisión profesional; no se declara conformidad con normativas sanitarias (MDR, FDA u otras).
- Sesgos desconocidos: no hay documentación sobre datos de entrenamiento, distribución de pacientes ni sesgos demográficos.
- Idiomas no declarados: se desconoce el soporte real de castellano u otros idiomas; la model card está en chino.
- Longitud de contexto no documentada; el modelo hereda el contexto de Qwen3.5-9B, pero no se especifica el valor.
- Licencia Apache 2.0 declarada, pero la model card remite a LICENSE, NOTICE y a las licencias de los modelos padre; conviene verificar el repositorio antes de uso comercial.
- El método de fusión no está documentado, lo que dificulta reproducir el entrenamiento y auditar el checkpoint.
- Requiere versiones muy recientes de Transformers (5.20.2 según el autor), lo que puede limitar la compatibilidad con entornos existentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-9B-MedicalVQA-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de dominio: https://huggingface.co/adidukrembzuai/MedChain-R1-9B
- Paper, blog o demo: no disponible
