# nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3e

## Resumen

Granite-4.2-3B-DoomQuant-MLX-oQ3e es una cuantizacion de 3 bits (3,50 bits por parametro de media) del modelo ibm-granite/granite-4.2-3b, publicada por el usuario nexus-syntegra mediante su metodo DoomQuant. El modelo original lo desarrolla IBM y esta orientado a generacion de texto y conversacion en 12 idiomas. Esta version concreta esta empaquetada en formato MLX, pensada para ejecutarse en Macs con chip de Apple (M1 o posterior) a traves de mlx-lm o LM Studio.

La relevancia de esta publicacion radica en la reduccion de tamano: el repositorio ocupa 1,60 GB frente a los 7,32 GB del modelo original (un 78% menos), manteniendo la misma eleccion de siguiente token en el 86,7% de los casos segun la medicion del autor sobre 274.050 tokens de texto no visto durante el proceso de cuantizacion. El autor propone la cuantizacion como una optimizacion guiada por calidad y no solo por tamano de archivo, y ofrece cinco variantes (oQ3e, oQ3.5e, oQ4e, oQ5e, oQ6e) con distintos niveles de fidelidad.

El contexto declarado es de 131.072 tokens, identico al del modelo base, y la licencia es Apache 2.0, heredada del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-3b); no se detalla en la model card |
| Parametros totales | 3.659.737.600 (3,66 B), segun la model card del autor |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 3,50 bits por parametro de media (oQ3e, 3-bit); otras variantes del mismo metodo a 3,5, 4, 5 y 6 bits |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca mlx) |
| Tamano del repositorio | 1,60 GB |
| Biblioteca de inferencia | mlx-lm (probado con 0.32.3.dev0+bd0c171), LM Studio |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indica numero de capas, atencion, datos de entrenamiento, numero de tokens ni si hubo RLHF, DPO u otras tecnicas de alineacion. Lo unico disponible es el identificador del modelo base (ibm-granite/granite-4.2-3b), su numero de parametros (3.659.737.600) y la longitud de contexto (131.072 tokens). Toda la informacion arquitectonica y de entrenamiento relativa al modelo original debe consultarse en la model card de IBM, que no forma parte de los datos proporcionados.

En cuanto al proceso de cuantizacion, el autor describe DoomQuant como un metodo que prioriza la calidad sobre el tamano y la velocidad, con calculos especificos para cada modelo y para el programa que lo ejecuta. Los pesos se cuantizan a una media de 3,50 bits por parametro (etiqueta 3-bit), produciendo un archivo de 1,60 GB. La fidelidad reportada frente al original es del 86,7% de coincidencia en la eleccion del siguiente token, con una puntuacion de "drift" de 206,2 (0 = copia perfecta; cuanto menor, mejor). El autor afirma haber validado la cuantizacion sobre 274.050 tokens de texto no visto durante el proceso. No se detallan los algoritmos concretos de cuantizacion ni las tecnicas de calibracion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tags conversational).
- Soporte multilingue en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y dialogos extensos.
- Compatible con llama.cpp, Ollama y LM Studio en la variante GGUF del mismo autor; en esta version MLX, compatible con mlx-lm y LM Studio en Mac.
- No se documentan de forma explicita capacidades de vision, audio, tool calling, function calling ni agentes multi-paso. El autor no las menciona ni las descarta, por lo que deben considerarse no confirmadas en esta informacion.

## Casos de uso

- Asistencia conversacional local en Mac: mediante mlx-lm o `mlx_lm.server` se puede levantar una API compatible con OpenAI en localhost:8080 y atender un asistente de chat sobre documentos extendidos gracias a los 131.072 tokens de contexto.
- Prototipado rapido de aplicaciones de texto en local: el repositorio de 1,60 GB cabe en el almacenamiento de un portatil con Apple silicon, lo que permite validar prompts y flujos conversacionales sin depender de servicios en la nube.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o libros completos, siempre aceptando la perdida de fidelidad del 13,3% en la eleccion de palabras.
- Aplicaciones multilingues: al cubrir 12 idiomas, sirve para clasificacion, resumen o generacion en escenarios que mezclan idiomas, aunque la model card no reporta calidad por idioma.
- Despliegue en entornos con recursos limitados: con 3,50 bits por parametro es viable ejecutar el modelo en equipos Apple silicon con poca memoria unificada, reservando espacio para el KV cache.
- Pruebas de sustituibilidad de modelos: como cuantizacion validada contra el original con una metrica de drift, puede usarse en pruebas A/B para comparar la calidad percibida de la version reducida frente a la completa.
- Experimentacion academica: util para reproducir comparativas de cuantizaciones MLX de 3 bits publicadas en el ecosistema, dado que el autor documenta comparacion con 14 archivos MLX publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la del autor:

