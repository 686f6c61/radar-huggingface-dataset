# ProjectAstroAI/Sonke-2.0-350M

## Resumen

Sönke-2.0-350M es un modelo de lenguaje de 350 millones de parámetros entrenado desde cero por ProjectAstroAI, un desarrollador individual, sobre GPUs propias. Se trata de la evolución de Sönke-1.5-350M, con un entrenamiento adicional orientado a conversación que mejora el seguimiento de instrucciones, añade capacidad de llamada a funciones (tool calling) y refuerza matemáticas, código y preguntas de opción múltiple. Mantiene un modo de razonamiento previo a la respuesta, activable o desactivable mediante la plantilla de chat.

La relevancia del modelo es acotada pero clara: demuestra que un LM de tamaño reducido, entrenado de forma independiente y con un pipeline de datos curado (mezcla de FinePDFs, FineWeb-Edu, UltraData-Code, UltraData-Math, Nemotron SFT y ToolACE, entre otros), puede alcanzar un rendimiento funcional en function calling (BFCL 46.7) partiendo de cero, algo que su versión anterior no lograba en absoluto. Su licencia Apache 2.0 y su huella de memoria lo hacen desplegable en hardware de consumo.

Arquitectura propietaria (requiere `trust_remote_code=True`), 348.743.986 parámetros, licencia Apache 2.0 con restricciones adicionales derivadas del uso de datos generados con modelos DeepSeek. El modelo está pensado como banco de pruebas y para tareas de baja criticidad, no para producción sensible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only propietaria (requiere `trust_remote_code=True`) |
| Parámetros totales | 348.743.986 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; inferencia documentada en bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0, con restricciones adicionales de LICENSE-DEEPSEEK-MODEL (párrafo 5 y Anexo A) |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con una arquitectura propia definida por el autor, motivo por el cual la carga exige `trust_remote_code=True`. No se han publicado detalles sobre número de capas, dimensión oculta, cabezas de atención ni tipo de atención (estándar, GQA o lineal). La inferencia documentada emplea bfloat16 sobre CUDA, con generación por muestreo (temperatura 0.7, top_p 0.9, repetition_penalty 1.05) o greedy para llamadas a funciones. Una limitación práctica conocida es que el batching requiere prompts de la misma longitud.

