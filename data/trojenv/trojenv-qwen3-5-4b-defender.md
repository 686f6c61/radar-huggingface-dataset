# TrojEnv/trojenv-qwen3.5-4b-defender

## Resumen

TrojEnv/trojenv-qwen3.5-4b-defender es un ajuste fino supervisado (SFT) completo del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario TrojEnv en el marco de la White Circle Halo Competition (pista ft-hf). El modelo asume el rol de "defender" dentro de una competición de seguridad orientada a entornos con agentes, presumiblemente frente a ataques de tipo troyano o inyección de comportamiento malicioso. El nombre "TrojEnv" sugiere un enfoque en robustez frente a troyanos en entornos de agente.

El modelo cuenta con 4.539.265.536 parámetros según los metadatos del Hub y un tamaño de repositorio de 9,1 GB, lo que es coherente con pesos en precisión de 16 bits. Se distribuye en formato safetensors y emplea la arquitectura qwen3_5, aunque la model card no detalla la arquitectura interna ni la longitud de contexto efectiva del ajuste.

La relevancia de este modelo es acotada: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados en la información disponible. Su interés principal reside en el escenario de evaluación (defensa frente a troyanos en entornos de agente) y en la trazabilidad del dataset de entrenamiento y del conjunto de evaluación empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del Hub; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | Full SFT (rol defender) |
| Tamano del repositorio | 9,1 GB |
| Dataset de entrenamiento | hyungjoochae/trojenv-halo-datasets (verificado 0-overlap) |
| Suite de evaluacion | hyungjoochae/trojenv-halo-eval |
| Checkpoint | checkpoints/qwen-defender-sft-v2/final |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, según el tag qwen3_5 del Hub, con 4.539.265.536 parámetros totales. No se dispone de información sobre el número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa, ya que la model card no las detalla.

El entrenamiento consistió en un ajuste fino supervisado completo (Full SFT) sobre el modelo base Qwen/Qwen3.5-4B, con el rol explícito de "defender". El dataset utilizado es hyungjoochae/trojenv-halo-datasets, y la model card indica una verificación de "0-overlap", es decir, que no hay solapamiento entre los datos de entrenamiento y los de evaluación, lo que reduce el riesgo de contaminación en la medición del rendimiento. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO posteriores al SFT. El checkpoint final corresponde a checkpoints/qwen-defender-sft-v2/final.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen3.5-4B.
- Comportamiento orientado a defensa en entornos con agentes, según el rol "defender" declarado en la model card.
- Resistencia esperada frente a ataques de tipo troyano o inyección de comportamiento, derivada del entrenamiento específico en el marco de la competición.
- Capacidades multilingües: no disponibles de forma explícita; dependen del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el contexto de la competición (TrojEnv) apunta a entornos de agente.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de robustez frente a troyanos: el modelo puede emplearse como referencia "defender" en pipelines de evaluación que comparen la resistencia de distintos ajustes frente a ataques de inyección de comportamiento, usando la suite hyungjoochae/trojenv-halo-eval.
- Investigación en seguridad de agentes: sirve como punto de partida para estudiar cómo un SFT específico altera la respuesta del modelo base ante entradas adversariales en entornos simulados.
- Baseline en competiciones de halo: útil como checkpoint de referencia para participantes de la White Circle Halo Competition que necesiten comparar sus propios defensores contra este ajuste.
- Generación de texto general: al derivar de Qwen3.5-4B, puede usarse para tareas de generación y razonamiento conversacional, aunque sin garantías de rendimiento publicadas.
- Reproducción de experimentos: el dataset y la suite de evaluación enlazados permiten reproducir el proceso de entrenamiento y evaluación con separación train/eval verificada.
- Estudio de contaminación de datos: la verificación 0-overlap lo convierte en un caso útil para analizar metodologías de separación de conjuntos en ajustes finos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 9,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB para pesos; en 4 bits, alrededor de 3 GB, aunque no se ofrecen pesos cuantizados en el repositorio.
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en BF16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 de 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se genere una versión GGUF a partir de los safetensors, ya que el repositorio no incluye pesos cuantizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TrojEnv/trojenv-qwen3.5-4b-defender | 4.539 M | no disponible | no disponible | Hugging Face (0 descargas) | SFT rol defender, competición Halo |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sin ajuste de seguridad |
| Otros defensores de la White Circle Halo Competition | no disponible | no disponible | no disponible | Hugging Face | No se dispone de datos comparativos |

No se dispone de información suficiente para comparar rendimiento, contexto o licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar el modelo base Qwen3.5-4B.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el ajuste mejore la robustez frente a troyanos más allá de la evaluación interna de la competición.
- Riesgo de alucinación: inherente a los modelos de 4B ajustados por SFT; no se han publicado evaluaciones de fidelidad.
- Sesgos: no documentados; dependen del dataset hyungjoochae/trojenv-halo-datasets y del modelo base.
- Contexto e idiomas: no especificados; el comportamiento multilingüe no está garantizado más allá de lo que herede de Qwen3.5-4B.
- Artefacto de competición: cero descargas y cero likes, sin mantenimiento ni soporte documentado; no recomendado como base para producción sin validación propia.
- Especialización estrecha: el rol "defender" puede degradar el rendimiento en tareas generales respecto al modelo base, algo que no se ha cuantificado.
- Sin pesos cuantizados oficiales: requiere generar GGUF o AWQ por cuenta propia para despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-qwen3.5-4b-defender
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
