# tinkersnot/qwen3.5-2b-khazarai-GGUF

## Resumen

`tinkersnot/qwen3.5-2b-khazarai-GGUF` es una conversión a formato GGUF de 4 bits del modelo comunitario `khazarai/Qwen3.5-2B-Qwen3.6-plus-Distilled`, un fine-tune destilado en razonamiento de `unsloth/Qwen3.5-2B` (copia de Qwen3.5-2B del equipo Qwen). El autor de este repositorio no ha entrenado el modelo: únicamente ha cambiado el formato de pesos y aplicado cuantización Q4_K_M mediante `llama.cpp` (release b13537).

El modelo resuelve el caso de uso de razonamiento y chat en un tamaño de 2B parámetros, pensado para ejecutarse en hardware modesto con llama.cpp y servidores compatibles con la API de OpenAI. Su relevancia radica en que ofrece un modelo de razonamiento con etiquetas think en un único archivo de 1,3 GB, aunque el propio autor advierte de que la cuantización de 4 bits no ha sido evaluada y que un archivo hermano de 4 bits perdió rendimiento frente a sus puntuaciones registradas.

No se dispone de información sobre idiomas soportados, pipeline ni evaluación de calidad en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), detalles no disponibles |
| Parametros totales | 1.942.653.248 (1,94B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens recomendados por el autor (el archivo permite mas) |
| Tipos de cuantizacion | Q4_K_M unicamente (un solo archivo GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (convertido con `convert_hf_to_gguf.py` y `llama-quantize`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer de 1,94B parámetros. Sobre esa base, el repositorio `khazarai/Qwen3.5-2B-Qwen3.6-plus-Distilled` aplica un fine-tune de destilación de razonamiento, presumiblemente a partir de trazas de un modelo mayor (Qwen3.6-plus, segun el nombre). No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable de esta conversión es operativa: el GGUF define `add_bos_token: false` y no declara BOS id, por lo que el servidor no debe añadir token de inicio. El modelo razona dentro de etiquetas think, y los prompts deben renderizarse externamente con el formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`) y enviarse en crudo al endpoint `/completion`. El autor indica que la conversión se realizó con llama.cpp b13537 y que cada archivo lleva asociado un `gguf-meta-<tipo>.json` con los metadatos leídos del GGUF.

## Capacidades

- Generación de texto conversacional en formato chat de Qwen.
- Razonamiento explícito mediante etiquetas think (modo de pensamiento).
- Destilación orientada a razonamiento, segun el nombre del modelo base comunitario.
- Compatible con endpoints estilo OpenAI (`endpoints_compatible` en los tags del Hub).
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas en la información disponible.
- No se ha documentado soporte de decodificación especulativa ni otras optimizaciones de inferencia.

## Casos de uso

- Chat local en equipos de sobremesa: con 1,94B parámetros en Q4_K_M (1,3 GB), el modelo cabe en cualquier GPU consumer con 4 GB o más de VRAM y permite conversaciones multi-turno con contexto de 4096 tokens sin depender de la nube.
- Asistente de razonamiento en entornos con recursos limitados: el modo think permite obtener cadenas de razonamiento antes de la respuesta final, útil para depuración de lógica o resolución de problemas paso a paso en portátiles o Raspberry Pi con llama.cpp.
- Integración en servidores compatibles con la API de OpenAI: el tag `endpoints_compatible` facilita conectarlo a clientes que esperan el esquema de completions, siempre que el llamador renderice el prompt con el formato de chat de Qwen y no añada BOS.
- Prototipado de pipelines de agentes: al ser un modelo pequeño y rápido, sirve para validar bucles de razonamiento multi-paso antes de escalar a modelos mayores, aunque no hay soporte documentado de tool calling.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el archivo `gguf-meta-Q4_K_M.json` con metadatos del GGUF, lo que permite reproducir la conversión y comparar con otras cuantizaciones del mismo modelo base.
- Educación e investigación sobre destilación de razonamiento: al estar bajo Apache 2.0 y derivar de un fine-tune comunitario, se puede inspeccionar cómo se comporta un modelo de 2B destilado en razonamiento frente a su base sin destilar.
- Despliegue en entornos air-gapped: un único archivo GGUF de 1,3 GB con licencia permisiva simplifica la distribución en redes aisladas donde no se pueden descargar modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el archivo de 4 bits no ha sido evaluado y que un archivo de 4 bits de un modelo hermano (el ejecutor de shell en `qwen3.5-0.8b-shell-s3cpt-GGUF`) perdió claramente frente a sus puntuaciones registradas, por lo que recomienda tratar este archivo como no verificado hasta que se publique una evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en Q4_K_M (archivo de 1,32 GB más overhead de contexto de 4096 tokens).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); en servidores, A100 o H100 son innecesarias para este tamaño y resultarían sobredimensionadas.
- Cabe en GPU consumer: sí, en practicamente cualquier GPU moderna con 4 GB o más; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (probado con la release b13537), servidores compatibles con la API de OpenAI que acepten GGUF, y cualquier runtime que soporte GGUF. No se ha documentado compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tinkersnot/qwen3.5-2b-khazarai-GGUF | 1,94B | 4096 recomendado | apache-2.0 | GGUF Q4_K_M | Sin evaluar; conversion de un fine-tune comunitario |
| unsloth/Qwen3.5-2B | no disponible | no disponible | apache-2.0 | safetensors (presumible) | Modelo base del que deriva |
| khazarai/Qwen3.5-2B-Qwen3.6-plus-Distilled | no disponible | no disponible | apache-2.0 | no disponible | Fine-tune destilado en razonamiento, origen de esta conversion |
| qwen3.5-0.8b-shell-s3cpt-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo hermano mencionado por el autor; su Q4 perdio frente a sus puntuaciones |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M no ha sido evaluada; el autor advierte de que un archivo de 4 bits de un modelo hermano perdió rendimiento frente a sus puntuaciones registradas, por lo que la calidad real es desconocida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 2B destilado en razonamiento, es esperable un riesgo mayor que en modelos de mayor tamaño, pero no hay evaluación publicada.
- Limitaciones de contexto: el autor recomienda 4096 tokens aunque el archivo permita más; no se han documentado límites de idioma.
- Restricción operativa importante: el GGUF define `add_bos_token: false` y no declara BOS id; añadir un token de inicio puede degradar la calidad de las respuestas.
- Los prompts deben renderizarse con el formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`) y enviarse en crudo a `/completion`; no se debe confiar en que el servidor aplique la plantilla de chat automáticamente.
- Licencia Apache 2.0 permisiva para uso comercial, heredada de la cadena de modelos base y fine-tunes; solo se cambió el formato y la cuantización.
- No hay soporte documentado de tool calling, agentes, visión ni audio, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tinkersnot/qwen3.5-2b-khazarai-GGUF
- Modelo base comunitario: https://huggingface.co/khazarai/Qwen3.5-2B-Qwen3.6-plus-Distilled
- Modelo base de Unsloth: https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo hermano mencionado por el autor: repositorio `qwen3.5-0.8b-shell-s3cpt-GGUF` (sin URL completa en la informacion disponible)
- Repositorio de llama.cpp (release b13537 mencionada): no se proporciona URL en la informacion disponible