El entrenamiento parte de Sönke-1.5 y añade una fase orientada a chat. La mezcla de datos incluye corpus de pretraining (FinePDFs-Edu, DCLM, FineWeb-Edu, FinePhrase, Ultra-FineWeb-L3, Wikipedia 2026, Nemotron-Pretraining-Specialized-v1.2), datos de código y matemáticas (UltraData-Code, UltraData-Math, Code-Reasoning, Math-Reasoning), datos de instrucciones y SFT (Nemotron-SFT-Instruction-Following-Chat-v3, Nemotron-Cascade-2-SFT-Data, ToolACE, TxT360-v2, Pretrain-Behaviors) y datasets de evaluación formativa (GSM8K, Hendrycks MATH, AceCode-87K, RLVR-IFeval, SciQ, CommonsenseQA, OpenBookQA, QASC, RACE). El autor declara que se verificó que ningún dato adicional solapara con los conjuntos de test. No se especifican el número de tokens de entrenamiento, la composición porcentual ni si se aplicaron RLHF, DPO o RLVR, aunque la presencia de RLVR-IFeval sugiere un uso de verificación por recompensa en el seguimiento de instrucciones.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento previo a la respuesta mediante etiquetas think, activable con `enable_thinking=True` en la plantilla de chat.
- Llamada a funciones (tool calling): el modelo emite llamadas en formato `[func_name(param=valor), ...]` a partir de funciones declaradas en el mensaje de sistema en JSON. Recomendado decodificado greedy.
- Razonamiento matemático básico (GSM8K 0-shot sin thinking: 21.3).
- Generación de código (HumanEval pass@1: 20.1; MBPP+: 28.8).
- Respuesta a preguntas de opción múltiple (MMLU 36.9, ARC-C 31.5).
- Seguimiento de instrucciones con formato estricto (IFEval 45.7, IFBench 16.7).
- Soporte de plantilla de chat vía `apply_chat_template` con control de modo thinking.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Sin soporte de visión, audio ni agentes multi-paso autónomos documentado.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: con 350M de parámetros y licencia Apache 2.0, sirve para validar pipelines de chat, plantillas y flujos multi-turno antes de migrar a modelos mayores, sin coste de licencia.
- Enrutamiento de llamadas a funciones en entornos embebidos: su BFCL de 46.7 y su formato de salida `[func(...)]` permiten integrarlo como capa de decisión ligera que selecciona qué herramienta invocar en un agente mayor, con decodificado greedy para reducir variabilidad.
- Clasificación y respuesta a preguntas de opción múltiple: adecuado para tareas de triaje, etiquetado o exámenes sintéticos donde se elige entre opciones cerradas (ARC-C 31.5, MMLU 36.9), siempre con revisión humana.
- Generación de código de apoyo en documentación y tests: puede redactar fragmentos cortos y funciones auxiliares (HumanEval 20.1) para autocompletar ejemplos en docs o generar casos de test triviales, no para código de producción sin revisión.
- Experimentación académica y docencia: al ser entrenado desde cero y con arquitectura propia, es útil para estudiar el efecto de mezclas de datos, SFT y modos de razonamiento en modelos pequeños.
- Evaluación comparativa de harnesses: su batería publicada (MMLU, MMLU-Pro, GPQA, IFEval, BFCL) y su reproducibilidad con `trust_remote_code` lo hacen útil como baseline en pruebas de infraestructura de evaluación.
- Filtrado y reformateo de texto en pipelines de datos: tareas de reescritura, resumen corto o normalización de formato en inglés, ejecutables en una sola GPU de consumo.

## Benchmarks y rendimiento

Comparativa publicada por el autor (MMLU 5-shot; HellaSwag y ARC-C 0-shot; GSM8K 0-shot sin thinking; HumanEval pass@1):

| Modelo | MMLU | HellaSwag | ARC-C | GSM8K | HumanEval |
|---|---|---|---|---|---|
| Sönke-2.0-350M | 36.9 | 43.5 | 31.5 | 21.3 | 20.1 |
| Sönke-1.5-350M | 27.1 | 43.3 | 29.3 | 19.9 | 18.3 |
| Sönke-1.0-350M | 28.6 | 42.0 | 28.8 | 12.3 | 12.2 |
| SmolLM2-360M | 25.0 | 54.5 | 38.4 | 3.2 | 12.2 |
| Qwen2.5-0.5B | 47.5 | 52.1 | 35.6 | 41.6 | 30.5 |
| Qwen2.5-1.5B | 60.9 | 67.9 | 54.7 | 68.5 | 37.2 |

El autor advierte que los números de modelos ajenos provienen de sus propias model cards con distinto número de shots, por lo que las diferencias pequeñas no son significativas.

Comparativa ampliada Sönke-1.5 vs Sönke-2.0 con el mismo harness, fp32 y mismos ajustes:

| Benchmark | Sönke-1.5 | Sönke-2.0 |
|---|---|---|
| MMLU | 27.6 | 35.8 |
| MMLU-Pro | 12.2 | 17.6 |
| GPQA Diamond | 29.3 | 30.3 |
| HellaSwag | 43.3 | 43.5 |
| GSM8K | 19.9 | 21.3 |
| MATH-500 | 12.6 | 15.4 |
| HumanEval / HumanEval+ | 18.3 / 17.1 | 20.1 / 19.5 |
| MBPP+ | 28.6 | 28.8 |
| IFEval | 43.8 | 45.7 |
| IFBench | 13.7 | 16.7 |
| BFCL (function calling) | 0.0 | 46.7 |

