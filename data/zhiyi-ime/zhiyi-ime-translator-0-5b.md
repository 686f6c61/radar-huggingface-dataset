# zhiyi-ime/zhiyi-ime-translator-0.5B

## Resumen

Zhiyi translation model V5-1226-0.5B (zhiyi-mt-v5-1226) es un modelo de traduccion neuronal de aproximadamente 470 millones de parametros desarrollado por el proyecto Zhiyi IME (autor del Hub: zhiyi-ime). Su proposito es la traduccion offline integrada en un metodo de entrada: traduce candidatos de IME y frases completas mientras el usuario escribe, entre chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita (nueve idiomas), e incorpora una cabeza de etiquetado gramatical (part-of-speech) para el candidato seleccionado.

El modelo esta construido sobre la arquitectura Qwen3 (Qwen3ForCausalLM) con 20 capas, tamano oculto de 1024 y embeddings de entrada atados a la capa de salida. Deriva de NiuTrans/LMT-60-0.6B, al que se le han eliminado 8 de sus 28 capas, y se distribuye con licencia Apache 2.0 en formato safetensors (float32) y GGUF (Q4_K_M). La version V5-1226, publicada en diciembre de 2026, reemplaza a V5-1209 y mejora de forma medible la traduccion de frases completas mediante un nuevo entrenamiento con datos regenerados por Hy-MT3-7B y una pasada adicional de aprendizaje por refuerzo.

