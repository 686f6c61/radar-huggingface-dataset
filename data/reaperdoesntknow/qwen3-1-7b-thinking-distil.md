# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de lenguaje de 2.031.739.904 parámetros (~2,03 B, derivado de Qwen3-1.7B) publicado por el usuario de Hugging Face reaperdoesntknow, asociado a Convergent Intelligence LLC (Research Division). Consiste en un ajuste fino supervisado (SFT) del modelo base reaperdoesntknow/Disctil-Qwen3-1.7B orientado a destilar los patrones de razonamiento extendido del profesor Qwen3-30B-A3B-Thinking en un estudiante de 1,7 B.

La propuesta es trasladar a un modelo pequeño de despliegue en el borde (edge) la capacidad de generar cadenas de deliberación largas: reconsideración de hipótesis, backtracking y reevaluación antes de emitir la respuesta final. El entrenamiento se realiza con TRL (SFTTrainer) sobre el conjunto longwriter-6k, con una longitud máxima de secuencia de 4.096 tokens, en precisión BF16 y sobre NVIDIA H100.

Su relevancia práctica reside en que ofrece razonamiento de tipo "thinking" en un tamaño que cabe en GPUs de consumo, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers y text-generation-inference. En el momento de la consulta acumula 2.746 descargas y 1 like en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03 B; el autor indica 1,7 B efectivos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (max position); entrenamiento con 4.096 de longitud máxima de secuencia |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Hidden size | 2.048 |
| Capas | 28 |
| Cabezas de atención | 16 (Q) / 8 (KV), GQA |
| Dimensión de cabeza | 128 |
| Intermediate size | 6.144 |
| Vocabulario | 151.936 |
| Precisión | BF16 |
| Función de activación | SiLU |
| Tamaño del repositorio | 8,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only con atención de clave-valor agrupada (GQA): 16 cabezas de consulta y 8 de clave/valor, dimensión de cabeza de 128, 28 capas, hidden size de 2.048 e intermediate size de 6.144. El vocabulario es de 151.936 tokens, coherente con la familia Qwen3, y la posición máxima soportada es de 40.960 tokens.

El entrenamiento es una destilación por ajuste fino supervisado directo (SFT) mediante TRL (SFTTrainer), no una destilación a nivel de logits. El profesor es Qwen3-30B-A3B-Thinking y el estudiante parte de reaperdoesntknow/Disctil-Qwen3-1.7B. El conjunto principal es longwriter-6k, con muestras de generación de formato largo que conservan cadenas de razonamiento extendidas; las etiquetas del Hub mencionan además dos datasets de cadena de pensamiento (0xZee/dataset-CoT-Differential-Equations-636 y 0xZee/dataset-CoT-Linear-Algebra-667), aunque la model card no detalla su peso en el entrenamiento. Se usó una longitud máxima de secuencia de 4.096 tokens, precisión BF16 y GPU NVIDIA H100.

La decisión de usar SFT directo en lugar de KD a nivel de logits se justifica por la naturaleza de la señal: el valor está en la estructura de la generación (cómo el profesor plantea, reconsidera y resuelve), no solo en las probabilidades del token final. El autor remite a TopologicalQwen para la variante con pipeline de destilación completo (descomposición BV, detección de saltos y ordenación curricular).

## Capacidades

