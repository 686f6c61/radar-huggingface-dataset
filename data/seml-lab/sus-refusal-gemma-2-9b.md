# SEML-Lab/sus-refusal-gemma-2-9b

## Resumen

`sus-refusal-gemma-2-9b` es un adaptador de steering de activaciones (activation steering) publicado por SEML-Lab sobre el modelo base `google/gemma-2-9b-it`, orientado a modular el comportamiento de rechazo (refusal) del modelo. Se trata de un artefacto de investigación técnica que no reentrena los pesos del modelo base, sino que modifica la dirección de las activaciones internas para alterar la propensión del modelo a rechazar peticiones. La ficha se asocia al preprint arXiv:2612.27282.

Con 9.000 millones de parámetros heredados del modelo base, arquitectura transformer y ventana de contexto de 8.192 tokens (valores de referencia de Gemma 2 9B), el artefacto es relevante en el contexto de la investigación en seguridad de LLM: permite medir y manipular qué activa el comportamiento de rechazo sin necesidad de fine-tuning completo, lo que facilita estudios de interpretabilidad y red-teaming reproducibles.

La licencia declarada es MIT. El tamaño del repositorio es de 0,0 GB, lo que indica que el artefacto no incluye pesos completos del modelo base, sino un fichero de vectores de steering o de configuración de reducidas dimensiones. El acceso al repositorio está restringido (gated).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-2-9b-it`; artefacto de activation steering sobre el mismo) |
| Parámetros totales | 9.000 millones (heredados del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base) |
| Tipos de cuantización | no disponible (el artefacto no incluye pesos; aplica la cuantización del modelo base: bf16, int8, int4/GGUF según herramienta) |
| Idiomas soportados | no disponible en la ficha del artefacto (el modelo base Gemma 2 9B IT soporta inglés y otros idiomas, pero el artefacto no declara lista específica) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio es de 0,0 GB; no contiene pesos safetensors/GGUF del modelo base, previsiblemente ficheros de vectores de steering) |

## Arquitectura y entrenamiento

El artefacto se construye sobre `google/gemma-2-9b-it`, un transformer decoder-only denso de 9.000 millones de parámetros con 8.192 tokens de contexto, entrenado con datos públicos y mediante técnicas de alineamiento (IT/SFT y RLHF/DPO en el modelo base de Google). Sobre este modelo no se realiza un fine-tuning supervisado convencional: la técnica de activation steering añade vectores de intervención en las activaciones internas de determinadas capas para desplazar la dirección de representación asociada a respuestas de rechazo (refusal direction), de modo que el modelo responda de forma más o menos abstencionista según el vector aplicado.

No se dispone en la información proporcionada de detalles sobre el dataset utilizado para estimar los vectores de steering, el número de capas intervenidas, la magnitud o los hiperparámetros de entrenamiento, ni la metodología exacta del paper arXiv:2612.27282. El artefacto se distribuye como fichero de configuración/vectores y requiere cargar el modelo base separadamente mediante la librería de referencia. La innovación destacable es la naturaleza intervencionista y reversible del método: el comportamiento de refusal se modula sin alterar los pesos originales, permitiendo activar y desactivar el steering y comparar frente al modelo base sin retraining.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 2 9B IT.
- Modulación condicional del comportamiento de rechazo mediante activation steering (control de la tasa de negativa ante peticiones).
- Soporte de tool calling / function calling (heredado de Gemma 2 IT).
- Multi-turno con 8.192 tokens de contexto (heredado del modelo base).
- Capacidad multilingüe (heredada de Gemma 2; el artefacto no declara lista propia).
- Uso como herramienta de investigación en interpretabilidad: análisis de la dirección de refusal, red-teaming reproducible y evaluación de seguridad.
- Posibilidad de activar o desactivar el steering para estudios comparativos (baseline vs. steered).
- No dispone de capacidades de visión, audio ni thinking mode declaradas en la información disponible.

## Casos de uso

- Investigación en interpretabilidad de refusal: aplicar los vectores de steering a `gemma-2-9b-it` y medir la variación en la tasa de rechazo sobre un conjunto de prompts contradictorios, para estudiar qué capas y direcciones codifican el comportamiento de abstención.
- Red-teaming y auditoría de seguridad: usar el steering para forzar al modelo a responder a peticiones que normalmente rechaza y analizar qué categorías de contenido activan la dirección de refusal, generando informes reproducibles para equipos de seguridad.
- Evaluación de robustez de clasificadores de refusal: comparar las salidas steered frente a las del modelo base para calibrar detectores de contenido sensible en pipelines de moderación.
- Experimentos académicos replicables: distribuir el artefacto (línea base + vectores) para que otros laboratorios reproduzcan los resultados de arXiv:2612.27282 sin reentrenar el modelo base.
- Desarrollo de sistemas de decisión de abstención configurables: en un chat de asistencia técnica, el operador puede ajustar la magnitud del steering para incrementar o reducir la propensión a rechazar consultas según la política de negocio, siempre que se valide contra la política de contenido.
- Generación de datasets de contraste: producir pares de respuestas (rechazo vs. cumplimiento) para entrenar clasificadores de contenido sensible o modelos de seguridad, aprovechando el control fino del steering.
- Demostraciones didácticas de mecanismos de seguridad en LLM: en formación para desarrolladores, activar y desactivar el steering para mostrar empíricamente que la negativa es un comportamiento aprendido y localizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base: ~18-20 GB en bf16 (9.000 M de parámetros a 2 bytes por parámetro más activaciones), ~10-12 GB en int8, ~5-6 GB en int4/GGUF Q4.
- El artefacto de steering añade únicamente los vectores de activación (del orden de megabytes a decenas de megabytes según capas y dimensión), sin impacto material en VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 24 GB (bf16 en 24 GB con margen ajustado; int8/int4 más holgado). En RTX 3090 24 GB también es viable en bf16 con gestión de KV cache controlada.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 24 GB en bf16 con contexto moderado, y en RTX 4070 Ti/4080 16 GB con cuantización int8/int4.
- Opciones de despliegue: vLLM, TGI, llama.cpp (GGUF con capas de steering aplicables o mediante hooks), Ollama (con el modelo base cuantizado y los vectores gestionados fuera), Transformers con `forward hooks` para inyectar los vectores de steering.
- Latencia y throughput estimados: no disponible para el artefacto. En el modelo base, el overhead del steering es despreciable (suma de vectores por capa), pero el coste dominante es el de inferencia del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-refusal-gemma-2-9b | 9.000 M (heredados) | 8.192 tokens (base) | Activation steering sobre Gemma 2 9B IT | MIT | HF, gated |
| google/gemma-2-9b-it | 9.000 M | 8.192 tokens | Modelo base IT (referencia) | Gemma Terms | HF, gated |
| Líneas de steering de refusal en Llama 3 8B (p. ej. artefactos de steering comparables) | 8.000 M (heredados) | 8.192 tokens | Activation steering sobre Llama 3 8B | MIT/Llama 3 (según artefacto) | HF, no disponible para este listado |
| Modelos de refusal/abliteration tipo "uncensored" (fine-tuning) | 9.000 M | 8.192 tokens | Fine-tuning de pesos (no reversible) | variable | HF |

No se dispone de benchmarks comparativos publicados para este artefacto en la información ofrecida. La ventaja diferencial frente a los modelos "uncensored" por fine-tuning es la reversibilidad y la granularidad del control; frente al modelo base, la diferencia es exclusivamente el comportamiento de rechazo bajo steering.

## Limitaciones y advertencias

- Riesgo de alucinación heredado del modelo base; el steering no modifica la fidelidad factual.
- El steering puede producir respuestas incoherentes o no alineadas si la magnitud es elevada; conviene calibrar los coeficientes en rango pequeño y validar out-of-distribution.
- Riesgo de seguridad: al reducir el refusal, el modelo puede generar contenido sensible o inapropiado. El artefacto está orientado a investigación, no a producción abierta sin políticas de moderación aguas abajo.
- Acceso restringido (gated) en Hugging Face: requiere aceptar condiciones del repositorio y del modelo base `google/gemma-2-9b-it`, que también es gated.
- Licencia MIT declarada por el autor, pero los términos del modelo base (Gemma Terms of Use) aplican al uso del modelo base y podrían imponer restricciones adicionales de uso comercial y de redistribución.
- Idiomas soportados no declarados en la ficha del artefacto; el rendimiento multilingüe puede variar respecto al modelo base.
- No contiene pesos completos (repo 0,0 GB): el usuario debe obtener el modelo base por separado y cargar los vectores mediante la metodología del paper; sin el paper o la librería de referencia, la reproducibilidad queda condicionada.
- Contexto máximo de 8.192 tokens heredado; no admite ventanas más largas sin técnicas adicionales.
- Artefacto reciente (creado en diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta: no hay evidencia pública de robustez fuera del autor.
- No disponible información sobre sesgos específicos inducidos por el steering ni sobre su impacto en tareas que no sean de refusal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SEML-Lab/sus-refusal-gemma-2-9b
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Preprint asociado: arXiv:2612.27282 (según etiqueta del repositorio)
- No se han encontrado otros enlaces (blog, demo, paper HTML o repos de código) en la información proporcionada.
