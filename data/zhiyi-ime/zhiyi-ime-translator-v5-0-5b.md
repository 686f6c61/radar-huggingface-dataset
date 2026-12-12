# zhiyi-ime/zhiyi-ime-translator-v5-0.5B

## Resumen

Zhiyi translation model V5-1209-0.5B (identificador interno `zhiyi-mt-v5-1209`) es un modelo de traduccion neuronal especializado en el contexto de entrada de un metodo de entrada (IME). Lo desarrolla el proyecto Zhiyi IME y resuelve un problema muy concreto: traducir candidatos de IME y frases completas mientras el usuario escribe, entre nueve idiomas (chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita), con una cabeza auxiliar de etiquetado morfologico (part-of-speech) para el candidato. Esta pensado para ejecutarse de forma totalmente offline dentro del propio IME.

Tecnicamente es un transformer decoder-only de la familia Qwen3 (`Qwen3ForCausalLM`) de 20 capas, tamano oculto 1024 y embeddings de entrada atados a la capa de salida, con 470.202.368 parametros (0,5B). Deriva del modelo base NiuTrans/LMT-60-0.6B al que se le han eliminado 8 de sus 28 capas (se conservan las capas 0-6, 10, 11, 16-23 y 25-27), manteniendo la misma estructura, tamano y velocidad que las versiones v3 y v4 del mismo autor.

