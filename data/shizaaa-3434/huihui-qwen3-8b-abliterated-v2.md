# Shizaaa-3434/Huihui-Qwen3-8B-abliterated-v2

## Resumen

Huihui-Qwen3-8B-abliterated-v2 es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3-8B, publicada por el usuario Shizaaa-3434 en Hugging Face. La model card original corresponde a huihui-ai/Huihui-Qwen3-8B-abliterated-v2, una modificacion creada mediante tecnicas de abliteration (ablacion de direcciones de rechazo en los pesos) con la herramienta remove-refusals-with-transformers.

El modelo conserva la arquitectura y el tamano del Qwen3-8B original (8.190.735.360 parametros, aproximadamente 8,2 mil millones) y su contexto nativo, pero elimina las respuestas de negativa tipicas del modelo base, lo que lo hace adecuado para casos de uso donde se requiere menor censura en las respuestas. La version v2 corrige problemas de "garbled codes" (texto corrupto) presentes en la version anterior, modificando la capa 0 del transformer.

Es relevante para desarrolladores que necesitan un modelo conversacional de ~8B con licencia Apache 2.0, ejecutable en GPU de consumo, y con control sobre el comportamiento de rechazo, aunque con las advertencias de seguridad y calidad que implica la ablacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), basada en Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 (~8,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la model card muestra ejemplo con BitsAndBytes 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso derivado de Qwen/Qwen3-8B. No se ha entrenado desde cero: se ha obtenido mediante abliteration, una tecnica que identifica y elimina las direcciones de activacion asociadas con el rechazo (refusal) en los pesos del modelo, sin necesidad de reentrenamiento completo. La model card indica que se uso un metodo "nuevo y mas rapido" que produce mejores resultados que la version anterior, y que se modifico la capa 0 para eliminar el problema de codigos corruptos (garbled codes).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que el modelo hereda el entrenamiento del Qwen3-8B base y la model card no detalla esos datos. La innovacion tecnica destacable es la propia abliteration aplicada con remove-refusals-with-transformers, que permite eliminar rechazos sin TransformerLens y con un procedimiento mas rapido. El modelo soporta el modo thinking de Qwen3, con un toggle para activarlo o desactivarlo (en Ollama mediante `/set think` y `/set nothink`).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo thinking (etiquetas think) activable o desactivable.
- Generacion de codigo y matematicas (heredadas de Qwen3-8B).
- Soporte de chat con plantilla de chat de Qwen3 (`apply_chat_template`).
- Respuestas sin mecanismos de rechazo (uncensored) gracias a la abliteration.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo es text-generation).

## Casos de uso

- **Generacion de codigo en produccion**: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar o explicar codigo, aprovechando su herencia de Qwen3-8B y su licencia Apache 2.0 permisiva para uso comercial.
- **Atencion al cliente automatizada**: gestiona conversaciones multi-turno con contexto conversacional; al no rechazar temas sensibles por defecto, es util en escenarios donde el filtrado previo se realiza en otra capa.
- **Investigacion sobre seguridad y alineacion**: permite estudiar el comportamiento de modelos sin refusal, comparando respuestas con el Qwen3-8B original para analizar sesgos y mecanismos de rechazo.
- **Generacion creativa sin restricciones editoriales**: escritura de ficcion, guiones o contenido donde el modelo base tiende a rechazar temas oscuros o controvertidos.
- **Asistentes de razonamiento con modo thinking**: activando el modo thinking se obtienen cadenas de razonamiento para tareas de matematicas y logica, desactivandolo para respuestas directas de baja latencia.
- **Despliegue local en GPU de consumo**: al ser un modelo de ~8,2B con cuantizacion 4-bit (BitsAndBytes) o GGUF via Ollama, puede ejecutarse en equipos con 8-16 GB de VRAM para prototipado y uso personal.
- **Evaluacion comparativa de tecnicas de abliteration**: la version v2 sirve como referencia para medir mejoras frente a la v1 (correccion de garbled codes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en bfloat16, aproximadamente 16-17 GB (el repo pesa 16,4 GB en safetensors); en cuantizacion 4-bit (BitsAndBytes), aproximadamente 5-6 GB; en GGUF Q4, aproximadamente 5 GB.
- **GPU recomendadas**: A100, H100 o L40S para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16; RTX 3090/4080 (16-24 GB) para bfloat16 o 8-bit.
- **Cabe en GPU de consumo**: si, en RTX 4090 (bfloat16 o cuantizado), RTX 3090, RTX 4080 y GPUs de 8-12 GB con cuantizacion 4-bit.
- **Opciones de despliegue**: transformers (con BitsAndBytes), Ollama (`huihui_ai/qwen3-abliterated:8b-v2`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/vLLM no se mencionan explicitamente pero son compatibles con pesos convertibles.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada; la model card incluye un `CustomTextStreamer` para medir first token latency y tokens por segundo, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2 | ~8,2B | No disponible | Apache 2.0 | Variante abliterated, v2 con correccion de garbled codes |
| Qwen/Qwen3-8B | ~8,2B | No disponible | Apache 2.0 | Modelo base original con refusal estandar |
| huihui-ai/Qwen3-8B-abliterated (v1) | ~8,2B | No disponible | Apache 2.0 | Version anterior con problemas de garbled codes |
| Huihui-Qwen3-8B-abliterated-v2 (Ollama) | ~8,2B | No disponible | Apache 2.0 | Misma variante empaquetada para Ollama |

## Limitaciones y advertencias

- **Sesgos conocidos**: al eliminar los mecanismos de rechazo, el modelo puede generar contenido sesgado, ofensivo o peligroso sin filtros; requiere capas de moderacion externas en produccion.
- **Riesgo de alucinacion**: como todo LLM de ~8B, puede inventar datos; la abliteration no corrige este comportamiento y puede aumentar la confianza en respuestas incorrectas.
- **Limitaciones de contexto o idioma**: no se dispone de datos sobre la longitud de contexto efectiva tras la ablacion ni sobre el soporte multilingue; se hereda lo que ofrezca Qwen3-8B.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor original (huihui-ai) y el publicador (Shizaaa-3434) no ofrecen garantias; el uso de contenido generado es responsabilidad del usuario.
- **Caveat de produccion**: la model card la describe como una implementacion "cruda, proof-of-concept"; la abliteration puede degradar la calidad en tareas que requieren matices o seguridad. La version v2 corrige garbled codes, pero no hay benchmarks que cuantifiquen la perdida de rendimiento frente al Qwen3-8B original.
- **Repositorio con 0 descargas y 1 like**: la variante de Shizaaa-3434 es una copia de bajo uso; se recomienda verificar la integridad de los pesos frente al repositorio original de huihui-ai.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Shizaaa-3434/Huihui-Qwen3-8B-abliterated-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Repositorio original de la model card: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Version anterior: https://huggingface.co/huihui-ai/Qwen3-8B-abliterated
- Ollama: https://ollama.com/huihui_ai/qwen3-abliterated:8b-v2
- Herramienta de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
