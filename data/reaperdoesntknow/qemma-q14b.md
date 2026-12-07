# reaperdoesntknow/Qemma-Q14B

## Resumen

Qemma-Q14B es un modelo de lenguaje presentado por el usuario de Hugging Face reaperdoesntknow, bajo el paraguas de Convergent Intelligence LLC: Research Division. Se trata de un híbrido construido a nivel de pesos que fusiona el cuerpo y el MLP de Gemma-3-1B-it con la atención y la cabeza de Qwen3-14B, proyectando y alineando las representaciones a la dimensión oculta de Gemma. El modelo se somete después a un ajuste supervisado (SFT) orientado a razonamiento paso a paso y a seguir instrucciones.

La propuesta es inusual: en lugar de destilar o adaptar con LoRA, el autor combina geometrías de pesos de dos arquitecturas distintas y justifica el proceso con un marco matemático propio denominado Discrepancy Calculus (DISC), en concreto con la llamada Gap Envelope Integral, que mide el salto entre representaciones en las fronteras de fusión entre capas. La model card menciona además una variante Redux con escalado RoPE de tipo YaRN y una longitud máxima de posición declarada de 524.288 tokens.

El dato de parámetros reales en safetensors es de 1.009.478.016 parámetros (aproximadamente 1.000 millones), lo que contrasta con el nombre comercial "Q14B" y con el modelo base Qwen3-14B citado. El repositorio ocupa 24,3 GB. Es relevante ahora como caso de estudio de fusión entre arquitecturas y de las discrepancias que pueden aparecer entre la nomenclatura, la model card y los pesos efectivamente publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida por fusión de pesos: cuerpo y MLP de Gemma-3-1B-it + atención y cabeza de Qwen3-14B, proyectadas a la dimensión oculta de Gemma |
| Parametros totales | 1.009.478.016 (según safetensors); la model card cita componentes de Qwen3-14B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | max_position_embeddings = 524.288 según la model card, con escalado RoPE tipo YaRN |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en bfloat16 según el ejemplo de carga) |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone Gemma-3 de 26 capas con hidden size 1152 y MLP de 6912, sobre el que se injerta una atención de estilo Qwen reorganizada en 4 cabezas de 256 dimensiones (head_dim 128, hidden 5120, intermediate_size 17408, 40 cabezas de atención, 8 cabezas KV y 40 capas ocultas declaradas). El tokenizador y la plantilla de chat son los de Gemma-3. La fusión se realiza a nivel de pesos, sin adaptadores, con una lógica de fusión por capas y una etapa posterior de alineamiento de embeddings. La variante Redux añade escalado RoPE de tipo YaRN con ratio 1:* a partir de max_position_embeddings = 524288.

El entrenamiento consistió en aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de una ronda corta de 8 pasos para realinear embeddings tras la fusión, y unos 256 pasos de SFT con TIGER-Lab/MathInstruct más ultrachat_200k. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu, Datasets 4.4.1 y Tokenizers 0.22.1. La model card menciona etiquetas think para el razonamiento paso a paso, pero no documenta RLHF ni DPO.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Razonamiento paso a paso mediante etiquetas think, fomentado por el SFT.
- Resolución de problemas matemáticos, apoyada por el dataset MathInstruct.
- Ayuda con código y análisis, según los usos previstos declarados por el autor.
- Punto de partida para SFT o RLHF adicionales.
- Plantilla de chat propia de Gemma-3 (chat_template.jinja).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés según el campo language.

## Casos de uso

- Investigación sobre fusión de arquitecturas: sirve para estudiar cómo se comportan los pesos de dos modelos distintos al combinarse a nivel de capa y qué métricas de discrepancia resultan útiles, dado el marco DISC descrito.
- Experimentos de razonamiento paso a paso: el SFT con etiquetas think permite probar protocolos de cadena de razonamiento en un modelo de ~1.000 millones de parámetros.
- Prácticas de matemáticas asistidas: el entrenamiento con MathInstruct lo hace adecuado para prototipos de resolución guiada de ejercicios en inglés.
- Base para ajuste fino posterior: su tamaño contenido y su licencia OSL-3.0 permiten usarlo como punto de partida en proyectos de SFT o RLHF de investigación.
- Evaluación de robustez de tokenizadores híbridos: al usar el tokenizador de Gemma-3 con atención de Qwen, es útil para medir efectos del tokenizador en tareas de instrucción.
- Docencia y divulgación: permite ilustrar en un entorno controlado qué es una fusión de pesos y qué limitaciones prácticas tiene frente a la destilación o el ensamblado de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2 GB solo para pesos (1.009 millones de parámetros), más overhead de activaciones y caché KV; el repositorio de 24,3 GB sugiere que puede haber artefactos adicionales que conviene revisar antes de desplegar.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 en fp16/bf16; una RTX 4090, A100 o H100 ofrecen margen sobrado para el tamaño efectivo de pesos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090, siempre que la carga real coincida con los ~1.000 millones de parámetros publicados.
- Opciones de despliegue: transformers (uso indicado en la model card), text-generation-inference (tag endpoints_compatible) y, si se generan conversiones, llama.cpp u Ollama; no se publican pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q14B | 1.009.478.016 (safetensors) | 524.288 declarados (YaRN) | OSL-3.0 | Hugging Face, transformers | Fusión híbrida Gemma-3 + Qwen3, solo inglés |
| google/gemma-3-1b-it | ~1.000 millones | 32.768 | Gemma Terms | Hugging Face, amplio ecosistema | Modelo base del cuerpo; multimodal en su familia |
| Qwen/Qwen3-14B | ~14.000 millones | 32.768 nativo, ampliable | Apache 2.0 | Hugging Face, vLLM, llama.cpp | Modelo base de la atención; multilingüe y con tool calling |
| Qwen3-1.7B (referencia de tamaño) | ~1.700 millones | 32.768 | Apache 2.0 | Hugging Face | Alternativa consolidada en el rango de 1-2B |

## Limitaciones y advertencias

- El nombre "Q14B" y la referencia a Qwen3-14B no coinciden con los 1.009 millones de parámetros publicados en safetensors; conviene verificar los pesos antes de asumir capacidades de un modelo de 14B.
- La model card mezcla especificaciones de dos arquitecturas (hidden 1152 frente a hidden 5120, 26 capas frente a 40), lo que dificulta reproducir la configuración exacta.
- Riesgo de alucinación reconocido por el autor; no apto para decisiones críticas de seguridad, médicas, legales o financieras.
- Idiomas: solo inglés declarado, sin garantías en castellano ni en otras lenguas.
- La licencia OSL-3.0 impone condiciones de copyleft sobre obras derivadas; revisar compatibilidad antes de uso comercial.
- El marco DISC y la Gap Envelope Integral son una formulación propia del autor sin validación externa publicada en la información disponible.
- El proceso de entrenamiento es corto (unas 512 + 8 + 256 pasos) y no documenta RLHF ni evaluaciones de seguridad.
- El repositorio de 24,3 GB para ~1.000 millones de parámetros sugiere posibles duplicados o artefactos; revisar el contenido antes de descargar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base del cuerpo: https://huggingface.co/google/gemma-3-1b-it
- Modelo base de la atención: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de instrucciones: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset matemático: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
- Colección DistilQwen del autor: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
