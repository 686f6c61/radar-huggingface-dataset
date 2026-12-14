# xtools-at/SmolMed3-3B

## Resumen

SmolMed3-3B es un ajuste fino mediante LoRA del modelo SmolLM3-3B de Hugging Face, especializado en razonamiento médico y publicado por el usuario xtools-at bajo licencia Apache 2.0. El punto de partida no es el SmolLM3 original, sino la variante "heretic" de K0D3IN, un derivado que elimina parte de los comportamientos de rechazo del modelo base. Sobre esa base se entrenó con el conjunto de datos mamachang/medical-reasoning para orientar al modelo hacia tareas de respuesta a preguntas clínicas.

El modelo hereda la arquitectura de SmolLM3, un transformer de 3.000 millones de parámetros con una ventana de contexto amplia y soporte para razonamiento multi-paso. Su tamaño reducido lo hace desplegable en hardware de consumo, lo que resulta relevante para prototipos de asistentes clínicos, extracción de información de historiales o sistemas de triaje en entornos con recursos limitados.

La ficha se publica con muy poca documentación adicional: el autor no detalla hiperparámetros de entrenamiento, número de tokens vistos ni resultados de evaluación. Además, la model card marca una nueva versión (xtools-at/SmolLM3-3B-Medical-Reasoning), lo que sugiere que este repositorio puede considerarse sustituido. Cualquier uso en producción debería validarse empíricamente antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3), ajuste fino LoRA |
| Parametros totales | 3.000 millones (heredados de SmolLM3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de SmolLM3; no confirmada por el autor) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Instruct-heretic, un transformer decoder-only de 3.000 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA, técnica que congela los pesos originales e introduce adaptadores de bajo rango, reduciendo el coste computacional del entrenamiento. El conjunto de datos empleado es mamachang/medical-reasoning, orientado a preguntas y respuestas con razonamiento clínico.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, la configuración de LoRA (rango, alpha, módulos objetivo), la tasa de aprendizaje ni si hubo fases de RLHF o DPO posteriores. Tampoco se documenta si los adaptadores se fusionaron con los pesos base o se distribuyen por separado; el tamaño del repositorio (0,1 GB) sugiere que podría tratarse de un conjunto reducido de pesos, aunque no es posible confirmarlo con los datos aportados. La etiqueta "heretic" indica que la base eliminó parte de los comportamientos de rechazo del modelo original, lo que tiene implicaciones directas sobre la seguridad del ajuste.

## Capacidades

- Generación de texto y respuesta a preguntas en el dominio médico, incluyendo preguntas clínicas con razonamiento intermedio.
- Razonamiento multi-paso heredado de SmolLM3, con soporte de etiquetas think en el modelo base (no confirmado tras el ajuste).
- Respuesta a preguntas de opción múltiple y formato conversacional instruct.
- Capacidad multilingüe limitada: el autor declara únicamente inglés.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta visión, audio ni otras modalidades.
- No se documenta modo de pensamiento explícito ni control de esfuerzo de razonamiento en esta variante.

## Casos de uso

- Prototipado de asistentes de triaje clínico: el modelo puede responder preguntas estructuradas sobre síntomas y derivar a profesionales, siempre con supervisión humana y validación contra guías clínicas.
- Extracción de información de historiales y notas médicas: útil para convertir texto libre en campos estructurados en pipelines de preprocesamiento, gracias a su tamaño reducido y despliegue local.
- Generación de preguntas de evaluación para formación médica: puede producir bancos de preguntas con razonamiento paso a paso a partir de temarios, revisando después la corrección factual.
- Soporte a la codificación clínica: ayuda a mapear descripciones de diagnósticos a códigos CIE/SNOMED en un primer paso, con verificación por un codificador humano.
- Chatbot informativo para pacientes en inglés: respuestas sobre educación sanitaria general, con avisos explícitos de que no sustituye una consulta médica.
- Investigación en ajuste fino médico: sirve como caso de estudio de LoRA sobre SmolLM3 con un dataset de razonamiento, útil para comparar metodologías en entornos académicos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3.000 millones de parámetros, puede ejecutarse en una única GPU de consumo para demos y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para los pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits, aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 o H100 para despliegues concurrentes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16; RTX 4060 Ti de 16 GB o GPUs con 8 GB para cuantizaciones.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando cuantización; en fp16 se recomienda 12 GB o más.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta presente en el repo), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolMed3-3B | 3.000 M | no disponible | Apache 2.0 | Ajuste LoRA médico sobre SmolLM3-3B-heretic |
| SmolLM3-3B (HuggingFaceTB) | 3.000 M | no disponible en esta ficha | Apache 2.0 | Modelo base generalista, con modo de razonamiento |
| Qwen2.5-3B-Instruct | 3.000 M | no disponible en esta ficha | Apache 2.0 | Alternativa generalista de tamaño similar |
| Llama-3.2-3B-Instruct | 3.000 M | no disponible en esta ficha | Licencia comunitaria Llama | Alternativa generalista con restricciones de uso |

La comparación se limita a parámetros y licencia porque no hay datos de rendimiento publicados para SmolMed3-3B. La ventaja diferencial del modelo es su especialización médica y su base "heretic", que reduce rechazos; la desventaja es la ausencia de evaluación y de pesos cuantizados.

## Limitaciones y advertencias

- Riesgo elevado de alucinación en contenido médico: no hay evaluación publicada que respalde la precisión clínica.
- La base "heretic" elimina parte de los comportamientos de rechazo, lo que puede aumentar la probabilidad de respuestas inseguras ante preguntas sensibles.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación clínica hace desaconsejable su uso directo en entornos sanitarios sin supervisión profesional.
- No se distribuyen pesos GGUF ni cuantizaciones oficiales, lo que limita el despliegue en CPU.
- La model card apunta a una nueva versión (SmolLM3-3B-Medical-Reasoning); este repositorio podría quedar obsoleto.
- Sin datos de sesgos, toxicidad ni evaluación de seguridad.
- No apto como dispositivo médico ni para diagnóstico autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xtools-at/SmolMed3-3B
- Modelo base del ajuste: https://huggingface.co/K0D3IN/SmolLM3-3B-Instruct-heretic
- SmolLM3 original: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/mamachang/medical-reasoning
- Nueva versión indicada por el autor: https://huggingface.co/xtools-at/SmolLM3-3B-Medical-Reasoning
