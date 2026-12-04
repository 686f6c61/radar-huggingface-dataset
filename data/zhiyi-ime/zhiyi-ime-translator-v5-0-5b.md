# zhiyi-ime/zhiyi-ime-translator-v5-0.5B

## Resumen

Zhiyi translation model V5-Preview-0.5B (zhiyi-mt-v5-preview) es un modelo de traduccion offline de 470 millones de parametros desarrollado por zhiyi-ime para su integracion en el teclado Zhiyi IME. Traduce candidatos de entrada y frases entre chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita, e incorpora una cabeza de etiquetado gramatical (part-of-speech) para el candidato. El modelo esta pensado para ejecutarse localmente mientras el usuario escribe, sin depender de la nube.

La novedad de la version V5-Preview frente a v4-1113-RL es que la traduccion de un candidato se plantea como continuacion del texto previo al cursor: el modelo ajusta sujeto, persona, numero y tiempo verbal al contexto (por ejemplo, "她昨天|买了一本书" se traduce como "bought a book" y "他每天都|跑步" como "runs"), sin repetir la traduccion del contexto ni anadir mayusculas o puntuacion que la continuacion no llevaria. Sin contexto, el comportamiento es el de una traduccion aislada.

Arquitectura Qwen3ForCausalLM de 20 capas, hidden size 1024, embeddings de entrada atados a la capa de salida y 470.202.368 parametros reales segun safetensors. Deriva del modelo base NiuTrans/LMT-60-0.6B, al que se le han eliminado 8 de sus 28 capas. Se distribuye bajo licencia Apache 2.0 en formato safetensors (float32) y GGUF cuantizado Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (Qwen3ForCausalLM), transformer decoder-only, 20 capas, hidden size 1024, embeddings atados |
| Parametros totales | 470.202.368 (470M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el contexto de entrenamiento usa los ultimos 80 caracteres antes del cursor) |
| Tipos de cuantizacion | float32 (safetensors); Q4_K_M (GGUF) |
| Idiomas soportados | zh, en, ja, ko, fr, de, es, ru, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M con y sin cabeza POS) |
| Modelo base | NiuTrans/LMT-60-0.6B (8 de 28 capas eliminadas) |
| Tamano del repo | 2,6 GB |
| Descargas | 332 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 20 capas, hidden size 1024 y embeddings de entrada atados a la capa de salida. Parte de NiuTrans/LMT-60-0.6B, del que se conservan las capas 0-6, 10, 11, 16-23 y 25-27 (8 capas eliminadas de las 28 originales). Mantiene la misma estructura, tamano y velocidad que las versiones v3, v4, v4-1026 y v4-1113-RL. Incluye una cabeza auxiliar de part-of-speech de aproximadamente 10 MB distribuida aparte (`pos_head/`) y, en el GGUF `-pos`, escrita como metadatos (`zhiyi.pos_head.*`).

El entrenamiento parte del modelo promediado desde el que arranco el RL de v4-1113-RL y consta de dos fases. Primero, una pasada sobre 363.859 pares: 203.859 candidatos con su texto precedente real (candidatos de IME chino, palabras de los otros ocho idiomas y texto chino, japones y coreano con otros idiomas mezclados), traducidos a los demas idiomas como continuacion del contexto por Qwen3.8-27B, de los cuales 42.651 son conversiones erroneas (juzgadas por Qwen3.8-27B) traducidas caracter a caracter; mas 160.000 pares de los datos de v4-1113-RL (frases, candidatos sin contexto, palabras ambiguas) para evitar olvido catastrofico. Despues, aprendizaje por refuerzo con GRPO sobre 16.800 elementos, usando la recompensa basada solo en reglas de v4-1113-RL (idioma destino verificado con GlotLID, conservacion de numeros y nombres en alfabeto latino, significado anotado de palabras ambiguas, sin copia, repeticion ni respuestas demasiado largas) mas dos comprobaciones nuevas para candidatos en contexto: mayuscula inicial y puntuacion final de la continuacion del profesor, y ausencia de nombres copiados del contexto que no aparezcan ni en el candidato ni en la traduccion del profesor. No se emplea ninguna metrica de calidad aprendida en la recompensa. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba.

## Capacidades

- Traduccion entre nueve idiomas (zh, en, ja, ko, fr, de, es, ru, vi) en cualquier direccion, incluida la traduccion de candidatos de IME.
- Traduccion contextualizada como continuacion del texto previo al cursor: ajusta sujeto, persona, numero y tiempo verbal al contexto, sin repetir la traduccion del contexto ni anadir mayusculas o puntuacion improcedentes.
- Traduccion aislada cuando se omite la linea `Context:`.
- Etiquetado gramatical (part-of-speech) del candidato mediante cabeza auxiliar.
- Manejo de conversiones erroneas (caracteres homofonos incorrectos): las traduce tal cual, sin sustituirlas por una conjetura del contexto.
- Conservacion de numeros y nombres en alfabeto latino en la salida.
- Capacidad multilingue cruzada: el contexto puede estar en un idioma distinto al del candidato.
- No dispone de tool calling, function calling, modo agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Teclado con traduccion en tiempo real: el modelo traduce el candidato seleccionado mientras el usuario escribe, integrandose en el flujo del IME Zhiyi. Su tamano de 470M y su GGUF Q4_K_M de 322-332 MB permiten ejecucion local sin conexion.
- Traduccion de continuacion coherente en mensajeria: al escribir una frase y seleccionar una palabra o expresion, el modelo produce la forma que encaja gramaticalmente con el contexto previo ("runs", "bought a book"), util para chats multilingues donde la concordancia importa.
- Etiquetado gramatical para correctores y sugerencias: la cabeza POS permite clasificar el candidato y alimentar funciones de correccion, resaltado o sugerencia dentro del teclado.
- Traduccion offline en dispositivos con recursos limitados: el GGUF Q4_K_M (322 MB sin cabeza, 332 MB con cabeza) cabe en moviles y equipos modestos mediante llama.cpp.
- Procesamiento de texto multilingue por lotes: mediante transformers en float32 o bfloat16 se pueden traducir pares candidato-contexto en pipelines de preprocesado o anotacion.
- Traduccion de palabras ambiguas con desambiguacion por contexto: el modelo usa el contexto solo para elegir el significado, lo que resulta util en glosarios o asistentes de escritura donde una misma palabra admite varias traducciones.
- Integracion en herramientas de entrada para lenguas asiaticas: conversion de candidatos chinos, japoneses o coreanos a otros idiomas conservando la forma gramatical del texto circundante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint safetensors en float32 ocupa aproximadamente 1,9 GB de pesos (470M parametros), por lo que la inferencia en float32 requiere del orden de 2-3 GB de VRAM; en bfloat16 se reduce a la mitad. El GGUF Q4_K_M ocupa 322 MB (sin cabeza POS) o 332 MB (con cabeza POS).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada para el modelo en cualquiera de sus cuantizaciones; tambien cabe en GPUs de gama de entrada y en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, e incluso en CPU y dispositivos moviles con la cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (4.56 o superior para `dtype=`; versiones anteriores usan `torch_dtype=`), llama.cpp (GGUF), llama-server parcheado para etiquetas POS, text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que mantiene la misma velocidad que las versiones v3 y v4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zhiyi-ime-translator-v5-0.5B | 470M | no disponible (contexto de 80 caracteres en entrenamiento) | 9 | Apache 2.0 | safetensors, GGUF |
| NiuTrans/LMT-60-0.6B (modelo base) | 0,6B (28 capas) | no disponible | no disponible | no disponible | no disponible |
| v4-1113-RL (version anterior del mismo autor) | 470M | no disponible | 9 | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta entrenado con un unico prompt (el de v4-1113-RL, palabra por palabra); otros prompts funcionan mucho peor. Es imprescindible respetar el formato exacto, incluido el salto de linea final tras `assistant`.
- La decodificacion debe ser greedy y detenerse en `<|im_end|>`.
- El contexto se limita a los ultimos 80 caracteres antes del cursor, tal como se entreno; contextos mas largos no se aprovechan.
- Aunque el prompt indica que el contexto solo sirve para elegir el significado, en este modelo tambien determina la forma de la traduccion, lo que puede sorprender si se espera una traduccion literal aislada.
- Las conversiones erroneas se traducen tal cual, de modo que la salida puede parecer incorrecta; es un comportamiento intencionado, no un fallo.
- Riesgo de alucinacion y de deriva en textos fuera del dominio de entrenamiento (candidatos de IME, palabras y frases cortas); no se han publicado evaluaciones de sesgo.
- Cobertura limitada a nueve idiomas; no se garantiza calidad fuera de ellos.
- La cabeza de part-of-speech solo esta disponible en `pos_head/` (transformers) o en el GGUF `-pos` con un llama-server parcheado; el GGUF sin cabeza no la incluye.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base NiuTrans/LMT-60-0.6B, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene pocas descargas (332) y cero likes, lo que sugiere una validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-v5-0.5B
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Release translator-v5-preview: https://github.com/dd1000001000/zhiyi_models/releases/tag/translator-v5-preview
- GlotLID (verificador de idioma usado en la recompensa): https://huggingface.co/cis-lmu/glotlid
- Qwen (familia del modelo profesor y de la arquitectura): https://huggingface.co/Qwen
