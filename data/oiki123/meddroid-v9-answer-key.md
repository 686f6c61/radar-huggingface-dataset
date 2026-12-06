# Oiki123/meddroid-v9-answer-key

## Resumen

MedDroid-v9-answer-key es un ajuste fino (fine-tune) del modelo médico MedDroid-v9, que a su vez es una LoRA sobre MedGemma-4B-it. Lo desarrolla Touko Ursin (usuario Oiki123 en Hugging Face) en el contexto de un hackathon de razonamiento clínico, y su propósito es generar una "segunda opinión" estructurada en JSON ante un caso clínico: un diagnóstico diferencial con códigos ICD-10-CM y preguntas o pruebas recomendadas. El modelo parte de la arquitectura de MedGemma-4B-it (transformer denso de aproximadamente 3.880 millones de parámetros) y se distribuye cuantizado en Q4_K_M GGUF, con un tamaño de repositorio de 2,5 GB.

La innovación del proyecto es metodológica: en lugar de entrenar con anotaciones humanas, se mostraron 1.341 informes de casos publicados (split de entrenamiento de MedCaseReasoning) al propio MedDroid-v9 junto con el razonamiento y el diagnóstico confirmado como notas privadas, y se filtraron las respuestas que situaban el diagnóstico confirmado en primera posición, citaban el texto del caso, usaban códigos ICD-10-CM válidos y limitaban la probabilidad máxima al 75%. El resultado fueron 1.458 ejemplos de entrenamiento con los que se siguió entrenando la LoRA (1 época, LR 5e-5), se fusionó en MedGemma-4B-it en 16 bits y se cuantizó a Q4_K_M.

Es relevante ahora porque demuestra un ciclo de destilación de razonamiento clínico sobre un modelo base abierto de 4B que cabe en 8 GB de RAM y se ejecuta offline con llama.cpp u Ollama, lo que abarata enormemente el despliegue de asistentes de apoyo a la decisión. No obstante, las propias métricas del autor (Top-1 del 25,5% en 200 casos de test abiertos) sitúan al modelo lejos de un uso clínico real y lo enmarcan como herramienta de apoyo para profesionales cualificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de MedGemma-4B-it, familia Gemma) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el autor sugiere `-c 8192` al lanzar llama-server |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base se fusiono en 16 bits antes de cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (terminos de Google Health AI Developer Foundations, aplicables por MedGemma); las anadidos de MedDroid son libres para investigacion y uso no comercial |
| Formato de pesos | GGUF (repo de 2,5 GB); el modelo base se distribuye en safetensors de 16 bits |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de MedGemma-4B-it, un modelo médico de Google construido sobre la familia Gemma con aproximadamente 3,88 mil millones de parámetros. Sobre esa base, MedDroid-v9 aplica una LoRA que este fine-tune continúa entrenando con un conjunto de datos sintético generado por el propio modelo: 1.341 informes de casos de MedCaseReasoning (split de entrenamiento, licencia MIT) se pasaron por MedDroid-v9 junto con el razonamiento del autor y el diagnóstico confirmado como notas privadas, y se filtraron las respuestas que cumplían cinco criterios (diagnóstico confirmado en primera posición, fundamentación en el texto del caso, códigos ICD-10-CM reales y coherentes con el nombre del diagnóstico, no mencionar las notas y tope del 75% en la probabilidad superior). El filtro dejó 1.458 ejemplos (785 diferenciales y 673 respuestas a preguntas o pruebas).

El entrenamiento consistió en una época adicional de la LoRA sobre esos ejemplos usando únicamente el prompt plano de Second Opinion, con tasa de aprendizaje 5e-5. Después se fusionó en MedGemma-4B-it en 16 bits y se cuantizó a Q4_K_M. No se usaron otros modelos ni casos de test en el proceso. La innovación técnica destacable es este esquema de "answer key" autogenerada: el modelo aprende de sus propias salidas ya validadas por un filtro determinista, lo que reduce el coste de anotación clínica a cambio de heredar los sesgos del modelo profesor. No consta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto clínico estructurado en JSON para el formato Second Opinion (diagnóstico diferencial, probabilidades y códigos ICD-10-CM).
- Razonamiento diagnóstico sobre casos clínicos: ordena hipótesis, las fundamenta en el texto del caso y limita la probabilidad superior al 75%.
- Sugerencia de preguntas y pruebas diagnósticas adicionales (673 de los ejemplos de entrenamiento son de este tipo).
- Codificación clínica con ICD-10-CM: el entrenamiento filtra por códigos reales y coherentes con el nombre del diagnóstico.
- Conversación multi-turno (tag `conversational` en Hugging Face), aunque el uso documentado es de prompt único.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no documentado; el flujo es de una sola llamada con prompt fijo.
- Modo thinking explícito: no documentado; la model card no menciona etiquetas think.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Apoyo a la decisión clínica en consulta: un médico introduce el caso y el modelo devuelve un diferencial priorizado con códigos ICD-10-CM, útil como checklist de hipótesis a descartar antes de cerrar el diagnóstico. Es adecuado por su formato JSON validable y su bajo coste de ejecución offline.
- Codificación clínica asistida: el modelo propone códigos ICD-10-CM para el diagnóstico principal, con una tasa de códigos inexistentes del 3,0% según el autor, lo que permite usarlo como primer borrador que un codificador humano revisa.
- Formación médica y simulación de casos: al ejecutarse en 8 GB de RAM con Ollama o llama.cpp, sirve para desplegar un tutor de razonamiento diferencial en portátiles de estudiantes sin conexión ni coste de API.
- Investigación en razonamiento clínico: el notebook del autor documenta entrenamiento, exportación y evaluación, lo que facilita reproducir el pipeline de destilación con otros conjuntos de casos.
- Triaje documental en entornos con restricciones de privacidad: al ser un modelo local de 2,5 GB, permite procesar notas clínicas sin enviarlas a servicios en la nube, requisito habitual en hospitales.
- Generación de preguntas y pruebas diagnósticas: el modelo produce listas de preguntas o tests recomendados para completar la historia clínica, aprovechable en sistemas de anamnesis guiada.
- Evaluación comparativa de modelos médicos: sirve como baseline abierto y reproducible para medir Top-1 y Top-5 en tareas de diagnóstico diferencial con el harness del hackathon.

