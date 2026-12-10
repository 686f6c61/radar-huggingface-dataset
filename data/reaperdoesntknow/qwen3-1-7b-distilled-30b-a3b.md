# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B STEM Proof Distilled (DISC v3) es un modelo de lenguaje causal de aproximadamente 2.031 millones de parámetros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) mediante destilación de conocimiento a partir de Qwen/Qwen3-30B-A3B-Instruct-2507 sobre Qwen/Qwen3-1.7B como modelo base. El objetivo es trasladar a un modelo de 1,7B parámetros la capacidad de razonamiento estructurado en dominios STEM (física, matemáticas, ingeniería, biología) que el profesor de 30B parámetros con arquitectura MoE exhibe en tareas de demostración y chain-of-thought.

La relevancia del modelo reside en su metodología de entrenamiento: una destilación informada por discrepancia que no trata todos los tokens por igual, sino que detecta los puntos de pivote del razonamiento (donde la derivación cambia de técnica o introduce un lema clave) mediante el operador de discrepancia discreta aplicado a la secuencia de divergencia KL por token. Esto permite que un modelo pequeño, desplegable en hardware de consumo, aprenda la estructura de las demostraciones y no solo la continuación procedural suave.

El modelo se distribuye bajo licencia Apache 2.0, está orientado a inglés, se entrenó con contexto de 1.024 tokens y se publica en formato safetensors para su uso con la librería transformers. Su tamaño compacto y su enfoque en razonamiento STEM lo posicionan como candidato para despliegue en el borde (edge) y para pipelines donde el coste por inferencia es crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (transformer decoder-only) |
| Parametros totales | 2.031.739.904 (~2,031M) |
| Parametros activos | no disponible (no es MoE; el profesor sí lo es) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de la familia Qwen3, inicializado desde Qwen/Qwen3-1.7B y destilado desde el profesor Qwen/Qwen3-30B-A3B-Instruct-2507 (arquitectura MoE con aproximadamente 30B parámetros totales y 3B activos). El entrenamiento se realizó durante 1 época sobre 6.122 muestras de chain-of-thought STEM, con 5.815 de entrenamiento y 307 de evaluación, batch efectivo de 8 mediante acumulación de gradientes, AdamW con weight decay 0,01, learning rate 1,5e-5 con decaimiento coseno y 30 pasos de warmup, precisión bf16 y temperatura de destilación 2,0.

La innovación técnica es la destilación informada por discrepancia (DISC v3), que combina tres operadores. Primero, una KD ponderada por discrepancia: la divergencia KL por token entre profesor y estudiante se trata como una secuencia y se le aplica un operador de discrepancia discreta para identificar saltos locales (pivotes de razonamiento), a los que se asigna un amplificador de 3,0× cuando superan el umbral media + 2σ. Segundo, un suavizado DG-Limit para tokens del estudiante con entropía alta (por encima de media + 1σ), donde los logits se sustituyen por una media de vecindad de 3 tokens antes de calcular la KD, estabilizando el flujo de gradiente en singularidades. Tercero, una regularización por energía de discrepancia (λ = 0,02) que monitoriza la divergencia estructural independientemente de la pérdida media y penaliza su incremento. La función de pérdida total es L = 0,55 · CE_weighted + 0,45 · KD_disc + 0,02 · E_disc, con una ponderación de la región de demostración que decae de 2,5× a 1,5× a lo largo del entrenamiento (identificada entre las marcas `Proof:` y `Final Answer:`).

## Capacidades