Su relevancia actual esta en la innovacion de "continuacion contextual": el modelo traduce un candidato como continuacion del texto que lo precede, de modo que respeta sujeto, persona, numero y tiempo verbal sin retraducir el contexto. La version V5-1209 anade una pasada adicional de entrenamiento con traducciones generadas por Hy-MT3-7B para mejorar la calidad de frases completas, y se distribuye tanto en safetensors (float32) como en GGUF Q4_K_M para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), decoder-only, 20 capas, hidden size 1024, embeddings atados |
| Parametros totales | 470.202.368 (0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 (safetensors) y Q4_K_M (GGUF); el repo incluye Q4_K_M sin cabeza POS (322 MB) y Q4_K_M con cabeza POS (332 MB) |
| Idiomas soportados | zh, en, ja, ko, fr, de, es, ru, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de Qwen3 con 20 capas, hidden size 1024 y embeddings de entrada atados a la capa de salida. Parte de NiuTrans/LMT-60-0.6B, un modelo de traduccion, al que se le han eliminado 8 de sus 28 capas (se conservan 0-6, 10, 11, 16-23 y 25-27), resultando en 470M parametros. Incluye una cabeza auxiliar de part-of-speech (10 MB) que se distribuye por separado para transformers (`pos_head/`) y embebida como metadatos GGUF (`zhiyi.pos_head.*`) para el llama-server parcheado de Zhiyi IME.

El entrenamiento de V5-Preview consta de dos pasos. Primero, una pasada sobre 363.859 pares: 203.859 candidatos con su texto precedente real (candidatos de IME chinos, palabras de los otros ocho idiomas, texto chino, japones y coreano mezclado con otros idiomas) traducidos a todos los demas idiomas como continuacion del contexto por Qwen3.8-27B, de los cuales 42.651 son conversiones erroneas traducidas caracter a caracter; mas 160.000 pares de los datos de v4-1113-RL (frases, candidatos sin contexto, palabras ambiguas). Segundo, aprendizaje por refuerzo con GRPO (una pasada sobre 16.800 elementos) usando la recompensa basada en reglas de v4-1113-RL (idioma destino verificado con GlotLID, conservacion de numeros y nombres en alfabeto latino, significado anotado de palabras ambiguas, sin copia, repeticion ni respuestas excesivamente largas) y dos comprobaciones nuevas para candidatos en contexto: mayuscula inicial y puntuacion final de la continuacion del profesor, y ausencia de nombres copiados del contexto que no aparezcan ni en el candidato ni en la traduccion del profesor. No se emplea ninguna metrica de calidad aprendida en la recompensa.

La novedad de V5-1209 es una pasada adicional (learning rate 5e-6) sobre 200.000 pares: 80.000 frases, lineas de chat, clausulas y pasajes cortos de los datos de v4-1113-RL, de los cuales 79.368 llevan una traduccion nueva de Hy-MT3-7B (los otros 632 conservan la antigua por ser vacia, en idioma incorrecto, repetitiva o demasiado larga o corta); 80.000 pares mas sin cambios (candidatos sin contexto, palabras ambiguas); y 40.000 candidatos en contexto del paso 1 para preservar el comportamiento de continuacion. No hay RL posterior. Las fuentes de texto son SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba.

## Capacidades

- Traduccion de candidatos de IME como continuacion del texto precedente: tras "我今天很" el candidato "想你" se traduce como "miss you" y no como "I miss you.", respetando sujeto, persona, numero y tiempo.
- Traduccion de frases completas, lineas de chat, clausulas y pasajes cortos entre los nueve idiomas soportados.
- Traduccion entre todos los pares de los nueve idiomas, incluido el caso en que el contexto este en un idioma distinto al del candidato.
- Etiquetado morfologico (part-of-speech) del candidato mediante cabeza auxiliar dedicada.
- Traduccion literal de conversiones erroneas (caracteres equivocados que suenan igual): se traducen tal como se escribieron, sin sustituirlas por una conjetura del contexto.
- Traduccion sin contexto: cuando no hay texto precedente, el modelo traduce de forma autonoma (por ejemplo, "想你" pasa a "I miss you.").
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo conversacional ni agentico.

## Casos de uso

- Metodo de entrada (IME) con traduccion en tiempo real: el modelo se invoca mientras el usuario escribe para ofrecer la traduccion del candidato seleccionado como continuacion de la frase, con latencia propia de un modelo de 0,5B y ejecucion offline.
- Traduccion asistida en edicion bilingue: al escribir en chino, japones o coreano y necesitar la version en ingles, frances o aleman, el modelo mantiene la coherencia gramatical con el texto ya escrito sin retraducirlo.
- Correccion de conversiones erroneas: cuando el IME produce caracteres equivocados que suenan igual, el modelo los traduce literalmente, de modo que el usuario detecta visualmente el error en lugar de recibir una traduccion plausible pero infiel.
- Etiquetado morfologico para desambiguacion: la cabeza POS permite al IME conocer la categoria gramatical del candidato y ordenar o filtrar sugerencias en funcion del contexto sintactico.
- Traduccion de lineas de chat y mensajes cortos: el modelo esta entrenado especificamente con lineas de chat y clausulas, lo que lo hace adecuado para mensajeria multilingue entre los nueve idiomas soportados.
- Despliegue en dispositivos con recursos limitados: la version GGUF Q4_K_M (322-332 MB) permite ejecutar el modelo en llama.cpp sobre hardware modesto, sin conexion y con requisitos de memoria reducidos, integrado en el propio IME.
- Traduccion de palabras ambiguas sin contexto: para terminos polisemicos, el modelo usa el significado anotado y evita copiar el contexto, util en glosarios y diccionarios de traduccion.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Preferencia en comparacion ciega por pares (jueces LLM), frases | ~59% de los pares con decision a favor de V5-1209 frente a V5-Preview | V5-Preview |
| Preferencia en comparacion ciega por pares, frases | 46-49% frente a v4-1113-RL | v4-1113-RL |
| Candidatos en contexto, 100 casos escritos a mano | 72 exactos | v4-1113-RL: 32 |
| COMET-22 en FLORES-200 | 0,3 puntos inferior a V5-Preview | V5-Preview |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar; el modelo es de traduccion y no de razonamiento general.

## Requisitos de hardware

- VRAM estimada: el checkpoint float32 ocupa aproximadamente 1,9 GB (470M parametros x 4 bytes); la version GGUF Q4_K_M ocupa 322 MB sin cabeza POS y 332 MB con ella.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM para la version GGUF; para float32 en transformers, una GPU de 4-6 GB es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (safetensors float32), llama.cpp (GGUF Q4_K_M), llama-server parcheado de Zhiyi IME para la cabeza POS, y text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que mantiene la misma velocidad que las versiones v3 y v4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zhiyi-ime-translator-v5-0.5B | 470M | no disponible | 9 | Apache 2.0 | Especializado en IME, continuacion contextual y POS |
| NiuTrans/LMT-60-0.6B (base) | 0,6B (28 capas) | no disponible | no disponible | no disponible | Modelo base; el V5 elimina 8 capas |
| v4-1113-RL (misma familia) | 470M | no disponible | 9 | Apache 2.0 | Version anterior; mejor COMET-22, peor en candidatos en contexto (32/100 exactos) |
| Hy-MT3-7B (profesor) | 7B | no disponible | no disponible | no disponible | Usado como profesor para generar traducciones de frases; mucho mayor |

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el prompt exacto de entrenamiento (formato `im_start`/`im_end` con instruccion de sistema y contexto); otros prompts funcionan mucho peor.
- No es un modelo conversacional ni agentico: no soporta tool calling, function calling ni razonamiento multi-paso.
- La traduccion de conversiones erroneas es literal por diseno, de modo que el resultado puede parecer incorrecto; es una decision deliberada para que el usuario detecte el error.
- COMET-22 en FLORES-200 es 0,3 puntos inferior a V5-Preview, por lo que la mejora en frases no se refleja en esa metrica automatica.
- La cabeza de part-of-speech no esta incluida en el GGUF Q4_K_M estandar; solo en la variante `-pos.gguf` y con el llama-server parcheado de Zhiyi IME.
- Zhiyi IME sigue descargando V5-Preview (manifest 8) en lugar de V5-1209, por lo que la integracion en el producto puede no reflejar aun esta version.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo pequeno entrenado con datos mayoritariamente de web y Wikipedia, puede heredar sesgos de esas fuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base NiuTrans/LMT-60-0.6B debe verificarse de forma independiente por si impone condiciones adicionales.
- Longitud de contexto no documentada: el uso esta pensado para contextos cortos (texto inmediatamente anterior al cursor), no para documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-v5-0.5B
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Repositorio de Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Release del modelo de traduccion: https://github.com/dd1000001000/zhiyi_models/releases/tag/translator-v5-preview
- Profesor Hy-MT3-7B: https://huggingface.co/tencent/Hy-MT3-7B
- Qwen3.8-27B (profesor de candidatos): https://huggingface.co/Qwen
- GlotLID (verificacion de idioma): https://huggingface.co/cis-lmu/glotlid
