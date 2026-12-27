# YuyangZhao/NonCorp-Qwen3.5-4B-SOTOPIA-pi-BC-Step170

## Resumen

NonCorp-Qwen3.5-4B-SOTOPIA-pi-BC-Step170 es un ajuste fino (fine-tune) completo de Qwen3.5-4B desarrollado por el usuario YuyangZhao, dentro de una reproducción no corporativa del marco SOTOPIA-π (Wang et al., ACL 2024) orientada a negociación simulada. El modelo encarna el rol de comprador en juegos de negociación de dos partes, aprendido por clonación de comportamiento a partir de partidas generadas por un modelo maestro (deepseek-v4.1-flash con modo de razonamiento desactivado) contra un vendedor congelado (Qwen3.5-27B).

El entrenamiento se realizó por SFT sobre los 591 juegos filtrados de mayor puntuación (de 1.000 generados), lo que produjo 2.239 ejemplos de entrenamiento, uno por turno de comprador: 2.100 ofertas, 138 aceptaciones y 1 abandono. El checkpoint liberado corresponde al paso 170 (final de la época 5), seleccionado por mayor recompensa media sobre 198 escenarios de validación.

Su relevancia es acotada pero concreta: es un artefacto de investigación reproducible para estudiar negociación multi-turno con modelos de lenguaje de 4B a 5B parámetros, con la particularidad de que el pipeline declarado (image-text-to-text) proviene de la arquitectura multimodal de la familia Qwen3.5, aunque el uso evaluado es únicamente textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (pipeline declarado: image-text-to-text); detalles internos de capas no disponibles |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | No aplica (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos Safetensors sin cuantizar en dos shards) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (dos shards); tamaño del repositorio 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y se ajusta con supervisión completa de todos los parámetros (SFT), calculando la pérdida únicamente sobre las respuestas del comprador. Cada paso del optimizador utilizó 64 ejemplos; se empleó una tasa de aprendizaje de 1e-5 con calentamiento durante el primer 5 % de los pasos y decaimiento coseno hasta cero, AdamW con betas (0,9; 0,95) y decaimiento de pesos de 0,01. El entrenamiento completo abarcó 20 épocas (680 pasos, 34 por época).

Los datos de entrenamiento proceden de 1.000 negociaciones jugadas por el maestro sobre 100 tareas (una partida por tarea contra 10 personalidades de vendedor distintas). Siguiendo el protocolo SOTOPIA-π, se conservaron las dos partidas de mayor puntuación por tarea y las situadas entre el puesto 3 y el 10 cuya recompensa superase el mínimo entre la media de la tarea y la media global, resultando en 591 juegos y 2.239 ejemplo de turno. Un detalle metodológico relevante: los juegos se recopilaron antes de que el prompt del comprador incorporase la regla de presupuesto ("You never pay more than your budget."), mientras que la evaluación posterior sí usó el prompt nuevo; el autor verificó que ninguna oferta ni aceptación del maestro superó el presupuesto. Se evaluaron checkpoints en los pasos 68, 136, 170, 204, 340 y 680 sobre 198 escenarios de validación (99 ítems, dos extracciones cada uno) frente al vendedor Qwen3.5-27B, y se seleccionó el paso 170. La liberación no incluye el modelo de autorrefuerzo (SR).

## Capacidades

- Generación de texto conversacional multi-turno orientada a negociación de dos partes en el rol de comprador.
- Producción de acciones estructuradas en formato JSON, con una tipología acotada a ofertas, aceptaciones y abandono de la negociación.
- Razonamiento sobre reglas de presupuesto y tareas de negociación de SOTOPIA, aprendido por imitación del modelo maestro.
- Soporte de entradas de solo texto; aunque el pipeline declarado es image-text-to-text, la evaluación del autor se realizó sin imágenes.
- Modo de razonamiento desactivado durante la evaluación, coherente con el maestro empleado en la destilación.
- Soporte de tool calling, agentes generales y capacidades multilingües: no disponibles ni documentados para este fine-tune.
- Capacidades de visión, audio u otras modalidades: no disponibles ni evaluadas.

## Casos de uso

