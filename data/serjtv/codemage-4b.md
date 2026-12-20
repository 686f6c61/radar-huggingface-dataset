# SerjTv/CodeMage-4B

## Resumen

CodeMage-4B es un adaptador LoRA en desarrollo para generación de código, construido sobre el modelo base Qwen/Qwen3.5-4B (Apache-2.0) por el autor SerjTv. El proyecto aplica QLoRA (4-bit NF4) para especializar el modelo base en generación de código Python a partir de instrucciones en inglés, usando exclusivamente datos de entrenamiento escritos por humanos y con licencia permisiva (codeparrot/apps, MIT).

El modelo se encuentra en estado de trabajo en curso: el repositorio contiene la model card, avisos de licencia y el resumen del experimento, pero los pesos del adaptador y los resultados finales de benchmarks todavía no se han publicado. El adaptador LoRA tiene aproximadamente 21,2 M de parámetros entrenables (0,47 % del modelo base), con rango r=16 y alpha=16 sobre las capas lineales del modelo de lenguaje.

Su relevancia radica en explorar el ajuste fino eficiente en parámetros (QLoRA) de modelos híbridos pequeños (Gated DeltaNet + atención con compuertas) sobre datos de código abiertos y sin datos generados por OpenAI, así como en documentar el proceso en hardware de consumo (una RTX 2060 SUPER de 8 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención con compuertas (modelo base Qwen3.5-4B), con adaptador LoRA |
| Parámetros totales | ~4B (modelo base) + ~21,2M entrenables en el adaptador LoRA (0,47 %) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens en el modelo base; entrenamiento con secuencias de hasta 2.048 tokens |
| Tipos de cuantización | QLoRA 4-bit NF4 para entrenamiento; cuantizaciones de inferencia no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (los pesos aún no están publicados); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B emplea una arquitectura híbrida que combina capas Gated DeltaNet con capas de atención con compuertas, y es un modelo unificado de visión y lenguaje con contexto nativo de hasta 262.144 tokens. Sobre este base se aplica un adaptador LoRA con r=16, alpha=16 y dropout=0,05 en las capas lineales del modelo de lenguaje, entrenado mediante QLoRA en 4 bits NF4.

El entrenamiento se realiza con PyTorch, Transformers v5, TRL SFTTrainer, PEFT, bitsandbytes y Unsloth, en una única NVIDIA GeForce RTX 2060 SUPER de 8 GB. En GPUs Turing, las capas Gated DeltaNet se entrenan en float32 porque el backward en float16 produce NaN; el pico de VRAM durante el entrenamiento es de aproximadamente 4,5–5,8 GB. Se usa la plantilla ChatML de Qwen en modo no-thinking (bloque think vacío) y se enmascaran los tokens del prompt en la pérdida (train_on_responses_only).

Los datos de entrenamiento provienen exclusivamente de codeparrot/apps (licencia MIT), con soluciones Python escritas por humanos. La ejecución actual usa 5.000 ejemplos del split de entrenamiento de APPS, con hasta 3 soluciones humanas distintas por problema, durante 1 época. No se incluyen datos generados por OpenAI.

## Capacidades

- Generación de código Python a partir de instrucciones en inglés, orientada a problemas algorítmicos.
- Explicación de código y asistencia de programación en inglés.
- Generación de texto en modo no-thinking (sin razonamiento encadenado explícito).
- Capacidad de visión y lenguaje heredada del modelo base Qwen3.5-4B (no verificada tras el ajuste fino).
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (el ajuste fino se hizo en modo no-thinking).
- Capacidades multilingües: solo inglés; el autor indica explícitamente que no se ha ajustado con instrucciones en ruso.

## Casos de uso

- Asistencia de programación en investigación: el adaptador sirve para estudiar el efecto del ajuste fino QLoRA sobre modelos híbridos pequeños con datos permisivos, comparando el rendimiento frente al modelo base en HumanEval.
- Generación de soluciones a problemas algorítmicos: entrenado sobre APPS, el modelo puede producir funciones Python para problemas de programación competitiva y algoritmos clásicos (por ejemplo, fusionar intervalos solapados) a partir de una descripción en inglés.
- Evaluación de técnicas de cuantización y entrenamiento en hardware de consumo: el proyecto documenta una configuración reproducible de QLoRA en 8 GB de VRAM (RTX 2060 SUPER), útil como referencia para quienes ajustan modelos de 4B en GPUs de gama media.
- Base para pipelines de generación de código en entornos controlados: al estar bajo Apache-2.0 y entrenado solo con datos MIT, puede integrarse en flujos internos donde se exige trazabilidad de licencias de los datos de entrenamiento.
- Estudio de modelos sin datos sintéticos: sirve como caso de referencia para proyectos que quieren evitar datos generados por OpenAI en el ajuste fino de asistentes de código.
- Prototipado de asistentes de código en inglés: una vez publicados los pesos, puede desplegarse con Transformers + PEFT para pruebas de generación de funciones Python con decodificación greedy.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al modelo base antes del ajuste fino, evaluado en HumanEval (164 tareas Python) con decodificación greedy (do_sample=False), prompt de chat no-thinking, extracción del bloque de código Python y ejecución de los tests oficiales con un tiempo límite de 10 segundos por tarea.

| Modelo | Datos de entrenamiento | HumanEval pass@1 |
|---|---|---:|
| Qwen3.5-4B (instruct) | — | 75,6 % (124/164) |
| Qwen3.5-4B + LoRA (ejecución actual) | APPS (humano, MIT) | En entrenamiento (TBD) |

No se han publicado resultados de benchmarks del adaptador ajustado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 4B en float16 se estiman del orden de 8–10 GB, y en cuantización 4-bit del orden de 3–4 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible en la documentación; el entrenamiento se realizó en una NVIDIA GeForce RTX 2060 SUPER (8 GB, Turing).
- Cabe en GPU de consumo: sí, el entrenamiento QLoRA cupo en 8 GB de VRAM con un pico de 4,5–5,8 GB.
- Opciones de despliegue: Transformers + PEFT (código de ejemplo en la model card con AutoProcessor, AutoModelForMultimodalLM y PeftModel); vLLM, llama.cpp, Ollama y TGI no están documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| CodeMage-4B (este modelo) | ~4B + 21,2M LoRA | 262.144 tokens (base); 2.048 en entrenamiento | HumanEval del adaptador: TBD; base 75,6 % | Apache-2.0 | Adaptador no publicado aún |
| Qwen/Qwen3.5-4B (base) | ~4B | 262.144 tokens | HumanEval 75,6 % (124/164) | Apache-2.0 | Publicado |
| Otras alternativas de 4B para código | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de investigación sin terminar, no un modelo de producción; los pesos del adaptador no están publicados.
- Entrenado solo con instrucciones en inglés; no se ha ajustado con instrucciones en ruso ni otros idiomas.
- Los datos de entrenamiento son únicamente Python y se centran en problemas algorítmicos de programación.
- Entrenado en modo no-thinking; la calidad de razonamiento encadenado puede ser inferior a la del modelo base Qwen3.5-4B.
- Puede alucinar APIs, producir código inseguro o incorrecto y no garantiza que los tests pasen.
- No tiene ajuste de seguridad más allá del modelo base.
- Usos fuera de alcance: aplicaciones críticas de seguridad, despliegue autónomo de código sin revisión humana y generación de malware u otro contenido dañino.
- Las ejecuciones preliminares anteriores fueron descartadas y sus checkpoints no se publicarán; los resultados de benchmarks del adaptador están pendientes.
- La licencia Apache-2.0 permite uso comercial, pero el estado inacabado del modelo desaconseja su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SerjTv/CodeMage-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/apps
- Avisos de terceros: https://huggingface.co/SerjTv/CodeMage-4B/blob/main/THIRD_PARTY_NOTICES.md
- Referencia arXiv (HumanEval): https://arxiv.org/abs/2107.03374
- Referencia arXiv (Codex): https://arxiv.org/abs/2105.09938
