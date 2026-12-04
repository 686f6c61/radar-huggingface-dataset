# polaper/sana-0.6b-maximalist-lora

## Resumen

SANA 0.6B Maximalist es un LoRA de estilo entrenado sobre el modelo de difusión SANA-Sprint 0.6B de Efficient-Large-Model, concretamente sobre el checkpoint teacher de 1024 px. Lo desarrolla el usuario polaper como parte de un proyecto personal de estilización de imagen (repositorio sana-style-project) y aplica una estética maximalista, barroca, pachinko y vaporwave sobre el modelo base. No es un modelo generativo autónomo: es un adaptador de bajo rango que modifica el comportamiento del SANA-Sprint subyacente.

El adaptador tiene rango 32, se aplica sobre los módulos de atención y MixFFN del transformer de difusión, y se entrenó durante 1600 pasos sobre un conjunto curado de 91 imágenes, sin trigger word (el estilo se activa por la propia composición del prompt y la escala del adaptador). El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es acotada pero clara: demuestra cómo estilizar un modelo de difusión eficiente como SANA (0,6B parámetros, resolución 1024 px) con un coste de entrenamiento mínimo y sin necesidad de palabras clave, integrándose directamente en el ecosistema diffusers mediante `load_lora_weights`. Está pensado para quien quiera generar imágenes con una estética recargada concreta usando pipelines de 2 a 20 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión SANA-Sprint 0.6B (atención + MixFFN) |
| Parametros totales | 0,6B en el modelo base; rango LoRA 32 (número de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible; el modelo base se usa en bfloat16 |
| Idiomas soportados | no disponible (los prompts se procesan en el codificador de texto del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

El LoRA se monta sobre SANA-Sprint 0.6B, un transformer de difusión de Efficient-Large-Model que emplea atención lineal y un autoencoder DC-AE con factor de compresión 32×, lo que le permite generar imágenes de 1024×1024 px con un coste computacional muy inferior al de modelos de difusión convencionales de mayor tamaño. El adaptador inyecta matrices de bajo rango (rank 32) en las capas de atención y en los bloques MixFFN del transformer, sin modificar el codificador de texto ni el VAE.

El entrenamiento consistió en 1600 pasos sobre 91 imágenes curadas con estética maximalista, sin trigger word, de modo que el estilo se controla mediante la escala del adaptador (`set_adapters` con pesos entre 1,40 y 1,55 según el pipeline) y la formulación del prompt. No se documenta en la información disponible el uso de RLHF, DPO ni datos de preferencia; se trata de un ajuste supervisado de estilo. El autor publica además dos variantes fusionadas del modelo (teacher a 20 pasos y sprint a 2–4 pasos) y un repositorio con ADRs que documentan decisiones de diseño como el efecto de escalas superiores a 1,4.

## Capacidades

- Generación de imágenes text-to-image a 1024×1024 px con estética maximalista, barroca, pachinko y vaporwave.
- Aplicación de estilo sin trigger word: el efecto se activa con la escala del adaptador y el prompt.
- Compatible con dos pipelines: SanaPipeline (teacher, 20 pasos, escala recomendada 1,55) y SanaSprintPipeline (4 pasos, escala recomendada 1,40).
- Integración nativa con diffusers mediante `load_lora_weights` y `set_adapters`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada.
- Sin capacidades multilingües documentadas más allá del codificador de texto del modelo base.

## Casos de uso

- Ilustración editorial con estética recargada: el LoRA permite generar portadas, carteles y piezas gráficas con textura barroca y saturación cromática alta en 1024 px, usando el pipeline teacher a 20 pasos para máxima fidelidad de estilo.
- Prototipado rápido de conceptos visuales: con el pipeline Sprint a 4 pasos y escala 1,40, se pueden generar variaciones de una idea en segundos, adecuado para sesiones de ideación donde prima la velocidad sobre el detalle.
- Generación de fondos y texturas para videojuegos o motion graphics: la estética pachinko y vaporwave encaja en assets decorativos de alta saturación, y la resolución 1024 px es suficiente para muchos usos de fondo.
- Exploración artística personal: al no requerir trigger word, el adaptador se puede combinar con prompts libres para experimentar con la intensidad del estilo ajustando la escala del adaptador entre 1,0 y 1,55.
- Integración en pipelines de generación por lotes con diffusers: al ser un LoRA de 0,1 GB sobre un modelo de 0,6B, se puede cargar y descargar en memoria con bajo coste y encadenar con otros adaptadores en un mismo pipeline.
- Docencia y experimentación con LoRA: el repositorio incluye ADRs y código, lo que lo convierte en un ejemplo práctico de entrenamiento de estilo sobre un modelo de difusión eficiente con un dataset pequeño (91 imágenes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base SANA-Sprint 0.6B en bfloat16 es ligero y, por su tamaño, es probable que quepa en GPUs de consumo con 8 GB o más, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el ejemplo de la model card usa `cuda` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: diffusers (SanaPipeline y SanaSprintPipeline), con carga del LoRA mediante `load_lora_weights`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el pipeline Sprint a 4 pasos reduce el número de evaluaciones del transformer frente al teacher a 20 pasos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Pasos | Licencia | Tipo |
|---|---|---|---|---|---|
| polaper/sana-0.6b-maximalist-lora | 0,6B (base) + LoRA rank 32 | 1024 px | 2–20 | Apache 2.0 | LoRA de estilo |
| Efficient-Large-Model/Sana_Sprint_0.6B_1024px_teacher_diffusers | 0,6B | 1024 px | 20 | no disponible en la información | Modelo base de difusión |
| Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers | 0,6B | 1024 px | 2–4 | no disponible en la información | Modelo base de difusión |
| polaper/sana-0.6b-maximalist-teacher | 0,6B | 1024 px | 20 | Apache 2.0 | Modelo fusionado con estilo |
| polaper/sana-0.6b-maximalist-sprint | 0,6B | 1024 px | 2–4 | Apache 2.0 | Modelo fusionado con estilo |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otros LoRA de estilo de la misma categoría.

## Limitaciones y advertencias

- SANA 0.6B con DC-AE 32× no renderiza texto pequeño o complejo de forma legible, según la propia model card.
- Escalas de adaptador superiores a 1,4 pueden añadir textura agresiva en prompts muy recargados (documentado en el ADR-0005 del repositorio).
- El estilo se entrenó sobre solo 91 imágenes, lo que puede limitar la diversidad y la generalización a composiciones muy distintas de las del dataset.
- Al no tener trigger word, el control del estilo depende de la escala del adaptador y del prompt, lo que puede producir resultados inconsistentes entre prompts.
- No se documentan sesgos conocidos ni evaluación de alucinación visual; al ser un modelo de imagen, el riesgo relevante es la generación de contenido no fiel al prompt.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar la licencia del modelo base antes de uso comercial en producción.
- Sin datos de benchmarks ni de rendimiento publicados, por lo que no se puede avalar su calidad frente a alternativas.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/polaper/sana-0.6b-maximalist-lora
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_teacher_diffusers
- Modelo teacher fusionado: https://huggingface.co/polaper/sana-0.6b-maximalist-teacher
- Modelo sprint fusionado: https://huggingface.co/polaper/sana-0.6b-maximalist-sprint
- Repositorio del proyecto (código, pipeline y ADRs): https://github.com/AlPeFe/sana-style-project
