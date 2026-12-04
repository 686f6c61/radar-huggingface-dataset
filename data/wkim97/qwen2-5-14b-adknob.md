# wkim97/Qwen2.5-14B-AdKnob

## Resumen

Qwen2.5-14B-AdKnob es un adaptador LoRA publicado por wkim97 sobre el modelo base Qwen/Qwen2.5-14B-Instruct. El adaptador implementa la técnica AdKnob, presentada en el artículo "AdKnob: Ad Intensity Control and Labeling for LLM-Native Advertising" (NeurIPS 2026), que permite controlar la intensidad con la que un modelo de lenguaje inserta contenido publicitario en sus respuestas y etiquetar automáticamente qué frases de una respuesta constituyen publicidad.

El modelo resuelve un problema específico del ámbito de la publicidad nativa en LLM: dado un anunciante y un texto publicitario, el modelo genera respuestas a preguntas del usuario con un nivel de intensidad publicitaria configurable (por ejemplo, nivel 3), y un segundo componente permite clasificar qué fragmentos de la respuesta son publicitarios mediante puntuaciones comparadas con un umbral (TAU). El repositorio incluye código auxiliar en el paquete `adknob` para codificar prompts, cargar el modelo y etiquetar respuestas.

Es relevante por su enfoque poco habitual: no es un modelo de propósito general, sino un checkpoint especializado en una tarea de control y etiquetado de publicidad dentro de respuestas generadas. Se distribuye como adaptador PEFT (0,3 GB) sobre el modelo base de 14 mil millones de parámetros de Qwen, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-14B-Instruct |
| Parametros totales | 14 mil millones (modelo base); adaptador LoRA de tamano no especificado (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Qwen2.5) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14 mil millones de parámetros. El entrenamiento del adaptador se realiza mediante DPO (Direct Preference Optimization) con LoRA, según indican las etiquetas de la model card (`dpo`, `lora`). El dataset utilizado es wkim97/MI-KnobSet, un conjunto de datos específico para la tarea de control de intensidad publicitaria.

La innovación técnica principal es el mecanismo AdKnob, que permite condicionar la generación a un nivel de intensidad publicitaria (parámetro `level` en el ejemplo de uso) y, por separado, etiquetar las frases de una respuesta generada como publicitarias o no mediante `label_response`, que devuelve spans y puntuaciones comparadas con un umbral TAU. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto condicionada a un nivel de intensidad publicitaria configurable (parámetro `level`).
- Inserción controlada de contenido de marca y copy publicitario en respuestas a preguntas del usuario.
- Etiquetado de respuestas: identificación de spans (fragmentos) publicitarios dentro de una respuesta generada.
- Puntuación de fragmentos publicitarios y filtrado mediante umbral TAU.
- Codificación de prompts con marca, copy publicitario, pregunta y nivel de intensidad.
- Generación determinista disponible (`do_sample=False` en el ejemplo).
- Capacidades heredadas del modelo base Qwen2.5-14B-Instruct (generación, razonamiento, código, multilingüismo), aunque no se documentan explícitamente en la model card para este adaptador.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre publicidad nativa en LLM: permite estudiar cómo varía la inserción de contenido publicitario según el nivel de intensidad configurado, generando respuestas con distintos grados de promoción de marca para análisis comparativo.
- Etiquetado automático de datasets publicitarios: la función `label_response` permite anotar qué frases de una respuesta son publicitarias, facilitando la construcción de corpus etiquetados para entrenar o evaluar otros modelos.
- Auditoría de respuestas generadas: dado un modelo que inserta publicidad, AdKnob puede usarse para detectar y cuantificar la presencia de contenido promocional en sus salidas mediante las puntuaciones frente a TAU.
- Simulación de escenarios de marketing conversacional: generar respuestas a preguntas de usuarios (por ejemplo, sobre servicios bancarios) con un nivel de promoción controlado para evaluar la percepción del usuario.
- Evaluación de sesgo publicitario: comparar respuestas con nivel 0 y nivel alto para medir el impacto de la intensidad publicitaria en la calidad y neutralidad del texto.
- Desarrollo de sistemas de publicidad nativa controlada: integrar el adaptador en pipelines que requieran insertar promociones de marca de forma dosificada y verificable, con etiquetado posterior de los fragmentos promocionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,3 GB, pero requiere cargar el modelo base Qwen2.5-14B-Instruct completo para la inferencia.
- VRAM estimada para el modelo base en precisión completa (FP16/BF16): aproximadamente 28 GB, más overhead de activaciones y KV cache.
- VRAM estimada con cuantización de 8 bits: en torno a 15-16 GB; con 4 bits: en torno a 8-9 GB (estimaciones para el modelo base, no confirmadas en la model card).
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con suficiente VRAM (RTX 4090 de 24 GB en FP16 ajustado o cuantizado; RTX 3090 similar).
- Cabe en GPU consumer con cuantización (por ejemplo, RTX 4090, RTX 3090, o GPUs de 16 GB con cuantización 4 bits).
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador; compatible con frameworks que soporten PEFT (transformers + peft). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-AdKnob | 14B (base) + LoRA | no disponible | Control y etiquetado de publicidad | apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-14B-Instruct | 14B | no disponible | Instrucciones generales | apache-2.0 | Hugging Face |
| Alternativas especializadas en publicidad nativa en LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables en la misma tarea específica de control de intensidad publicitaria y etiquetado.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de propósito general; su uso está orientado a la tarea de publicidad nativa y etiquetado, por lo que su rendimiento fuera de ese dominio no está documentado.
- Requiere el modelo base Qwen2.5-14B-Instruct y el paquete de código `adknob` para su uso; no es autónomo.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente para este adaptador.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento con contenido publicitario puede introducir sesgos hacia marcas o sectores concretos del dataset MI-KnobSet.
- El etiquetado depende del umbral TAU; una elección inadecuada puede producir falsos positivos o negativos en la detección de contenido publicitario.
- Idiomas soportados no documentados; se heredan del modelo base, pero no se confirma su comportamiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base y del dataset.
- El repositorio tiene muy pocas descargas (25) y ningún "like", lo que sugiere escasa validación por parte de la comunidad; conviene tratarlo como un artefacto de investigación.
- No se documentan limitaciones de contexto específicas ni resultados de evaluación reproducibles en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wkim97/Qwen2.5-14B-AdKnob
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Artículo (arXiv): https://arxiv.org/abs/2611.00822
- Código: https://github.com/wkim97/AdKnob
- Dataset: https://huggingface.co/datasets/wkim97/MI-KnobSet
