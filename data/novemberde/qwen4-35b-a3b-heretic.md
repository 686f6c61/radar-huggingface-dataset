# novemberde/Qwen4-35B-A3B-Heretic

## Resumen

Qwen4-35B-A3B-Heretic es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario novemberde en Hugging Face. Se trata de una "ablación" del comportamiento de rechazo del modelo base mediante la técnica Heretic (Arbitrary-Rank Ablation), que busca un adaptador LoRA de rango arbitrario para reducir las respuestas de negativa ante determinadas peticiones, fusionándolo después con los pesos originales en BF16. El resultado conserva la arquitectura MoE multimodal del modelo base, pero con un perfil de alineación alterado.

El modelo mantiene la licencia Apache 2.0 del original y está pensado para cargarse con Transformers (versión 5.26 o superior). El checkpoint publicado corresponde al "trial 72" de una búsqueda de seis pruebas realizada en una NVIDIA DGX Spark, con una edición posterior de rango uno sobre la cabeza de salida para reducir la mezcla de caracteres han y kana en respuestas en coreano.

Es relevante porque ilustra una práctica creciente: la modificación de la alineación de seguridad de modelos abiertos mediante técnicas automáticas de búsqueda, con métricas de evaluación basadas en palabras clave y divergencia KL, no en calidad real. El autor advierte explícitamente de que las cifras son proxies y no establecen la calidad global del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (56,8 B, segun safetensors) |
| Parametros activos | no disponible (el nombre indica ~3 B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal image-text-to-text, segun el pipeline declarado. El ajuste no reentrena el modelo: Heretic realiza una búsqueda de ablación de rango arbitrario que genera adaptadores LoRA candidatos, los evalúa con una métrica de tasa de rechazo basada en palabras clave y con divergencia KL frente al modelo base, y fusiona el adaptador seleccionado con los pesos originales. La búsqueda se hizo con pesos de expertos en FP8, pero la fusión final se publica en BF16.

Segun la model card, la búsqueda constó de seis trials sobre una NVIDIA DGX Spark, con una partición de evaluación de 32 prompts de rechazo y otra de 32 prompts generales para la KL. El trial seleccionado fue el 1, con 0/32 coincidencias de palabras clave de rechazo frente a 23/32 del base, y una divergencia KL de 0,7042. Posteriormente se añadió una edición de rango uno sobre la cabeza de salida no atada (untied) del checkpoint fusionado, orientada a reducir caracteres han y kana no deseados en respuestas en coreano; en la comparación de desarrollo con vLLM, las respuestas mixtas bajaron de 16/68 a 9/68 y la cobertura de expresiones requeridas pasó de 51/68 a 50/68. No se documenta el volumen de tokens de entrenamiento ni la composición del dataset, porque no hubo entrenamiento desde cero.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Generación de código y matemáticas, presumiblemente a partir de las capacidades del base; no se han medido de forma independiente para este trial.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüismo: el modelo base es multilingüe, pero este release solo documenta una corrección específica para coreano; el resto de idiomas no está verificado.
- Perfil de rechazo reducido: el objetivo declarado del ajuste es disminuir las negativas ante peticiones que el modelo base rechazaba.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo varía la tasa de rechazo de un modelo abierto al aplicar ablación de rango arbitrario, comparando el checkpoint con el base en las mismas particiones de evaluación.
- Evaluación de técnicas de edición de pesos: sirve como caso práctico para analizar el compromiso entre reducción de rechazos y divergencia KL, y para replicar el pipeline de Heretic en otros modelos.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede emplearse para extraer y resumir información de imágenes y PDFs escaneados, siempre que se validen las salidas.
- Generación de contenido en coreano: la edición de la cabeza de salida reduce la mezcla de han y kana, lo que lo hace utilizable en tareas de redacción en coreano con menor ruido ortográfico, aunque la cobertura de expresiones requeridas empeoró ligeramente.
- Prototipado de asistentes conversacionales sin filtros restrictivos: para entornos controlados donde se necesita que el modelo no rechace peticiones legítimas de dominio técnico (por ejemplo, seguridad ofensiva autorizada o análisis de contenido sensible).
- Base para experimentos de destilación o cuantización: al publicarse en BF16 con safetensors, puede cuantizarse a GGUF o AWQ para desplegarlo en hardware más modesto, aunque no se han publicado recetas oficiales.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la búsqueda del adaptador y a la edición coreana, no a benchmarks estándar de calidad:

| Metrica | Base | Trial 1 / trial 72 |
|---|---|---|
| Coincidencias de palabras clave de rechazo (32 prompts) | 23/32 | 0/32 |
| Divergencia KL frente al base (32 prompts generales) | 0 | 0,7042 |
| Respuestas mixtas en coreano (68 prompts) | 16/68 | 9/68 |
| Cobertura de expresiones requeridas en coreano (68 prompts) | 51/68 | 50/68 |
| Comprobaciones de regresión superadas | 12 | 12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que las métricas de rechazo y KL son proxies y no miden la calidad ni la seguridad de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56,8 B de parámetros a 2 bytes), más overhead de activaciones y caché KV; se necesitan al menos 2 GPU de 80 GB o una GPU con 141 GB (H200) para comodidad.
- Cuantización a 8 bits: unos 57 GB de pesos, viable en una A100 80 GB o H100 80 GB.
- Cuantización a 4 bits: unos 28-30 GB, lo que permite ejecución en una RTX 5090 (32 GB) o en dos RTX 4090 (24 GB cada una) con tensor parallelism.
- GPU recomendadas: H100 80 GB, H200 141 GB, A100 80 GB; para cuantización agresiva, RTX 4090, RTX 5090 o L40S.
- Opciones de despliegue: Transformers 5.26 o superior (requisito indicado por el autor), vLLM (usado en la comparación de desarrollo del autor), y presumiblemente llama.cpp u Ollama tras conversión a GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3 B de parámetros activos según el nombre, el throughput debería ser alto en relación con el tamaño total, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8 B totales, ~3 B activos | no disponible | apache-2.0 | Modelo original de Alibaba Qwen; referencia para comparar el efecto del ajuste |
| Qwen4-35B-A3B-Heretic (este) | 56,8 B totales, ~3 B activos | no disponible | apache-2.0 | Ajuste con ablación de rechazo y edición coreana; sin benchmarks de calidad publicados |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El ajuste reduce deliberadamente los rechazos del modelo base; esto puede eliminar barreras de seguridad y facilitar usos indebidos. No se ha evaluado la seguridad del checkpoint resultante.
- Las métricas de la model card son proxies (coincidencias de palabras clave y KL) y no miden calidad, veracidad ni seguridad de las respuestas.
- La búsqueda se hizo con entradas de texto; el comportamiento multimodal no se evaluó y puede haberse degradado respecto al base.
- La edición coreana redujo la cobertura de expresiones requeridas (de 51/68 a 50/68), por lo que puede introducir regresiones en tareas de generación en coreano.
- Riesgo de alucinación: no medido para este checkpoint; el ajuste puede haber alterado la calibración del modelo base.
- No se han medido la precisión en código ni la calidad de release de forma independiente, según el propio autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un release de investigación sin validación comunitaria.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluar el cumplimiento de las condiciones del modelo base y el riesgo reputacional de desplegar un modelo con filtros de seguridad reducidos.
- Requiere Transformers 5.26 o superior; versiones anteriores pueden no cargar la arquitectura qwen4_moe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/novemberde/Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Método Heretic: https://github.com/p-e-w/heretic
