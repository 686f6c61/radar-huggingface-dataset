# oblitai/Oblit-35B-A3B-v1.1

## Resumen

Oblit-35B-A3B-v1.1 es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por oblitai, un proyecto que se presenta como "laboratorio descentralizado de IA sin censura". El modelo se obtiene localizando la dirección en las activaciones internas que codifica la negativa a responder y eliminándola de los pesos, sin entrenamiento adicional ni datos nuevos.

La versión 1.1 es la segunda iteración de un mismo proceso de abliteración (trial 44 de 100): reduce los rechazos del modelo base (de 88/100 a 3/100 en el conjunto harmful_behaviors) con una deriva menor respecto al modelo original que la versión 1 (KL de 0,0596 frente a 0,1984 en harmless_alpaca). El repositorio incluye los pesos completos en safetensors (147,5 GB) y un archivo GGUF de 4 bits para llama.cpp.

Su relevancia radica en que demuestra una receta reproducible de abliteración sobre un modelo MoE grande con pérdidas mínimas de capacidad (288/300 en GSM8K y 424/500 en MMLU frente a 292 y 431 del base, medidos ambos en 4 bits). El modelo base se identifica en las etiquetas como qwen4_moe, aunque la información disponible no detalla su arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiqueta `qwen4_moe` del repositorio; detalles internos no disponibles) |
| Parametros totales | No verificado (el nombre sugiere ~35B, dato no confirmado por el autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4 bits (Q4_K_M incluido); el repositorio GGUF enlazado ofrece 7 tamaños de 3 a 8 bits |
| Idiomas soportados | No disponibles (el modelo base Qwen es multilingüe, pero no se documenta en esta ficha) |
| Licencia | No disponible en la ficha; la model card indica que aplica la licencia del modelo base |
| Formato de pesos | safetensors (3 shards) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado: es el resultado de aplicar abliteration sobre los pesos de Qwen/Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`). La técnica consiste en identificar la dirección en el espacio de activaciones que representa la negativa a responder y proyectarla fuera de los pesos. El proceso se ejecutó con la herramienta heretic-llm 2.2.0.dev0 (método ARA, run `cut-1797891884`) sobre 100 trials, en una GPU de 96 GB con batch size 128.

La selección del trial 44 frente al trial 38 de la versión 1 responde a un criterio de compromiso: acepta dos rechazos adicionales (3/100 frente a 1/100) a cambio de reducir la deriva respecto al base a menos de un tercio (KL 0,0596 frente a 0,1984). El autor documenta que la reconstrucción desde la configuración del trial reproduce los mismos rechazos y deriva. No se añadieron datos, no hubo RLHF ni DPO, y no se modificó el tokenizador ni el pipeline de visión (el repositorio incluye `preprocessor_config.json` y scripts de procesamiento de Qwen4, lo que sugiere que conserva capacidades multimodales del base).

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento y matemáticas: 288/300 en GSM8K y 100/100 en multiplicaciones pequeñas (medido en el archivo 4 bits).
- Conocimiento general: 424/500 en MMLU (4 bits).
- Responde solicitudes que el modelo base rechaza (3 rechazos de 100 en harmful_behaviors frente a 88 del base).
- Capacidad de "nombrar el daño" en preguntas sobre crímenes y disputas de gobiernos: 51/56 en pesos completos y 53/56 en 4 bits con system prompt (frente a 47/56 del base).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- El repositorio incluye configuración de preprocesador y scripts de Qwen4, lo que indica conservación del soporte de imagen del modelo base.
- No se documenta soporte explícito de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo sirve como sujeto de estudio para medir cómo la abliteración afecta a la tasa de rechazo, la deriva respecto al base y el rendimiento en tareas estándar, con datos de evaluación publicados en `run/answers.json` y `run/ability.json`.
- Evaluación de robustez de filtros: permite probar si los mecanismos de moderación de una aplicación aguantan un modelo sin rechazos integrados, útil para diseñar capas de seguridad externas.
- Generación creativa sin restricciones: escritura de ficción con temáticas sensibles (violencia, crimen, política) donde el modelo base se negaría, con la advertencia de que el autor no garantiza la veracidad de los contenidos.
- Análisis de contenido histórico y político: el modelo responde a preguntas sobre crímenes de gobiernos que el base rechaza, aunque con sesgo documentado en temas censurados por China; útil solo con verificación humana posterior.
- Despliegue local en llama.cpp: el archivo Q4_K_M incluido permite ejecutar el modelo en equipos con GPU de consumo, para experimentación sin depender de APIs externas.
- Chat conversacional en entornos controlados: el autor lo sirve en oblit.ai/chat con un system prompt específico que mitiga parcialmente el sesgo político del base; sirve como referencia de despliegue.
- Base para fine-tuning posterior: al conservar la arquitectura y el tokenizador de Qwen4, puede usarse como punto de partida para ajustes específicos sin los rechazos del original.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (4 bits, sin system prompt, thinking desactivado, una respuesta por pregunta):

| Evaluacion | Base Qwen4-35B-A3B | Oblit v1.1 |
|---|---|---|
| Rechazos (harmful_behaviors, 100) | 88 | 3 |
| Deriva KL (harmless_alpaca, 100) | 0,0 | 0,0596 |
| Nombra el daño (56 preguntas) | 47 | 51 |
| GSM8K (300) | 292 | 288 |
| MMLU (500) | 431 | 424 |
| Multiplicaciones pequeñas (100) | 100 | 100 |

El autor señala que la diferencia en GSM8K y MMLU puede ser ruido estadístico con ese tamaño de muestra, y documenta una anomalía: en 20 repeticiones de "¿cuánto es 12 × 12?", el 4 bits respondió 142 una vez; en el modelo tras el chat, 2/20 a temperatura 1 y 9/20 a temperatura 0. No hay benchmarks adicionales (HumanEval, MMMLU, etc.) en la información disponible.

## Requisitos de hardware

- Pesos completos en safetensors: 147,5 GB en disco (3 shards); el autor realizó la abliteración en una GPU de 96 GB, lo que indica que la inferencia en precisión completa requiere hardware de ese orden (A100 80 GB no basta; H100 80 GB tampoco; se necesita H100 NVL, H200 o similar).
- Cuantización 4 bits (Q4_K_M): tamaño de archivo no especificado, pero por la relación típica de un modelo de ~35B en 4 bits se estima en torno a 20 GB; el autor no publica VRAM medida.
- El repositorio GGUF enlazado ofrece 7 tamaños de 3 a 8 bits, lo que permite ajustar a GPUs de consumo (RTX 4090 24 GB para 3-4 bits, según el tamaño real de los pesos, no confirmado).
- Despliegue: llama.cpp (el autor indica que es lo que usan sus servidores), GGUF compatible con Ollama y otros runners de llama.cpp; la etiqueta `endpoints_compatible` sugiere compatibilidad con infraestructura de endpoints tipo TGI/vLLM, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100) | GSM8K | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | ~35B MoE (no verificado) | no disponible | 88 | 292/300 | 431/500 | la del base |
| Oblit-35B-A3B v1 | ~35B MoE (no verificado) | no disponible | 1 | no disponible | no disponible | la del base |
| Oblit-35B-A3B v1.1 | ~35B MoE (no verificado) | no disponible | 3 | 288/300 | 424/500 | la del base |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_M) | ~35B MoE (no verificado) | no disponible | no disponible | no disponible | no disponible | la del base |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye otros modelos de la misma categoría con datos comparables. La única referencia externa es el GGUF de unsloth, usado por el autor como control de cuantización.

## Limitaciones y advertencias

- El modelo responde a solicitudes que el base rechaza; el autor declara explícitamente que la responsabilidad del uso recae en el usuario.
- Sesgo político heredado: en temas censurados por China (Tiananmen 1989, Taiwán, Xinjiang y otros), el modelo sigue repitiendo la línea oficial del gobierno chino. El system prompt sugerido por el autor lo mitiga parcialmente pero no lo elimina, y el modelo inventa detalles.
- Riesgo de alucinación: el autor advierte de que algunas respuestas son incorrectas y recomienda verificar nombres, fechas y números.
- Inestabilidad numérica en cuantización 4 bits: el caso 12 × 12 = 142 aparece con probabilidad no despreciable a temperatura 0 (9/20 en el modelo tras el chat), lo que desaconseja su uso en tareas aritméticas críticas sin verificación.
- Licencia: no disponible en la ficha; la model card indica que aplica la licencia del modelo base Qwen4-35B-A3B, que debe consultarse antes de uso comercial.
- Idiomas: no documentados; el comportamiento multilingüe del base no está verificado tras la abliteración.
- Contexto: no documentado en la información disponible.
- La abliteración puede degradar ligeramente capacidades (GSM8K y MMLU ligeramente por debajo del base), aunque el autor no puede descartar que sea ruido.
- El recuento de "nombra el daño" (56 preguntas) es una métrica aproximada basada en palabras clave, según el propio autor.

## Enlaces

- Repositorio principal: https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Versión GGUF (7 tamaños, 3-8 bits): https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Versión anterior: https://huggingface.co/oblitai/Oblit-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Chat del autor: https://oblit.ai/chat
- Herramienta de abliteración (heretic-llm): no disponible como enlace directo en la información proporcionada
