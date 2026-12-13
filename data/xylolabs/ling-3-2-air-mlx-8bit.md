# Xylolabs/Ling-3.2-air-MLX-8bit

## Resumen

Ling-3.2-air-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Ling-3.2-air, desarrollado originalmente por inclusionAI (equipo vinculado a Ant Group). La conversión la firma Xylolabs, que publica una familia de cuantizaciones MLX en 3, 4, 6 y 8 bits. El modelo base es un transformer híbrido de tipo MoE (mezcla de expertos) con atención lineal, disenado para automatización de flujos de trabajo, razonamiento sobre documentos profesionales y tareas agénticas de terminal.

El modelo original tiene 124.000 millones de parámetros totales, de los cuales solo 5.500 millones se activan por token, lo que permite un coste de inferencia muy inferior al de un modelo denso de su tamano. Emplea una arquitectura híbrida con 35 capas KDA (atención lineal) y 7 capas Gated MLA en proporción 5:1, 512 expertos enrutados y 1 experto compartido, con 8 expertos activados. La ventana de contexto nativa que recomienda el autor es de 256K tokens.

La relevancia de esta ficha concreta radica en que es una cuantización de 8 bits (8,42 bits por peso) que preserva prácticamente la precisión del BF16 original: divergencia KL media de 0,0136 y una concordancia top-1 superior al 95% en WikiText-2, chat y texto reservado. Esto la hace útil para desplegar el modelo en hardware Apple Silicon con mlx-lm, aunque el tamano del repositorio (131 GB) exige equipos con memoria unificada muy elevada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, proporción 5:1) |
| Parametros totales | 124.414.211.552 (124B) |
| Parametros activos | 5.5B |
| Longitud de contexto | 256K tokens (receta recomendada por el autor del modelo base) |
| Tipos de cuantizacion | 8 bits MLX (8,42 bits por peso); la familia incluye también 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), requiere `mlx-lm` 0.32.2 o superior |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air emplea una arquitectura híbrida de mezcla de expertos con atención lineal. Concretamente, combina 35 capas KDA (atención lineal con decaimiento) y 7 capas Gated MLA (atención multi-cabeza latente con compuerta), en una proporción 5:1, más 2 capas densas. El MoE cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, con un tamano intermedio de experto de 768 y un tamano intermedio denso de 6144. El hidden size es 2560, con 32 cabezas de atención y un vocabulario de 157.184 tokens.

El modelo base comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, aunque esta cuantización concreta es solo de texto: se omiten los pesos de visión y los de MTP (multi-token prediction). El autor del modelo base recomienda SGLang con decodificación especulativa NEXTN (MTP) y optimizaciones de decodificación para Hopper. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La cuantización MLX aplica un esquema de 8 bits con un fichero de código personalizado (`bailing_moe_v3_clamped.py`) que reproduce los clamps SwiGLU del `config.json` original en las capas 34 a 41.

## Capacidades

- Generación de texto y razonamiento general, con un índice de inteligencia de 23 en Artificial Analysis Intelligence Index v5.0.1.
- Automatización de flujos de trabajo: 61% en AutomationBench-AA, frente al 15,7% del modelo predecesor.
- Razonamiento sobre documentos profesionales: tasa de aprobación total del 16% en GDP.pdf y Elo de 1340 en AA-Briefcase v1.1.
- Tareas agénticas de terminal: 27% de tasa de aprobación en Terminal-Bench 4.0.
- Análisis cuantitativo de datos y trabajo legal: 87,7% de aprobación de criterios en Harvey LAB-AA v1.1.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el perfil agéntico del modelo base lo hace plausible.
- Capacidades de visión: omitidas en esta cuantización (solo texto).

## Casos de uso