- Investigación en negociación multiagente: sirve como política de comprador reproducible en entornos SOTOPIA y banco de pruebas para comparar estrategias de negociación frente a vendedores más grandes (por ejemplo, Qwen3.5-27B).
- Evaluación de clonación de comportamiento: permite medir hasta qué punto un modelo de 4,66 mil millones de parámetros imita a un maestro de mayor capacidad en tareas de regateo, dado que el proceso de selección de datos y checkpoints está documentado.
- Generación sintética de diálogos de negociación: el modelo puede producir turnos de comprador (ofertas y aceptaciones) para construir datasets de entrenamiento en dominios de compraventa simulada.
- Alineación y seguridad en agentes económicos: útil para estudiar el cumplimiento de restricciones de presupuesto en agentes conversacionales, ya que el autor documenta que ninguna acción del maestro superó el límite presupuestario.
- Prototipado de asistentes de compra con regateo: integrable mediante Transformers con AutoModelForImageTextToText y AutoTokenizer en entornos que soporten Qwen3.5, para experimentar con prompts de comprador y formato de acción JSON.
- Docencia y reproducción científica: el paquete completo (data de filtrado, épocas, métricas de selección) facilita reproducir SOTOPIA-π con recursos de 4B a 5B parámetros en lugar de modelos de decenas de miles de millones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta que el paso 170 obtuvo la mayor recompensa media sobre 198 escenarios de validación frente al vendedor Qwen3.5-27B, sin publicar las cifras de recompensa ni resultados de MMLU, HumanEval, GSM8K u otras pruebas estandarizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos Safetensors en precisión completa el tamaño del repositorio es de 9,3 GB, por lo que se requiere aproximadamente 10 a 12 GB de VRAM en fp16/bf16 (considerando caché de clave-valor y sobrecarga). El dato exacto de memoria por cuantización no está disponible.
- GPU recomendadas: no documentadas por el autor. Por el tamaño del modelo, son adecuadas tarjetas de 16 GB o más (RTX 4080/4090, L40S, A10G) para inferencia en precisión nativa; A100 u H100 no son necesarias para un modelo de 4,66 mil millones de parámetros.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 16 GB en bf16; no hay datos confirmados para tarjetas de 8 a 12 GB.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoTokenizer` (según la model card); la descarga se realiza con la CLI de Hugging Face (`hf download`). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen conversiones a GGUF publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-SOTOPIA-pi-BC-Step170 | 4,66 mil millones | No disponible | Ganó la selección de checkpoints en 198 escenarios de validación; cifras no publicadas | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4 mil millones (aproximado) | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| SOTOPIA-π (Wang et al., ACL 2024) | Depende del modelo base empleado en el paper | No disponible | Evaluado en la publicación original | No disponible | Paper en arXiv |

No se dispone de datos suficientes para comparar el rendimiento numérico frente a Qwen/Qwen3.5-4B ni frente a la implementación original de SOTOPIA-π.

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo entrenado por imitación sobre 591 juegos, puede producir ofertas o argumentos incoherentes fuera de la distribución de las tareas de entrenamiento.
- Sesgo de dominio: entrenado exclusivamente como comprador en negociaciones de SOTOPIA; su comportamiento fuera de ese rol o formato JSON no está validado.
- Sesgo de profesor: el modelo imita a deepseek-v4.1-flash con el razonamiento desactivado, por lo que hereda los sesgos y limitaciones estratégicas del maestro.
- Brecha de prompt: los datos se recopilaron antes de añadir la regla de presupuesto al prompt del comprador; la evaluación usó el prompt nuevo. Aunque el autor verificó que ninguna acción superó el presupuesto, el modelo no fue entrenado explícitamente con esa instrucción.
- Incompatibilidad de software: requiere un entorno de Transformers que soporte Qwen3.5; no hay conversiones a GGUF ni soporte documentado en motores de inferencia estándar como llama.cpp o vLLM.
- Idiomas soportados no documentados: no se puede asumir el multilingüismo del modelo base en este fine-tune.
- Entradas multimodales: aunque el pipeline declarado es image-text-to-text, no hay evidencia de que las capacidades de visión se conserven tras el ajuste solo con texto.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo está declarado como artefacto de investigación para negociación simulada; no debe emplearse para decisiones económicas reales sin validación adicional.
- Trazabilidad limitada: sin métricas numéricas publicadas de benchmarks, sin registro de entrenamiento incluido y con 0 descargas en el momento de la ficha.
- En el contexto del blog: el checkpoint no incluye el modelo de autorrefuerzo (SR), por lo que no se puede reproducir la fase completa del método SOTOPIA-π solo con esta liberación.

## Enlaces

- Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-SOTOPIA-pi-BC-Step170
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Paper SOTOPIA-π: https://arxiv.org/abs/2403.08715
