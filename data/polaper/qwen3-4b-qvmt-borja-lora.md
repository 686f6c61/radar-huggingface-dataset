# polaper/qwen3-4b-qvmt-borja-lora

## Resumen

El modelo `polaper/qwen3-4b-qvmt-borja-lora` es un adaptador LoRA de comportamiento entrenado sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario polaper. No se trata de un modelo de lenguaje generalista, sino de un adaptador especializado que da vida al personaje Borja dentro de un entorno interactivo 3D multiagente denominado QVMT. El adaptador modela un perfil de personalidad muy concreto: egocéntrico, dramático, con excusas imposibles y cero autocrítica, empleando español coloquial de la localidad vizcaína de Basauri.

El adaptador se ha entrenado mediante una combinación de SFT (3 épocas) y DPO cruzado (1 época) sobre 693 escenas de SFT (620 reales y 73 de grounding) y 262 pares DPO extraídos con un pipeline multimodal que combina Whisper, WavLM, Qwen2.5-VL, Qwen3-8B y técnicas de grounding anti-IA. El resultado es un adaptador de rango 32 con alpha 32 que produce salidas estructuradas: un pensamiento privado delimitado por etiquetas think seguido de un JSON tipado con acción, objetivo, emoción y diálogo.

La relevancia de este modelo radica en su enfoque de "behavior model" o modelo de comportamiento, una categoría emergente que no busca responder preguntas generales sino mantener una personalidad consistente y generar acciones estructuradas dentro de simulaciones interactivas. Su diseño Multi-LoRA permite cargar varios personajes sobre una misma instancia del modelo base, lo que reduce costes de despliegue en entornos con múltiples agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=32, alpha=32) |
| Parametros totales | No disponible (adaptador LoRA sobre Qwen3-4B; el repo ocupa 0,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B, no especificada en la model card) |
| Tipos de cuantizacion | El ejemplo de uso emplea 4-bit NF4 con doble cuantizacion (BitsAndBytes); el adaptador en si son pesos LoRA en safetensors |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-4B, un transformer decoder-only, y se entrena mediante PEFT con rango 32 y alpha 32. El entrenamiento combina dos fases: una primera de SFT durante 3 épocas sobre 693 escenas (620 reales y 73 de grounding) y una segunda de DPO cruzado de 1 época sobre 262 pares. Los datos se extrajeron con un pipeline multimodal que integra Whisper para transcripción de audio, WavLM para características de voz, Qwen2.5-VL para comprensión visual y Qwen3-8B para generación, junto con técnicas de grounding anti-IA para evitar que el modelo produzca respuestas genéricas o reconocibles como artificiales.

La innovación principal es el formato de salida estructurado: el modelo genera primero un pensamiento privado entre etiquetas think y después un objeto JSON con los campos `action`, `target`, `emotion` y `speech`. Las acciones están restringidas a un vocabulario cerrado (look_at_camera, sit, stand, walk_to, pace_nervously, gesticulate, point_at, check_phone, read, drink, eat, sigh, idle, open_fridge). El diseño Multi-LoRA permite cargar simultáneamente el adaptador de Borja y el de su compañero Joseba sobre la misma instancia del modelo base, activando uno u otro según el personaje que deba responder.

## Capacidades

