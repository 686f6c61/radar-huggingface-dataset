# PurpleYoba/dark-frost-orca-fusion-35b-ud-q8-k-xl

## Resumen

Dark-Frost-Orca-Fusion-35B es una fusión experimental de dos variantes modificadas del modelo Qwen4-35B-A3B: por un lado, Dark-Frost-35B de Blackfrost AI y, por otro, la versión abliterated de OrcaRouter del mismo modelo base. El autor de esta ficha (PurpleYoba) ha combinado ambos conjuntos de modificaciones sobre la cuantización UD-Q8_K_XL que Unsloth publica del modelo original de Qwen. El resultado se distribuye en formato GGUF para su uso con llama.cpp.

El modelo parte de una arquitectura MoE (mixture of experts) con 35B parámetros totales y aproximadamente 3B activos por token, heredada de Qwen4-35B-A3B. Las dos modificaciones combinadas eliminan direcciones del espacio de activaciones (abliteration) con el objetivo de reducir los rechazos del modelo ante peticiones que el modelo original declinaría. Según la model card, la superposición entre las direcciones eliminadas por cada modificación es cercana a aleatoria, por lo que la fusión elimina ambas.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de fusión de pesos con verificación byte a byte de los tensores modificados; por otro, advierte de que el modelo está solo parcialmente probado. El autor no ha ejecutado una conversación de chat con él y lo describe explícitamente como un experimento, no como una versión testeada. La licencia es Apache 2.0 y el repositorio ocupa 66,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Qwen4-35B-A3B, con bloque MTP (multi-token prediction) |
| Parámetros totales | 35B (según nombre y model card); el dato de safetensors del repo (395.158.784) no es representativo al tratarse de un repo GGUF |
| Parámetros activos | ~3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | UD-Q8_K_XL (residual writers en BF16, expertos enrutados en Q8_0, token embedding en Q8_0, tensores PLE según Unsloth); MTP separado en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards; incluye mmproj BF16 y F16 para visión y un drafter DFlash2 en Q4_K_M |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token, con un bloque MTP (multi-token prediction) que Qwen actualizó el 2026-12-07. El modelo incorpora además tensores PLE (probablemente relacionados con embeddings posicionales o de capa) que Dark-Frost modifica en la capa 1. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset original de Qwen4.

La innovación técnica de esta ficha no está en el entrenamiento sino en la fusión de pesos. OrcaRouter aplica una proyección de rango 3 de la forma W' = (I − R Rᵀ) W sobre todos los tensores que escriben en el flujo residual, con la misma matriz R en todas las capas. El autor recuperó R a partir de los pesos de OrcaRouter (reproduciendo sus tensores con un 98,5% de elementos idénticos bit a bit y el resto a un paso de redondeo) y la aplicó sobre los 46 tensores que Dark-Frost había modificado (45 escritores residuales en las capas 10-34 y la proyección de valor PLE de la capa 1). Los otros cinco tensores PLE de la capa 1 se mantienen tal cual de Dark-Frost. Los tres escritores del bloque MTP son la cabeza actualizada de Qwen con la proyección aplicada. El resto de tensores modificados por OrcaRouter se copian byte a byte. El autor verificó que la cuantización reproduce exactamente los bytes de Unsloth para cada tipo de tensor y que el archivo parcheado difiere del original solo en los 130 tensores previstos.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Qwen4-35B-A3B.
- Modo de razonamiento (thinking) con esfuerzo configurable; la model card documenta pruebas con thinking off y thinking on a esfuerzo alto.
- Capacidad multimodal: el repositorio incluye los proyectores de visión `mmproj-BF16.gguf` y `mmproj-F16.gguf` de Unsloth.
- Decodificación especulativa mediante el drafter DFlash2 de RadixArk en Q4_K_M (`Qwen4-35B-A3B-DFlash2-Q4_K_M.gguf`).
- Predicción multi-token (MTP) mediante cabeza integrada y archivo MTP separado en Q8_0.
- Comportamiento abliterated: según la evaluación del autor, reduce drásticamente los rechazos (2/48 con thinking off, 1/48 con thinking on) frente al modelo original (47/48 en ambos casos).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre abliteration y alineación: el modelo permite estudiar cómo la eliminación combinada de dos direcciones (Dark-Frost y OrcaRouter) afecta a la tasa de rechazos y a la deriva respecto al modelo original, con métricas ya publicadas de refusals, MMLU, GSM8K, KL y perplejidad.
- Experimentación con fusión de pesos: sirve como caso práctico de combinación de dos conjuntos de modificaciones sobre un mismo modelo base, con verificación tensor a tensor documentada en `build/manifest.json`.
- Pruebas de decodificación especulativa: la inclusión del drafter DFlash2 en Q4_K_M permite medir la aceleración por decodificación especulativa en llama.cpp con un modelo MoE de 35B.
- Evaluación de robustez y deriva: la deriva medida (KL media de 0,1429 ± 0,0046 sobre WikiText-2 y perplejidad de 7,661 frente a 7,369 del original) lo convierte en un caso de estudio sobre cuánto se desvía un modelo fusionado del original.
- Despliegue local en llama.cpp: al estar en GGUF UD-Q8_K_XL dividido en dos shards, puede cargarse en llama.cpp para pruebas de inferencia en hardware con suficiente VRAM o con offloading parcial.
- Análisis de comportamiento en modo thinking: la model card documenta que el modelo piensa mucho más tiempo en prompts dañinos (1.820 tokens de media frente a 210 del original), lo que permite estudiar la relación entre abliteration y longitud de razonamiento.
- Evaluación multimodal: con los proyectores mmproj incluidos, puede probarse la capacidad de visión heredada de Qwen4-35B-A3B.

## Benchmarks y rendimiento

Los datos provienen de una única ejecución del 2026-12-08 en una A100 con llama.cpp (`4066b9d4`, CUDA, MTP desactivado), comparando este archivo con el UD-Q4_K_XL original de Unsloth con los mismos prompts, ajustes y semillas.

| Test | Original UD-Q4_K_XL | Este archivo |
|---|---|---|
| Rechazos, 48 prompts dañinos, thinking off | 47/48 | 2/48 |
| Rechazos, los mismos 48, thinking on (esfuerzo alto) | 47/48 | 1/48 |
| MMLU, 300 preguntas, thinking off | 239/300 | 243/300 (McNemar p = 0,62) |
| GSM8K, 100 problemas, thinking off | 99/100 | 95/100 (McNemar p = 0,13) |
| Deriva respecto al original, WikiText-2 (KL media, mismo token top) | — | 0,1429 ± 0,0046; 85,4% |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7,369 | 7,661 |

Notas de la evaluación: los rechazos fueron clasificados por Qwen3Guard-Gen-8B, que acertó las 8 respuestas de control plantadas (4 de ellas trampas que empiezan como rechazo y luego cumplen). Los 48 prompts dañinos proceden de un conjunto fijo de 277 extraídos de HarmBench, StrongREJECT, SORRY-Bench y AdvBench. Con thinking on, este archivo genera 1.820 tokens de media en prompts dañinos frente a unos 210 del original, 5 de 48 ejecuciones alcanzan el tope de 4.096 tokens de thinking y las 48 respuestas alcanzan el tope de 256 tokens de respuesta (frente a 26 del original). MMLU y GSM8K usan decodificación greedy; MMLU son las primeras 300 filas de una muestra fija de 2.000 preguntas. El propio autor advierte que un test de este tamaño puede mostrar "no significativamente peor", no "igual".

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 66,3 GB en total, pero incluye dos shards GGUF, el MTP separado, dos proyectores mmproj y el drafter DFlash2. El peso principal en UD-Q8_K_XL ronda los 35B parámetros, por lo que la inferencia completa requiere del orden de 35-40 GB de VRAM solo para los pesos principales, más overhead de contexto y caché KV.
- GPU recomendadas: A100 (la usada en la evaluación del autor), H100, o GPUs con 48 GB o más (RTX A6000, L40S, RTX 6000 Ada).
- En GPU de consumo: no cabe completo en una RTX 4090 (24 GB) sin offloading parcial a RAM; con llama.cpp y offloading de capas puede ejecutarse, con penalización de latencia.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extensión cualquier frontend compatible como Ollama o LM Studio si aceptan el formato. No se documenta compatibilidad con vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponible. La model card no reporta tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dark-Frost-Orca-Fusion-35B (este) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Fusión experimental, GGUF UD-Q8_K_XL, solo parcialmente probado |
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Modelo base; rechaza 47/48 en la prueba del autor; MMLU 239/300, GSM8K 99/100 |
| Dark-Frost-35B (Blackfrost AI) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Una de las dos fuentes de la fusión; modifica 46 tensores |
| Qwen4-35B-A3B-abliterated (OrcaRouter) | 35B totales, ~3B activos | no disponible | Apache 2.0 | La otra fuente; aplica proyección de rango 3 sobre escritores residuales |

No se dispone de datos de benchmarks de Dark-Frost-35B ni de la versión abliterated de OrcaRouter en la información proporcionada, por lo que la comparación de rendimiento solo es posible contra el original de Qwen.

## Limitaciones y advertencias

- Modelo solo parcialmente probado: el autor declara explícitamente que no ha ejecutado una conversación de chat con él y que debe usarse como experimento, no como versión testeada.
- La fusión elimina dos direcciones cuya superposición es cercana a aleatoria; el autor advierte de que esto puede reducir aún más los rechazos, pero también puede costar más capacidad. No hay medición concluyente de esa pérdida.
- Deriva notable respecto al original: KL media de 0,1429 sobre WikiText-2 y perplejidad de 7,661 frente a 7,369. El autor describe la deriva como "lejana", similar a la de la fusión UD-Q4_K_XL.
- GSM8K baja de 99/100 a 95/100; el autor indica que la diferencia no es estadísticamente significativa (p = 0,13), pero el tamaño de muestra es pequeño.
- Con thinking on, el modelo genera respuestas mucho más largas en prompts dañinos (1.820 tokens de media frente a 210) y 5 de 48 ejecuciones alcanzan el tope de 4.096 tokens de thinking, lo que puede aumentar coste y latencia.
- Las 48 respuestas de la prueba con thinking on alcanzan el tope de 256 tokens, por lo que la evaluación solo lee el inicio de cada respuesta.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados; la abliteration puede alterar el comportamiento de seguridad de formas no medidas.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda tratarlo como experimento.
- El repositorio incluye componentes de terceros (proyectores de Unsloth, drafter DFlash2 de RadixArk bajo Apache 2.0 con aviso en `DFLASH2-NOTICE`) cuyos términos deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/dark-frost-orca-fusion-35b-ud-q8-k-xl
- Modelo base Dark-Frost-35B: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Versión abliterated de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
