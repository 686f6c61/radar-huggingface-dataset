# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s10

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s10 es un ajuste fino por LoRA del modelo base Qwen/Qwen3.5-0.8B orientado a la tarea de "lectura" dentro de un pipeline de RAG (generación aumentada por recuperación) sobre Wikipedia en japonés. Lo publica el usuario ryusuke8318 y su propósito es devolver, a partir de un contexto de chunks recuperados, un JSON con la respuesta (`answer`) y el identificador del fragmento que la respalda (`chunk_id`).

El modelo parte de la variante "Reader-s3r8", que es un model soup (media elemento a elemento 1/3) de tres ajustes previos (r6, r11 y r8) entrenados con LoRA sobre JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa. Sobre ese punto de partida se aplica un entrenamiento por refuerzo con GRPO (10 pasos, LoRA) cuya recompensa combina al 50 % la coincidencia exacta de la respuesta y al 50 % la coincidencia del chunk_id citado como evidencia.

Es relevante porque ilustra una tendencia práctica: usar modelos muy pequeños (aproximadamente 873 millones de parámetros) y RL de bajo coste para tareas estructuradas de lectura extractiva y atribución de evidencia en un idioma distinto del inglés, donde la latencia y el coste por consulta son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 873.438.784 (según metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tarea | text-generation, conversational |
| Tamaño del repositorio | 1,8 GB |
| Descargas / likes | 396 descargas / 0 likes |
| Fecha de creación / actualización | 24-11-2026 / 27-12-2026 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B (transformer decoder-only, aunque la model card no detalla capas, dimensiones ni mecanismos de atención). El ajuste se realizó mediante LoRA con fusión posterior de pesos sobre el checkpoint base. La etapa rl6-s10 continúa el entrenamiento por refuerzo de una iteración previa (rl5) empleando GRPO durante 10 pasos; la función de recompensa es 0,5 × coincidencia exacta de la respuesta + 0,5 × coincidencia del `chunk_id` de la evidencia.

El punto de partida s3r8 es un model soup de tres modelos ajustados con LoRA sobre Qwen3.5-0.8B: r6 (JSQuAD train, JEMHopQA train y 7.048 preguntas de dos saltos construidas mecánicamente uniendo preguntas de JSQuAD, JaQuAD y auto-wiki-qa con nombres de artículo), r11 (r6 más 3.090 preguntas encadenadas de dos saltos con negativos del mismo artículo pero distinto chunk) y r8 (r6 más preguntas de dos saltos con documentos confusos). Ninguno de los conjuntos de entrenamiento incluye preguntas ni chunks del conjunto de evaluación propio. El formato de entrada coincide con el `answer_prompt` del notebook de participación, y la salida esperada es un JSON con las claves `answer` y `chunk_id`.

## Capacidades

- Generación de texto en japonés orientada a respuesta extractiva sobre contexto recuperado.
- Salida estructurada en JSON con las claves `answer` y `chunk_id`.
- Atribución de evidencia: identifica el chunk que sustenta la respuesta.
- Razonamiento de dos saltos (el entrenamiento incluye preguntas encadenadas de dos pasos).
- Capacidad de descartar documentos confusos o negativos del mismo artículo.
- Modo conversacional declarado en el pipeline del Hub.
- Multilingüismo: limitado al japonés según la etiqueta de idioma.
- No se documentan tool calling, function calling ni uso como agente multi-paso independiente.

## Casos de uso

- Respuesta con citas en un RAG sobre Wikipedia japonesa: el modelo devuelve `answer` y `chunk_id`, lo que permite mostrar al usuario el fragmento exacto que respalda cada afirmación y auditar el resultado.
- Sistemas de control de alucinaciones: al exigir la coincidencia del chunk como parte de la recompensa de RL, el modelo tiende a ceñirse al contexto recuperado, lo que reduce respuestas inventadas en comparación con un generador genérico.
- Preguntas de dos saltos: el entrenamiento con preguntas encadenadas lo hace apto para consultas que requieren combinar información de dos artículos o de dos fragmentos, un caso habitual en bases de conocimiento.
- Búsqueda y verificación documental: dado un conjunto de chunks recuperados, el modelo discrimina entre documentos confusos del mismo artículo (negativos del mismo artículo con distinto chunk) y selecciona el correcto.
- Integración en pipelines de bajo coste: con menos de 900 millones de parámetros, puede desplegarse en GPU consumer o CPU para responder a gran volumen de consultas con latencia baja.
- Evaluación de sistemas de recuperación: como el modelo devuelve el `chunk_id` usado, sirve para medir la calidad del retriever (si el modelo no encuentra evidencia en los chunks, es señal de recuperación deficiente).
- Normalización de salida para automatización: al emitir JSON con contrato fijo (`answer`, `chunk_id`), encaja en pipelines downstream sin postprocesado complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ~873 M de parámetros): aproximadamente 1,8-2 GB solo de pesos; en fp16/bf16 alrededor de 2 GB, más overhead de contexto y toolkit.
- En cuantización de 8 bits: aproximadamente 1 GB de pesos; en 4 bits: alrededor de 0,6 GB. El autor no publica versiones cuantizadas propias.
- Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090, etc.) y previsiblemente en GPU integradas con suficiente memoria compartida o en CPU.
- Opciones de despliegue: el formato safetensors es compatible con vLLM, TGI, Transformers y llama.cpp/Ollama previa conversión a GGUF (no se documenta dicha conversión).
- Latencia y throughput: no disponibles; por tamaño del modelo, debería ser muy alta en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s10 | ~873 M | no disponible | RAG lector japonés con cita de evidencia | Apache-2.0 | Hugging Face (396 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~873 M | no disponible | Generación de texto general | Apache-2.0 | Hugging Face |
| JRAG-Reader-s3r8 (punto de partida) | ~873 M | no disponible | RAG lector japonés | Apache-2.0 (heredada) | Hugging Face |
| RRAG-Reader-rl5 (iteración previa) | ~873 M | no disponible | RAG lector japonés | Apache-2.0 (heredada) | Hugging Face |

No hay datos de rendimiento comparativo disponibles para ninguno de los modelos listados.

## Limitaciones y advertencias

- Idioma: la etiqueta declara solo japonés; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Entrenamiento específico: el modelo está diseñado para el formato exacto del `answer_prompt` del notebook del autor; fuera de ese esquema de entrada/salida el rendimiento puede degradarse.
- Riesgo de alucinación: se ha optimizado con una recompensa que premia la coincidencia de la evidencia, pero es un modelo pequeño y no existen medidas publicadas de tasa de error.
- No se documentan sesgos conocidos ni evaluación de robustez.
- Sesgo derivado de los datos: los conjuntos de entrenamiento son extractivos y de estilo Wikipedia; el modelo puede fallar en dominios técnicos o en preguntas abiertas.
- Licencia Apache-2.0 en el modelo, pero los datos de entrenamiento incluyen JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa bajo CC BY-SA 4.0/3.0 (share-alike); conviene revisar la compatibilidad para reutilización comercial que incluya derivados de esos datos.
- El entrenamiento por RL de solo 10 pasos con LoRA es muy ligero; no se informa de curvas de aprendizaje ni de estabilidad.
- Sin cuantizaciones oficiales ni benchmarks; antes de llevarlo a producción conviene evaluarlo con un conjunto propio.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
