# timesmith/Qwen4-35B-A3B-oQ2.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5h-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) distribuido por el usuario timesmith en Hugging Face. El checkpoint resultante ocupa 25,911 GiB y contiene 27.277 millones de parámetros lógicos, de los cuales 20.480 millones corresponden a una tabla de embeddings N-gram cuantizada a 4 bits, lo que reduce drásticamente el peso del componente más voluminoso del modelo.

La cuantización se ha realizado con oQ (oMLX v0.8.5), una herramienta de cuantización de precisión mixta orientada al ecosistema MLX de Apple Silicon. El resultado es un checkpoint en formato safetensors con un promedio efectivo de 17,683 bits por peso excluyendo la tabla de embeddings N-gram, o 8,160 bits por peso considerando el checkpoint completo. Incluye además una cabeza MTP (multi-token prediction) de 0,859 mil millones de parámetros y un módulo de visión de 0,447 mil millones.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva (2,5 bits nominales en los pesos del modelo de lenguaje) que permite ejecutar un MoE de gran tamaño en hardware de consumo; por otro, advierte de que se trata de un artefacto derivado sin model card completa, sin licencia declarada y sin benchmarks publicados, lo que limita su uso en producción sin una validación adicional por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con cabeza MTP y módulo de visión; tag `qwen4_moe` |
| Parametros totales | 27.276.671.635 (27,277 mil millones) según safetensors |
| Parametros activos | no disponible (el nombre del modelo sugiere 3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta oQ: affine 4-bit group 64, affine 8-bit group 128, affine 8-bit group 64, BF16, U32, N-gram affine 4-bit group 32; promedio efectivo 8,160 bits/peso en el checkpoint completo y 17,683 bits/peso excluyendo la tabla N-gram |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El checkpoint deriva de un modelo Qwen4-35B-A3B con arquitectura MoE, tal como indica el tag `qwen4_moe`. La información disponible no detalla el número de expertos, la dimensión oculta ni la composición del dataset de entrenamiento original. Lo que sí se documenta es la estructura del checkpoint cuantizado: un modelo de lenguaje de 5,491 mil millones de parámetros lógicos almacenado en 12,683 GiB, una tabla de embeddings N-gram de 20,480 mil millones de parámetros en 11,921 GiB, un módulo de visión de 0,447 mil millones de parámetros en 0,832 GiB y una cabeza MTP de 0,859 mil millones de parámetros en 0,475 GiB.

La innovación técnica principal es la cuantización de precisión mixta con oQ (oMLX v0.8.5), que asigna distintos esquemas según la sensibilidad de cada tensor: 4 bits con grupo 64 para el 2,952% de los pesos lógicos, 8 bits con grupo 64 para el 9,996%, 8 bits con grupo 128 para el 0,473%, BF16 para el 1,838%, U32 para el 9,657% y N-gram affine 4-bit con grupo 32 para el 75,084% restante. La presencia de una cabeza MTP (multi-token prediction) sugiere que el modelo original incorpora decodificación especulativa o predicción de múltiples tokens, aunque la información proporcionada no confirma su funcionamiento ni su rendimiento. No se dispone de datos sobre RLHF, DPO ni sobre el volumen de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen4-35B-A3B es un MoE de gran tamaño orientado a tareas de razonamiento, aunque la información disponible no detalla sus capacidades específicas.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 0,447 mil millones de parámetros, lo que indica soporte multimodal de entrada de imágenes.
- Predicción multi-token: la cabeza MTP de 0,859 mil millones de parámetros apunta a decodificación especulativa o generación de varios tokens por paso.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está empaquetado para la librería MLX y ocupa 25,911 GiB, por lo que puede ejecutarse en Macs con memoria unificada de 32 GB o superior, aprovechando la cuantización mixta para reducir el peso del modelo de lenguaje a 12,683 GiB.
- Experimentación con cuantización extrema: investigadores que estudien el impacto de la cuantización a 2,5 bits nominales en modelos MoE pueden usar este checkpoint como referencia para medir la degradación de calidad frente al modelo original en BF16.
- Prototipado multimodal en local: el módulo de visión de 0,832 GiB permite probar tareas de descripción de imágenes o respuesta visual a preguntas en un equipo de sobremesa, sin depender de APIs en la nube.
- Evaluación de decodificación especulativa: la cabeza MTP integrada permite medir la ganancia de throughput de la predicción multi-token en MLX frente a la decodificación autoregresiva clásica.
- Investigación sobre embeddings N-gram: la tabla N-gram de 20,480 mil millones de parámetros cuantizada a 4 bits es un caso de estudio para analizar el equilibrio entre tamaño de vocabulario, compresión y calidad en modelos de lenguaje.
- Reproducción de pipelines de cuantización: desarrolladores que quieran replicar el flujo de oQ (oMLX v0.8.5) pueden usar este checkpoint como ejemplo de asignación de precisión por tensor y validar la receta en sus propios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 25,911 GiB para el checkpoint completo en el formato cuantizado; se recomienda al menos 32 GB de memoria unificada en Apple Silicon para dejar margen al runtime y al contexto.
- GPU recomendadas: el checkpoint está en formato MLX, por lo que el hardware objetivo son los chips de Apple (series M1, M2, M3 y M4, especialmente variantes Pro, Max y Ultra). No se ha validado su ejecución en GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: en el ecosistema Apple, sí, en equipos con 32 GB o más de memoria unificada. En GPUs de consumo tipo RTX 4090 (24 GB) no cabría el checkpoint completo sin una cuantización adicional.
- Opciones de despliegue: MLX y oMLX son los entornos naturales para este checkpoint. No se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato es específico de MLX.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5h-mtp (este) | 27,277B lógicos | no disponible | oQ mixta, 8,160 bits/peso | no disponible | Hugging Face, formato MLX |
| Modelo base Qwen4-35B-A3B | no disponible | no disponible | BF16 original | no disponible | no disponible en la información |
| Otras cuantizaciones oQ de la familia Qwen4 | no disponible | no disponible | oQ mixta | no disponible | no disponible en la información |

No se dispone de información suficiente para comparar con alternativas de otros autores o familias de modelos.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia, lo que impide determinar si el uso comercial está permitido. Es imprescindible contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue en producción.
- Sin model card completa: no se documentan idiomas, contexto, composición del dataset ni proceso de alineación, lo que dificulta evaluar sesgos y comportamiento esperado.
- Cuantización agresiva: el promedio de 8,160 bits/peso en el checkpoint completo y de 17,683 bits/peso excluyendo la tabla N-gram implica una pérdida de precisión significativa respecto al modelo original en BF16; es esperable cierta degradación en tareas de razonamiento y generación de código.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasa de alucinación para este checkpoint.
- Dependencia del ecosistema MLX: el formato no es portable directamente a otros runtimes, lo que limita su uso a hardware Apple o a conversiones adicionales no documentadas.
- Sin benchmarks: no hay métricas publicadas (MMLU, HumanEval, GSM8K u otras) que permitan comparar su calidad con el modelo base u otras cuantizaciones.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de validación comunitaria.
- Fecha de creación futura: el repositorio indica 2026-12-05, dato que conviene verificar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/timesmith/Qwen4-35B-A3B-oQ2.5h-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
