# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de lenguaje de 2.031.739.904 parámetros (1,7B efectivos) desarrollado por Convergent Intelligence LLC (Research Division) y publicado en Hugging Face por el usuario reaperdoesntknow. Se trata de un destilado por supervisión (SFT) del profesor Qwen3-30B-A3B-Thinking, un modelo MoE de 30B totales con 3B activos, cuya característica diferencial es la generación de cadenas de razonamiento extendidas antes de emitir una respuesta. El objetivo del modelo es comprimir ese comportamiento deliberativo en un estudiante de 1,7B que pueda ejecutarse en hardware de gama media.

El modelo parte del checkpoint reaperdoesntknow/Disctil-Qwen3-1.7B y se entrena sobre el dataset longwriter-6k, complementado con los datasets de CoT de 0xZee sobre ecuaciones diferenciales y álgebra lineal. La arquitectura es un transformer decoder-only Qwen3ForCausalLM con 28 capas, hidden size de 2048, GQA con 16 cabezas de consulta y 8 de clave/valor, y una ventana de contexto máxima de 40.960 tokens.

Su relevancia actual radica en la demanda de modelos pequeños con capacidad de razonamiento explícito para despliegues en el edge y en entornos con recursos limitados. Con 2.668 descargas y licencia Apache 2.0, es el modelo más descargado del portfolio DistilQwen del autor, lo que sugiere un interés práctico por variantes de 1,7B que preserven trazas de pensamiento largas sin requerir GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (max position); entrenado con 4.096 de secuencia máxima |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estándar de transformers (BF16 en origen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Hidden size | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension de cabeza | 128 |
| Intermediate size | 6144 |
| Vocabulario | 151.936 |
| Activacion | SiLU |
| Precision de entrenamiento | BF16 |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Qwen3, con 28 capas, hidden size de 2048, FFN intermedio de 6144 y atención con grouped-query attention (16 cabezas de consulta frente a 8 de clave/valor, dimensión de cabeza 128). El vocabulario es de 151.936 tokens y la posición máxima soportada es de 40.960 tokens, aunque el entrenamiento se realizó con una longitud de secuencia máxima de 4.096 tokens. Los pesos se distribuyen en BF16 y el repositorio ocupa 8,1 GB.

El entrenamiento consistió en un SFT directo mediante TRL (SFTTrainer) sobre NVIDIA H100, tomando como profesor Qwen3-30B-A3B-Thinking y como estudiante Qwen3-1.7B. El dataset principal es longwriter-6k, con muestras de generación long-form que preservan cadenas de razonamiento extendidas, complementado con los datasets de CoT de 0xZee sobre ecuaciones diferenciales (636 ejemplos) y álgebra lineal (667 ejemplos). El autor indica explícitamente que se optó por SFT directo en lugar de knowledge distillation a nivel de logits, porque la señal relevante reside en la estructura de la generación (cómo el profesor aborda, reconsidera y resuelve) y no solo en las probabilidades del token final. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional y long-form, con soporte de plantilla de chat mediante `apply_chat_template`.
- Razonamiento extendido: hereda del profesor Thinking la tendencia a deliberar antes de responder, incluyendo backtracking y reevaluación de hipótesis.
- Razonamiento matemático y científico aplicado, reforzado por los datasets de CoT de ecuaciones diferenciales y álgebra lineal.
- Generación de cadenas de pensamiento largas (hasta 2.048 tokens nuevos recomendados en las guías de generación).
- Soporte de conversaciones multi-turno a través de la plantilla de chat de Qwen3.
- Capacidad de generación long-form gracias al entrenamiento sobre longwriter-6k.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explícitamente; el razonamiento multi-paso se infiere del comportamiento Thinking, pero no hay confirmación en la model card.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Razonamiento matemático en el edge: el modelo puede resolver problemas de álgebra lineal y ecuaciones diferenciales paso a paso, gracias al entrenamiento específico con los datasets CoT de 0xZee, en dispositivos con recursos limitados donde no cabe un modelo de 30B.
- Tutor educativo con explicaciones razonadas: su tendencia a deliberar antes de responder lo hace adecuado para generar explicaciones didácticas que muestren el proceso de resolución, no solo el resultado, en plataformas de aprendizaje automático.
- Generación de documentación técnica long-form: el entrenamiento sobre longwriter-6k le permite producir textos extensos y estructurados, útil para manuales, informes o artículos técnicos con contexto de hasta 4.096 tokens de entrenamiento.
- Asistente de análisis con contexto medio: con 40.960 tokens de posición máxima, puede procesar documentos largos en tareas de resumen o extracción, aunque conviene validar el rendimiento más allá de los 4.096 tokens vistos en entrenamiento.
- Prototipado rápido de pipelines de razonamiento: al ser un modelo de 1,7B con licencia Apache 2.0, sirve para validar arquitecturas de agentes o cadenas de razonamiento antes de escalar a modelos mayores.
- Despliegue en entornos con GPU de consumo: su tamaño permite ejecución en GPUs de gama media (ver sección de hardware), adecuado para demos, investigación académica y aplicaciones de escritorio.
- Generación de código asistida: aunque no es la variante Coder del portfolio, puede emplearse para tareas de programación sencillas con razonamiento previo, siempre que se validen los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2,03B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 5 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,1 GB para pesos; en 4 bits, alrededor de 1,1 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: NVIDIA H100 fue la hardware de entrenamiento; para inferencia, cualquier GPU con al menos 6-8 GB de VRAM es suficiente en BF16. Una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en BF16, y en 4 GB o más con cuantización de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatible (tag `endpoints_compatible`); vLLM, llama.cpp y Ollama no están documentados explícitamente, pero al ser un modelo Qwen3 estándar en safetensors, deberían ser compatibles con las herramientas habituales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | 2,03B | 40.960 (entrenado a 4.096) | Apache 2.0 | Destilado Thinking vía SFT sobre longwriter-6k |
| Qwen3-1.7B (base) | 1,7B | 32.768 (según familia Qwen3) | Apache 2.0 | Modelo original sin destilación; no dispone de trazas Thinking extendidas |
| TopologicalQwen | 1,7B | no disponible | no disponible | Variante del mismo autor con pipeline TKD completo (BV decomposition, DualMind) |
| Qwen3-1.7B-Coder-Distilled-SFT | 1,7B | no disponible | no disponible | Variante Coder del mismo portfolio, orientada a descomposición jerárquica de problemas |

No se dispone de datos de benchmarks para establecer comparaciones cuantitativas de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Riesgo de bucles de razonamiento: el autor recomienda explícitamente un repetition penalty de 1,1-1,2 para evitar que el modelo se quede atrapado en cadenas de pensamiento repetitivas durante generaciones largas.
- Contexto efectivo limitado: aunque la posición máxima es de 40.960 tokens, el entrenamiento se realizó con 4.096 de secuencia máxima, por lo que el rendimiento más allá de esa longitud no está garantizado.
- Idiomas no documentados: la model card no especifica los idiomas soportados, lo que supone un riesgo para despliegues multilingües sin validación previa.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3, hereda los sesgos del modelo base y del profesor, no evaluados en la model card.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de 1,7B, la fidelidad factual puede degradarse en dominios especializados, especialmente fuera de matemáticas y long-form.
- Tool calling y comportamiento agéntico no documentados: no hay confirmación de soporte de function calling ni de razonamiento multi-paso estructurado, pese a las etiquetas `thinking` y `distillation`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las posibles restricciones heredadas del modelo base Qwen3.
- Modelo de investigación: publicado por una división de I+D con 1 único like y sin benchmarks públicos; para producción conviene realizar una evaluación propia antes de desplegarlo.
- Ausencia de cuantizaciones oficiales: no se documentan versiones GGUF o GPTQ en el repositorio, por lo que el despliegue en herramientas como llama.cpp u Ollama requeriría conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo base (checkpoint de partida): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
- Dataset CoT de ecuaciones diferenciales: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset CoT de álgebra lineal: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
- Variante TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Variante DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Variante Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Variante DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
