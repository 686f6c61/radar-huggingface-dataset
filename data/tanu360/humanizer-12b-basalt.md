# tanu360/Humanizer-12B-Basalt

## Resumen

Humanizer-12B-Basalt es un empaquetado en formato NVFP4 del modelo Humanizer 12B (un fine-tuning de google/gemma-4-12B desarrollado por jialinyyzz) preparado específicamente para el motor de inferencia Basalt. Su propósito es reescribir borradores generados por IA para que suenen como escritos por una persona, preservando los hechos del texto original (números, fechas, nombres). El autor del empaquetado, tanu360, lo publica con licencia Apache 2.0.

El modelo base es Gemma 4 12B, un transformer de 12.000 millones de parámetros, pero el empaquetado Basalt solo convierte las partes de texto: las componentes de visión y audio de Gemma 4 no están incluidas, por lo que el modelo lee y genera únicamente texto. La ventana de contexto es de 8192 tokens (instrucción, borrador y reescritura combinados).

Es relevante porque demuestra un caso de cuantización NVFP4 (MLP en NVFP4, atención en FP8, cabezas en filas FP8) con mejoras de rendimiento medibles sobre vLLM BF16 en una RTX 5090 (136 tok/s frente a 61 tok/s en un stream), manteniendo una calidad de "humanidad" dentro del ruido de muestreo según el detector de texto IA tropa-mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base google/gemma-4-12B), empaquetado para motor Basalt |
| Parametros totales | 12B (según nombre del modelo y base Gemma 4 12B) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | NVFP4 (MLP), FP8 (atención y cabezas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), 10.2 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/gemma-4-12B realizado por jialinyyzz con el objetivo de reescritura de texto para "humanizarlo". El empaquetado Basalt convierte el checkpoint original con `tools/convert/convert.py --checkpoint humanizer --mlp-nvfp4`, aplicando cuantización NVFP4 a las capas MLP y FP8 a atención y cabezas. Incluye un `chat_template.jinja` propio de humanizer con el token BOS añadido para compatibilidad con runtimes safetensors como vLLM.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El modelo no incluye drafter de decodificación especulativa: según la model card, el asistente de Gemma 4 12B solo aceptaba entre el 3 y el 5 % de los tokens de humanizer con su muestreo, por lo que la decodificación especulativa resultaba más lenta.

## Capacidades

- Generación y reescritura de texto: transforma borradores escritos por IA en texto con estilo humano.
- Preservación de hechos: mantiene números, fechas y nombres del original (con cierta pérdida en NVFP4, ver benchmarks).
- Instrucción en un solo turno: el borrador se envía como último mensaje de usuario; los system prompts y turnos previos se ignoran.
- Procesamiento de documentos largos por partición: el contexto de 8192 tokens cubre instrucción, borrador y reescritura; documentos más largos deben dividirse por párrafos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso según la información disponible.
- No soporta visión ni audio (no convertidos en el empaquetado).
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Reescritura de borradores de blog: enviar el texto generado por un LLM como último mensaje de usuario y obtener una versión con estilo humano, manteniendo cifras y nombres; adecuado porque el modelo está entrenado específicamente para esta tarea.
- Humanización de contenido editorial en producción: integrar el modelo en un pipeline de publicación para pasar borradores por una capa de reescritura antes de revisión humana, con verificación posterior de números y fechas.
- Redacción de boletines y newsletters: reescribir resúmenes automáticos con tono más natural para listas de correo, dividiendo documentos largos por párrafos.
- Generación de descripciones de producto: convertir fichas técnicas generadas automáticamente en texto comercial con estilo humano, revisando cifras antes de publicar.
- Post-procesado de respuestas de chatbots: aplicar humanizer a respuestas de un asistente antes de mostrarlas al usuario final, en despliegues con 16 streams concurrentes y 872 tok/s en RTX 5090.
- Preparación de textos para detección de IA: escenarios donde el texto debe pasar filtros de detección de contenido generado (el detector tropa-mini pasó de 0/48 en los borradores a 36/48 en las reescrituras NVFP4), aunque con implicaciones éticas que deben evaluarse.
- Limpieza de transcripciones o notas automáticas: reescribir notas generadas por sistemas automáticos para que sean legibles y naturales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de 48 borradores de blog escritos por un modelo de IA, reescritos una vez cada uno, en RTX 5090:

| Metrica | vLLM BF16 | Basalt FP8 | Basalt NVFP4 |
|---|---|---|---|
| tok/s, 1 stream | 61 | 108 | 136 |
| tok/s, 16 streams | 412 | 742 | 872 |
| Juzgados humanos (48) | 38 | 36 | 36 |
| Numeros conservados (142) | 140 | 135 | 131 |

Los borradores originales puntuaron 0/48 en el detector de texto IA tropa-mini. Las diferencias en el conteo de "humanos" están dentro del ruido de muestreo. NVFP4 pierde algunos números más que BF16 (131 frente a 140 de 142), por lo que se recomienda verificar números, fechas y nombres antes de publicar.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 10.2 GB en NVFP4; con KV en FP16 y contexto de 8192 tokens, se estima que cabe en GPUs consumer de 16 GB o más (la model card reporta pruebas en RTX 5090).
- GPU recomendadas: RTX 5090 (medida en la model card); no se especifican A100, H100 ni otras.
- Cabe en consumer GPU: sí, en GPUs con al menos ~12-16 GB de VRAM según el contexto y el número de streams.
- Opciones de despliegue: motor Basalt (comando `basalt serve Humanizer-12B-NVFP4.basalt --kv fp16 --max-context 8192 --max-running 16 --reasoning-effort none`); compatible con vLLM en BF16 como referencia; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 136 tok/s en 1 stream y 872 tok/s en 16 streams en RTX 5090 con Basalt NVFP4 (frente a 61 y 412 tok/s en vLLM BF16).
- Muestreo recomendado: temperature 1.0, top-p 0.95, top-k 0, min-p 0, repetition-penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanizer-12B-Basalt (NVFP4) | 12B | 8192 | 136 tok/s (1 stream, RTX 5090); 36/48 humano | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Humanizer 12B (BF16, vLLM) | 12B | 8192 | 61 tok/s (1 stream, RTX 5090); 38/48 humano | Apache 2.0 | Hugging Face (jialinyyzz/humanizer) |
| google/gemma-4-12B | 12B | no disponible | no disponible | Apache 2.0 | Hugging Face |

El empaquetado NVFP4 mejora el throughput entre 2,2x y 2,1x respecto a BF16 en vLLM, con una pérdida mínima de calidad juzgada (36 frente a 38 de 48) y algo más de pérdida en conservación de números (131 frente a 140). No se dispone de comparativas con otros modelos de reescritura de texto.

## Limitaciones y advertencias

- Solo texto: visión y audio de Gemma 4 no están convertidos en el empaquetado.
- Ignora system prompts y turnos previos de la conversación; el borrador debe enviarse como último mensaje de usuario.
- Contexto limitado a 8192 tokens para instrucción, borrador y reescritura combinados; documentos largos deben dividirse por párrafos.
- NVFP4 reduce la conservación de números (131/142 frente a 140/142 en BF16): verificar cifras, fechas y nombres antes de publicar.
- Riesgo de alucinación no evaluado en la información disponible; la tarea de reescritura puede introducir cambios no deseados.
- Sesgos conocidos: no disponibles en la información.
- Idiomas soportados: no disponibles en la información.
- Licencia Apache 2.0, pero el modelo no está afiliado ni respaldado por Google ni por los autores de humanizer.
- El modelo tiene 0 descargas y 0 likes en Hugging Face; es un empaquetado reciente (creado el 2026-12-20) sin validación comunitaria.
- Dependencia del motor Basalt (versión upstream 0.10.0); no hay soporte documentado para otros runtimes en formato NVFP4.
- El uso de humanizer para evadir detectores de texto IA puede tener implicaciones éticas y de política de contenido en plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanu360/Humanizer-12B-Basalt
- Modelo base humanizer: https://huggingface.co/jialinyyzz/humanizer
- Modelo base Gemma 4 12B: https://huggingface.co/google/gemma-4-12B
- Motor Basalt: https://github.com/jesdga95/basalt
- Detector de texto IA tropa-mini: https://huggingface.co/wasitaigeneratedcom/tropa-mini-ai-text-detector