Es relevante ahora porque demuestra un caso de uso muy especifico y util: la traduccion de continuacion contextual en un IME, donde la traduccion de un candidato debe encajar gramaticalmente con el texto ya escrito y no re-traducir el contexto previo. Ademas, su tamano (~0,47B) permite ejecucion local en CPU o GPU de consumo mediante llama.cpp, lo que encaja con la filosofia de herramientas offline y respetuosas con la privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (Qwen3ForCausalLM), 20 capas, hidden size 1024, embeddings de entrada atados a la capa de salida |
| Parametros totales | 470.202.368 (aprox. 470M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (disponible en el repo); checkpoint float32 en safetensors |
| Idiomas soportados | zh, en, ja, ko, fr, de, es, ru, vi (nueve idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M, con y sin cabeza POS) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura Qwen3 (Qwen3ForCausalLM) con 20 capas, tamano oculto 1024 y pesos de embeddings atados a la capa de salida, totalizando 470M parametros. Parte de NiuTrans/LMT-60-0.6B, del que se han eliminado 8 de las 28 capas originales (se conservan las capas 0-6, 10, 11, 16-23 y 25-27), manteniendo la misma estructura, tamano y velocidad que las versiones v3, v4, v4-1026, v4-1113-RL y V5-1209. Ademas, incorpora una cabeza de etiquetado gramatical (part-of-speech) para clasificar los candidatos de IME.

El entrenamiento de la version V5-1226 consta de varias fases: una primera pasada sobre 363.859 pares (candidatos con texto previo real, traduccion de continuacion por Qwen3.8-27B y 42.651 conversiones erroneas traducidas caracter a caracter), seguido de aprendizaje por refuerzo (GRPO, una pasada sobre 16.800 elementos) con recompensa basada en reglas (idioma destino detectado por GlotLID, preservacion de numeros y nombres en alfabeto latino, coherencia con el significado de palabras ambiguas, ausencia de copia, repeticion o respuestas excesivamente largas). La fase V5-1209 anadio una pasada sobre 200.000 pares, de los cuales 79.368 con traduccion nueva de Hy-MT3-7B. Finalmente, V5-1226 realizo dos pasadas sobre 1,79 millones de pares (cerca de un millon de pares de datos previos en las direcciones menos fuertes y 200.000 frases completas sin contexto traducidas de nuevo por Hy-MT3-7B) y una segunda ronda de RL sobre 16.800 candidatos en contexto. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba. No hay metrica de calidad aprendida en la recompensa de RL.

## Capacidades

- Traduccion entre nueve idiomas (zh, en, ja, ko, fr, de, es, ru, vi) en todas las direcciones.
- Traduccion de candidatos de IME como continuacion del contexto previo: tras "我今天很" el candidato "想你" pasa a "miss you" en lugar de "I miss you.", ajustando sujeto, persona, numero y tiempo verbal.
- Traduccion de frases completas sin contexto cuando no se proporciona texto previo.
- Etiquetado gramatical (part-of-speech) del candidato, mediante la cabeza POS incluida en el repo.
- Manejo de conversiones erroneas (caracteres homofonos incorrectos) traduciendolas tal cual se escribieron en lugar de adivinar por contexto.
- Traduccion de texto mixto en chino, japones y coreano con otros idiomas intercalados.
- Soporte de multiples idiomas incluso cuando el contexto esta en un idioma distinto al candidato.
- Capacidad de generacion de texto causal; entrenado con etiquetas think/prompt especifico (no disponible el detalle completo de la plantilla de chat).
- Compatible con text-generation-inference y con el patched llama-server de Zhiyi IME para obtener etiquetas POS.

## Casos de uso

- **Metodos de entrada (IME) offline**: integrar el modelo en Zhiyi IME o en un IME propio para traducir candidatos y frases mientras el usuario escribe, con continuacion contextual que respeta la gramatica del texto previo y sin conexion a la nube.
- **Traduccion de continuacion en editores y aplicaciones de escritura**: usar el modelo en un plugin de editor de texto que, al escribir una clausula en un idioma, ofrezca su traduccion continua al idioma destino sin traducir de nuevo el contexto ya vertido.
- **Procesamiento local multilingue de bajo coste**: desplegar en un dispositivo con CPU o GPU de consumo (el GGUF Q4_K_M ocupa 322 MB) para traducir pequenos fragmentos en entornos sin red o con requisitos de privacidad, aprovechando el formato GGUF con llama.cpp.
- **Preprocesamiento para pipelines de busqueda o clasificacion**: traducir consultas y documentos cortos entre los nueve idiomas antes de indexarlos, reduciendo el trabajo del downstream mediante un modelo compacto de 470M y ejecucion rapida.
- **Etiquetado gramatical en tiempo real**: usar la cabeza POS junto con la traduccion para anotar candidatos de IME con categoria gramatical, como parte de un teclado o corrector inteligente que filtra sugerencias.
- **Generacion de subtitulos o lineas cortas multilingues**: traducir frases cortas y dialogos (chat, lineas de subtitulos) entre los idiomas cubiertos, aprovechando el entrenamiento con lineas de chat del dataset de v4-1113-RL.
- **Investigacion en traduccion de continuacion contextual**: usar el modelo como referencia pequena de modelos de traduccion condicionada por prefijo, con datos y RL documentados y resultados publicados frente a V5-1209 (COMET-22 y comparaciones ciegas).

## Benchmarks y rendimiento

| Metrica | V5-1226 | V5-1209 | Diferencia |
|---|---|---|---|
| COMET-22 en FLORES-200 | No disponible (valor absoluto) | No disponible (valor absoluto) | +0,3 a favor de V5-1226 |
| COMET-22 en WMT24++ | No disponible (valor absoluto) | No disponible (valor absoluto) | +0,2 a favor de V5-1226 |
| Comparacion ciega de frases | Preferido en el 60% de los pares con veredicto | - | A favor de V5-1226 |
| Exactitud en 100 casos escritos a mano (candidatos) | 67 exactos | 72 exactos | -5 a favor de V5-1209 |

No se han publicado resultados absolutos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores corresponden a comparaciones internas proporcionadas por el autor.

## Requisitos de hardware

- **Inferencia en float32**: el checkpoint completo pesa aproximadamente 1,9 GB (0,47B × 4 bytes), por lo que caben en GPU de consumo con 4 GB o mas de VRAM, o en inferencia en CPU.
- **GGUF Q4_K_M**: 322 MB (sin cabeza POS) o 332 MB (con cabeza POS), apto para llama.cpp en CPU, GPU integrada y GPUs de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores, con amplio margen.
- **GPU recomendadas**: para uso en produccion de IME o servidor ligero, cualquier GPU consumer (RTX 3060/4060/4070/4090) es suficiente; tambien funciona en CPU. No se especifican recomendaciones de A100/H100 por ser un modelo pequeno, aunque puede ejecutarse en ellas.
- **Opciones de despliegue**: llama.cpp (build b11480 o posterior para cuantizacion; el patched llama-server de Zhiyi IME para POS), transformers, text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en el Hub) y cualquier runtime compatible con Qwen3.
- **Latencia y throughput**: no disponible en la informacion proporcionada. El autor indica la misma velocidad que las versiones v3, v4 y V5-1209, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Zhiyi-ime-translator-0.5B (V5-1226) | 470M | 9 (zh, en, ja, ko, fr, de, es, ru, vi) | Apache 2.0 | No disponible | HF (safetensors, GGUF) | COMET-22 +0,3 FLORES-200 y +0,2 WMT24++ frente a V5-1209; 60% preferido en comparacion ciega |
| NiuTrans/LMT-60-0.6B (modelo base) | ~0,6B | No disponible | No disponible | No disponible | HF | No disponible |
| Hy-MT3-7B (profesor usado para regenerar datos) | 7B | No disponible | No disponible | No disponible | HF (tencent/Hy-MT3-7B) | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de traduccion de tamano similar; solo se conocen las referencias del model card (modelo base NiuTrans/LMT-60-0.6B y profesor Hy-MT3-7B) y las comparaciones internas con V5-1209.

