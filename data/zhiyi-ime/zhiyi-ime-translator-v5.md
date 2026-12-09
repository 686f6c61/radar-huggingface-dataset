# zhiyi-ime/zhiyi-ime-translator-v5

## Resumen

Zhiyi translation model V5-Preview-0.5B (zhiyi-mt-v5-preview) es un modelo de traduccion automatica especializado, desarrollado por zhiyi-ime para su uso interno en Zhiyi IME, un metodo de entrada (IME) de codigo abierto. Resuelve un problema muy concreto: traducir candidatos y frases mientras el usuario escribe, entre chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita, con un cabezal adicional de etiquetado morfologico (part-of-speech) para los candidatos.

La innovacion principal de la version V5-Preview es que la traduccion de un candidato se genera como continuacion del texto que le precede, en lugar de traducirlo de forma aislada. Asi, tras 我今天很 ("today I am very"), el candidato 想你 se traduce como "miss you" y no como "I miss you."; la persona, el numero, el tiempo verbal y las mayusculas se ajustan al contexto. El modelo se apoya en la arquitectura Qwen3, con 20 capas, tamano oculto 1024 y 470 millones de parametros, derivado de NiuTrans/LMT-60-0.6B mediante la eliminacion de 8 de sus 28 capas.

Con licencia Apache 2.0, pesos en safetensors (float32) y GGUF (Q4_K_M, 322-332 MB), y soporte para transformers y llama.cpp, esta pensado para inferencia local y offline en el propio dispositivo del usuario. Tiene 389 descargas y 0 likes en Hugging Face, y el autor anuncia una nueva version basada en "hy-mt3" proximamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (Qwen3ForCausalLM), 20 capas, hidden size 1024, embeddings de entrada atados a la capa de salida |
| Parametros totales | 470.202.368 (470M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana formal; el contexto de entrenamiento usa los ultimos 80 caracteres antes del cursor |
| Tipos de cuantizacion | float32 (checkpoint transformers); Q4_K_M (GGUF) |
| Idiomas soportados | zh, en, ja, ko, fr, de, es, ru, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M, con y sin cabezal POS) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3 (Qwen3ForCausalLM) con 20 capas, hidden size 1024 y 470M parametros, con los embeddings de entrada atados a la capa de salida. Parte de NiuTrans/LMT-60-0.6B, al que se le eliminan 8 de sus 28 capas (se conservan las capas 0-6, 10, 11, 16-23, 25-27), manteniendo la misma estructura, tamano y velocidad que las versiones v3, v4, v4-1026 y v4-1113-RL. Incorpora ademas un cabezal de part-of-speech (10 MB) que se distribuye por separado en transformers y embebido como metadatos GGUF (`zhiyi.pos_head.*`) en la variante `-pos.gguf`.

El entrenamiento parte del modelo promediado desde el que arranco el aprendizaje por refuerzo de v4-1113-RL y consta de dos fases. Primero, una pasada sobre 363.859 pares: 203.859 candidatos con su texto precedente real (candidatos de IME chino, palabras de los otros ocho idiomas y texto chino, japones y coreano con otros idiomas mezclados), traducidos a los demas idiomas como continuacion del contexto por Qwen3.8-27B, de los cuales 42.651 son conversiones erroneas (juzgadas por Qwen3.8-27B) traducidas caracter a caracter; mas 160.000 pares de los datos de v4-1113-RL (frases, candidatos sin contexto, palabras ambiguas). Segundo, aprendizaje por refuerzo con GRPO (una pasada sobre 16.800 elementos) con la recompensa basada solo en reglas de v4-1113-RL (idioma destino verificado con GlotLID, conservacion de numeros y nombres en alfabeto latino, significado anotado de palabras ambiguas, ausencia de copia, repeticion o respuestas demasiado largas) y dos comprobaciones nuevas para candidatos en contexto: mayuscula inicial y puntuacion final de la continuacion del profesor, y no copiar del contexto ningun nombre que no aparezca ni en el candidato ni en la traduccion del profesor. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba.

## Capacidades

- Traduccion entre nueve idiomas (zh, en, ja, ko, fr, de, es, ru, vi) en cualquier direccion, incluyendo contextos en un idioma distinto al del candidato.
- Traduccion de candidatos de IME como continuacion del texto precedente, con concordancia de sujeto, persona, numero, tiempo verbal, mayusculas y puntuacion final.
- Traduccion de frases completas y de candidatos aislados cuando no se proporciona contexto.
- Etiquetado morfologico (part-of-speech) de los candidatos mediante cabezal dedicado.
- Manejo explicito de conversiones erroneas: traduce el texto tal como se escribio, sin sustituirlo por una conjetura del contexto.
- Conservacion de numeros y nombres en alfabeto latino durante la traduccion.
- Desambiguacion del significado de palabras ambiguas segun el contexto.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No soporta vision ni audio (no documentado).
- No dispone de modo thinking.