Condiciones declaradas: MMLU 5-shot sobre subconjunto fijo de 4.000 preguntas; MMLU-Pro 5-shot sobre 2.000; GPQA 0-shot; HellaSwag 0-shot sobre las 10.042; GSM8K y MATH-500 0-shot sin thinking; código pass@1 greedy; IFEval e IFBench prompt-level strict; BFCL media de simple, multiple, parallel y parallel-multiple.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bfloat16 para los pesos (348,7M × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. En GPUs de consumo el modelo se ejecuta con soltura.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la arquitectura propietaria hace probable que requiera adaptadores específicos para esos motores.
- Latencia y throughput: no disponibles. El batching está limitado a prompts de igual longitud, lo que reduce el throughput efectivo en servidores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | HumanEval | Licencia |
|---|---|---|---|---|---|---|
| Sönke-2.0-350M | 348,7M | no disponible | 36.9 | 21.3 | 20.1 | Apache 2.0 + restricciones DeepSeek |
| SmolLM2-360M | 360M | no disponible | 25.0 | 3.2 | 12.2 | Apache 2.0 |
| Qwen2.5-0.5B | 500M | no disponible | 47.5 | 41.6 | 30.5 | Apache 2.0 |

Sönke-2.0 supera a SmolLM2-360M en MMLU, GSM8K y HumanEval, y queda por debajo de Qwen2.5-0.5B en todas las métricas comparadas, pese a tener menos parámetros. Su ventaja diferencial es el function calling (BFCL 46.7), capacidad que no se reporta para los otros dos en la información disponible. Los datos de contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: "es pequeño, se equivoca en hechos (dirá con seguridad que la capital de Portugal es São Paulo), pierde el hilo en conversaciones largas y a veces rompe el formato. No lo uses para nada que importe".
- Riesgo alto de alucinación factual; no apto para producción sensible, atención al cliente real ni decisiones automatizadas.
- Solo inglés declarado; sin capacidades multilingües verificadas.
- Longitud de contexto no publicada; el autor reconoce pérdida de coherencia en conversaciones largas.
- Batching limitado a prompts de igual longitud, lo que complica el despliegue en servidores con tráfico heterogéneo.
- Requiere `trust_remote_code=True`, con la implicación de seguridad que conlleva ejecutar código del repositorio.
- Licencia Apache 2.0 pero sujeta a las restricciones de LICENSE-DEEPSEEK-MODEL (párrafo 5 y Anexo A) por el uso de datos generados con modelos DeepSeek; conviene revisarlas antes de uso comercial.
- Sin soporte documentado en motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI); la arquitectura propietaria puede requerir trabajo de integración.
- Sin datos publicados sobre sesgos; al entrenarse con corpus web en inglés, es esperable que herede sesgos de esas fuentes.
- Los benchmarks de modelos comparados provienen de harnesses distintos, por lo que las comparaciones entre familias son orientativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProjectAstroAI/Sonke-2.0-350M
- Versión anterior Sönke-1.5-350M: https://huggingface.co/ProjectAstroAI/Sonke-1.5-350M
- Dataset FinePDFs-Edu / DCLM / FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs_edu_50BT-dclm_30BT-fineweb_edu_20BT-shuffled
- Dataset FinePhrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset UltraData-Code: https://huggingface.co/datasets/openbmb/UltraData-Code
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset Nemotron-SFT-Instruction-Following-Chat-v3: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v3
- Dataset Nemotron-Cascade-2-SFT-Data: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-2-SFT-Data
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Hendrycks MATH: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Dataset RLVR-IFeval: https://huggingface.co/datasets/allenai/RLVR-IFeval
- Dataset AceCode-87K: https://huggingface.co/datasets/TIGER-Lab/AceCode-87K
- Dataset Wikipedia 2026: https://huggingface.co/datasets/NeuML/wikipedia-20260401
- Repositorio SmolLM2 (comparativa): https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio Qwen2.5-0.5B (comparativa): https://huggingface.co/Qwen/Qwen2.5-0.5B
