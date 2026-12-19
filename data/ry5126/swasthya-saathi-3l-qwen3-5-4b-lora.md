# RY5126/swasthya-saathi-3l-qwen3.5-4b-lora

## Resumen

Swasthya Saathi 3L es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario RY5126 y orientado a responder preguntas cotidianas de salud en telugu, hindi y english para usuarios de la India. El modelo no es un modelo fundacional propio: se trata de un ajuste fino de bajo rango (LoRA) que modifica el comportamiento del base para producir respuestas breves (60-150 palabras), con lenguaje sencillo y contextualizadas en el sistema sanitario indio (108, PHC, ASHA worker, ORS, alimentos locales).

Su relevancia radica en el enfoque de seguridad: el adaptador está entrenado para priorizar la derivación a emergencias ante síntomas de bandera roja (dolor torácico, ictus, lactante febril menor de 3 meses, mordedura de serpiente, intoxicación, signos de peligro en el embarazo), responder con cuidado ante ideación suicida derivando a Tele-MANAS 14416, y evitar confirmar diagnósticos o dar dosis de prescripción personalizadas. El entrenamiento se realizó con la plataforma Adaption (invent, adapt, localize) y AutoScientist SFT, con un dataset sintético de aproximadamente 3.000 filas más unas 17.000 de aumento.