## Casos de uso

- Metodo de entrada multilingue en tiempo real: integrado en Zhiyi IME, traduce candidatos mientras el usuario escribe, con inferencia local y offline gracias a su tamano de 470M y su GGUF de 322 MB, sin enviar pulsaciones a la nube.
- Continuacion contextual de frases a medio escribir: al traducir un candidato que sigue a un texto previo, ajusta persona, tiempo y mayusculas, lo que permite ofrecer sugerencias gramaticalmente coherentes en editores de texto y campos de formulario.
- Etiquetado morfologico para correctores y herramientas linguisticas: el cabezal POS permite anadir informacion gramatical a los candidatos, util para resaltado, correccion o analisis en aplicaciones de escritura.
- Traduccion de mensajes cortos en aplicaciones de chat: con ventanas de 80 caracteres de contexto, encaja en conversaciones de mensajeria donde el texto previo condiciona la forma de la traduccion.
- Despliegue en dispositivos con recursos limitados: el formato GGUF Q4_K_M (322-332 MB) permite ejecutarlo con llama.cpp en portatiles y equipos sin GPU dedicada, ideal para herramientas de escritorio de codigo abierto.
- Traduccion por lotes de pares cortos en pipelines de datos: al ser un modelo pequeno y con prompt fijo, puede procesar grandes volumenes de candidatos y frases con bajo coste computacional en servidores modestos.
- Prototipado de funciones de traduccion asistida en IDEs y editores: la API de transformers y el chat template incluido permiten integrarlo rapidamente en extensiones que traduzcan identificadores, comentarios o texto seleccionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint float32 ronda los 1,9 GB de pesos (470M parametros a 4 bytes); en bfloat16 se reduce a unos 0,94 GB. El GGUF Q4_K_M ocupa 322 MB (332 MB con cabezal POS).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 2-3 GB de VRAM libre para la version float32 o bfloat16; para el GGUF basta con CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers 4.56 o superior (con `dtype=`; versiones anteriores usan `torch_dtype=`), llama.cpp (GGUF), llama-server parcheado para las etiquetas POS, y text-generation-inference (el repo esta marcado como compatible con endpoints).
- Latencia y throughput estimados: no disponibles; el autor indica que mantiene "la misma estructura, tamano y velocidad" que las versiones v3 y v4, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ime-translator-v5 | 470M | 80 caracteres de contexto en entrenamiento | 9 | Apache 2.0 | Hugging Face, GGUF |
| NiuTrans/LMT-60-0.6B (modelo base) | 0,6B (28 capas) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B (profesor de destilacion) | 27B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El prompt esta fijado: el modelo se entreno con un unico prompt (el de v4-1113-RL, palabra por palabra) y no con el formato de chat de LMT-60; otros prompts funcionan mucho peor.
- El contexto se limita a los ultimos 80 caracteres antes del cursor, tal como se entreno; textos mas largos no se aprovechan.
- La decodificacion debe ser greedy y detenerse en `<|im_end|>`; no se documentan ajustes alternativos.
- Riesgo de alucinacion y de traducciones incorrectas en candidatos ambiguos o con errores de conversion, aunque el modelo intenta reflejar el error en lugar de corregirlo.
- Sesgos conocidos: no documentados por el autor; al entrenarse con corpus web (C4, mC4, FineWeb-2, LCCC, SkyPile-150B) puede heredar sesgos de esas fuentes.
- Limitaciones de idioma: solo cubre los nueve idiomas indicados; para un idioma de origen desconocido se acepta `Text` como nombre de origen, pero no se garantiza calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base NiuTrans/LMT-60-0.6B tiene su propia licencia que conviene verificar antes de un despliegue comercial.
- El cabezal POS solo esta disponible en transformers (carpeta `pos_head/`) o en el GGUF `-pos.gguf` con un llama-server parcheado; las builds de llama.cpp que no reconocen las claves `zhiyi.pos_head.*` las ignoran.
- El autor anuncia una nueva version basada en "hy-mt3", por lo que esta version puede quedar obsoleta pronto.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-v5
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release translator-v5-preview: https://github.com/dd1000001000/zhiyi_models/releases/tag/translator-v5-preview
- GlotLID: https://huggingface.co/cis-lmu/glotlid
- Qwen: https://huggingface.co/Qwen