## Limitaciones y advertencias

- **Sesgos**: no se han documentado; al entrenarse con corpus web multilingues (SkyPile-150B, C4, mC4, FineWeb-2, Wikipedia, Tatoeba) es previsible cierta presencia de sesgos propios de esos datos, aunque no hay analisis publicado.
- **Alucinacion y conversion erronea**: el modelo traduce las conversiones erroneas de caracteres tal cual se escribieron (no las corrige por contexto), por lo que esos casos se mostraran incorrectos de forma deliberada. La recompensa de RL penaliza copiar, repetir u obtener respuestas excesivamente largas, pero no hay metrica de calidad aprendida.
- **Regresion documentada**: en 100 casos escritos a mano la exactitud baja a 67 frente a 72 de V5-1209; la mejora de COMET-22 y comparaciones ciegas es a nivel de conjunto, no en todos los casos.
- **Idiomas**: cobertura limitada a nueve idiomas; el rendimiento en direcciones "mas debiles" se mejoro con 1,79 millones de pares, pero no hay evaluacion por direccion publicada.
- **Contexto**: la longitud maxima de contexto no esta indicada en la informacion disponible, por lo que no se pueden estimar limites de prefijo.
- **Licencia**: Apache 2.0, sin restricciones conocidas para uso comercial; el modelo base NiuTrans/LMT-60-0.6B y las fuentes de datos pueden tener condiciones propias que conviene verificar antes de uso industrial.
- **Produccion**: la cabeza POS solo funciona con transformers o con el patched llama-server de Zhiyi IME; el GGUF `-pos` no es necesario para traduccion y los builds estandar de llama.cpp ignoran las claves `zhiyi.pos_head.*`. Verificar la revision usada, ya que V5-1209 permanece en el historial (revision `53ff773`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-0.5B
- Proyecto Zhiyi IME (repositorio): https://github.com/dd1000001000/zhiyi_ime
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Profesor usado en regeneracion de datos: https://huggingface.co/tencent/Hy-MT3-7B
- Qwen3 (organizacion): https://huggingface.co/Qwen
- GlotLID (detector de idioma usado en la recompensa): https://huggingface.co/cis-lmu/glotlid