| Metrica | oQ3e | Original |
|---|---:|---:|
| Tamano de descarga | 1,60 GB | 7,32 GB |
| Mismo siguiente token (de 100) | 86,7 | 100 |
| Drift | 206,2 | 0 |
| Bits por parametro (media) | 3,50 | 16 |
| Parametros | iguales | 3.659.737.600 |
| Contexto (tokens) | 131.072 | 131.072 |

El autor indica que su version cuantizada queda mas cerca del original que 11 de los 14 archivos MLX publicados que probo, y por detras de 3. No se documentan latencia ni throughput.

## Requisitos de hardware

- Inferencia: el repositorio ocupa 1,60 GB en disco; la memoria unificada necesaria en Apple silicon debe cubrir los pesos mas el KV cache para el contexto elegido (hasta 131.072 tokens), cuyo consumo no se detalla.
- GPU recomendadas: Apple silicon M1 o posterior (requisito del formato MLX). En esta variante concreta no se soporta GPU NVIDIA, AMD ni Intel, ni ejecucion sin aceleracion por el empleo de MLX.
- Cabe en consumer: si, en Macs con chip M1 o posterior. Para RTX 30/40/50 o sistemas sin grafica, el autor ofrece variantes GGUF (llama.cpp, Ollama, LM Studio), vLLM INT4 (W4A16 y W4A16-L) y vLLM NVFP4 (RTX 50 y B200) en repositorios separados.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat`, `mlx_lm.server`), LM Studio, descarga via `hf download`.
- Latencia y throughput: no disponibles.
- La model card advierte de que la cuantizacion fue probada con mlx-lm 0.32.3.dev0+bd0c171 y que una version anterior podria no reconocer el modelo.

## Comparativa con modelos similares

No hay datos externos proporcionados para comparar frente a modelos comparables. La comparativa interna del propio autor es:

| Version | Descarga | Palabras cambiadas (de 100) | Drift |
|---|---:|---:|---:|
| oQ3e (este repo) | 1,60 GB | 13,3 | 206,2 |
| oQ3.5e | 1,94 GB | 7,9 | 90,3 |
| oQ4e | 2,29 GB | 5,0 | 44,7 |
| oQ5e | 2,63 GB | 3,4 | 25,5 |
| oQ6e | 2,97 GB | 2,3 | 15,4 |
| Original | 7,32 GB | 0 | 0 |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia de aproximadamente el 13,3% en la eleccion de siguiente token respecto al original; el autor recomienda subir de nivel (oQ3.5e u oQ4e) si hay margen de memoria o almacenamiento.
- Al ser una cuantizacion de 3 bits, se esperan perdidas de calidad en tareas sensibles a la precision (razonamiento matemático, codigo, instrucciones largas), aunque no se cuantifican en la model card.
- Alucinaciones: no se reportan tasas ni evaluaciones de factualidad; al tratarse de una version comprimida, el riesgo de alucinacion no puede asumirse menor que el del original.
- Idiomas: se listan 12, pero no se documenta el rendimiento por idioma ni el equilibro de datos del entrenamiento original.
- Licencia: apache-2.0, permisiva para uso comercial, siempre que se cumplan las condiciones de la licencia del modelo base; el autor indica que la licencia es "la misma" que la del original.
- Compatibilidad: solo Apple silicon (M1 o posterior) con MLX; la version de mlx-lm debe ser 0.32.3.dev0+bd0c171 o compatible.
- El conteo de parametros que ofrece el repositorio esta sin verificar; no deben inferirse consumos de memoria ni tamano de pesos a partir de el.
- El modelo se publico el 30 de diciembre de 2026 con 0 descargas y 1 like en el momento de la consulta: no existe evidencia comunitaria amplia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3e
- Modelo base: ibm-granite/granite-4.2-3b
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3.5e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ5e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ6e
- Variante GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Variante vLLM INT4: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16
- Variante vLLM INT4 grande: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L
- Variante vLLM NVFP4: enlace truncado en la model card original
