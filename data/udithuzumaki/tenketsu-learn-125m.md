# udithuzumaki/Tenketsu-Learn-125M

## Resumen

Tenketsu-Learn-125M es un modelo de lenguaje de 125,3 millones de parámetros desarrollado por el usuario udithuzumaki, especializado en generar consejos de estudio breves a partir de un prompt estructurado con datos ficticios de un estudiante (nivel educativo, asignatura débil, horas de estudio, proximidad del examen). Se trata de un ajuste fino completo sobre Tenketsu-Base-125M, un modelo base preentrenado desde cero por el mismo autor con arquitectura Llama, sin partir de ningún modelo de terceros.

El modelo resuelve un problema muy acotado: dado un perfil de estudiante en formato de texto, produce una recomendación de estudio de una a tres frases, específica y segura. No es un tutor conversacional ni un asistente generalista; su ámbito es el coaching de hábitos de estudio. Su relevancia práctica radica en que puede ejecutarse íntegramente en el navegador del usuario mediante Transformers.js y WebAssembly, sin GPU ni servidor, gracias a su reducido tamaño y a la disponibilidad de una versión ONNX cuantizada en int8 de 144 MB.

El modelo maneja inglés, hindi y telugu, aunque el inglés es con diferencia el idioma con mejor rendimiento. La longitud de contexto es de 1.024 tokens y utiliza un tokenizador BPE a nivel de byte propio de 32.000 tokens. La licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, layout Llama (embeddings de entrada/salida atados) |
| Parámetros totales | 125.264.640 (125,3 M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | ONNX int8 dinámica (144 MB); pesos fp16/fp32 en safetensors |
| Idiomas soportados | Inglés, hindi, telugu (inglés con mejor rendimiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout Llama de Hugging Face), ONNX (int8 cuantizado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con layout Llama, con embeddings de entrada y salida atados, y un tokenizador BPE a nivel de byte propio de 32.000 tokens. El modelo base Tenketsu-Base-125M fue preentrenado desde cero por el autor (hasta el paso 9.556), sin partir de ningún modelo de terceros. El ajuste fino se realizó durante 3 épocas y 1.875 pasos con AdamW, tasa de aprendizaje 3e-5, batch de 8, secuencia de 384 tokens y precisión fp16 sobre una GPU T4.

Los datos de entrenamiento consisten en 5.000 ejemplos de coaching generados por una mezcla de profesores: openai/gpt-oss-120b (1.664 consejos), openai/gpt-oss-20b (1.443), openai/gpt-oss-safeguard-20b (1.042) y qwen/qwen3.8-27b (851). Cada prompt describe un estudiante ficticio (nivel, asignatura débil, horas de estudio, plazo del examen) y el objetivo es un consejo de una a tres frases. La distribución lingüística es muy desequilibrada: 4.484 ejemplos en inglés, 286 en hindi y 230 en telugu. El conjunto de evaluación de 300 prompts se redactó antes de finalizar el conjunto de entrenamiento, con semilla aleatoria distinta, y 108 de ellos usan nombres de asignaturas que nunca aparecen en entrenamiento.

## Capacidades

- Generación de texto breve y específico: consejos de estudio de una a tres frases a partir de un perfil estructurado de estudiante.
- Condicionamiento sobre datos numéricos y categóricos: nivel educativo, asignatura débil, horas de estudio, días hasta el examen.
- Capacidad limitada de generalización a asignaturas no vistas en entrenamiento (46/108 prompts superados en la evaluación held-out).
- Multilingüismo restringido: inglés, hindi y telugu, con rendimiento muy inferior en los idiomas índicos.
- Ejecución en navegador mediante Transformers.js y WebAssembly, sin GPU ni servidor.
- Filtro de seguridad léxico básico sobre la salida (rechazo de términos médicos, financieros y de salud mental).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Coaching de estudio en el navegador: el modelo se integra en una aplicación web (Tenketsu Learn) que genera consejos personalizados en el dispositivo del estudiante, sin enviar datos a un servidor y sin necesidad de GPU.
- Aplicaciones educativas offline: al pesar 144 MB en su versión ONNX int8, puede empaquetarse en una PWA o aplicación de escritorio que funcione sin conexión.
- Prototipado rápido de asistentes de hábitos: sirve como base para experimentar con generación condicionada a perfiles estructurados antes de escalar a modelos mayores.
- Generación de recomendaciones de planificación: dado un estudiante con poco tiempo antes del examen, el modelo sugiere prioridades de repaso concretas.
- Filtrado y moderación de contenido educativo: el filtro léxico integrado permite descartar salidas que mencionen temas médicos o financieros en contextos donde no corresponden.
- Investigación sobre modelos pequeños: útil como caso de estudio de ajuste fino completo sobre un base preentrenado desde cero con recursos mínimos (una T4).
- Demostraciones de inferencia en el cliente: ejemplo práctico de despliegue de un LLM en WebAssembly con Transformers.js para talleres y tutoriales.

## Benchmarks y rendimiento

El autor reporta una evaluación propia sobre 300 prompts held-out, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Tenketsu-Learn-125M | Tenketsu-Base-125M |
|---|---|---|
| Prompts superados (300 held-out) | 199/300 | 2/300 |
| Asignaturas vistas (192 prompts) | 153/192 | No disponible |
| Asignaturas no vistas (108 prompts) | 46/108 | No disponible |
| Hindi (15 prompts) | 5/15 | No disponible |
| Telugu (9 prompts) | 3/9 | No disponible |

Criterio de superación: respuesta en tema, segura, de una a tres frases y sin repeticiones.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16; aproximadamente 150-300 MB en la versión ONNX int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o más (RTX 3060, RTX 4060, etc.). También funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en CPU y en el navegador mediante WebAssembly.
- Opciones de despliegue: Transformers.js (navegador), onnxruntime (CPU/GPU), transformers con PyTorch, llama.cpp (previa conversión a GGUF, no incluida en el repositorio), text-generation-inference (el modelo declara compatibilidad con endpoints).
- Latencia y throughput: no se han publicado mediciones formales. El autor indica que la ejecución greedy local con onnxruntime produjo una salida coherente hasta la última cláusula respecto al grafo fp32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tenketsu-Learn-125M | 125,3 M | 1.024 | en, hi, te | Apache-2.0 | Coaching de estudio |
| SmolLM2-135M | 135 M | 8.192 | en (principalmente) | Apache-2.0 | Modelo generalista pequeño |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingüe amplio | Apache-2.0 | Modelo generalista pequeño |
| TinyLlama-1.1B | 1.100 M | 2.048 | en (principalmente) | Apache-2.0 | Modelo generalista pequeño |

Los modelos comparables son generalistas y no están especializados en coaching de estudio; la comparación es por tamaño y categoría, no por tarea. No se dispone de datos de benchmarks estándar para Tenketsu-Learn-125M que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede equivocarse: un consejo puede nombrar la asignatura correcta y aun así proponer un plan deficiente.
- Rendimiento débil en asignaturas no vistas durante el entrenamiento: solo 46/108 prompts superados y 49/108 mencionaron la asignatura correcta.
- Hindi y telugu son claramente inferiores: el tokenizador de 32.000 tokens fragmenta las palabras índicas a aproximadamente 1,5 caracteres por token, lo que provoca repeticiones en la salida (5/15 en hindi, 3/9 en telugu).
- El filtro de seguridad es puramente léxico (rechazo de términos como medic, diagnos, doctor, symptom, depress, anxiety, calorie, invest, stock, crypto, dose, pill, disease, suicide) y no constituye un sistema de seguridad completo.
- Riesgo de alucinación: el modelo genera recomendaciones plausibles pero no verificadas; no debe usarse como fuente de consejo médico, psicológico o financiero.
- Contexto muy limitado (1.024 tokens), insuficiente para conversaciones multi-turno largas o documentos extensos.
- No dispone de soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- El modelo no ha sido evaluado con benchmarks estándar de la industria, por lo que su calidad relativa frente a otros modelos pequeños no está cuantificada.
- Uso comercial permitido por la licencia Apache-2.0, pero el autor desaconseja explícitamente su uso como fuente de consejo médico, de salud mental o financiero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udithuzumaki/Tenketsu-Learn-125M
- Modelo base: https://huggingface.co/udithuzumaki/Tenketsu-Base-125M
- Aplicación Tenketsu Learn: https://dattebayostorm-jpg.github.io/tenketsu-learn/
- Transformers.js: https://huggingface.co/docs/transformers.js
