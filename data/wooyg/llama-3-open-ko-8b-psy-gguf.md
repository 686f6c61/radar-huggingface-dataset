# wooyg/Llama-3-Open-Ko-8B-psy-gguf

## Resumen

Llama-3-Open-Ko-8B-psy-gguf es una cuantización en formato GGUF de un ajuste fino del modelo Llama 3 de 8B parámetros, publicado por el usuario wooyg en Hugging Face. El nombre sugiere una adaptación al coreano ("Ko") con un posible enfoque o ajuste adicional ("psy"), aunque la model card no documenta ni el proceso de entrenamiento ni la naturaleza exacta del ajuste fino. El modelo se distribuye exclusivamente como un único archivo GGUF en cuantización Q8_0, lo que lo hace directamente utilizable con llama.cpp y herramientas compatibles.

La relevancia de esta publicación es limitada: se trata de un artefacto derivado, no de un modelo original, y la documentación disponible es mínima. No se especifican datos de entrenamiento, licencia, idiomas soportados ni resultados de evaluación. Con 175 descargas y ningún "like" en el momento de la consulta, se trata de una publicación de bajo perfil dentro del ecosistema.

Para desarrolladores e investigadores, este modelo puede resultar útil únicamente como punto de partida para experimentar con un Llama 3 de 8B ajustado y cuantizado en Q8_0 vía llama.cpp, pero la ausencia de información sobre su procedencia y licencia desaconseja su uso en producción sin una evaluación previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único archivo publicado) |
| Idiomas soportados | no disponible (el nombre sugiere coreano) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 de 8B parámetros, un transformer decoder-only con atención multi-cabeza estándar, aunque la model card no detalla la configuración exacta de capas, dimensiones ocultas ni número de cabezas. El ajuste fino se realizó, según la model card, utilizando Unsloth, una librería optimizada para fine-tuning de LLMs que reduce el uso de memoria y acelera el entrenamiento. No se especifica el dataset utilizado, el número de tokens de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica concreta es que el resultado del ajuste fino se convirtió a formato GGUF y se publicó en cuantización Q8_0. No hay datos sobre el proceso de conversión, la versión de llama.cpp utilizada ni posibles modificaciones del tokenizador. El nombre del modelo sugiere un ajuste orientado al coreano, pero no se aporta evidencia documental de ello.

## Capacidades

- Generación de texto autoregresiva, heredada de la base Llama 3 8B.
- Posible soporte de conversación multi-turno (formato de chat no documentado explícitamente, aunque la model card menciona el flag `--jinja` para plantillas).
- Compatibilidad con llama.cpp y su CLI (`llama-cli`), lo que permite ejecución local en CPU y GPU.
- La model card menciona un comando para modelos multimodales (`llama-mtmd-cli`), pero no hay evidencia de que este modelo tenga capacidades de visión; probablemente sea una plantilla genérica de Unsloth.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no documentadas (el nombre sugiere coreano, sin confirmación).
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Experimentación local con Llama 3 8B: el archivo Q8_0 permite ejecutar el modelo en llama.cpp sin necesidad de infraestructura en la nube, útil para pruebas de concepto en máquinas con suficiente RAM/VRAM.
- Evaluación de ajustes finos comunitarios: investigadores pueden comparar el comportamiento de este ajuste frente al Llama 3 8B original en tareas de generación de texto, aunque sin documentación sobre el dataset de ajuste los resultados son difíciles de interpretar.
- Prototipado de asistentes conversacionales en coreano: si el nombre refleja realmente un ajuste orientado a ese idioma, podría usarse para generar respuestas en coreano, pero requeriría validación empírica previa.
- Despliegue en entornos con recursos limitados: la cuantización Q8_0 reduce el peso a aproximadamente 8,5 GB, lo que permite ejecución en GPUs de consumo con 12 GB o más de VRAM.
- Integración en pipelines de llama.cpp: al ser compatible con `llama-cli` y `--jinja`, puede incorporarse en scripts de generación por lotes o servidores ligeros.
- Educación y divulgación: como ejemplo práctico de cómo Unsloth produce artefactos GGUF a partir de ajustes finos, útil en talleres o tutoriales.
- No se recomienda su uso en producción sin antes verificar la licencia y la calidad del ajuste mediante evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 8,5-9 GB para los pesos, más overhead de contexto y KV cache (variable según longitud de contexto).
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4, A100 (cualquier GPU con 12 GB o más de VRAM para Q8_0).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4080, RTX 4090, siempre que se limite la longitud de contexto.
- Opciones de despliegue: llama.cpp (CLI, servidor), Ollama (previa conversión o importación), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI con este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-Open-Ko-8B-psy-gguf | 8,03B | no disponible | GGUF Q8_0 | no disponible | Hugging Face (175 descargas) |
| Llama 3 8B (Meta) | 8,03B | 8.192 tokens | safetensors, GGUF | Llama 3 Community License | Hugging Face, ampliamente adoptado |
| Mistral 7B Instruct | 7,24B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5 7B Instruct | 7,62B | 131.072 tokens | safetensors, GGUF | Apache 2.0 (mayoría de variantes) | Hugging Face, ampliamente adoptado |

La comparación directa es limitada porque este modelo carece de documentación sobre contexto, licencia y rendimiento. Frente a las alternativas, su principal desventaja es la opacidad; su ventaja es ser un artefacto GGUF listo para usar con llama.cpp.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido. Se debe contactar con el autor o asumir que no es apto para producción.
- Procedencia del ajuste fino no documentada: se desconoce el dataset, el objetivo ("psy") y si se aplicaron técnicas de alineación.
- Idiomas no confirmados: el nombre sugiere coreano, pero no hay evidencia; el comportamiento multilingüe es incierto.
- Riesgo de alucinación: inherente a los modelos Llama 3 8B, agravado por la falta de evaluación del ajuste.
- Sesgos: no documentados; se heredan los de la base Llama 3, que no han sido auditados en este artefacto.
- Contexto no especificado: se desconoce si se mantiene la ventana de 8.192 tokens de Llama 3 o se ha modificado.
- Única cuantización disponible (Q8_0): no hay versiones Q4_K_M, Q5_K_M u otras que reduzcan requisitos de hardware.
- Sin garantías de calidad: 175 descargas y 0 "likes" indican baja validación comunitaria.
- La mención a `llama-mtmd-cli` en la model card es probablemente una plantilla genérica; no hay evidencia de capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/wooyg/Llama-3-Open-Ko-8B-psy-gguf
- Unsloth (librería de fine-tuning): https://github.com/unslothai/unsloth
- llama.cpp (runtime compatible): https://github.com/ggml-org/llama.cpp
