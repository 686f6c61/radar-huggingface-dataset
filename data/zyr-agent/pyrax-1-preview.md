# zyr-AGENT/PYRAX-1-Preview

## Resumen

PYRAX 1 Preview es un adaptador PEFT LoRA de tipo QLoRA (4 bits NF4) desarrollado por ZYR AI (organización zyr-AGENT) sobre el modelo base Qwen2.5-Coder-1.5B-Instruct. No es un modelo autónomo, sino un artefacto de adaptación que debe cargarse junto al modelo base mediante la librería PEFT. Su foco declarado es la depuración de código Python: localización de errores, diagnóstico y reparación de funciones defectuosas.

El adaptador se entrenó con 400 pasos reportados, rango LoRA 16 y alpha 32, sobre un pipeline de datos de depuración y reparación de código Python que referencia DepDoctor y un conjunto suplementario de depuración. El resultado es un checkpoint experimental de tipo preview, no orientado a producción, cuya evaluación se limita a suites pequeñas y personalizadas.

Es relevante ahora como ejemplo de especialización ligera sobre un modelo de código de 1.5B parámetros: demuestra que un adaptador de bajo rango puede mejorar métricas concretas de reparación en un dominio estrecho, pero también evidencia las limitaciones de evaluar con muestras de 16 casos y de generalizar a reparación multiarchivo. El estado de distribución del repositorio es privado por defecto a la espera de una auditoría de derechos del dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 1.5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantización | Entrenamiento en 4 bits NF4 (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponible |
| Licencia | MIT (según metadatos de Hugging Face); la model card indica que no se afirma licencia del adaptador a la espera de revisión |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA / alpha | 16 / 32 |
| Pasos de entrenamiento reportados | 400 |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Tamaño del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

PYRAX 1 Preview es un adaptador LoRA de rango 16 y alpha 32 entrenado con QLoRA en precisión de 4 bits NF4 sobre Qwen2.5-Coder-1.5B-Instruct. El modelo base es un transformer decoder-only de 1.5B parámetros especializado en código; el adaptador añade matrices de bajo rango en las capas del transformer para desplazar el comportamiento hacia tareas de depuración y reparación en Python. El entrenamiento reportado consta de 400 pasos, una cifra reducida que sugiere un ajuste fino acotado y experimental.

Los datos de entrenamiento provienen de un pipeline de depuración y reparación de código Python que referencia DepDoctor y un dataset suplementario de depuración. La model card advierte que las revisiones exactas de los datasets, la procedencia a nivel de fila y las obligaciones de redistribución no se han auditado completamente para esta versión. No se documentan fases de RLHF ni DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el interés técnico reside en la aplicación de QLoRA sobre un modelo de código pequeño para una tarea estrecha.

## Capacidades

- Generación de texto y código en Python, con foco en localización de errores y propuesta de parches.
- Reparación de funciones defectuosas: el adaptador devuelve la función corregida completa cuando se le indica.
- Diagnóstico de bugs a partir de fragmentos de código y descripciones en lenguaje natural.
- Conversación multi-turno mediante la plantilla de chat del modelo base (apply_chat_template).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no documentado para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no documentado; la model card indica explícitamente que no es un agente autónomo de repositorio y no ejecuta tests por sí mismo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Revisión asistida de parches en Python: el adaptador recibe una función con un bug y devuelve la versión corregida; encaja en un flujo donde un humano revisa el parche y ejecuta la suite de tests antes de aplicarlo. Es adecuado por su entrenamiento específico en reparación, aunque requiere validación humana.
- Detección de errores en pipelines de CI/CD: integrado como paso de sugerencia (no de aplicación automática) que propone correcciones sobre los fallos de test reportados, con el desarrollador como validador final.
- Formación y docencia de depuración: generar explicaciones y correcciones de fragmentos defectuosos para que estudiantes comparen su solución con la propuesta del modelo.
- Preprocesado de issues de GitHub: clasificar y proponer correcciones preliminares para issues etiquetados como bug en proyectos Python pequeños, como triaje antes de la revisión humana.
- Evaluación de investigación sobre QLoRA: servir como checkpoint de referencia para estudiar cómo un adaptador de bajo rango modifica el comportamiento de un modelo de código de 1.5B en tareas de reparación.
- Prototipado de asistentes de código en local: al ser un adaptador de 0.1 GB sobre un modelo de 1.5B, permite experimentar en hardware modesto con un asistente especializado en depuración Python.
- Generación de tests de regresión: a partir de una función corregida, pedir al modelo casos de prueba que cubran el bug original, siempre con revisión posterior.

## Benchmarks y rendimiento

Resultados reportados por el autor en evaluaciones personalizadas, no en benchmarks estandarizados:

| Evaluación | Qwen base | PYRAX 1 Preview |
|---|---:|---:|
| Benchmark propio de reparación (16 casos) | 11/16 (68.75%) | 15/16 (93.75%) |
| Completaciones sintácticamente válidas en ese benchmark | 13/16 (81.25%) | 16/16 (100%) |
| RepoBench-Hard V1 (4 tareas controladas) | 0/4 | 1/4 |
| Smoke test en repositorio real pequeño | Aprobado | Aprobado |
| Throughput de generación (run en T4) | ~22 tokens/s | ~10 tokens/s |

Advertencias del autor: el benchmark de 16 casos es una suite propia y no se ha descartado solapamiento con los datos de entrenamiento; RepoBench-Hard V1 consta de solo cuatro tareas de inyección de bugs en un único repositorio; el smoke test fue superado por todos los modelos comparados y no demuestra ventaja; el throughput depende de GPU, cuantización, longitud de prompt y parámetros de generación. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0.1 GB; el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB, y en 4 bits NF4 alrededor de 1-2 GB. Cifras orientativas, no confirmadas en la documentación.
- GPU recomendadas: el autor reporta una ejecución en NVIDIA T4; cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para el modelo base en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamaño del modelo base y del adaptador.
- Opciones de despliegue: transformers + peft + accelerate + bitsandbytes (flujo documentado en la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador; la fusión del adaptador con el modelo base sería un paso previo habitual para esos motores.
- Latencia y throughput: aproximadamente 10 tokens/s para el adaptador frente a 22 tokens/s del modelo base en el run reportado sobre T4, con decodificación greedy (do_sample=False) y max_new_tokens=256.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PYRAX 1 Preview | Adaptador sobre 1.5B | No disponible | Depuración y reparación Python | MIT en metadatos; no afirmada en la model card | Hugging Face (repositorio privado por defecto) |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible en la información proporcionada | Código general e instrucciones | Apache-2.0 | Hugging Face, público |
| CodeGemma-2B | 2B | No disponible en la información proporcionada | Código general | Términos de Google (Gemma) | Hugging Face, público |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | No disponible en la información proporcionada | Código general | Licencia específica de DeepSeek | Hugging Face, público |

La comparación directa de rendimiento no es posible: PYRAX solo reporta métricas en suites propias y no hay resultados de benchmarks estándar para ninguno de los modelos en la información disponible. La diferencia principal es que PYRAX es un adaptador especializado, mientras que las alternativas son modelos completos de propósito general para código.

## Limitaciones y advertencias

- Tamaño de evaluación muy reducido: 16 casos propios y 4 tareas de RepoBench-Hard; los resultados no son concluyentes.
- Posible solapamiento entre el benchmark propio y los datos de entrenamiento, no descartado por el autor.
- Rendimiento débil en el benchmark de repositorio difícil (1/4), lo que sugiere escasa capacidad de reparación multiarchivo.
- Puede producir correcciones incorrectas, parches incompletos o regresiones; no ejecuta tests por sí mismo ni es un agente autónomo de repositorio.
- Dificultades con contexto multiarchivo, interacciones entre dependencias y APIs desconocidas.
- Generación más lenta que el modelo base en el run reportado (aproximadamente 10 frente a 22 tokens/s en T4).
- Sin auditoría de seguridad independiente ni evaluación de fiabilidad en producción.
- Estado de licencia ambiguo: los metadatos indican MIT, pero la model card declara que no se afirma licencia del adaptador y que la procedencia y los derechos del dataset no se han auditado; el repositorio está en distribución privada por defecto.
- Sesgos conocidos: no documentados en la información proporcionada.
- No apto como único revisor de parches en producción ni para software de seguridad crítica.
- Idiomas soportados no especificados; el foco declarado es Python y el entrenamiento se orienta a ese lenguaje.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/zyr-AGENT/PYRAX-1-Preview
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de transformers: https://github.com/huggingface/transformers
- Repositorio de bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Paper de LoRA: https://arxiv.org/abs/2106.09685
