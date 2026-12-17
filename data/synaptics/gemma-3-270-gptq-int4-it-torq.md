# Synaptics/gemma-3-270-GPTQ-int4-it-torq

## Resumen

`Synaptics/gemma-3-270-GPTQ-int4-it-torq` es una compilación del modelo Gemma 3 270M instruct de Google, cuantizado a INT4 mediante GPTQ y exportado al formato de runtime Torq para su ejecución en los procesadores de la serie Astra SL2610 de Synaptics con NPU integrada. El modelo resultante no es un checkpoint genérico de Hugging Face: contiene ficheros `.vmfb` (decoder estático y LM head separado), tablas de embeddings en BF16 y un vocabulario recortado a texto latino, puntuación y dígitos.

El propósito de esta publicación es facilitar el despliegue de un LLM de 270 millones de parámetros en hardware de borde con recursos muy limitados, sacrificando cobertura lingüística a cambio de eficiencia. Según la model card, en un SL2610 el modelo decodifica aproximadamente a 17 tokens por segundo y genera el primer token en menos de un segundo para prompts de chat cortos.

Es relevante porque muestra la cadena completa de cuantización y compilación (GPTQ asimétrico con tamaño de bloque 32 sobre las características de entrada, activaciones en BF16, vocabulario recortado y LM head separado) para llevar un transformer pequeño a un acelerador NPU propietario, un patrón cada vez más habitual en IA de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 270 millones (modelo base `google/gemma-3-270m-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de capas lineales en INT4 (GPTQ asimétrico, block size 32); activaciones en BF16; embeddings en BF16 |
| Idiomas soportados | No disponibles (vocabulario recortado a texto latino, puntuación y dígitos) |
| Licencia | Gemma |
| Formato de pesos | `.vmfb` (Torq), `.npy` (embeddings y LUT), checkpoint GPTQ en `gptq/` |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-3-270m-it`, un transformer decoder de 270 millones de parámetros orientado a tareas acotadas como clasificación de texto y extracción de datos. Sobre ese checkpoint se aplica cuantización GPTQ INT4 asimétrica con tamaño de bloque 32 a lo largo de las características de entrada de las capas lineales, manteniendo las activaciones en BF16.

La exportación con Torq divide el modelo en dos artefactos: `transformer.vmfb`, un decoder estático que recibe un embedding de token, la posición y la caché KV, y devuelve el estado oculto actualizado junto con la caché; y `lm_head.vmfb.trim`, que transforma el estado oculto en logits sobre el vocabulario recortado. El embedding lookup se realiza en el host con `token_embeddings.npy`, y `token_id_lut.npy` mapea los índices del vocabulario recortado a los IDs del tokenizer original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en tareas acotadas: clasificación, extracción de datos y respuestas cortas de chat.
- Instrucciones: el modelo base es la variante `-it`, por lo que está ajustado para seguir instrucciones.
- Entrada y salida exclusivamente de texto (la model card indica Input: Text, Output: Text).
- Vocabulario restringido a caracteres latinos, puntuación y dígitos, con LM head separado sobre ese vocabulario recortado.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el recorte de vocabulario limita el alcance a texto latino.

## Casos de uso

- Clasificación de texto en dispositivo: el modelo de 270M está diseñado para tareas bien definidas como etiquetado de documentos o detección de intención, ejecutándose en la NPU del SL2610 sin depender de la nube.
- Extracción estructurada de datos: convertir texto libre (formularios, registros, notas) en campos clave-valor aprovechando el vocabulario recortado a caracteres latinos, puntuación y dígitos, que cubre bien identificadores numéricos y fechas.
- Asistentes de chat locales de baja latencia: con 17 tokens/s y menos de un segundo hasta el primer token en prompts cortos, es viable para interacciones breves en dispositivos de borde.
- Filtrado y moderación previa en el dispositivo: usar el modelo como primera capa para descartar o priorizar contenido antes de enviarlo a un modelo mayor en servidor.
- Ajuste fino rápido para dominios específicos: la model card destaca su optimización para fine-tuning rápido; el checkpoint GPTQ incluido en `gptq/` permite partir de una base cuantizada para tareas verticales.
- Automatización de flujos en equipos industriales o IoT: integrado vía Torq Runtime en procesadores SL2610, puede generar resúmenes cortos o respuestas a comandos en entornos sin conectividad.
- Prototipado de pipelines de cuantización: el repositorio sirve como referencia reproducible del flujo `torq-export-model` con GPTQ INT4, recorte de vocabulario y LM head separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la velocidad de decodificación en hardware SL2610: aproximadamente 17 tokens por segundo, con un tiempo hasta el primer token inferior a 1 segundo para prompts de chat cortos.

## Requisitos de hardware

- Hardware objetivo: procesadores Synaptics Astra SL2610 con NPU Torq. El repositorio contiene artefactos compilados (`.vmfb`) específicos para esa NPU, no pesos ejecutables en GPU genérica.
- Software: Torq Compiler y Torq Runtime v2.3.0 o superior; se debe usar el tag `v2.3.0` del repositorio.
- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 1,2 GB e incluye el checkpoint GPTQ además de los artefactos compilados.
- GPU consumer: no aplica para los ficheros `.vmfb`; para ejecutar el checkpoint GPTQ en GPU haría falta un runtime compatible con GPTQ, no documentado en la información disponible.
- Opciones de despliegue: Torq Runtime con el demo de Gemma 3 de Torq Examples (`python setup_demos.py gemma3`, `python src/infer.py --instruct-model`). vLLM, llama.cpp, Ollama o TGI no están soportados para este formato según la información disponible.
- Throughput: aproximadamente 17 tokens/s en SL2610; latencia del primer token inferior a 1 segundo en prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synaptics/gemma-3-270-GPTQ-int4-it-torq | 270M | No disponible | `.vmfb` Torq + GPTQ INT4 | Gemma | Hugging Face (74 descargas) |
| google/gemma-3-270m-it | 270M | No disponible | Safetensors | Gemma | Hugging Face |
| Synaptics/gemma-3-270m-it | 270M | No disponible | No disponible | Gemma | Hugging Face |

La diferencia principal frente al checkpoint original de Google es el formato: esta versión está cuantizada a INT4 con GPTQ, con vocabulario recortado y compilada para la NPU Torq, lo que la hace ejecutable en SL2610 pero no intercambiable con los flujos estándar de Hugging Face. No se dispone de datos de benchmarks que permitan comparar la calidad de la versión cuantizada frente al modelo original.

## Limitaciones y advertencias

- El vocabulario está recortado a texto latino, puntuación y dígitos: cualquier texto con otros alfabetos o símbolos quedará fuera y el modelo no podrá procesarlo correctamente.
- El LM head es un modelo separado (`lm_head.vmfb.trim`) y el embedding lookup se hace en el host: la integración requiere respetar esa división y la LUT de IDs.
- Dependencia estricta de Torq Compiler y Torq Runtime v2.3.0 o superior y del tag `v2.3.0` del repositorio; no es portable a otros runtimes.
- La cuantización INT4 puede degradar la calidad respecto al modelo original; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Con 270 millones de parámetros, la capacidad de razonamiento y el conocimiento factual son limitados; es adecuado para tareas acotadas, no para razonamiento complejo.
- Riesgo de alucinación inherente a un modelo de este tamaño, especialmente en preguntas abiertas.
- La licencia Gemma impone condiciones de uso (incluida su política de uso prohibido); debe revisarse antes de un despliegue comercial.
- No se especifica la longitud de contexto soportada; el decoder estático recibe la posición y la caché KV, pero el límite efectivo no está documentado.
- El repositorio tiene muy poca tracción (74 descargas, 0 likes) y no hay pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synaptics/gemma-3-270-GPTQ-int4-it-torq
- Modelo base en Hugging Face: https://huggingface.co/Synaptics/gemma-3-270m-it
- Modelo original de Google: https://huggingface.co/google/gemma-3-270m-it
- Torq Examples (demo de Gemma 3): https://github.com/synaptics-torq/torq-examples
- Torq Tools: https://github.com/synaptics-torq/torq-tools
- Synaptics AI Developer Zone: https://developer.synaptics.com
- Astra Support Portal: https://synacsm.atlassian.net/servicedesk/customer/portal/543
- Web de Synaptics: https://www.synaptics.com/