- Automatización de flujos de trabajo administrativos: el modelo base obtiene un 61% en AutomationBench-AA, por lo que puede encadenar pasos multi-etapa sobre herramientas y APIs en entornos de oficina, con la ventaja de que solo activa 5,5B de parámetros por token.
- Análisis de documentos profesionales largos: con 256K tokens de contexto, puede procesar contratos, informes financieros o expedientes completos sin trocear, lo que encaja con su rendimiento en GDP.pdf y AA-Briefcase.
- Asistencia legal y revisión de contratos: el 87,7% de aprobación de criterios en Harvey LAB-AA v1.1 lo hace adecuado para tareas de extracción y verificación de cláusulas, siempre con revisión humana dada su tasa de alucinación material.
- Agentes de terminal y operaciones de CI/CD: el 27% en Terminal-Bench 4.0 permite usarlo en tareas de ejecución de comandos y depuración de pipelines, con supervisión.
- Análisis cuantitativo de datos: puede generar y explicar scripts de análisis, interpretar resultados tabulares y redactar informes, aprovechando su rendimiento en tareas de razonamiento sobre documentos.
- Despliegue local en estaciones de trabajo Apple Silicon: al estar en formato MLX, se ejecuta con mlx-lm en equipos con memoria unificada suficiente, útil para prototipado y entornos con requisitos de privacidad.
- Investigación sobre cuantización: la familia de cuantizaciones de Xylolabs (3, 4, 6 y 8 bits) con métricas KL publicadas sirve para estudiar el impacto de la precisión en modelos MoE híbridos.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización publicadas por Xylolabs, medidas en NVIDIA H200 con backend MLX CUDA frente a BF16:

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit | 131,001 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |
| MLX 6-bit | 102,941 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| MLX 4-bit | 72,742 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| MLX 3-bit | 57,642 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |

Resultados del modelo base Ling-3.2-air en evaluaciones del autor:

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| AutomationBench-AA | 61% |
| GDP.pdf (all-pass) | 16% |
| AA-Briefcase v1.1 (Elo) | 1340 |
| Terminal-Bench 4.0 | 27% |
| Harvey LAB-AA v1.1 (criterios) | 87,7% |
| Harvey LAB-AA v1.1 (all-pass, antes de control de alucinación) | 8,3% |
| Harvey LAB-AA v1.1 (all-pass, después de control de alucinación) | 0,8% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 131 GB, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead del runtime. No cabe en GPUs de consumo convencionales.
- GPU recomendadas: el autor del modelo base cita 4 GPUs de clase 141 GB (H20-3e o H200) o un nodo Blackwell de 4 GPUs para la receta con 256K de contexto en SGLang. Para MLX se midió en H200 con backend CUDA.
- Apple Silicon: es el destino natural del formato MLX; requiere equipos con memoria unificada de 128 GB o superior, y en la práctica más para contexto largo.
- Opciones de despliegue: mlx-lm (obligatorio `--trust-remote-code`), SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL` para el modelo base). No se documentan opciones GGUF, vLLM ni Ollama para esta cuantización.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-8bit | 124B | 5,5B | 256K | MIT | safetensors MLX 8-bit |
| Ling-3.2-air (base) | 124B | 5,5B | 256K | MIT | safetensors BF16 |
| Ling-3.2-air-MLX-4bit | 124B | 5,5B | 256K | MIT | safetensors MLX 4-bit |
| Ling-3.2-air-MLX-3bit | 124B | 5,5B | 256K | MIT | safetensors MLX 3-bit |

No se dispone de información sobre modelos de otros desarrolladores comparables en la misma categoría (MoE híbrido de ~124B con activación de ~5,5B) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 8 bits introduce una divergencia KL media de 0,0136 frente a BF16; aunque es baja, no es nula y puede acumularse en tareas de razonamiento largo.
- El modelo base muestra una caída muy acusada en Harvey LAB-AA v1.1 tras el control de alucinación material: del 8,3% al 0,8% de all-pass. El riesgo de alucinación en tareas legales y documentales es alto y exige verificación humana.
- Esta cuantización omite los pesos de visión y de MTP, por lo que no admite entrada multimodal ni decodificación especulativa NEXTN.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe homogéneo.
- La licencia MIT permite uso comercial, pero conviene revisar el fichero NOTICE por posibles atribuciones adicionales del modelo base.
- Requiere `--trust-remote-code`, lo que implica ejecutar código personalizado del repositorio; conviene auditar `bailing_moe_v3_clamped.py` antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- El contexto de 256K es la receta recomendada por el autor del modelo base; no se especifica si la cuantización MLX conserva esa ventana completa en la práctica.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantización MLX 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL (arquitectura relacionada): https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