- Generación de texto causal en inglés con énfasis en razonamiento estructurado y demostraciones paso a paso.
- Razonamiento matemático y resolución de problemas de álgebra lineal, ecuaciones diferenciales y matemáticas generales, gracias a los datasets CoT correspondientes.
- Razonamiento físico en mecánica clásica, mecánica teórica, electromagnetismo y física general.
- Razonamiento en ingeniería y biología molecular y fisiología, aunque con menor volumen de datos (574 y 71-114 muestras respectivamente).
- Producción de cadenas de razonamiento con estructura de demostración explícita (región `Proof:` a `Final Answer:`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modelo está orientado a CoT de un solo turno.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Tutoría automática de matemáticas y física: el modelo puede generar derivaciones paso a paso con estructura de demostración, adecuado para plataformas educativas que necesitan explicaciones intermedias y no solo la respuesta final, gracias al énfasis en la región `Proof:` durante el entrenamiento.
- Generación de soluciones razonadas en problemas de álgebra lineal y ecuaciones diferenciales: útil en herramientas de asistencia para estudiantes universitarios, donde el contexto de 1.024 tokens cubre enunciados y derivaciones de extensión moderada.
- Asistente de resolución de problemas de electromagnetismo y mecánica clásica: integrable en cuadernos interactivos o chatbots docentes que requieren justificar cada paso con principios físicos.
- Preprocesamiento y anotación de datasets STEM: el modelo puede generar cadenas de razonamiento sintéticas para aumentar corpus de entrenamiento en dominios con pocos datos, como biología molecular o fisiología.
- Despliegue en el borde (edge): con ~2,03B parámetros en bf16 (unos 4 GB de pesos), cabe en GPUs de consumo y en dispositivos con memoria limitada, lo que permite inferencia local sin conexión para aplicaciones de estudio.
- Filtrado y verificación de razonamientos en pipelines de datos: el modelo puede puntuar o reescribir derivaciones generadas por otros sistemas, aprovechando su sesgo hacia la estructura de prueba y la detección implícita de pivotes de razonamiento.
- Prototipado rápido de asistentes STEM en investigación: al ser un modelo pequeño con licencia Apache 2.0, sirve como baseline para experimentos de destilación o para comparar metodologías DISC frente a KD estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para pesos (2,03B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 5-6 GB para contexto de 1.024 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,1 GB para pesos; en 4 bits, alrededor de 1,1 GB (estimaciones a partir del recuento de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 son suficientes y sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en bf16 y en tarjetas con 4 GB o más en cuantización de 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque el autor no los publica en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B (este) | ~2,03B | 1.024 (entrenamiento) | Apache 2.0 | Hugging Face, safetensors | Destilado de Qwen3-30B-A3B con DISC v3 sobre 6.122 muestras STEM |
| Qwen/Qwen3-1.7B (base) | ~2,03B | contexto nativo de Qwen3-1.7B (no disponible en la informacion) | Apache 2.0 | Hugging Face | Modelo generalista; sin el sesgo hacia demostraciones STEM |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | ~30B totales, ~3B activos | contexto nativo de Qwen3-30B (no disponible en la informacion) | Apache 2.0 | Hugging Face | MoE de referencia; mucho mayor coste de inferencia |

La comparativa de rendimiento frente a estos modelos no está disponible: el autor no publica métricas de benchmarks ni comparaciones cuantitativas con el base o el profesor.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está validado y probablemente degrade la calidad del razonamiento.
- El contexto de entrenamiento es de solo 1.024 tokens, lo que limita derivaciones largas y conversaciones multi-turno; enunciados o pruebas extensas pueden truncarse.
- Riesgo de alucinación inherente a un modelo de 1,7B parámetros: puede generar pasos de demostración plausibles pero incorrectos, especialmente en dominios con pocos datos de entrenamiento (biología molecular, fisiología, ingeniería).
- El dataset de destilación es reducido (6.122 muestras, 1 época), por lo que la cobertura de temas STEM es limitada y puede no generalizar a problemas fuera de la distribución de los datasets CoT de 0xZee.
- No se documentan evaluaciones de sesgo; al entrenarse solo con datos STEM en inglés, los sesgos lingüísticos y de dominio no están caracterizados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el dominio objetivo antes de producción.
- El nombre del modelo ("Distilled-30B-A3B") puede inducir a confusión: el modelo resultante tiene ~2,03B parámetros, no 30B; el "30B-A3B" se refiere al profesor.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que obliga a cuantizar manualmente para despliegue en hardware muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset CoT Theoretical Mechanics: https://huggingface.co/datasets/0xZee/dataset-CoT-Theoretical-Mechanics-307
- Dataset CoT Linear Algebra: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
- Dataset CoT Electromagnetism: https://huggingface.co/datasets/0xZee/dataset-CoT-Electromagnetism-580
- Dataset CoT Molecular Biology: https://huggingface.co/datasets/0xZee/dataset-CoT-Molecular-Biology-71
- Dataset CoT Physiology: https://huggingface.co/datasets/0xZee/dataset-CoT-Physiology-114
- Dataset CoT Classical Mechanics: https://huggingface.co/datasets/0xZee/dataset-CoT-Classical-Mechanics-343
- Dataset CoT Differential Equations: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset CoT Physics: https://huggingface.co/datasets/0xZee/dataset-CoT-Physics-2254
- Dataset CoT Engineering: https://huggingface.co/datasets/0xZee/dataset-CoT-Engineering-574
- Dataset CoT Mathematics: https://huggingface.co/datasets/0xZee/dataset-CoT-mathematics
