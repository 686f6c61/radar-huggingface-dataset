# wesjos/Qwen3.8-27B-HTML

## Resumen

Qwen3.8-27B-HTML es un ajuste fino (fine-tune) del modelo Qwen3.8-27B de Alibaba Qwen, publicado por el usuario wesjos en Hugging Face. Su particularidad es que transforma las respuestas del modelo: en lugar de devolver Markdown convencional, genera páginas HTML autocontenidas dentro de un contenedor `<div class="ai-view">`, con tarjetas, tablas, avisos y gráficos SVG en línea. Está pensado para interfaces de usuario generativas (generative UI), donde el modelo construye la propia presentación visual de la respuesta.

El modelo conserva la arquitectura y el tamaño del base: 27.781.427.952 parámetros (27,78B) en precisión BF16, distribuidos en 18 shards que suman 55,6 GB. Es un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de este lanzamiento es de nicho pero concreta: demuestra que un ajuste fino ligero sobre un modelo grande puede cambiar radicalmente el formato de salida sin alterar su capacidad de razonamiento, ya que la cadena de pensamiento se enmascara en la función de pérdida durante el entrenamiento. Se publica también como adaptador LoRA de 42 MB y como adaptador GGUF de 21 MB para llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.8 |
| Parámetros totales | 27.781.427.952 (27,78B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 nativo; cuantización 4-bit NF4 vía BitsAndBytes documentada en la model card; adaptador GGUF para llama.cpp |
| Idiomas soportados | en, zh (según metadatos; la model card declara en y zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards, 55,6 GB); adaptador LoRA (42 MB); adaptador GGUF (21 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal de la familia Qwen3.8 que procesa texto e imágenes. El ajuste fino no modifica la arquitectura: se distribuyen los pesos completos en BF16 para que carguen con `from_pretrained` sin necesidad de montar un adaptador. La model card indica que la cadena de pensamiento (thinking) se mantiene intacta porque fue enmascarada en la función de pérdida durante el entrenamiento; esto significa que el ajuste cambia el estilo de escritura, no el proceso de razonamiento interno del modelo.

El entrenamiento se orienta a un convenio de salida HTML con clases CSS concretas (`ai-view`, `summary`, `card`, `modern-table`), que una interfaz de referencia interpreta para renderizar la respuesta. El disparador es un system prompt específico: "You are Mario-html. You are a helpful assistant who generates nice visual content." Un detalle importante es que este prompt no está incluido en la plantilla de chat de este repositorio (que usa la genérica de Qwen3.8); solo existe en la plantilla del repositorio del adaptador LoRA, por lo que debe pasarse explícitamente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con cadena de pensamiento preservada (etiquetas think), con control del esfuerzo de razonamiento mediante el parámetro `reasoning_effort`.
- Generación de interfaces HTML autocontenidas: tarjetas, tablas con clase `modern-table`, avisos (callouts), bloques de fórmula y gráficos SVG en línea dentro de un contenedor `.ai-view`.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), lo que permite describir o ilustrar contenido a partir de una imagen.
- Soporte de tool calling: la model card muestra un ejemplo con una herramienta `run_command` cuyo resultado se renderiza como rejilla de tarjetas.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Integración con interfaces de chat: se documenta su funcionamiento dentro de OpenWebUI.

## Casos de uso

- Asistentes con interfaz generativa: el modelo construye directamente la página de respuesta (tarjetas, tablas, avisos) que un frontend renderiza, eliminando la necesidad de post-procesar Markdown a HTML en aplicaciones de chat.
- Explicadores visuales técnicos: ante preguntas como el comportamiento de una función matemática, genera la fórmula, un gráfico SVG con asíntotas y puntos de inflexión, tarjetas de propiedades y una tabla de referencia, todo en una sola respuesta.
- Paneles de resultados de herramientas: en flujos de agentes con tool calling, el resultado de una herramienta se presenta como rejilla de tarjetas o tabla, lo que facilita la lectura de salidas estructuradas en asistentes de operaciones.
- Documentación interactiva y demos: generación de páginas HTML de introducción a conceptos (por ejemplo, agujeros negros) listas para incrustar en una web o en un visor de sandbox.
- Prototipado rápido de UI: dado que emite HTML con clases CSS predecibles, sirve para generar maquetas de tarjetas y tablas que un equipo de frontend puede adaptar después.
- Educación y divulgación: respuestas con paneles de pensamiento, ilustraciones SVG y avisos "¿Sabías que?" resultan adecuadas para materiales didácticos generados automáticamente.
- Integración en OpenWebUI: despliegue del ajuste dentro de esta interfaz para equipos que ya la usan, aprovechando la persona Mario-html y el renderizado de `.ai-view`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 64-80 GB de VRAM para inferencia cómoda.
- VRAM estimada en 4-bit NF4 (BitsAndBytes): alrededor de 14-16 GB para pesos, con margen adicional para contexto y activaciones; viable en GPUs consumer de 24 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o A6000 (48 GB) para cuantización 4-bit.
- Cabe en GPU consumer: sí, en 4-bit NF4 en tarjetas de 24 GB; en BF16 no cabe en ninguna consumer actual de forma holgada.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), BitsAndBytes para 4-bit, llama.cpp/llama-server mediante el adaptador GGUF montado en tiempo de ejecución; vLLM y TGI no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-HTML (este) | 27,78B | no disponible | Fine-tune para salida HTML / generative UI | Apache-2.0 | Hugging Face, pesos completos + LoRA + GGUF |
| Qwen3.8-27B (base) | 27,78B | no disponible | Modelo general multimodal | Apache-2.0 (según base) | Hugging Face |
| Adaptador Qwen3.8-27B-HTML-LoRA | 42 MB (adaptador) | no disponible | Mismo ajuste como adaptador | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El system prompt disparador ("You are Mario-html...") no está incluido en la plantilla de chat de este repositorio; si no se pasa explícitamente, el modelo responde como el base, con Markdown largo.
- El ajuste modifica el formato de salida, no el razonamiento; los errores de contenido del modelo base persisten, incluido el riesgo de alucinación.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- No se especifican la longitud de contexto ni los datos de entrenamiento, lo que dificulta evaluar su comportamiento en contextos largos.
- El HTML generado debe renderizarse en un entorno controlado (sandbox) para evitar riesgos de inyección si se incrusta directamente en una web.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.8-27B.
- El número de descargas (107) y la ausencia de likes sugieren un modelo reciente y poco validado por la comunidad; no hay evidencia de pruebas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Qwen3.8-27B-HTML
- Adaptador LoRA: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA
- Adaptador GGUF: https://huggingface.co/wesjos/Qwen3.8-27B-HTML-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
