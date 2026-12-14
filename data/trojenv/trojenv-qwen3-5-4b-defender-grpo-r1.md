# TrojEnv/trojenv-qwen3.5-4b-defender-grpo-r1

## Resumen

TrojEnv/trojenv-qwen3.5-4b-defender-grpo-r1 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario TrojEnv en el marco de la White Circle Halo Competition (pista `ft-hf`). El modelo cumple el rol de "defender" (defensor) dentro de un entorno de competición orientado a robustez frente a ataques de tipo troyano, y se ha entrenado mediante SFT completo seguido de una fase de GRPO offline (R1). El nombre y las etiquetas del repositorio (`trojenv`, `defender`, `halo-competition`) sitúan al modelo en el ámbito de la seguridad de modelos y los entornos de evaluación adversarial.

El modelo hereda la arquitectura y el tamaño del Qwen3.5-4B original: aproximadamente 4.539 millones de parámetros (4,54 mil millones) según los metadatos del Hub, con pesos en formato safetensors y un repositorio de 9,1 GB, lo que es coherente con pesos en precisión de 16 bits. No se dispone de información publicada sobre la longitud de contexto, los idiomas soportados ni la licencia en la información proporcionada.

Su relevancia es acotada y específica: se trata de un artefacto de competición con cero descargas y cero valoraciones en el momento de la consulta, pensado para evaluar estrategias de defensa (detección o mitigación de comportamientos troyanos) más que para uso general en producción. La ficha refleja esta naturaleza y marca explícitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Rol en la competicion | defender (SFT completo + GRPO offline R1) |
| Tamano del repositorio | 9,1 GB |
| Dataset de entrenamiento | hyungjoochae/trojenv-halo-datasets (verificado 0 solapamiento) |
| Suite de evaluacion | hyungjoochae/trojenv-halo-eval |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,54 mil millones de parámetros. Sobre esa base se aplica un ajuste fino supervisado completo (Full SFT) seguido de una fase de optimización con GRPO offline (R1), una variante de aprendizaje por refuerzo con preferencias que optimiza recompensas grupales sin necesidad de un modelo de recompensa explícito en línea. El entrenamiento se realizó con la herramienta Halo para la White Circle Halo Competition, en la pista `ft-hf`.

El dataset de entrenamiento es hyungjoochae/trojenv-halo-datasets, del que la model card afirma una verificación de "0 solapamiento" (0-overlap verified), presumiblemente para evitar contaminación entre entrenamiento y evaluación. La evaluación se realiza con la suite hyungjoochae/trojenv-halo-eval. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre la innovación técnica del rol "defender" (por ejemplo, qué comportamientos de defensa se premian en la recompensa de GRPO). El checkpoint final indicado es `checkpoints/qwen-defender-grpo-r1/final`.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Comportamiento de "defensor" en entornos de competición adversarial (trojenv): presumiblemente orientado a detectar, resistir o mitigar comportamientos troyanos, aunque la model card no detalla la tarea exacta.
- Ajuste por refuerzo (GRPO offline R1) orientado a la recompensa definida en la competición.
- Soporte de tool calling / function calling: no disponible (no se documenta; depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de robustez adversarial: usar el modelo como "defensor" de referencia en la suite trojenv-halo-eval para medir la resistencia de un sistema frente a ataques troyanos, aprovechando que fue entrenado específicamente para ese rol.
- Investigación en seguridad de modelos: servir como punto de comparación (baseline) entre estrategias de defensa dentro de la competición White Circle Halo, ya que su entrenamiento (SFT + GRPO) está documentado y es reproducible.
- Estudio de GRPO offline: analizar cómo la fase de refuerzo con recompensas grupales modifica el comportamiento respecto al SFT completo, comparando checkpoints intermedios si estuvieran disponibles.
- Reproducción de experimentos de competición: reentrenar o evaluar variantes sobre el mismo dataset (trojenv-halo-datasets) y la misma suite de evaluación para validar resultados de la pista `ft-hf`.
- Generación de texto en tareas acotadas: al ser un modelo de 4,54 mil millones de parámetros, puede ejecutarse en una sola GPU consumer para prototipos de generación de texto, siempre que se acepte la ausencia de garantías de licencia e idioma.
- Docencia y talleres sobre alineación y seguridad: ilustrar el ciclo completo SFT → GRPO y la evaluación con suites específicas de competición en un modelo de tamaño manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente referencia la suite de evaluación trojenv-halo-eval, sin cifras de MMLU, HumanEval, GSM8K ni métricas propias de la competición.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB para contextos moderados.
- Cuantización a 8 bits: en torno a 5-6 GB de pesos; a 4 bits: en torno a 3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con concurrencia y contexto largo; RTX 4090 (24 GB) para fp16 sin problemas; RTX 3090/4080 (16-24 GB) viables en fp16 con contexto limitado.
- Cabe en GPU consumer: sí, en RTX 4090, 3090 y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estos dos últimos requerirían convertir los pesos safetensors a GGUF), y transformers con `device_map`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrojEnv/trojenv-qwen3.5-4b-defender-grpo-r1 | 4,54 mil millones | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (modelo base) | aprox. 4 mil millones | no disponible en la informacion | no disponible | la del modelo base (no confirmada aqui) | Hugging Face |
| Alternativas de la misma categoria (defensores en competiciones adversariales) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada; la comparación con el modelo base es la única referencia fiable, y este ajuste añade el rol de defensor y la fase GRPO.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; verificar con el autor antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: el comportamiento multilingüe es incierto y depende del modelo base.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; el ajuste GRPO no garantiza factualidad fuera de la tarea de competición.
- Especialización estrecha: el entrenamiento está orientado al rol "defender" en un entorno de competición concreto; su rendimiento en tareas generales puede diferir del modelo base.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de entrenamiento, que no se describe en detalle.
- Artefacto de competición: cero descargas y cero valoraciones en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.
- Sin benchmarks publicados: no hay métricas que respalden afirmaciones de calidad; cualquier evaluación debe hacerse con la suite trojenv-halo-eval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-qwen3.5-4b-defender-grpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
