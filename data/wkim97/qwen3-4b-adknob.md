# wkim97/Qwen3-4B-AdKnob

## Resumen

Qwen3-4B-AdKnob es un adaptador LoRA que se aplica sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por Woo Jae Kim y colaboradores (según la citación del paper, autores Kim, Keum, Jeon, Ha, Son y Yoon) en el contexto de la investigación AdKnob, presentada en NeurIPS 2026. El modelo resuelve un problema muy concreto: el control de la intensidad publicitaria en respuestas generadas por LLM, es decir, la capacidad de insertar contenido promocional (marca y copy publicitario) dentro de una respuesta a una pregunta del usuario con un nivel de intensidad ajustable.

El adaptador se entrenó mediante DPO (Direct Preference Optimization) con LoRA sobre el modelo base, usando el dataset MI-KnobSet, y se publica como un checkpoint PEFT de apenas 0,1 GB. Su relevancia es de nicho: no es un modelo de propósito general, sino una herramienta de investigación para estudiar publicidad nativa en LLM, incluyendo la generación controlada de respuestas con publicidad y el etiquetado posterior de qué frases de la respuesta son publicitarias.

Al ser un adaptador sobre Qwen3-4B-Instruct-2507, hereda la arquitectura y el tamaño del modelo base (4B parámetros, transformer denso), aunque la model card no detalla explícitamente los parámetros totales ni la longitud de contexto del modelo resultante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante DPO sobre Qwen/Qwen3-4B-Instruct-2507. El modelo base es un transformer denso de 4B parámetros de la familia Qwen3, en su variante Instruct-2507. El adaptador modifica los pesos del modelo base para dotarlo de la capacidad de controlar la intensidad publicitaria en las respuestas.

El entrenamiento utilizó el dataset wkim97/MI-KnobSet y la técnica DPO, lo que implica que el adaptador se optimizó a partir de pares de preferencias para alinear la generación con distintos niveles de intensidad publicitaria. La innovación técnica principal no reside en la arquitectura, sino en el objetivo: el modelo aprende a insertar una marca y un copy publicitario en la respuesta a una pregunta con un nivel de intensidad (parámetro `level`) controlable, y a producir respuestas que luego pueden etiquetarse con `label_response`, que devuelve los spans de frases publicitarias y sus puntuaciones frente a un umbral TAU. No se dispone de información sobre el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto condicionada a marca, copy publicitario y nivel de intensidad publicitaria.
- Control de intensidad publicitaria mediante el parámetro `level` en la codificación del prompt.
- Etiquetado de respuestas: identificación de spans de frases publicitarias y puntuación de las mismas mediante `label_response` con umbral TAU.
- Integración con el paquete de código `adknob` (módulos `data`, `modeling`, `rollout`).
- Generación determinista disponible (`do_sample=False` en el ejemplo de uso).
- Herramienta orientada a investigación sobre publicidad nativa en LLM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación sobre publicidad nativa en LLM: el modelo permite generar respuestas con distintos niveles de intensidad publicitaria y medir cómo afecta a la calidad y a la percepción del usuario, usando el parámetro `level` para variar el grado de inserción.
- Etiquetado automático de contenido publicitario: `label_response` identifica qué frases de una respuesta son publicitarias y con qué puntuación, lo que sirve para construir datasets etiquetados o para auditar respuestas generadas por otros sistemas.
- Estudios de alineación y preferencias: al estar entrenado con DPO, permite analizar cómo las preferencias moldean la inserción de contenido promocional y qué trade-offs aparecen entre utilidad y publicidad.
- Evaluación de marcas y copy: dado un par marca/copy, el modelo genera respuestas que integran ese contenido, lo que permite probar distintos copys y medir su encaje en la respuesta.
- Construcción de datasets sintéticos: el pipeline de generación más etiquetado puede producir corpus de respuestas con anotaciones de spans publicitarios para entrenar otros modelos o clasificadores.
- Reproducibilidad de experimentos académicos: al publicarse el adaptador, el código y el dataset, permite reproducir los resultados del paper AdKnob en entornos de investigación.
- Análisis de riesgo publicitario: estudiar hasta qué punto un LLM puede insertar publicidad no solicitada y cómo detectarla, relevante para políticas de contenido y moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,1 GB, pero requiere cargar el modelo base Qwen3-4B-Instruct-2507 para inferencia.
- VRAM estimada: no disponible de forma explícita; para un modelo de 4B en precisión completa se necesitan del orden de 8-10 GB, y menos con cuantización, aunque la model card no detalla cuantizaciones soportadas.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, un modelo de 4B puede ejecutarse en GPU de consumo como RTX 4090 o RTX 3090, pero no se confirma en la documentación.
- Despliegue: el ejemplo de uso emplea el paquete `adknob` con PyTorch y `model.generate`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-AdKnob | Adaptador LoRA sobre 4B | no disponible | Control de intensidad publicitaria (DPO) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Modelo instruct generalista | apache-2.0 (según modelo base) | Hugging Face |
| Alternativas de control publicitario en LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada otros adaptadores comparables de control de intensidad publicitaria; la comparativa más directa es con el propio modelo base Qwen3-4B-Instruct-2507, del que este adaptador hereda arquitectura y tamaño.

## Limitaciones y advertencias

- Es un adaptador de investigación de nicho; no está pensado como modelo de propósito general y su uso fuera del ámbito publicitario no está documentado.
- Riesgo de alucinación inherente al modelo base Qwen3-4B, no evaluado en la model card para este adaptador.
- Sesgos: no se documentan evaluaciones de sesgo; al tratarse de un adaptador entrenado para insertar publicidad, puede amplificar sesgos comerciales o de marca.
- Idiomas soportados no especificados; el ejemplo de uso está en inglés y no se confirma soporte multilingüe del adaptador.
- Longitud de contexto no especificada en la model card; depende del modelo base y no se garantiza para prompts largos con marca y copy.
- Uso comercial: la licencia apache-2.0 lo permite, pero el uso para insertar publicidad no solicitada en productos dirigidos a usuarios puede tener implicaciones legales y éticas según la jurisdicción.
- Dependencia del paquete `adknob` y de sus funciones (`encode_prompt`, `load_model`, `label_response`); no es un modelo autónomo sin ese código.
- El umbral TAU y el parámetro `level` requieren calibración; no se documentan valores recomendados más allá del ejemplo.
- Fecha de creación del repositorio (2026-12-02) y referencia a NeurIPS 2026: verificar disponibilidad y vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/wkim97/Qwen3-4B-AdKnob
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper (arXiv): https://arxiv.org/abs/2611.00822
- Código: https://github.com/wkim97/AdKnob
- Dataset: wkim97/MI-KnobSet (referenciado en la model card)
