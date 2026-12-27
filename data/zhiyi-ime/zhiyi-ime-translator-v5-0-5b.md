# zhiyi-ime/zhiyi-ime-translator-v5-0.5B

## Resumen
Zhiyi translation model V5-1226-0.5B (zhiyi-mt-v5-1226) es un modelo de traduccion automatica neuronal de 470 millones de parametros desarrollado por zhiyi-ime, orientado a funcionar de forma offline dentro del input method editor (IME) Zhiyi. Traduce candidatos de entrada y frases completas entre chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita, e incorpora una cabeza de etiquetado morfologico (part-of-speech) para el candidato mostrado.

El modelo parte de la base NiuTrans/LMT-60-0.6B, a la que se han eliminado 8 de sus 28 capas, y emplea la arquitectura de Qwen3 (`Qwen3ForCausalLM`) con 20 capas, tamaño oculto de 1024 y embeddings de entrada ligados a la capa de salida. La relevancia principal radica en el uso de contexto inmediato en la traduccion de candidatos: la traduccion de un candidato continua el texto previo al cursor (por ejemplo, "想你" tras "我今天很" se traduce como "miss you", no como "I miss you."), lo que permite coherencia de sujeto, persona, numero y tiempo verbal sin traducir de nuevo el contexto.

La version 2026-12-26 sustituye a V5-1209-0.5B y se distribuye en safetensors (float32) para transformers y en GGUF Q4_K_M para llama.cpp, con variantes que incuyen o no la cabeza POS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), 20 capas, hidden size 1024, embeddings ligados |
| Parametros totales | 470.202.368 (470M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la ventana de contexto usada en entrenamiento es de 80 caracteres previos al cursor |
| Tipos de cuantizacion | float32 (checkpoint original); Q4_K_M en GGUF |
| Idiomas soportados | chino, ingles, japones, coreano, frances, aleman, espanol, ruso, vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
El modelo es un transformer causal de tipo Qwen3 con 20 capas, 1024 de dimension oculta y 470M de parametros, derivado de NiuTrans/LMT-60-0.6B tras recortar 8 de sus 28 capas. Los embeddings de entrada estan ligados a la capa de salida, lo que reduce el numero de parametros y mantiene la estructura, tamaño y velocidad de las versiones v3, v4, v4-1026, v4-1113-RL y V5-1209.

El entrenamiento parte de la base preentrenada y se realiza de forma conjunta sobre varias tareas: traduccion de frases completas, traduccion de candidatos con y sin texto previo, y desambiguacion de palabras ambiguas. Se emplearon modelos maestros (Hy-MT2-7B, Hy-MT2-30B-A3B, Hy-MT3-7B y Qwen3.8-27B) como profesores. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba. La model card no especifica datos sobre RLHF o DPO ni el numero exacto de tokens de entrenamiento.

Un rasgo tecnico destacable es el comportamiento de continuacion en candidatos: el modelo utiliza hasta los 80 caracteres previos al cursor como contexto para decidir tiempo, persona, numero y forma, pero no re-traduce el contexto ni anade mayusculas o puntuacion que no correspondan a una continuacion. Una conversion erronea (caracteres homofonos mal transcritos) se traduce tal cual, sin corregirlo por inferencia del contexto.

## Capacidades
- Traduccion entre nueve idiomas (zh, en, ja, ko, fr, de, es, ru, vi) en ambos sentidos y entre pares no chinos.
- Traduccion de candidatos de IME continuando el texto previo al cursor, con coherencia de sujeto, persona, numero y tiempo verbal.
- Traduccion de frases completas sin contexto, comportamiento por defecto cuando se omite la linea `Context:`.
- Desambiguacion de palabras ambiguas usando el contexto (por ejemplo, "bank" con contexto "We sat on the grass by the river").
- Etiquetado morfologico (part-of-speech) del candidato mediante una cabeza dedicada de 10 MB (`pos_head/`), disponible en transformers y en el GGUF `-pos` para el llama-server parcheado.
- Capacidad de generacion de texto generica ligada al prompt especifico de traduccion; no se han documentado capacidades de razonamiento general, codigo, matematicas, vision, audio ni tool calling.
- Soporte multilingue amplio, incluido el cruce de contexto en un idioma distinto al del candidato.

## Casos de uso
- Correctores y teclados predictivos en sistemas IME: el modelo traduce el candidato actual al idioma destino mientras el usuario escribe, manteniendo concordancia con los ultimos 80 caracteres previos al cursor.
- Traduccion en linea en el propio dispositivo: al ser un modelo de 470M y 322 MB en Q4_K_M, puede ejecutarse offline dentro de aplicaciones de escritorio o moviles sin depender de API externas.
- Asistencia a la composicion en chino para hablantes de otras lenguas: al traducir tanto el texto escrito como el candidato, el usuario sin fluencia en chino puede confirmar o descartar la traduccion antes de aceptarla.
- Soporte de escritura multilingue en el IME: traduccion de un fragmento en japones, coreano o frances a espanol o ingles dentro de la misma interfaz de entrada, con contexto que determina la forma verbal.
- Etiquetado morfologico integrado: el llama-server parcheado (GGUF `-pos`) puede devolver etiquetas POS del candidato para resaltados gramaticales o resenas de escritura.
- Evaluacion de calidad de traduccion automatica en entornos con recursos limitados: comparar versiones (V5-1209 vs V5-1226) en FLORES-200 y WMT24++ con un modelo de 470M util como linea base rapida.
- Traduccion de microtexto en formularios o barras de busqueda: el prompt permite pasar solo el texto sin contexto para traducir de forma aislada (por ejemplo, "今天天气不错" a "The weather is nice today").

## Benchmarks y rendimiento

La informacion disponible incluye datos comparativos parciales de la version V5-1226 frente a V5-1209; no se proporcionan resultados absolutos en MMLU, HumanEval ni GSM8K.

| Metrica | V5-1226 | V5-1209 | Notas |
|---|---|---|---|
| COMET-22 en FLORES-200 | +0.3 sobre V5-1209 | linea base | ganancia reportada en la model card |
| COMET-22 en WMT24++ | +0.2 sobre V5-1209 | linea base | ganancia reportada en la model card |
| Comparacion ciega por juez (frases completas) | preferido en 60% de los pares con lado elegido | referencia | empate en candidatos con contexto |
| 100 casos escritos a mano (coincidencia exacta) | 67 | 72 | un poco inferior |

## Requisitos de hardware
- VRAM estimada para inferencia en Q4_K_M: aproximadamente 0,4-0,6 GB (archivo de 322 MB) mas overhead de llama.cpp; en float32 en torno a 1,9 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna; cabe con holgura en RTX 3060 12GB, RTX 4060, RTX 4090, y tambien en iGPU y CPU.
- Cabe en GPU consumer: si, de forma amplia; tambien es viable en CPU y en dispositivos de gama media.
- Opciones de despliegue: transformers 4.56 o superior (por `dtype=`, anteriores usan `torch_dtype=`), llama.cpp (`llama-server`), GGUF con llama.cpp b11480 o posterior. La model card no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la model card; la version anterior comparte "structure, size and speed" con v3/v4, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| zhiyi-ime-translator-v5-0.5B | 470M | no disponible (contexto de entrenamiento 80 caracteres) | 9 (zh, en, ja, ko, fr, de, es, ru, vi) | Apache 2.0 | especializado en IME, cabeza POS, GGUF Q4_K_M |
| NiuTrans/LMT-60-0.6B | 0.6B | no disponible | no disponible | no disponible en la informacion | modelo base del que se eliminan 8 de 28 capas |
| Hy-MT2-7B | 7B | no disponible | no disponible | no disponible en la informacion | usado como profesor en el entrenamiento; mucho mayor |
| Hy-MT2-30B-A3B | 30B (MoE, 3B activos) | no disponible | no disponible | no disponible en la informacion | usado como profesor; mayor capacidad pero mayor coste |

No se dispone de comparativas publicadas con otros modelos de traduccion de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al ser un modelo pequeno entrenado con fuentes web (C4, mC4, FineWeb-2) puede reflejar sesgos de dominio y de frecuencia de idioma.
- Riesgo de alucinacion: en candidatos con conversion erronea (caracteres homofonos), el modelo traduce literalmente, lo que produce resultados incorrectos visibles; no corrige por contexto.
- Limitaciones de contexto o idioma: la ventana practica de contexto es de 80 caracteres; el prompt es especifico y otros prompts funcionan mucho peor.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias; el modelo base tiene su propia licencia no verificada en la informacion.
- Caveats para produccion: decodificacion greedy y parada en `<|im_end|>`; el template de chat debe coincidir con el prompt de entrenamiento; el GGUF `-pos` requiere el llama-server parcheado de Zhiyi IME para devolver etiquetas POS; la evaluation por juez muestra igualdad en candidatos con contexto y retroceso en 100 casos manuales (67 frente a 72).
- La traduccion de un candidato sin contexto equivale al comportamiento previo (por ejemplo, "想你" -> "I miss you."), sin adaptacion a texto circundante.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-v5-0.5B
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Modelo base NiuTrans/LMT-60-0.6B: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Modelo profesor Hy-MT3-7B: https://huggingface.co/tencent/Hy-MT3-7B
- Revision historica V5-1209: revision `53ff773` del repositorio del modelo
- Repositorio Qwen: https://huggingface.co/Qwen
