# root4k/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-BF16-ngram-mtp

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-oQ4e-BF16-ngram-mtp es una conversión no oficial al formato MLX del checkpoint abliterado de Huihui AI sobre Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La variante ha sido producida por el usuario root4k mediante la herramienta oMLX 0.8.6rc2 y combina cuantización oQ4e (base afín de 4 bits con grupo de 64) con la retención íntegra de las tablas BF16 originales de N-gram y PLE, además de incluir los módulos MTP (multi-token prediction) y de visión.

El modelo está orientado a ejecución local en Apple Silicon, con soporte de entrada imagen-texto y decodificación acelerada mediante un draft model DFlash2 externo. Su relevancia radica en ofrecer una versión ejecutable en Mac Studio de un MoE grande con capacidades multimodales, tool calling y modo de razonamiento, manteniendo la licencia Apache 2.0.

El repo ocupa 63,4 GB en disco repartidos en 13 shards de Safetensors, de los cuales 40,96 GB corresponden a la tabla BF16 de N-gram. El modelo base es huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, derivado a su vez de Qwen4-35B-A3B del equipo Qwen de Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con módulos MTP y torre de visión |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits afín, group size 64); tablas N-gram/PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 13 shards, 63,38 GB en disco |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La conversión conserva los 128 tensores BF16 originales correspondientes a las tablas N-gram y PLE, verificados con SHA-256 frente al checkpoint de Huihui y al Qwen4 oficial. Los pesos principales se cuantizan a oQ4e (base afín de 4 bits con grupo de 64) sin aplicar parches sobre pesos ya cuantizados.

Se incluyen los módulos MTP (multi-token prediction) y la torre de visión, aunque su aceleración y uso efectivo dependen del backend. La decodificación especulativa se apoya en un draft model externo (Qwen4-35B-A3B-DFlash2) seleccionado como "Splash" en oMLX. No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO. La abliteración (reducción del comportamiento de rechazo) fue aplicada por Huihui AI sobre el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento con modo thinking configurable (por ejemplo, `thinking: high`), con salida separada.
- Tool calling y function calling con argumentos parseados.
- Decodificación acelerada mediante MTP y draft model externo DFlash2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Generación de código y matemáticas: no confirmadas explícitamente en la model card.

## Casos de uso

- Asistente conversacional local en Mac Studio: el modelo puede gestionar diálogos multi-turno con entrada de imágenes y modo thinking en un equipo Apple Silicon de 128 GB, sin depender de la nube.
- Análisis de imágenes con razonamiento: al soportar image-text-to-text y thinking, es adecuado para tareas de descripción, extracción de información y preguntas sobre capturas o documentos escaneados.
- Automatización con tool calling: integrable en flujos donde el modelo invoque funciones externas (APIs, consultas a bases de datos), validando los argumentos generados antes de ejecutarlos.
- Generación asistida de código en entornos locales: útil para autocompletado y refactorización en estaciones de trabajo con Apple Silicon, aprovechando la aceleración MTP.
- Prototipado de agentes multi-paso: el modo thinking y el soporte de herramientas permiten construir agentes que planifiquen y ejecuten secuencias de acciones, con validación de esquemas JSON por parte del usuario.
- Investigación sobre alineación y comportamiento de rechazo: al ser una variante abliterada, sirve para estudiar cómo cambia la tasa de rechazo respecto al Qwen4 original en tareas sensibles.
- Evaluación de cuantización oQ4e en MoE: permite medir la degradación de calidad frente al BF16 original en tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo completo ocupa 63,38 GB en disco; en ejecución se requiere memoria unificada suficiente para los pesos cuantizados más la tabla BF16 de N-gram (40,96 GB) y el contexto. El autor probó el modelo en un Mac Studio M4 Max con 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio M4 Max de 128 GB validado). No hay datos de ejecución en GPU NVIDIA.
- Cabe en GPU consumer: no hay información sobre compatibilidad con RTX 4090 u otras GPU consumer; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: oMLX (versión 0.8.6rc2 o superior), con backend "Splash" y draft model Qwen4-35B-A3B-DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La aceleración MTP y el draft model DFlash2 están pensados para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-oQ4e-BF16-ngram-mtp (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, checkpoint original |
| Qwen4-35B-A3B (Qwen team) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, checkpoint oficial |
| Qwen4-35B-A3B-DFlash2 (incoai) | draft model | no disponible | no disponible | Hugging Face, usado como draft |

## Limitaciones y advertencias

- El modelo base ha sido abliterado: presenta un comportamiento de rechazo reducido, lo que implica riesgos de generar contenido sensible sin filtros.
- La cuantización no constituye una evaluación de seguridad; no debe confiarse en los rechazos del modelo ni en la validación de salidas cuando se conceden permisos de herramientas sobre datos o sistemas sensibles.
- El modo thinking no garantiza una salida JSON exacta conforme a un esquema; los usuarios programáticos deben validar argumentos de herramientas y salidas estructuradas.
- La aceleración MTP y la torre de visión dependen del backend; su disponibilidad efectiva no está garantizada en todos los entornos.
- El draft model DFlash2 no está incluido en el repositorio y debe descargarse por separado.
- No hay información sobre idiomas soportados ni longitud de contexto.
- La conversión es no oficial y no ha sido validada por el equipo Qwen ni por Huihui AI.
- El recuento de parámetros no está verificado por Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root4k/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-BF16-ngram-mtp
- Modelo base (Huihui): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Revisión concreta del checkpoint base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/ab982bc91941d8fb1404683ba9e8d3baef3ebe39
- Draft model DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
