# vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX-int8

## Resumen

hinglish2english-qwen2.5-1.5b-ONNX-int8 es una conversión a formato ONNX con cuantización de 8 bits del modelo adityamangal98/hinglish2english-qwen2.5-1.5b, un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct desarrollado por el equipo Qwen de Alibaba. El modelo original lo entrenó Aditya Mangal y esta variante la publica vikasghodke con el objetivo concreto de ejecutarla en el navegador mediante transformers.js y WebGPU. Resuelve una tarea muy específica: reescribir texto en hinglish (hindi escrito en alfabeto latino, mezclado con inglés) a inglés claro y natural, preservando significado, tono, nombres, cifras y horas.

La relevancia de esta ficha no está en la arquitectura, heredada íntegramente de Qwen2.5-1.5B, sino en el empaquetado: pesos ONNX cuantizados a int8 (1,9 GB), caché KV en float16 con dimensión fija de 128 y compatibilidad declarada con WebGPU que expone la extensión `shader-f16`. Esto permite inferencia local en el navegador sin backend, algo poco habitual en modelos de este tamaño.

El modelo es de propósito estrecho: no es un asistente general, sino un traductor especializado en una única dirección (hinglish a inglés). Con 1.500 millones de parámetros y licencia Apache-2.0, se posiciona como una pieza de infraestructura ligera para aplicaciones web de traducción más que como un modelo de razonamiento o generación abierta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), conversión ONNX |
| Parámetros totales | 1.500 millones (1,5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la caché KV se fija con `kv_cache_dim` = 128) |
| Tipos de cuantización | int8 (pesos), caché KV en float16 |
| Idiomas soportados | en, hi (entrada en hinglish, salida en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx` + `model_quantized.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar. Sobre esa base, Aditya Mangal realizó un ajuste fino supervisado para la tarea de traducción hinglish-inglés; la model card no detalla el volumen de datos, la composición del dataset ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se especifica el número de tokens de entrenamiento.

La innovación técnica de esta variante concreta está en el proceso de conversión: se usó `onnxruntime_genai.models.builder` con cuantización int8 restringida a las operaciones MatMul (`op_types_to_quantize=MatMul`), se fijó la dimensión de caché KV a 128 y se añadieron `head_dim` y un bloque `transformers.js_config` con caché KV en float16 para el formato q8. El resultado se dividió en dos ficheros porque un único archivo de 1,9 GB no cargaba en un navegador sobre un Mac de 8 GB. La carga requiere WebGPU con `shader-f16`, ya que las capas de embeddings emplean GatherBlockQuantized.

## Capacidades

- Traducción de hinglish a inglés: reescritura de texto donde el hindi aparece transcrito en alfabeto latino y mezclado con inglés, manteniendo significado, tono, nombres propios, números y horas.
- Generación de texto conversacional: hereda la capacidad base de Qwen2.5-1.5B-Instruct, aunque el ajuste fino la orienta a la tarea de traducción.
- Ejecución en navegador: pensada para transformers.js con WebGPU, sin necesidad de servidor.
- Multilingüismo limitado: entrada en hinglish (hindi romanizado + inglés), salida únicamente en inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Traducción en el navegador sin backend: integrar el modelo en una web estática con transformers.js y WebGPU para que el usuario pegue texto en hinglish y reciba inglés al instante, sin enviar datos a un servidor. Es el escenario para el que se empaquetó esta variante (la usa Quietchip's Hinglish to English).
- Normalización de mensajes de soporte: en un chat de atención al cliente donde el usuario escribe en hinglish, el modelo convierte el mensaje a inglés antes de pasarlo a un sistema de ticketing o a un clasificador entrenado solo en inglés.
- Moderación de contenido multilingüe: traducir comentarios en hinglish a inglés para aplicar reglas y filtros existentes en inglés, reduciendo la necesidad de modelos de moderación específicos por idioma.
- Preprocesado para pipelines de NLP: usar el modelo como paso previo de traducción para que analizadores de sentimiento, extracción de entidades o resúmenes entrenados en inglés funcionen sobre texto originalmente en hinglish.
- Accesibilidad y localización: ofrecer una capa de traducción en aplicaciones educativas o de mensajería para hablantes de hindi que escriben en alfabeto latino, sin salir del cliente.
- Privacidad en dispositivos: al ejecutarse íntegramente en el navegador con WebGPU, permite traducir contenido sensible sin transmitirlo a terceros, útil en entornos sanitarios o legales.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| chrF (CMU Hinglish DoG, 60 líneas, vs. inglés humano) | 56,2 |
| chrF de la versión 4-bit (vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX) | 52,5 |
| chrF copiando el hinglish sin traducir (baseline) | 40,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica reportada es chrF sobre una muestra de 60 líneas del conjunto de test CMU Hinglish DoG.

## Requisitos de hardware

- VRAM estimada: los pesos int8 ocupan 1,9 GB; con caché KV en float16 y overhead de runtime, el consumo en GPU se sitúa por encima de los 2 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU y `shader-f16` en el navegador; en servidor, GPU con suficiente memoria para 2-3 GB de pesos.
- GPU de consumo: cabe en tarjetas integradas y discretas modernas con WebGPU; la model card menciona pruebas en un Mac de 8 GB, donde un único archivo de 1,9 GB no cargaba y fue necesario dividirlo.
- Opciones de despliegue: transformers.js con WebGPU (objetivo principal); ONNX Runtime GenAI para entornos nativos; llama.cpp o vLLM no son compatibles directamente con este formato ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX-int8 | 1,5B | no disponible | ONNX int8 | Apache-2.0 | Hugging Face |
| adityamangal98/hinglish2english-qwen2.5-1.5b (base) | 1,5B | no disponible | safetensors | Apache-2.0 | Hugging Face |
| vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX (4-bit) | 1,5B | no disponible | ONNX 4-bit | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (modelo origen) | 1,5B | 32.768 tokens (según Qwen) | safetensors, GGUF | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo linaje; no se dispone de información sobre otros modelos especializados en hinglish-inglés con los que contrastar rendimiento.

## Limitaciones y advertencias

- Modelo de propósito estrecho: está ajustado para traducir hinglish a inglés; su uso como asistente general o para otras direcciones de traducción no está validado.
- Riesgo de alucinación y de alterar cifras, nombres o tono: la propia instrucción del sistema insiste en preservarlos, lo que indica que el modelo puede desviarse en esos aspectos.
- Contexto limitado: la caché KV se fija a 128 en esta conversión, lo que restringe la longitud efectiva de las secuencias procesables en el navegador.
- Dependencia de WebGPU: requiere un navegador con WebGPU y soporte de `shader-f16`; en equipos sin estas capacidades no funcionará.
- Idiomas: solo entrada en hinglish y salida en inglés; no cubre otras variedades del hindi romanizado ni code-switching con otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el autor de la conversión no ofrece garantías y remite la autoría del modelo a sus creadores originales.
- Sin datos de benchmarks estándar ni de sesgos: no se han publicado evaluaciones de sesgo, toxicidad o robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX-int8
- Modelo base del ajuste fino: https://huggingface.co/adityamangal98/hinglish2english-qwen2.5-1.5b
- Modelo origen de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Versión 4-bit del mismo autor: https://huggingface.co/vikasghodke/hinglish2english-qwen2.5-1.5b-ONNX
- Aplicación que lo usa: https://quietchip.com/hinglish-to-english/
