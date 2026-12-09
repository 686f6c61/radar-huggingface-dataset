# Oiki123/meddroid-v9-answer-key

## Resumen

MedDroid-v9-answer-key es un ajuste fino por destilación de MedDroid-v9, un adaptador LoRA sobre MedGemma-4B-it orientado a apoyo a la decisión clínica. Lo desarrolla Touko Ursin (usuario Oiki123) en el contexto de un hackathon, y su propósito es generar segundas opiniones estructuradas en JSON sobre casos clínicos: diagnóstico diferencial, códigos ICD-10, probabilidades y pruebas recomendadas. El modelo resuelve el problema de la baja calidad formal de las respuestas del modelo original, que producía formatos inválidos y códigos ICD-10 inexistentes con frecuencia.

Técnicamente es un transformer decoder-only de 3.880 millones de parámetros (base MedGemma-4B-it), distribuido como LoRA fusionado en 16 bits y cuantizado a Q4_K_M GGUF (2,5 GB). El entrenamiento consistió en destilar 1.458 ejemplos generados por el propio MedDroid-v9 a partir de 1.341 informes de casos publicados (MedCaseReasoning), con una limpieza posterior de los objetivos y una mezcla de pesos entre el adaptador original y el estudiante.

Su relevancia es doble: por un lado, documenta de forma inusualmente transparente el proceso de destilación y sus resultados (incluidos los negativos); por otro, muestra las limitaciones prácticas de este tipo de ajustes en dominios médicos, donde las métricas de formato mejoran pero la capacidad de razonamiento clínico no necesariamente lo hace. La licencia es la de Google Health AI Developer Foundations, con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MedGemma-4B-it, familia Gemma 3) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el autor recomienda `-c 8192` en llama-server |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en safetensors y pesos 16 bits fusionados |
| Idiomas soportados | ingles (en) |
| Licencia | health-ai-developer-foundations (Google Health AI Developer Foundations); las aportaciones propias de MedDroid son libres solo para investigacion y uso no comercial |
| Formato de pesos | safetensors (adaptador `lora-final/`, `step2-unmixed/`) y GGUF (`meddroid-v9-answerkey.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de MedGemma-4B-it, un transformer decoder-only de la familia Gemma 3 con 3.880 millones de parámetros, sobre el que MedDroid-v9 aplica un LoRA. El proceso de este modelo es una destilación en cuatro pasos: primero, MedDroid-v9 genera respuestas JSON para 1.341 informes de casos del split de entrenamiento de MedCaseReasoning (MIT), usando como notas privadas el razonamiento de los autores y el diagnóstico confirmado. Segundo, esas respuestas se limpian: se reordena el diagnóstico confirmado a primera posición, se sustituyen códigos ICD-10 inexistentes por el código CMS ICD-10-CM 2026 más cercano, se reescriben las probabilidades para que la máxima quede entre el 35 % y el 75 %, se eliminan hechos no presentes en el caso y se descartan respuestas que mencionan las notas, quedando 1.458 ejemplos (785 diferenciales, 673 respuestas a preguntas y pruebas). Tercero, se entrena el LoRA estudiantil con solo el prompt plano de Second Opinion durante una época con LR 5e-5 (guardado en `step2-unmixed/`). Cuarto, se mezclan los pesos: dW = 0,5·dW(MedDroid-v9) + 0,5·dW(estudiante), expresado como un único LoRA de rango 16, fusionado en MedGemma-4B-it de 16 bits y cuantizado a Q4_K_M.

La mezcla responde a un problema observado: el estudiante entrenado en solitario repetía la misma lista de hechos para todos los diagnósticos en 149 de 200 respuestas de test. No se usó ningún otro modelo para escribir o revisar los datos de entrenamiento, y ningún caso de test se empleó en el entrenamiento. No se documenta RLHF ni DPO; el ajuste es supervisado sobre objetivos destilados y corregidos.

## Capacidades

- Generación de segundas opiniones clínicas estructuradas en JSON: diagnóstico diferencial, probabilidades, códigos ICD-10 y pruebas recomendadas.
- Razonamiento clínico sobre casos descritos en texto (viñetas de caso), con soporte para razonamiento multi-paso dentro de una única respuesta.
- Generación de texto y respuestas conversacionales en inglés.
- Evaluación de un diagnóstico de trabajo propuesto por el médico (soporte o no soporte), aunque con rendimiento limitado (ver limitaciones).
- Ejecución local y offline mediante llama.cpp, con compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de cuantización GGUF para despliegue en CPU o GPU de gama baja.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Segunda opinión clínica asistida en entornos de investigación: dado un caso descrito en texto, el modelo genera un diferencial priorizado con probabilidades y pruebas sugeridas, útil para estudiar cómo razonan los modelos sobre casos publicados.
- Formación médica y simulación: los residentes pueden contrastar su propio diferencial con el del modelo sobre viñetas de caso, usando las probabilidades y los códigos ICD-10 como material de discusión (siempre con supervisión docente).
- Evaluación de pipelines de decisión clínica: sirve como baseline reproducible en experimentos de NLP médico, ya que el autor publica las salidas crudas y el harness de evaluación.
- Despliegue local en entornos con restricciones de privacidad: al ejecutarse offline con llama.cpp en 2,5 GB, puede correr en máquinas sin GPU o en portátiles, sin enviar datos de casos a servicios externos.
- Prototipado de asistentes de codificación clínica: genera códigos ICD-10-CM para diagnósticos, útil como paso inicial en herramientas de codificación que después revisa un codificador humano (con la advertencia de que muchos códigos son reales pero incorrectos para el diagnóstico).
- Investigación sobre destilación y calidad de datos: el repositorio documenta paso a paso la generación de la answer key, la limpieza y la mezcla de pesos, lo que lo convierte en un caso de estudio para quienes trabajan en ajuste fino de modelos médicos pequeños.
- Docencia sobre limitaciones de la IA médica: sus resultados negativos documentados (por ejemplo, que no distingue diagnósticos de trabajo correctos de incorrectos) son material útil para enseñar calibración y validación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 200 casos de test abiertos (temperatura 0,2, top_k 40, top_p 0,95, min_p 0,05, Q4_K_M servido con `llama-server`):

| Metrica | MedDroid-v9 | Estudiante solo | Final (mezcla) |
|---|---|---|---|
| Top-1 | 21,0 % | 25,5 % | 25,0 % |
| Top-5 | 40,5 % | 40,5 % | 43,0 % |
| Respuestas con problemas de formato (validate()) | 81 | 16 | 28 |
| Diagnóstico top con categoría ICD-10 inexistente | 10,5 % | 3,0 % | 6,0 % |
| Misma lista de hechos para todos los diagnósticos | 27 | 149 | 40 |
| Mismo diagnóstico listado dos veces | 7 | 54 | 28 |
| Diagnóstico de trabajo erróneo marcado (n=51) | 2,0 % | 23,5 % | 31,4 % |
| Diagnóstico de trabajo correcto respaldado (n=49) | 65,3 % | 42,9 % | 30,6 % |
| Respuestas de diagnóstico de trabajo con problemas de formato (n=100) | 74 | 29 | 52 |

El autor indica que la comparación final frente a MedDroid-v9 en top-1 supone 11 casos ganados y 3 perdidos (McNemar exacto p = 0,06). En los 20 casos del starter, con el harness `meddroid_eval.V9` sin cambios, el modelo final obtiene 40 % top-1 y 50 % top-5, frente al 40 % / 55 % que el starter atribuye a MedDroid-v9; los problemas de formato bajan de 8 a 1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 2,5 GB en disco; la inferencia requiere aproximadamente 3-4 GB de memoria considerando el contexto de 8.192 tokens.
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060, RTX 4090, e incluso en GPUs con 4-6 GB de VRAM con contexto reducido.
- También puede ejecutarse en CPU: el autor publicó un notebook de comprobación en CPU ejecutado por Kaggle sin GPU, lo que confirma viabilidad en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -m meddroid-v9-answerkey.Q4_K_M.gguf -c 8192`), llama-cpp-python (el autor advierte que la wheel CUDA no carga en la imagen actual de Kaggle), y en general cualquier runtime compatible con GGUF. No se documenta soporte verificado para vLLM o TGI con este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 / Top-5 (200 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9-answer-key | 3,88 B | no disponible (recomendado 8.192) | 25,0 % / 43,0 % | Health AI Developer Foundations (no comercial para aportaciones propias) | GGUF y LoRA en Hugging Face |
| MedDroid-v9 (base del ajuste) | 3,88 B | no disponible | 21,0 % / 40,5 % | misma familia | Hugging Face |
| MedGemma-4B-it (modelo base) | 3,88 B | no disponible | no disponible en la informacion | Health AI Developer Foundations | Hugging Face (Google) |

No se dispone de datos comparativos frente a otros modelos médicos de tamaño similar (por ejemplo, variantes de Meditron, BioMistral o Llama-3-Med) en la información proporcionada.

## Limitaciones y advertencias

- No supera de forma consistente al modelo del que parte: en los 20 casos del starter obtiene 40 % top-1 y 50 % top-5 frente al 40 % / 55 % de MedDroid-v9, y la mejora en top-1 sobre 200 casos no alcanza significación estadística (p = 0,06).
- No distingue diagnósticos de trabajo correctos de incorrectos: dice "no soportado" al 41 % de los médicos correctos y al 31 % de los incorrectos, con un veredicto acertado del 31 % frente al 33 % de MedDroid-v9.
- Calibración deficiente: asigna exactamente 60 % al diagnóstico top en 175 de 200 respuestas, un hábito aprendido del tope del 75 % impuesto en la limpieza, no una probabilidad calibrada; en 7 respuestas llega al 80-90 %.
- Códigos ICD-10: aunque la mayoría son reales, solo el 15,6 % encaja con el nombre del diagnóstico top (frente al 12,5 % de MedDroid-v9).
- Menos alertas rojas: solo 13 de 200 respuestas contienen una alerta real no repetida del prompt (MedDroid-v9: 85).
- 24 de 200 respuestas no proponen ninguna prueba (MedDroid-v9: 0) y una respuesta falló por completo.
- Listas de hechos repetidas: 40 respuestas repiten la misma lista para todos los diagnósticos (frente a 27 de MedDroid-v9 y 149 del estudiante solo).
- La mezcla de pesos se decidió tras observar los resultados del estudiante en los mismos 200 casos de test, por lo que las ganancias son optimistas.
- Puede afirmar hechos que el caso contradice; toda respuesta requiere revisión médica.
- Evaluado solo sobre informes de casos publicados, no sobre pacientes reales; es apoyo a la decisión para un médico cualificado, no un diagnóstico.
- Solo inglés; sin soporte multilingüe documentado.
- Licencia restrictiva: se aplican los términos de Google Health AI Developer Foundations (MedGemma); las aportaciones propias son libres solo para investigación y uso no comercial, lo que impide su uso comercial directo sin licencia adicional.
- Riesgo de sesgo y alucinación inherente a un modelo de 3,88 B ajustado sobre datos sintéticos generados por otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oiki123/meddroid-v9-answer-key
- Modelo base del ajuste: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Salidas crudas de evaluación: https://huggingface.co/datasets/Oiki123/meddroid-v9-work
- Notebook de entrenamiento, mezcla, exportación y evaluación: https://www.kaggle.com/code/toukoursin/meddroid-v9-taught-by-its-own-answer-key
- Notebook de comprobación en CPU: https://www.kaggle.com/code/toukoursin/meddroid-v9-answer-key-cpu-check
- Términos de licencia de Google Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
