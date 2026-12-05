# timesmith/Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-oQ6h-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta versión concreta la publica el usuario timesmith en Hugging Face y está pensada para su uso con MLX, el framework de Apple para ejecutar modelos en silicio unificado. El checkpoint conserva 31.389 millones de parámetros lógicos y emplea una cuantización de precisión mixta generada con oQ (oMLX v0.8.5), con un promedio efectivo de 12,399 bits por peso para el conjunto del checkpoint.

La particularidad de esta variante es la presencia de una tabla de embeddings N-gram de gran tamaño (20.480 millones de parámetros lógicos, el 65,2% del total) almacenada en cuantización afín de 6 bits con grupo 32, junto con una cabeza MTP (multi-token prediction) de 0,859 millones de parámetros y un módulo de visión de 0,447 millones. El resultado es un paquete de 48,7 GB que no sigue el esquema habitual de cuantización uniforme: combina capas en BF16, U32, 8 bits y 6 bits según su sensibilidad.

Es relevante ahora porque ilustra una tendencia creciente: cuantizaciones híbridas de precisión mixta orientadas a hardware de consumo con memoria unificada, que permiten ejecutar modelos MoE de más de 30.000 millones de parámetros en equipos Apple sin renunciar a las capas críticas en mayor precisión. No obstante, la información pública disponible sobre esta publicación concreta es muy escasa: cero descargas, cero likes y sin model card más allá de los detalles de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y módulo de visión |
| Parametros totales | 31.389.186.707 (31,389B lógicos) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 6 bits grupo 64; afín 8 bits grupo 128; afín 8 bits grupo 64; BF16; U32; N-gram afín 6 bits grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |
| Bits por peso efectivos | 12,399 (checkpoint completo); 22,536 excluyendo la tabla N-gram |
| Tamano del repositorio | 48,7 GB (45,309 GiB de pesos) |
| Desglose por componente | Lenguaje 9,604B / 27,125 GiB; N-gram 20,480B / 16,690 GiB; Visión 0,447B / 0,832 GiB; MTP 0,859B / 0,663 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con un módulo de visión integrado y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa o generación de varios tokens por paso. El checkpoint incluye cuatro componentes diferenciados: el modelo de lenguaje (9,604B parámetros lógicos), una tabla de embeddings N-gram de 20,480B, el codificador de visión (0,447B) y la cabeza MTP (0,859B). La tabla N-gram domina el recuento de parámetros y se almacena en 6 bits con grupo 32, lo que reduce su huella a 16,690 GiB.

No se dispone de información sobre los datos de entrenamiento originales (número de tokens, composición del corpus, uso de RLHF o DPO) en la información proporcionada. Tampoco se documentan innovaciones de entrenamiento específicas más allá de la propia cabeza MTP. Lo que sí está documentado es el proceso de cuantización: oQ (oMLX v0.8.5) aplica precisión mixta asignando BF16 y U32 a las capas más sensibles (0,973B y 6,275B parámetros lógicos respectivamente), 8 bits a 2,855B parámetros y 6 bits al resto, incluyendo la tabla N-gram. Este esquema busca preservar la calidad en las capas críticas mientras comprime agresivamente las partes redundantes.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen4-35B-A3B es un MoE de propósito general; esta cuantización conserva la funcionalidad completa del checkpoint original.
- Procesamiento de visión: incluye un módulo de visión de 0,447B parámetros, por lo que admite entradas de imagen además de texto.
- Predicción multi-token (MTP): la cabeza dedicada de 0,859B parámetros habilita decodificación especulativa y potencialmente mayor throughput en generación.
- Tool calling y function calling: no confirmado explícitamente en la información disponible, pero esperable en la familia Qwen4; tratar como no verificado.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están documentados en esta publicación.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta permiten ejecutar un MoE de 31B lógicos en equipos con memoria unificada de 64 GB o superior, usando el runtime MLX directamente sobre el checkpoint safetensors.
- Prototipado de asistentes multimodales en local: el módulo de visión integrado permite construir demos de descripción de imágenes o respuesta a preguntas visuales sin depender de la nube, siempre que el hardware tenga memoria suficiente.
- Investigación sobre cuantización de precisión mixta: el checkpoint sirve como caso de estudio de cómo oQ distribuye bits entre capas (BF16, U32, 8 bits, 6 bits) y de su impacto en calidad frente al modelo original.
- Evaluación de decodificación especulativa: la cabeza MTP incluida permite experimentar con generación multi-token y medir aceleraciones en MLX frente a decodificación autoregresiva estándar.
- Generación de texto offline en estaciones de trabajo Mac: para tareas de redacción, resumen o análisis de documentos donde la privacidad impide enviar datos a APIs externas.
- Benchmarking de hardware: útil para medir throughput y latencia de un MoE cuantizado en distintos chips Apple (M-series Max/Ultra) y comparar con alternativas GGUF en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la distribución de bits y el tamaño de almacenamiento por componente, sin métricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 45,309 GiB (48,7 GB en disco), por lo que se necesita al menos 48-64 GB de memoria unificada para cargarlo con margen para el contexto y los estados intermedios.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o más (M1/M2/M3/M4 Max y Ultra). El formato MLX no está pensado para GPUs NVIDIA o AMD.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en configuraciones de 64 GB o superiores; no es viable en equipos de 16 o 32 GB. En GPUs discretas de consumo (RTX 4090 con 24 GB) no cabe tal cual, al ser un checkpoint MLX.
- Opciones de despliegue: MLX (librería nativa del checkpoint) y, potencialmente, mlx-lm para el modelo de lenguaje; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es específico de MLX.
- Latencia y throughput: no disponible. No se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6h-mtp (este) | 31,389B lógicos (MoE) | no disponible | MLX safetensors, cuantización mixta | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B original | ~35B (MoE, ~3B activos según nomenclatura) | no disponible | safetensors BF16 | no disponible | no disponible en la información |
| Cuantizaciones GGUF equivalentes (familia Qwen) | variable | no disponible | GGUF | variable | ecosistema llama.cpp |

No se dispone de datos de rendimiento comparativos ni de especificaciones del modelo original en la información proporcionada, por lo que la comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- Información pública mínima: cero descargas, cero likes y ausencia de model card detallada; no hay garantías de calidad ni de fidelidad respecto al modelo original.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; verificar la licencia del modelo Qwen4-35B-A3B original antes de cualquier despliegue en producción.
- Riesgo de degradación por cuantización: aunque la precisión mixta preserva capas sensibles, la tabla N-gram en 6 bits y el resto del modelo en 6-8 bits pueden introducir pérdida de calidad frente al BF16 original; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos para esta cuantización.
- Sesgos: no documentados; se heredan los del modelo base, que no está descrito en la información disponible.
- Limitaciones de idioma y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana de contexto.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a silicio Apple; no es portable a GPUs NVIDIA sin reconversión.
- Idiomas y casos de uso no verificados: cualquier capacidad más allá de la generación de texto y la visión debe validarse empíricamente antes de usarse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/timesmith/Qwen4-35B-A3B-oQ6h-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