- Generación de pensamiento privado y acciones estructuradas en formato JSON tipado con campos de acción, objetivo, emoción y diálogo.
- Interpretación del estado de un entorno 3D (lugar, objetos presentes, personajes) y de los diálogos públicos de otros agentes.
- Roleplay consistente con un perfil de personalidad definido: egocéntrico, dramático, evasivo y con español coloquial de Basauri.
- Generación de diálogo en español coloquial con registro local.
- Soporte de Multi-LoRA: convivencia de varios adaptadores de personaje sobre un mismo modelo base.
- No se documentan capacidades de tool calling, function calling, razonamiento matemático, código, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Simulación de agentes conversacionales en entornos 3D: el adaptador genera acciones y diálogo coherentes con el estado del entorno, lo que permite poblar escenas interactivas con personajes con personalidad propia sin programar árboles de comportamiento manualmente.
- Videojuegos narrativos con NPCs dinámicos: al producir JSON tipado con acciones válidas, el motor del juego puede ejecutar directamente las decisiones del personaje sin necesidad de un parser complejo.
- Investigación en modelos de comportamiento: sirve como caso de estudio de cómo el SFT más DPO puede moldear un perfil de personalidad concreto manteniendo la coherencia a lo largo de múltiples turnos.
- Prototipado de experiencias multiagente: junto con el adaptador de Joseba, permite desplegar dos personajes con personalidades distintas sobre una sola instancia del modelo base, reduciendo el coste de VRAM frente a cargar dos modelos completos.
- Generación de contenido narrativo con voz propia: útil para escribir diálogos de un personaje con un registro lingüístico muy marcado (español coloquial de Basauri) manteniendo consistencia estilística.
- Evaluación de técnicas anti-IA: el pipeline de grounding empleado en los datos de entrenamiento puede replicarse para estudiar cómo evitar que los personajes suenen genéricos o artificiales en producciones interactivas.
- Docencia y demostraciones de PEFT: el repositorio, con su código y ADRs públicos, sirve como ejemplo práctico de entrenamiento de adaptadores LoRA con SFT y DPO para perfiles de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo de la model card emplea cuantizacion 4-bit NF4 del modelo base Qwen3-4B, lo que permite ejecutarlo en GPUs de consumo con al menos 6-8 GB de VRAM. En precisión completa (bf16) el modelo base de 4B requiere aproximadamente 8-10 GB de VRAM, más el overhead del adaptador (0,8 GB en disco).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizacion 4-bit; A100 o H100 para despliegues multi-LoRA con varios personajes simultáneos en bf16.
- Cabe en GPU de consumo: sí, con cuantizacion 4-bit en GPUs de 8 GB o más; en bf16 en GPUs de 12 GB o más.
- Opciones de despliegue: transformers + peft (documentado en la model card), con soporte de BitsAndBytes para cuantizacion. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| polaper/qwen3-4b-qvmt-borja-lora | Adaptador sobre Qwen3-4B | No disponible | LoRA de comportamiento | Apache 2.0 | Hugging Face |
| polaper/qwen3-4b-qvmt-joseba-lora | Adaptador sobre Qwen3-4B | No disponible | LoRA de comportamiento | No disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible | LLM generalista | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para el personaje Borja y el formato de salida JSON con vocabulario de acciones cerrado; fuera de ese contexto su comportamiento no está garantizado.
- El idioma de entrenamiento es únicamente español coloquial de Basauri; no se documenta soporte para otros idiomas o registros.
- Riesgo de alucinación en el contenido del diálogo y en las acciones generadas, ya que el modelo prioriza la coherencia del personaje sobre la veracidad factual.
- El perfil de personalidad es deliberadamente egocéntrico y dramático; no es adecuado para aplicaciones de atención al cliente, asistencia factual o cualquier uso que requiera neutralidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe verificarse por separado.
- El pipeline de datos emplea técnicas de grounding anti-IA; no se documenta el impacto de estas técnicas en la diversidad de respuestas ni posibles modos de fallo.
- No se documentan límites de contexto específicos del adaptador; se heredan del modelo base, pero no se confirman en la model card.
- El número de descargas (5) y likes (0) indica que el modelo es muy reciente y no ha sido validado por la comunidad; conviene tratarlo como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/polaper/qwen3-4b-qvmt-borja-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Personaje compañero (Multi-LoRA): https://huggingface.co/polaper/qwen3-4b-qvmt-joseba-lora
- Código, pipeline y ADRs: https://github.com/AlPeFe/qvmt-behavior-pipeline
