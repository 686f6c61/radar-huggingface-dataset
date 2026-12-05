# ProjectAstroAI/Sonke

## Resumen

Sönke-1.0-350M es un modelo de lenguaje de 350 millones de parámetros (348.743.986 exactos según los pesos en safetensors) desarrollado desde cero por ProjectAstroAI, un autor individual que entrena el modelo en su propia GPU. Está diseñado como un pequeño modelo conversacional capaz de mantener diálogos, resolver operaciones matemáticas básicas, escribir fragmentos cortos de código y, de forma destacable para su tamaño, razonar antes de responder mediante un modo de pensamiento opcional.

El modelo se encuentra en fase de entrenamiento activo: la versión publicada corresponde al paso 58.666, tras 22.800 millones de tokens procesados, y el autor indica que subirá nuevos checkpoints a medida que avance el entrenamiento. Utiliza una arquitectura propia (requiere `trust_remote_code=True`) y está orientado exclusivamente al inglés.

Su relevancia radica en ser un ejemplo de entrenamiento desde cero a pequeña escala con un pipeline de datos muy cuidado —combina corpus web filtrados, datos de código, matemáticas, instrucciones y datasets de NVIDIA Nemotron— y con soporte nativo de etiquetas think para razonamiento. Con licencia Apache 2.0, es un modelo interesante para experimentación, investigación educativa y despliegue en hardware muy limitado, aunque sus capacidades absolutas siguen siendo modestas y el propio autor desaconseja su uso en aplicaciones críticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer propio (custom_code, requiere `trust_remote_code=True`) |
| Parámetros totales | 348.743.986 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; compatibles con cuantización estándar vía safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0, con restricciones adicionales de LICENSE-DEEPSEEK-MODEL (párrafo 5 y Anexo A) |
| Formato de pesos | safetensors (repo de 1,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 350M parámetros con implementación propia del autor, lo que obliga a cargar el modelo con `trust_remote_code=True`. No se detalla en la información disponible el número de capas, dimensión oculta, cabezas de atención ni el mecanismo exacto de atención. El modelo incorpora un modo de pensamiento opcional controlado mediante el parámetro `enable_thinking` en la plantilla de chat, que activa la generación de etiquetas think antes de la respuesta final.

El entrenamiento se realiza desde cero sobre una mezcla extensa de datasets: corpus web filtrados (finepdfs_edu, dclm, fineweb_edu, Ultra-FineWeb-L3), datos de código y matemáticas (UltraData-Code, UltraData-Math, Code-Reasoning, Math-Reasoning), instrucciones y comportamientos (TxT360-v2, Pretrain-Behaviors), Wikipedia, y varios conjuntos especializados de NVIDIA (Nemotron-Pretraining-Specialized-v1.2, Nemotron-SFT-Competitive-Programming-v2, Nemotron-SFT-Math-v4, Nemotron-SFT-Science-v2, Nemotron-SFT-Instruction-Following-Chat-v3 y Nemotron-Cascade-2-SFT-Data). La presencia de datasets SFT de NVIDIA sugiere una fase de ajuste supervisado sobre instrucciones, matemáticas, ciencia y programación competitiva. El checkpoint publicado corresponde a 22.800 millones de tokens de entrenamiento (paso 58.666). No se especifica si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de plantilla de chat multi-turno.
- Razonamiento previo a la respuesta mediante modo thinking opcional (`enable_thinking`).
- Matemáticas básicas: el autor lo describe como capaz de hacer «basic math».
- Generación de código en fragmentos pequeños, con entrenamiento específico en programación competitiva y razonamiento de código.
- Instrucciones: ajustado con datasets SFT de seguimiento de instrucciones y conversación.
- Ciencia: entrenado con Nemotron-SFT-Science-v2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Visión o audio: no disponible.

## Casos de uso

- Experimentación e investigación educativa: por su tamaño reducido y su arquitectura propia, es útil para estudiar el efecto de mezclas de datos curadas (web, código, matemáticas, instrucciones) en modelos pequeños y para reproducir curvas de entrenamiento desde cero.
- Prototipado de asistentes conversacionales en inglés: puede gestionar diálogos multi-turno básicos mediante la plantilla de chat, adecuado para demos y pruebas de concepto donde no se requiere precisión factual.
- Generación de fragmentos de código de ejemplo: entrenado con datos de programación competitiva y razonamiento de código, puede producir snippets cortos para ilustrar conceptos en documentación o tutoriales, siempre con revisión humana.
- Prácticas de matemáticas elementales: su ajuste con Nemotron-SFT-Math-v4 y GSM8K permite generar explicaciones paso a paso de operaciones sencillas en entornos educativos no críticos.
- Evaluación de técnicas de razonamiento en modelos pequeños: el modo thinking permite comparar respuestas con y sin cadena de pensamiento en un modelo de 350M, útil para investigar cuándo el razonamiento explícito aporta valor a esta escala.
- Despliegue en hardware muy limitado: con 348M parámetros y pesos en bfloat16 (~0,7 GB), cabe en GPUs de consumo con poca VRAM o incluso en CPU, lo que permite ejecutar inferencia local en portátiles y dispositivos embebidos para pruebas.
- Fine-tuning ligero: al ser Apache 2.0 y de tamaño pequeño, sirve como base para ajuste supervisado en tareas concretas de inglés con recursos computacionales mínimos.

## Benchmarks y rendimiento

| Modelo | MMLU | HellaSwag | ARC-C | GSM8K | HumanEval |
|---|---|---|---|---|---|
| Sönke-1.0-350M | 28,6 | 42,0 | 28,8 | 12,3 | 12,2 |
| SmolLM2-360M | 25,0 | 54,5 | 38,4 | 3,2 | 12,2 |
| Qwen2.5-0.5B | 47,5 | 52,1 | 35,6 | 41,6 | 30,5 |
| Qwen2.5-1.5B | 60,9 | 67,9 | 54,7 | 68,5 | 37,2 |

Metodología declarada por el autor: MMLU en 5-shot, HellaSwag y ARC-C en 0-shot, GSM8K en 0-shot sin thinking y HumanEval pass@1. Los resultados de SmolLM2 en MMLU, ARC-C y HumanEval se ejecutaron con la misma metodología; el resto proviene de las model cards originales con distinto número de shots, por lo que las diferencias pequeñas no son concluyentes. Sönke supera a SmolLM2-360M en MMLU (28,6 frente a 25,0) y GSM8K (12,3 frente a 3,2), pero queda por detrás en HellaSwag y ARC-C, y muy lejos de Qwen2.5-0.5B en todas las métricas salvo HellaSwag.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bfloat16 (348M parámetros × 2 bytes), más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría 0,35 GB y en 4 bits unos 0,18 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bfloat16; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: transformers (requerido `trust_remote_code=True`); al tener arquitectura propia, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está garantizada y no se documenta en la información disponible.
- Latencia y throughput: no disponible. El autor advierte que los batches requieren prompts de la misma longitud por ahora, lo que limita el batching dinámico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sönke-1.0-350M | 348M | no disponible | 28,6 | 12,3 | Apache 2.0 (+ restricciones DeepSeek) | Hugging Face, transformers |
| SmolLM2-360M | 360M | no disponible | 25,0 | 3,2 | Apache 2.0 | Hugging Face, amplio ecosistema |
| Qwen2.5-0.5B | 500M | no disponible | 47,5 | 41,6 | Apache 2.0 | Hugging Face, vLLM, Ollama, etc. |

Sönke compite en la categoría de modelos sub-500M. Frente a SmolLM2-360M muestra mejor MMLU y GSM8K, pero peor HellaSwag y ARC-C. Frente a Qwen2.5-0.5B queda claramente por detrás en todas las métricas salvo HellaSwag, aunque hay que tener en cuenta que Sönke sigue en entrenamiento y que su arquitectura propia limita la compatibilidad con herramientas estándar de despliegue.

## Limitaciones y advertencias

- Modelo en entrenamiento activo (paso 58.666, 22.800 millones de tokens): el autor indica explícitamente que no está terminado y que subirá nuevos checkpoints.
- El propio autor advierte: «It gets facts wrong, loses track in long chats, and sometimes messes up formatting. Don't use it for anything that matters». Riesgo alto de alucinación y de pérdida de coherencia en conversaciones largas.
- Solo soporta inglés; no hay capacidades multilingües.
- Longitud de contexto no documentada; el requisito de prompts de igual longitud en batches sugiere limitaciones prácticas en el serving.
- Arquitectura propia con `custom_code`: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor y reduce la compatibilidad con frameworks de inferencia optimizados.
- Licencia Apache 2.0 pero con restricciones adicionales: parte de los datos de entrenamiento se generó con modelos DeepSeek, por lo que aplican las restricciones de uso de LICENSE-DEEPSEEK-MODEL (párrafo 5 y Anexo A). Es necesario revisarlas antes de un uso comercial.
- Rendimiento muy por debajo de modelos del mismo rango de parámetros en matemáticas y código (GSM8K 12,3 y HumanEval 12,2), lo que limita su uso en tareas que requieran precisión.
- Sin datos publicados sobre sesgos específicos, pero al entrenarse sobre corpus web filtrados es probable que herede sesgos presentes en esos datos.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines agénticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProjectAstroAI/Sonke
- Repositorio del autor en Hugging Face: https://huggingface.co/ProjectAstroAI
- Licencia DeepSeek referenciada: LICENSE-DEEPSEEK-MODEL (incluida en el repositorio del modelo)
- Créditos de datasets: NOTICE (incluido en el repositorio del modelo)
- Dataset principal de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/finepdfs_edu_50BT-dclm_30BT-fineweb_edu_20BT-shuffled
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset Nemotron-Pretraining-Specialized-v1.2: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-Specialized-v1.2
- Dataset Nemotron-SFT-Instruction-Following-Chat-v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v3
