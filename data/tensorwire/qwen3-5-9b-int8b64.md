# tensorwire/Qwen3.5-9B-int8b64

## Resumen

Qwen3.5-9B-int8b64 es una cuantización en 8 bits del modelo multimodal Qwen3.5-9B, desarrollada por el tercero independiente Tensorwire sobre los pesos oficiales de Qwen (Alibaba Cloud). El modelo base es un modelo de 9.000 millones de parámetros con capacidades de visión y texto (pipeline `image-text-to-text`), orientado a generación conversacional y razonamiento multimodal. Tensorwire ha reempaquetado los pesos en su propio formato propietario `int8b64` para su motor de inferencia Tensorwire.

La relevancia práctica de esta versión radica en la reducción de huella: el repositorio ocupa 14,8 GB, aproximadamente la mitad de lo que requeriría el modelo en BF16. Sin embargo, los tensores cuantizados usan un layout de bloques propio (cada fila se divide en bloques de 64 pesos con un entero con signo de 8 bits y una escala FP16 por bloque) que transformers y vLLM no pueden cargar; es imprescindible el motor Tensorwire para ejecutarlo. El modelo se distribuye bajo licencia Apache-2.0, la misma del original, con fecha de creación el 28 de diciembre de 2026 y última actualización el 31 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (capas de atención lineal más atención estándar), visión y cabeza de predicción multi-token (MTP); 32 capas de texto |
| Parámetros totales | 9B según el nombre del modelo base; recuento no verificado en esta ficha |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8b64 (bloques de 64 pesos, entero con signo de 8 bits con escala FP16 por bloque); embedding, normas y torre de visión en FP16; cuatro tensores por capa de atención lineal en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario de Tensorwire (un archivo por capa de texto, más `skeleton.safetensors`, `vision.safetensors` y `mtp-draft-head/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea 32 capas de texto con una combinación de atención lineal y atención estándar, además de una torre de visión para el procesamiento de imágenes y una capa de predicción multi-token (MTP). Esa capa MTP, incluida aquí en `mtp-draft-head/` junto con su embedding y cabeza, está pensada para decodificación especulativa en el motor Tensorwire. Los pesos del texto y de la cabeza de salida usan el formato `int8b64`; el embedding, las normas de atención y MLP y la torre de visión se mantienen en FP16, y cuatro tensores pequeños de cada capa de atención lineal se conservan en FP32.

Tensorwire no aporta datos sobre el entrenamiento del modelo base: número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO) no están disponibles en la información proporcionada. Los cambios realizados por Tensorwire consisten en cuantizar las matrices lineales y la cabeza de salida a bloques de 64 pesos con escala derivada del máximo de cada bloque, truncar los valores BF16 a FP16 (con pérdida de precisión en valores muy pequeños) y reorganizar los tensores en un archivo por capa, tomando como origen la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B.

## Capacidades

- Generación de texto y conversación multi-turno con soporte de plantilla de chat (`chat_template.jinja` incluida).
- Comprensión de imagen y texto (`image-text-to-text`) mediante la torre de visión incluida en `vision.safetensors`.
- Razonamiento y tareas de conocimiento general propias del modelo base Qwen3.5-9B.
- Decodificación especulativa nativa a través de la capa MTP, cuando se ejecuta en el motor Tensorwire.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y uso en agentes: no disponibles como datos verificados en esta ficha.

## Casos de uso

- Asistente conversacional multimodal de autoalojamiento: el modelo acepta imagen y texto y mantiene conversaciones multi-turno; su huella de 14,8 GB en disco permite desplegarlo en infraestructura propia sin depender de APIs externas.
- Análisis documental con imágenes en flujos internos: combinando torre de visión y una cabeza de predicción multi-token para acelerar la generación, puede describir o extraer información de capturas, diagramas y páginas escaneadas.
- Integración en pipelines on-premise con motor Tensorwire: para organizaciones que ya usan ese runtime, la capa MTP incluida reduce la latencia de decodificación sin costo adicional en almacenamiento.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir la degradación de calidad del formato int8b64 frente al modelo Qwen3.5-9B original en BF16.
- Prototipado de agentes con entrada visual: escenarios donde un sistema orquesta llamadas a herramientas a partir de capturas de pantalla o documentos visuales, sujeto a validar tool calling en cada entorno.
- Despliegue en entornos con GPU de 24 GB: el tamaño reducido en comparación con BF16 facilita cargar el modelo en una RTX 4090 o L4, siempre con el motor Tensorwire.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las puntuaciones publicadas en la ficha de Qwen/Qwen3.5-9B corresponden a los pesos originales, no a esta cuantización.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 14,8 GB y los pesos int8b64 deberían reducir el footprint respecto al BF16 original, pero no se han publicado cifras de VRAM de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; por el tamaño del repositorio sería plausible en tarjetas de 24 GB o superiores, pero requiere validación con el motor Tensorwire.
- Opciones de despliegue: exclusivamente el motor Tensorwire. Los archivos `.safetensors` son legibles por cualquier lector safetensors, pero los tensores cuantizados usan un layout de bloques propietario que transformers y vLLM no pueden cargar; para esos frameworks debe usarse el repositorio original Qwen/Qwen3.5-9B. No es un GGUF para llama.cpp.
- Latencia y throughput: no disponibles; se espera beneficio de la decodificación especulativa vía `mtp-draft-head/`, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime soportado |
|---|---|---|---|---|---|
| tensorwire/Qwen3.5-9B-int8b64 | 9B (base) | no disponible | int8b64 (propietaria) | Apache-2.0 | Solo motor Tensorwire |
| Qwen/Qwen3.5-9B | 9B | no disponible | BF16 | Apache-2.0 | transformers, vLLM y safetensors estándar |
| Otras cuantizaciones GGUF de Qwen3.5-9B | 9B | no disponible | GGUF (GGUF estándar) | Apache-2.0 | llama.cpp, Ollama y derivados |

La comparativa con modelos de terceros no está disponible porque la información proporcionada solo cubre esta cuantización y su modelo base.

## Limitaciones y advertencias

- Los pesos de 8 bits son aproximaciones de los originales; las respuestas pueden diferir de las del modelo Qwen3.5-9B sin cuantizar.
- Los benchmarks del repositorio oficial no son aplicables a esta versión.
- Incompatibilidad total con transformers y vLLM: cualquier carga fuera del motor Tensorwire fallará o requerirá usar el repositorio original.
- El truncado de BF16 a FP16 en embedding, normas y torre de visión introduce pérdida de precisión en valores muy pequeños.
- La cuantización no ha sido revisada por Qwen ni por Alibaba Cloud; es un trabajo de un tercero.
- Licencia Apache-2.0 con copyright de Alibaba Cloud en el LICENSE original; el uso comercial está permitido, pero deben conservarse los avisos de atribución.
- Idiomas soportados, sesgos y riesgos de alucinación no están detallados en la información disponible; rigen las advertencias de la model card original de Qwen.
- Verificación de integridad recomendada: ejecutar `md5sum -c MANIFEST.md5` en la carpeta principal y de nuevo en `mtp-draft-head/`.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Qwen3.5-9B-int8b64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE
