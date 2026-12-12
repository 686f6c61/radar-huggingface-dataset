# zhiyi-ime/zhiyi-ime-translator-v5

## Resumen

Zhiyi translation model V5-1209-0.5B (zhiyi-mt-v5-1209) es un modelo de traduccion offline especializado en candidatos de entrada de metodos de entrada (IME), desarrollado por zhiyi-ime para su propio teclado Zhiyi IME. Traduce candidatos y frases entre chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita, e incorpora una cabeza de etiquetado gramatical (part-of-speech) para el candidato. Su proposito es traducir mientras el usuario escribe, con la particularidad de que la traduccion del candidato se plantea como continuacion del texto previo al cursor.

Arquitectonicamente es un transformer decoder-only Qwen3 (Qwen3ForCausalLM) de 20 capas, hidden size 1024, embeddings de entrada atados a la capa de salida y 470.202.368 parametros reales (0,47B). Deriva de NiuTrans/LMT-60-0.6B tras eliminar 8 de sus 28 capas. Esta version (2026-12-09) sustituye a V5-Preview en el repositorio y anade una pasada adicional de entrenamiento con traducciones de frases generadas por Hy-MT3-7B de Tencent, mejorando la calidad de frases completas sin perder el comportamiento de continuacion en contexto.

Es relevante porque ocupa un nicho muy concreto: traduccion de baja latencia en el propio dispositivo (322-332 MB en GGUF Q4_K_M), con licencia Apache 2.0, pensada para integrarse en un IME de escritorio en lugar de en un servicio en la nube. No es un modelo de proposito general ni compite en benchmarks de razonamiento, sino en traduccion contextual de fragmentos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (Qwen3ForCausalLM), decoder-only, 20 capas, hidden size 1024, embeddings atados |
| Parametros totales | 470.202.368 (0,47B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 (safetensors), Q4_K_M (GGUF) |
| Idiomas soportados | zh, en, ja, ko, fr, de, es, ru, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 20 capas y hidden size 1024, 470M parametros y embeddings de entrada atados a la capa de salida. Parte de NiuTrans/LMT-60-0.6B, al que se le eliminan 8 de sus 28 capas (se conservan las capas 0-6, 10, 11, 16-23, 25-27), manteniendo la misma estructura, tamano y velocidad que las versiones v3 y v4 anteriores. Incluye una cabeza auxiliar de part-of-speech (10 MB) distribuida por separado en `pos_head/` y, para el servidor llama.cpp parcheado de Zhiyi IME, embebida como metadatos GGUF (`zhiyi.pos_head.*`).

El entrenamiento se realizo en tres fases. La primera (V5-Preview, paso 1) consistio en una pasada sobre 363.859 pares: 203.859 candidatos con su texto precedente real traducidos como continuacion del contexto por Qwen3.8-27B (incluyendo 42.651 conversiones erroneas traducidas caracter a caracter) mas 160.000 pares de los datos de v4-1113-RL para evitar olvido. La segunda (paso 2) aplico aprendizaje por refuerzo con GRPO durante una pasada sobre 16.800 elementos, con una recompensa basada solo en reglas (idioma destino verificado con GlotLID, conservacion de numeros y nombres en alfabeto latino, significado de palabras ambiguas, ausencia de copia, repeticion o respuestas demasiado largas) y dos comprobaciones nuevas para candidatos en contexto: mayuscula inicial y puntuacion final de la continuacion del profesor, y no copiar nombres del contexto que no aparezcan ni en el candidato ni en la traduccion del profesor. La tercera fase, nueva en V5-1209, es una pasada adicional con learning rate 5e-6 sobre 200.000 pares, de los cuales 79.368 frases llevan traduccion nueva de Hy-MT3-7B; no hubo RL posterior porque otra pasada del paso 2 no produjo cambios medibles. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba.

La innovacion principal es el tratamiento del candidato como continuacion del texto previo al cursor: tras "我今天很" el candidato "想你" se traduce como "miss you" y no como "I miss you.", ajustando sujeto, persona, numero y tiempo verbal al contexto, sin repetir la traduccion del contexto ni anadir mayuscula o punto final que la continuacion no tendria. El modelo se entreno con un unico prompt concreto (formato ChatML con instruccion de sistema), no con el formato de chat de LMT-60, y otros prompts funcionan mucho peor.

## Capacidades

- Traduccion de candidatos IME y frases entre nueve idiomas (zh, en, ja, ko, fr, de, es, ru, vi).
- Traduccion contextual como continuacion del texto previo al cursor, con concordancia de sujeto, persona, numero y tiempo verbal, tambien cuando el contexto esta en otro idioma distinto al del candidato.
- Traduccion de conversiones erroneas (caracteres homofonos equivocados) tal como se escribieron, sin sustituirlas por una conjetura del contexto.
- Etiquetado gramatical (part-of-speech) del candidato mediante cabeza auxiliar.
- Traduccion sin contexto de palabras y frases sueltas (comportamiento heredado de versiones anteriores).
- Conservacion de numeros y nombres en alfabeto latino durante la traduccion.
- Resolucion del significado de palabras ambiguas segun el contexto.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Traduccion en tiempo real dentro de un IME de escritorio: el modelo recibe el texto antes del cursor y el candidato seleccionado y devuelve la traduccion como continuacion, con latencia baja gracias a sus 0,47B de parametros y a la cuantizacion Q4_K_M de 322 MB.
- Escritura multilingue asistida: un usuario que redacta en chino puede previsualizar como continuaria la frase en ingles, japones o espanol antes de confirmar el candidato, manteniendo la coherencia gramatical con lo ya escrito.
- Correccion de conversiones erroneas en la entrada: al traducir literalmente los caracteres mal convertidos, el usuario detecta el error porque la traduccion resultante es incorrecta, lo que sirve como senal de revision.
- Etiquetado gramatical para interfaces de entrada: la cabeza de part-of-speech permite mostrar informacion morfologica del candidato (categoria gramatical) en la interfaz del teclado sin llamadas a red.
- Despliegue offline en equipos sin GPU: con el GGUF Q4_K_M y llama.cpp puede ejecutarse en CPU en portatiles, lo que encaja en entornos con requisitos de privacidad o sin conectividad.
- Traduccion de fragmentos cortos y lineas de chat en aplicaciones de mensajeria: el modelo maneja frases, clausulas y pasajes cortos, util para previsualizar mensajes entre los nueve idiomas soportados.
- Integracion en pipelines de traduccion de bajo coste: al ser Apache 2.0 y de 0,47B, puede desplegarse con text-generation-inference o llama.cpp como componente de traduccion de candidatos dentro de herramientas de productividad.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son comparaciones ciegas por pares realizadas por dos jueces LLM y la metrica COMET-22 sobre FLORES-200.

| Evaluacion | Resultado |
|---|---|
| Preferencia de traduccion de frases frente a V5-Preview (jueces LLM, pares con decision) | preferido en aproximadamente el 59% de los pares |
| Preferencia de traduccion de frases frente a v4-1113-RL | 46-49% (practicamente empatado) |
| Candidatos en contexto, 100 casos escritos a mano | 72 exactos (v4-1113-RL: 32) |
| COMET-22 en FLORES-200 frente a V5-Preview | 0,3 puntos inferior |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor senala que la bajada de COMET-22 tambien se observa en los propios modelos profesores (Hy-MT3-7B).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9 GB en float32 (470M parametros) y alrededor de 0,4-0,6 GB en Q4_K_M, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para float32; para Q4_K_M basta una GPU integrada o una GTX 1650/RTX 3050 de 4 GB. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (safetensors float32), llama.cpp (GGUF Q4_K_M), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y el llama-server parcheado de Zhiyi IME para la cabeza de part-of-speech.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; el autor indica que mantiene la misma velocidad que las versiones v3 y v4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zhiyi-mt-v5-1209 | 0,47B | no disponible | 9 | Apache 2.0 | Especializado en candidatos IME con continuacion contextual; GGUF de 322 MB |
| NiuTrans/LMT-60-0.6B (modelo base) | 0,6B | no disponible | no disponible | no disponible | Modelo de traduccion del que deriva; 28 capas frente a 20 |
| Hy-MT3-7B (Tencent) | 7B | no disponible | no disponible | no disponible | Usado como profesor para las traducciones de frases; mucho mayor y no disenado para IME |
| v4-1113-RL (misma familia) | 0,47B | no disponible | 9 | Apache 2.0 | Version anterior; mejor COMET-22 pero mucho peor en candidatos en contexto (32/100 frente a 72/100) |

## Limitaciones y advertencias

- Modelo de nicho: entrenado con un unico prompt concreto (formato ChatML con instruccion de sistema); otros prompts funcionan mucho peor, lo que limita su reutilizacion fuera del caso de uso previsto.
- No es un modelo de proposito general: no se han publicado capacidades de razonamiento, codigo, matematicas, tool calling ni agentes, y probablemente rinda mal en esas tareas.
- COMET-22 inferior en 0,3 puntos frente a V5-Preview en FLORES-200, aunque las comparaciones por pares favorezcan a V5-1209 en frases; la metrica automatica y el juicio humano discrepan.
- Riesgo de alucinacion en traducciones de fragmentos ambiguos o con contexto insuficiente, aunque el diseno intenta mitigar la invencion de contenido no presente en el contexto.
- El comportamiento de continuacion puede producir traducciones que parezcan incompletas (sin mayuscula inicial ni punto final) cuando se usan fuera del contexto de un IME.
- Las conversiones erroneas se traducen literalmente, de modo que la salida puede ser incorrecta a proposito; no debe usarse como corrector ortografico.
- Longitud de contexto no documentada: no se especifica cuantos tokens de contexto previo admite, lo que dificulta planificar su uso en parrafos largos.
- La cabeza de part-of-speech solo esta disponible en el GGUF `-pos.gguf` con el llama-server parcheado de Zhiyi IME o mediante `pos_head/` en transformers; el GGUF estandar no la incluye.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos por idioma ni evaluaciones de robustez fuera de los nueve idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-v5
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Modelo profesor de frases: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release translator-v5-preview: https://github.com/dd1000001000/zhiyi_models/releases/tag/translator-v5-preview
- GlotLID (verificacion de idioma en la recompensa): https://huggingface.co/cis-lmu/glotlid