- Generación de texto conversacional con plantilla de chat (apply_chat_template).
- Razonamiento extendido en modo "thinking": el modelo tiende a deliberar antes de responder, con cadenas largas de razonamiento.
- Razonamiento matemático y de ecuaciones diferenciales y álgebra lineal, por los datasets CoT referenciados en las etiquetas.
- Generación de texto de formato largo, derivada del entrenamiento sobre longwriter-6k.
- Soporte de conversaciones multi-turno mediante el formato de mensajes de Qwen3.
- Compatibilidad con text-generation-inference y endpoints compatibles del Hub.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente de razonamiento en el borde: desplegar el modelo en una GPU de consumo o en un portátil para resolver problemas de matemáticas y lógica paso a paso, aprovechando su tendencia a deliberar antes de responder y su ventana de 40.960 tokens.
- Generación de explicaciones técnicas largas: redactar tutoriales o documentación con desarrollo argumental extenso, dado el entrenamiento sobre longwriter-6k y la recomendación de permitir hasta 1.024-2.048 tokens nuevos.
- Resolución de problemas de ecuaciones diferenciales y álgebra lineal en entornos educativos: el modelo se ajustó con datasets de cadena de pensamiento de esas materias, por lo que puede mostrar el desarrollo intermedio además del resultado.
- Componente de un pipeline de destilación o investigación: servir como estudiante de referencia para comparar métodos de destilación (SFT directo frente a KD a nivel de logits o pipelines topológicos) dentro de la colección DistilQwen.
- Generación aumentada por recuperación (RAG) sobre documentos largos: la ventana de 40.960 tokens permite incluir contexto extenso, aunque el entrenamiento se limitó a 4.096 tokens de secuencia, por lo que conviene validar el comportamiento más allá de ese umbral.
- Prototipado rápido de aplicaciones conversacionales: integrarlo con transformers o text-generation-inference para pruebas de concepto con coste de inferencia bajo, gracias a sus ~2 B de parámetros.
- Evaluación comparativa de modelos pequeños con capacidad de razonamiento: usarlo como línea base de 1,7 B frente a modelos densos de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2,03 B × 2 bytes), más caché KV y overhead; en la práctica, del orden de 6-8 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1-1,2 GB. No se distribuyen pesos cuantizados en el repositorio (solo safetensors en BF16).
- GPU recomendadas: NVIDIA H100 (usada en el entrenamiento); para inferencia son suficientes GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en BF16 para contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en BF16 para contextos moderados, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference y endpoints compatibles del Hub. No se mencionan vLLM, llama.cpp ni Ollama en la información disponible, aunque al ser un Qwen3 estándar en safetensors deberían ser aplicables con las herramientas habituales de conversión.
- Latencia y throughput estimados: no disponibles.
- Nota de contexto: aunque la posición máxima es de 40.960 tokens, el entrenamiento se hizo con secuencias de hasta 4.096 tokens; el uso con contextos muy superiores a 4.096 no está validado por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | ~2,03 B (1,7 B efectivos) | 40.960 tokens (entrenado a 4.096) | SFT de destilación desde Qwen3-30B-A3B-Thinking | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | ~2,03 B | 40.960 tokens (según familia Qwen3) | Modelo base de la familia | Apache 2.0 | Hugging Face |
| TopologicalQwen (misma colección) | ~2,03 B | No disponible | Pipeline TKD completo con descomposición BV | No disponible | Hugging Face |
| Qwen3-1.7B-Coder-Distilled-SFT (misma colección) | ~2,03 B | No disponible | Destilación desde profesor Coder, descomposición jerárquica | No disponible | Hugging Face |
| DiStil-Qwen3-1.7B-uncensored (misma colección) | ~2,03 B | No disponible | Destilación sin censura informada por DISC | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a estas alternativas.

## Limitaciones y advertencias

- Riesgo de bucles de razonamiento: el propio autor recomienda repetition penalty de 1,1-1,2 para evitar que el modelo quede atrapado en repeticiones durante generaciones largas.
- Longitud de entrenamiento limitada a 4.096 tokens: aunque la posición máxima es de 40.960, el comportamiento con contextos muy largos no está validado y puede degradarse.
- Sesgos: no se documentan sesgos específicos; al derivar de Qwen3 y de datos de destilación, hereda los sesgos del profesor y de los datasets empleados (longwriter-6k y los datasets CoT de matemáticas).
- Alucinación: no hay evaluación publicada de tasas de alucinación ni benchmarks que respalden la fiabilidad factual.
- Idiomas: no se especifican los idiomas soportados; el vocabulario de 151.936 tokens es el de Qwen3, pero no hay confirmación explícita del rendimiento multilingüe tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (longwriter-6k y los datasets de 0xZee) antes de un despliegue comercial.
- Modelo de nicho con muy poca validación externa: 1 like y 2.746 descargas en el Hub, sin benchmarks ni evaluaciones independientes publicadas.
- La model card está incompleta en la sección de metodología (el texto se corta en "Full method"), por lo que faltan detalles del procedimiento de destilación.
- Etiquetas think: el modelo hereda la tendencia del profesor a razonar antes de responder; en producción hay que presupuestar tokens adicionales para esas cadenas y decidir si se muestran o se ocultan al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo base: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
- Dataset CoT Differential Equations: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset CoT Linear Algebra: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