## Benchmarks y rendimiento

Resultados publicados por el autor en 200 casos de test abiertos (mismo harness, prompts, muestreo y validador):

| Metrica | MedDroid-v9 | Este modelo |
|---|---|---|
| Top-1 (acierto en primera posición) | 21,0% | 25,5% |
| Top-5 | 40,5% | 40,5% |
| Respuestas con problemas de formato (validate()) | 81 | 16 |
| Diagnóstico principal con código ICD-10 no existente | 10,5% | 3,0% |
| Diagnóstico de trabajo erróneo detectado (n=51) | 2,0% | 23,5% |
| Diagnóstico de trabajo correcto respaldado (n=49) | 65,3% | 42,9% |

El autor señala que la mejora en Top-1 supone 9 casos netos (17 ganados, 8 perdidos) y que con n=200 no es estadísticamente significativa (McNemar p = 0,11). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que el GGUF Q4_K_M de 2,5 GB funciona con 8 GB de RAM; en GPU, la inferencia completa en Q4_K_M requiere aproximadamente 3-4 GB de VRAM, más overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090); para mayor throughput, A100 o H100 con vLLM si se convierte a formato compatible.
- Cabe en GPU consumer: sí, en RTX 3060/4060 y superiores; también en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server -m meddroid-v9-answerkey.Q4_K_M.gguf -c 8192`), Ollama; vLLM y TGI requerirían pesos en safetensors no incluidos en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MedDroid-v9-answer-key | 3,88B | no disponible (uso sugerido 8192) | health-ai-developer-foundations | GGUF Q4_K_M | Top-1 25,5% en 200 casos; especializado en Second Opinion JSON |
| MedDroid-v9 (base) | 3,88B (LoRA sobre MedGemma-4B-it) | no disponible | misma familia | safetensors/LoRA | Top-1 21,0%; mejor soporte de diagnóstico de trabajo correcto (65,3%) |
| MedGemma-4B-it | 3,88B | no disponible en la informacion | Health AI Developer Foundations | safetensors | Modelo base médico de Google; sin fine-tune específico de diferencial |
| MedGemma-27B-it | 27B | no disponible en la informacion | Health AI Developer Foundations | safetensors | Variante mayor de la misma familia; requiere hardware muy superior |

No se dispone de datos de benchmarks comparables de MedGemma-4B-it o MedGemma-27B-it en la información proporcionada.

## Limitaciones y advertencias

- El 27% de las respuestas repiten un mismo diagnóstico en varias filas del diferencial (frente al 3,5% de MedDroid-v9), lo que degrada la utilidad práctica del listado.
- El modelo respalda menos a menudo un diagnóstico de trabajo correcto: 42,9% frente al 65,3% del modelo anterior, un retroceso claro en esa métrica.
- La mejora en Top-1 no es estadísticamente significativa (p = 0,11 con n = 200); las cifras proceden de un único conjunto de test abierto, no de pacientes reales.
- Riesgo de alucinación clínica: aunque la tasa de códigos ICD-10 inexistentes baja al 3,0%, sigue habiendo códigos inventados y diagnósticos no fundamentados en el texto del caso.
- Solo soporta inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La licencia health-ai-developer-foundations impone términos de Google para MedGemma; los añadidos de MedDroid son libres solo para investigación y uso no comercial, por lo que el uso comercial requiere revisión legal.
- Es una herramienta de apoyo a la decisión para médicos cualificados, no un sistema de diagnóstico autónomo; no debe usarse sin supervisión clínica.
- El entrenamiento se basa en salidas autogeneradas y filtradas del propio modelo, lo que puede amplificar sesgos del modelo profesor y de la distribución de los informes de caso de MedCaseReasoning.
- No hay información sobre tool calling, agentes o modo thinking, lo que limita su integración en pipelines complejos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oiki123/meddroid-v9-answer-key
- Modelo base (LoRA): https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Notebook de entrenamiento, exportación y evaluación: https://www.kaggle.com/code/toukoursin/meddroid-v9-taught-by-its-own-answer-key
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