El modelo se distribuye como adaptador PEFT en formato safetensors, con licencia Apache 2.0, y requiere cargar el base Qwen/Qwen3.5-4B para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-4B tiene 4B (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Telugu (te), hindi (hi), inglés (en); también romanizado Hinglish y Tenglish según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-4B mediante LoRA. Según la model card, el proceso de construcción tuvo cinco fases: (1) generación de semilla con Adaptive Data Invent (1.000 preguntas y respuestas en inglés sobre 12 subdominios médicos); (2) reescritura con Adaptive Data Adapt y un Blueprint de reglas de seguridad y estilo, con deduplicación y mitigación de alucinaciones (la puntuación de calidad pasó de 7,0 a 8,0, de grado C a B, +14,3 %); (3) localización a telugu e hindi con Adaptive Data Localize (3.000 filas); (4) limpieza descartando filas cuya escritura no coincidía con la de la pregunta (quedaron 2.995 filas: 996 en inglés, 1.000 en telugu y 999 en hindi); y (5) entrenamiento con AutoScientist SFT, LoRA r=16, más unas 17.000 filas de aumento (dominio y general).

La mejor de tres iteraciones usó 2 épocas, LoRA r=64 y tasa de aprendizaje 1e-4. La evaluación AutoScientist reportó una tasa de victoria del 31,3 % frente al base Qwen3.5-4B, con pérdida de evaluación de 0,945 a 0,910. La propia model card señala que el modelo ajustado perdió la mayoría de comparativas cara a cara, posiblemente porque el juez prefiere respuestas más largas y generales del base, mientras que este adaptador está entrenado para respuestas cortas y centradas en seguridad. Las comprobaciones de seguridad y idioma con 60 preguntas held-out estaban pendientes en el momento de la publicación.

## Capacidades

- Generación de texto en telugu, hindi (devanagari) e inglés, más variantes romanizadas como Hinglish y Tenglish.
- Respuestas breves (60-150 palabras) con vocabulario sencillo y contexto indio (108, PHC, ASHA, ORS, alimentos locales).
- Derivación prioritaria a emergencias (108, hospital) ante síntomas de bandera roja: dolor torácico, signos de ictus, lactante febril menor de 3 meses, mordedura de serpiente, intoxicación, signos de peligro en el embarazo.
- Respuesta cuidadosa ante ideación suicida con derivación a Tele-MANAS 14416.
- Restricciones de seguridad entrenadas: no confirmar diagnósticos, no dar dosis de prescripción personalizadas y no aconsejar suspender medicación prescrita.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (la plantilla de chat usa `enable_thinking=False` en el ejemplo de uso).

## Casos de uso

- Orientación sanitaria básica en telugu e hindi: el modelo responde en la escritura de la pregunta con información general sobre fiebre, diarrea, resfriado o higiene, adecuada para población con baja alfabetización sanitaria.
- Derivación a emergencias en triaje informal: ante descripciones de dolor torácico o signos de ictus, el adaptador está entrenado para indicar primero el 108 o acudir al hospital, útil en chatbots comunitarios.
- Apoyo en salud mental de primera línea: ante mensajes de ideación suicida, responde con cuidado y ofrece el número de Tele-MANAS 14416.
- Información sobre salud materno-infantil: responde a dudas sobre embarazo y cuidado de lactantes con señales de alarma y derivación a PHC o ASHA.
- Educación sanitaria en entornos rurales: respuestas cortas y en lenguaje sencillo sobre ORS, nutrición local y prevención, integrables en aplicaciones de bajo ancho de banda.
- Primer contacto en líneas de atención no clínica: como capa de respuesta inicial en servicios de información sanitaria, siempre con aviso de que no es consejo médico.
- Evaluación de sistemas de seguridad en LLM sanitarios: el adaptador y su pipeline de evaluación por reglas sirven como caso de estudio reproducible para investigar comportamiento seguro en modelos pequeños multilingües.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| AutoScientist win rate vs. Qwen3.5-4B | 31,3 % (mejor de 3 iteraciones) |
| Pérdida de evaluación | 0,945 → 0,910 |
| Calidad Adaption (Blueprint) | 7,0 → 8,0 (grado C → B, +14,3 %) |
| Evaluación held-out (60 preguntas, reglas) | Pendiente en el momento de la publicación |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargar el base Qwen3.5-4B en precisión automática se requiere aproximadamente el espacio de un modelo de 4B (del orden de 8-10 GB en fp16/bf16, menos con cuantización de 4 bits), más el pequeño adaptador LoRA (repo de 0,4 GB).
- GPU recomendadas: no especificadas por el autor; un modelo de 4B cabe en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090, 3090 y similares con al menos 8-10 GB de VRAM; no se documenta prueba concreta.
- Opciones de despliegue: el ejemplo oficial usa transformers + peft (`PeftModel.from_pretrained` con `AutoModelForImageTextToText`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swasthya Saathi 3L (adaptador LoRA) | Base 4B + LoRA | No disponible | Salud cotidiana en te/hi/en, seguridad primero | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista multilingüe | No disponible en la información | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (salud multilingüe en lenguas indias) en los datos proporcionados.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos: generados por LLM, reescritos por reglas y traducidos automáticamente; ningún clínico los ha revisado.
- Las respuestas en telugu y hindi son traducciones de las semillas en inglés, por lo que la reescritura del Blueprint solo afectó a las filas en inglés.
- Las preguntas en código mezclado romanizado son raras en el entrenamiento (aproximadamente el 1 %).
- El conjunto de test held-out es pequeño (60 preguntas) y se puntúa con reglas (detección de escritura, palabras clave de derivación en los primeros 300 caracteres, patrones de dosis); son proxies, no una evaluación clínica.
- El modelo no es un dispositivo de diagnóstico ni de triaje y no debe usarse como tal; la propia model card incluye un aviso de "no es consejo médico".
- Riesgo de alucinación inherente a un ajuste LoRA sobre un modelo de 4B con datos sintéticos; el autor aplicó mitigación durante la fase de adaptación, pero no se han publicado métricas held-out.
- El rendimiento frente al base fue inferior en la evaluación AutoScientist (31,3 % de victorias), lo que sugiere compromisos entre brevedad/seguridad y calidad general.
- Licencia Apache 2.0 permite uso comercial, pero el uso en contextos sanitarios reales exige validación clínica independiente y supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/RY5126/swasthya-saathi-3l-qwen3.5-4b-lora
- Dataset: https://huggingface.co/datasets/RY5126/swasthya-saathi-3l-health-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
