# ozankaraali/qitv-mt-milmmt-46-1b

## Resumen

MiLMMT-46-1B-v0.1 en formato ONNX int4 es una exportación cuantizada del modelo de traducción multilingüe MiLMMT-46-1B-v0.1 desarrollado por Xiaomi Research. El modelo original está construido sobre Gemma 3 1B y cubre 46 idiomas, orientado específicamente a tareas de traducción automática. Esta versión concreta, publicada por el usuario ozankaraali, empaqueta los pesos en ONNX int4 para su ejecución en dispositivos mediante onnxruntime-genai, con el objetivo declarado de servir a la traducción on-device de subtítulos generados por IA en la plataforma QiTV.

La relevancia de esta ficha radica en que ilustra el patrón de despliegue de modelos de traducción pequeños en entornos de borde: un modelo de aproximadamente 1.000 millones de parámetros, cuantizado a 4 bits y exportado a ONNX, con un repositorio de solo 0,7 GB. Esto lo hace viable en hardware sin GPU dedicada, a costa de renunciar a la flexibilidad del modelo completo y de fijar una interfaz de inferencia muy específica (salida `next_token` en lugar de logits).

No se dispone de información pública sobre el número exacto de parámetros activos, la composición del dataset de entrenamiento ni resultados de benchmarks en la documentación proporcionada. La model card se limita a describir los cambios técnicos introducidos en la exportación ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B), exportado a ONNX |
| Parámetros totales | aproximadamente 1.000 millones (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (exportación ONNX con onnxruntime-genai model builder) |
| Idiomas soportados | 46 idiomas (según el modelo base MiLMMT-46-1B-v0.1) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`) |

## Arquitectura y entrenamiento

El modelo base es MiLMMT-46-1B-v0.1 de Xiaomi Research, un modelo de traducción multilingüe construido sobre la arquitectura Gemma 3 1B. Se trata de un transformer decoder-only con atención por grupos de consultas (GroupQueryAttention), tal como se deduce de los nodos modificados durante la exportación. La exportación ONNX conserva 26 capas de caché KV (`past_key_values.{0..25}`), lo que confirma una profundidad de 26 bloques.

Esta versión concreta no aporta entrenamiento nuevo: es una conversión de pesos. La exportación se realizó con el model builder de onnxruntime-genai 0.20 con los parámetros `-p int4 -e cpu`. Entre los cambios técnicos aplicados destacan la eliminación del atributo `sliding_window_cache` de los nodos GroupQueryAttention (rechazado por onnxruntime 1.28), la sustitución de la salida `logits` por una salida `next_token` (argmax sobre el vocabulario en la última posición) y el desplazamiento de la operación Gather de la última posición antes de la multiplicación de la lm head, de modo que solo se calcula la proyección final para el último token. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Traducción automática entre 46 idiomas mediante un prompt de plantilla fija con nombre de idioma origen y destino.
- Generación de texto token a token en modo decoder autoregresivo con caché KV.
- Ejecución en CPU mediante onnxruntime 1.28 o superior, sin requerir GPU.
- Inferencia on-device optimizada para latencia en el cálculo de la lm head (solo última posición).
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agente, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión, audio ni multimodalidad, pese a la base Gemma 3.
- El soporte multilingüe se limita a los 46 idiomas del modelo base, sin lista explícita disponible.

## Casos de uso

- Traducción on-device de subtítulos de vídeo: el modelo está diseñado explícitamente para la traducción de subtítulos generados por IA en QiTV, ejecutándose en CPU con onnxruntime y un peso de repositorio de 0,7 GB, lo que permite integrarlo en aplicaciones de escritorio o dispositivos de borde.
- Aplicaciones de traducción sin conexión: al no requerir GPU ni servicios en la nube, puede empaquetarse en aplicaciones móviles o de escritorio que traduzcan texto entre los 46 idiomas soportados en entornos con conectividad limitada.
- Subtitulado automático en pipelines de vídeo: integrado tras un sistema de reconocimiento de voz, traduce las transcripciones a otro idioma antes de la publicación, con la ventaja de que el formato ONNX se puede insertar en flujos de procesamiento por lotes con onnxruntime.
- Traducción de documentación técnica multilingüe: el modelo acepta pares de idiomas mediante la plantilla de prompt, por lo que puede usarse para traducir manuales o notas de versión a varios idiomas de forma secuencial.
- Prototipado rápido de sistemas de traducción en investigación: la exportación int4 y la interfaz de salida `next_token` simplifican la integración con motores de inferencia ligeros, útil para experimentos de decodificación o evaluación de calidad sin infraestructura pesada.
- Traducción de contenido generado por usuarios en foros o chats: con un modelo de 1B en int4, es viable desplegarlo en servidores modestos para traducir mensajes en tiempo real entre los idiomas cubiertos, siempre que se gestione la latencia por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona una verificación de equivalencia: 120 de 120 líneas idénticas en 6 pares de idiomas con onnxruntime 1.28.2, comparando la salida del modelo exportado con la del original. No se aportan métricas de BLEU, chrF, MMLU ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU documentado; en GPU, un modelo de 1B en int4 ocupa aproximadamente 0,5-0,7 GB de pesos, más la caché KV.
- GPU recomendadas: no especificadas; al ser una exportación `-e cpu`, el objetivo principal es CPU. Cualquier GPU con soporte de onnxruntime podría ejecutarlo, pero no se documenta.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB en int4), aunque la exportación está pensada para CPU.
- Opciones de despliegue: onnxruntime 1.28 o superior con onnxruntime-genai 0.20; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MiLMMT-46-1B-v0.1 (ONNX int4, esta ficha) | ~1B | no disponible | 46 | Gemma Terms | ONNX int4 |
| MiLMMT-46-1B-v0.1 (original) | ~1B | no disponible | 46 | Gemma Terms | safetensors (presumiblemente) |
| Gemma 3 1B | ~1B | no disponible | multilingüe | Gemma Terms | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia Gemma Terms of Use impone restricciones de uso comercial; es necesario revisar los términos en ai.google.dev/gemma/terms antes de un despliegue en producción.
- La salida `next_token` sustituye a los logits, lo que impide aplicar técnicas de decodificación que requieran la distribución completa (por ejemplo, muestreo con temperatura o beam search sobre logits).
- El atributo `sliding_window_cache` fue eliminado, lo que puede alterar el comportamiento en secuencias que excedan la ventana deslizante del modelo original.
- No se documentan sesgos conocidos, pero al derivar de Gemma 3 hereda los sesgos potenciales de su dataset de entrenamiento, no disponible.
- Riesgo de alucinación en traducción: no se han publicado evaluaciones de fidelidad ni de tasas de error en los 46 idiomas.
- La lista explícita de idiomas soportados no está disponible en la documentación.
- El modelo está pensado para CPU y onnxruntime 1.28+; otras versiones de onnxruntime pueden rechazar la exportación.
- No se garantiza compatibilidad con ecosistemas de inferencia estándar (vLLM, llama.cpp), lo que limita su portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ozankaraali/qitv-mt-milmmt-46-1b
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-1B-v0.1
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
