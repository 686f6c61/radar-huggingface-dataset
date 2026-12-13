# Starezax/mamaylm-4b-ua-school-math-pot-lora

## Resumen

El modelo `Starezax/mamaylm-4b-ua-school-math-pot-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un modelo de 4.330 millones de parámetros derivado de Gemma 3. Lo desarrolla el usuario Starezax en el contexto del curso de IA de la UCU y la competición de Kaggle "Ukrainian school math SLM". Su propósito es muy específico: dado un problema de matemáticas escolares en ucraniano de los grados 5 y 6, generar un programa corto en Python que almacene el resultado en la variable `answer`, para que después un calculador exacto lo ejecute y produzca la respuesta final.

La relevancia del modelo reside en su enfoque metodológico: utiliza program-of-thought (PoT) combinado con autoentrenamiento estilo STaR, generando los datos de entrenamiento a partir de los propios modelos base sin recurrir a datos externos ni a LLMs propietarios. Con solo 29,8 millones de parámetros entrenables (0,69 % del total) y una época de entrenamiento sobre dos NVIDIA T4, el adaptador mejora la precisión exacta del modelo base en el conjunto de validación de problemas escolares ucranianos, alcanzando 0,984 en modo greedy y 0,997 con votación mayoritaria y ejemplos en el prompt.

El adaptador no modifica los pesos del modelo base: se carga como un módulo PEFT adicional, lo que permite reutilizar la infraestructura de MamayLM-Gemma-3-4B-IT y mantener la licencia Gemma original. Es un artefacto de investigación acotado a una tarea y un idioma concretos, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B IT) |
| Parametros totales | 4.330 millones (modelo base) + 29,8 millones entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el modelo base en sus formatos habituales |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje Gemma 3 4B IT, con rango 16, alpha 32 y dropout 0,05. El entrenamiento se realizó durante una época con tasa de aprendizaje 2e-4, schedule coseno con warmup, optimizador AdamW sin weight decay, batch efectivo de 4 (micro-batch 1 con acumulación de gradientes) y clipping de gradiente 1,0. Se usó precisión float32 porque las T4 no soportan bf16 y fp16 desborda en Gemma 3. El entrenamiento se ejecutó en Kaggle sobre 2×NVIDIA T4.

Los datos de entrenamiento son programas Python generados por los propios modelos base (Gemma-3-4B-IT y MamayLM-4B), tres programas por problema a temperatura 0,8, siguiendo el paradigma STaR de autoentrenamiento. Se partió de 1526 problemas del `train.csv` de la competición, repartidos en 29 habilidades; se reservó el 25 % de cada habilidad para validación (382 problemas, semilla 42) y los 1144 restantes formaron el conjunto de ajuste. Un programa se conservaba solo si el calculador exacto producía la respuesta verdadera y no contenía simplemente la respuesta como número. Para los 17 problemas sin ningún programa correcto se usaron las pistas del `train.csv` y un segundo intento resolvió 14 de ellos. Adicionalmente se generaron problemas sintéticos variando números en problemas y programas resueltos, usados únicamente como conjunto de comprobación extra (no para entrenar este adaptador).

## Capacidades

- Generación de programas Python a partir de enunciados de matemáticas escolares en ucraniano (grados 5 y 6), con el resultado almacenado en la variable `answer`.
- Razonamiento program-of-thought: el modelo no responde directamente, sino que produce código ejecutable que un calculador exacto evalúa.
- Resolución de problemas de aritmética y matemáticas escolares en 29 habilidades distintas.
- Soporte de few-shot prompting: incluir tres problemas resueltos similares en el prompt mejora la precisión hasta 0,997.
- Votación mayoritaria sobre cinco programas generados, que eleva la precisión a 0,992.
- Capacidad multilingüe limitada al ucraniano para esta tarea (el modelo base puede tener otras, pero el adaptador está especializado).
- No se documenta soporte de tool calling genérico, agentes multi-step ni vision/audio para este adaptador.

## Casos de uso

- Corrección automática de deberes de matemáticas: el adaptador recibe el enunciado en ucraniano y devuelve un programa Python que, ejecutado por un calculador exacto, produce la respuesta verificable, lo que permite integrarlo en una plataforma educativa con validación determinista.
- Generación de conjuntos de datos sintéticos verificados: al producir programas ejecutables, se pueden generar problemas resueltos con etiqueta comprobada automáticamente, útil para aumentar datos de entrenamiento de otros modelos.
- Tutoría escolar automatizada en ucraniano: el sistema puede mostrar al alumno el programa que resuelve el problema, no solo la respuesta, facilitando el aprendizaje del razonamiento paso a paso.
- Evaluación de modelos base en matemáticas escolares: el adaptador sirve como referencia de precisión (0,984–1,000) para comparar otros SLM en la misma tarea y idioma.
- Pipeline de competición Kaggle: reproducible con votación mayoritaria y ejemplos en el prompt, alcanzó 0,99906 en el leaderboard público.
- Investigación en autoentrenamiento (STaR): el adaptador y su receta de generación de datos son un caso de estudio de cómo un modelo pequeño puede mejorarse con datos generados por sí mismo sin LLMs propietarios.
- Filtrado de problemas mal etiquetados: los casos donde ningún programa acierta señalan posibles errores en el dataset original, útil para auditoría de datos.

## Benchmarks y rendimiento

Precisión exacta sobre los 382 problemas de validación retenidos del `train.csv`. Cada respuesta es el resultado de ejecutar el programa del modelo en el calculador exacto.

| Configuracion | MamayLM base | Este adaptador |
|---|---|---|
| Un programa, greedy | 0,969 | 0,984 |
| 5 programas, votacion mayoritaria | 0,948 | 0,992 |
| 5 programas + 3 problemas resueltos similares en el prompt | 0,990 | 0,997 |
| Igual, con ejemplos verificados en problemas hermanos | no ejecutado | 1,000 |

La mejor configuración alcanza también 1,000 en un conjunto de comprobación separado de 554 problemas sintéticos. El pipeline completo obtuvo 0,99906 en el leaderboard público de Kaggle.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 4,33B en fp16 requiere aproximadamente 8,7 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizó en 2×NVIDIA T4 (16 GB cada una); para inferencia cabe en GPUs consumer con al menos 12–16 GB de VRAM en fp16, o menos con cuantización del modelo base.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080 (16 GB) en fp16; en GPUs de 8 GB requeriría cuantización del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; compatible con frameworks que soporten LoRA como vLLM (con adaptadores), TGI y transformers. No se documenta soporte directo en llama.cpp u Ollama para el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM 4B + LoRA PoT) | 4,33B + 29,8M | no disponible | 0,984–1,000 | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT (base) | 4,33B | no disponible | 0,948–0,990 | gemma | Hugging Face |
| Gemma-3-4B-IT (base) | 4,33B | no disponible | no disponible en la informacion | gemma | Hugging Face |

La comparación directa disponible se limita al modelo base MamayLM y a Gemma-3-4B-IT, ambos usados en la generación de datos. No se proporcionan resultados de otros SLM en la misma competición.

## Limitaciones y advertencias

- Especialización estrecha: solo resuelve problemas de matemáticas escolares en ucraniano de grados 5 y 6; fuera de ese dominio su comportamiento no está caracterizado.
- Dependencia del calculador exacto: la respuesta final no la produce el modelo, sino la ejecución del programa Python; errores de sintaxis o de lógica en el código generado producen respuestas incorrectas.
- Riesgo de alucinación en el código: el modelo puede generar programas que se ejecutan pero calculan mal, o que contienen la respuesta codificada en lugar de calcularla (el filtro de entrenamiento mitiga pero no elimina este riesgo).
- Sesgos: no documentados; al entrenarse solo con datos generados por los modelos base, hereda los sesgos de estos.
- Limitaciones de idioma: el adaptador está entrenado únicamente en ucraniano; no se garantiza funcionamiento en otros idiomas.
- Restricciones de licencia: la licencia es `gemma`, sujeta a los términos de uso de Gemma de Google; es necesario revisar las condiciones para uso comercial.
- Sin datos de benchmarks estándar (MMLU, GSM8K, HumanEval): la evaluación se limita a la tarea específica de la competición.
- Reproducibilidad: entrenado en Kaggle con 2×T4 y fp32; no se documentan semillas completas ni versiones exactas de librerías.
- Contexto máximo: no especificado en la información proporcionada; depende del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Starezax/mamaylm-4b-ua-school-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Gemma 3 (Google): no disponible en la información proporcionada
- Competición Kaggle "Ukrainian school math SLM": no disponible enlace directo en la información proporcionada
- Curso UCU AI (homework 4): no disponible enlace directo en la información proporcionada
