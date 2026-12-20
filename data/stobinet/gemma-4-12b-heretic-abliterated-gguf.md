# stobinet/gemma-4-12b-heretic-abliterated-GGUF

## Resumen

Este repositorio distribuye una suite completa de cuantizaciones GGUF del modelo `culturerevolt/gemma-4-12b-heretic-abliterated`, una variante "abliterated" (sin rechazos categóricos) de la arquitectura Gemma-4 de Google DeepMind en su version de 12B. La ablacion se realizo mediante la tecnica Heretic de Philipp Emanuel Weidmann, que elimina las cadenas de rechazo categórico preservando la norma de los pesos. El autor, `stobinet`, publica las cuantizaciones con una matriz de importancia (iMatrix) personalizada para mitigar la perdida de calidad en niveles bajos de bits.

El modelo tiene 11.907.350.576 parametros y se distribuye exclusivamente en formato GGUF, con seis variantes que cubren desde Q8_0 (referencia casi sin perdida) hasta IQ3_XS (para hardware de 8-12 GB de VRAM). La model card menciona soporte multimodal de vision mediante un proyector `mmproj` separado y una arquitectura unificada sin encoder que proyecta parches de imagen directamente en las capas de embedding.

Su relevancia radica en ofrecer una alternativa local, sin censura categorica y con cuantizacion calibrada, orientada a generacion creativa, pipelines agenticos con tool calling y despliegue en hardware de consumo. El repositorio ocupa 50,5 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma-4, arquitectura unificada con proyeccion de parches de imagen sin encoder) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131k tokens segun la model card (mencionado en la tabla de cuantizaciones) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_XS (todas con iMatrix excepto Q8_0) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el calibrado usa corpus en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector multimodal `gemma-4-12b-it-mmproj-f16.gguf` en F16) |

## Arquitectura y entrenamiento

El modelo base es una variante abliterated de `gemma-4-12b-it`. La ablacion se aplica mediante "norm-preserving directional ablation" (framework Heretic), que identifica y suprime las direcciones de activacion responsables de los rechazos categoricos sin destruir la norma de los pesos. La arquitectura subyacente es un transformer denso de ~12B parametros con soporte multimodal de vision mediante proyeccion directa de parches de imagen a las capas de embedding, sin encoder visual separado.

Las cuantizaciones se generaron con una matriz de importancia hibrida (`imatrix.dat`) calibrada sobre 200 fragmentos de alta entropia (~100.000 tokens) con tamano de bloque de 512 tokens y sincronizacion `-b 512 -ub 512`. El dataset de calibracion combina corpus linguisticos en ingles (`text_en_large`) para logica y razonamiento, cadenas estructuradas de tool calling (`tools_large`) para preservar JSON y puntuacion agentica, y prosa creativa para fidelidad narrativa. No se dispone de datos sobre el numero total de tokens de preentrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de ficcion creativa con profundidad narrativa.
- Razonamiento y consistencia deductiva (segun la calibracion declarada).
- Tool calling y function calling con preservacion de sintaxis JSON y estructuras anidadas.
- Capacidades agenticas y de razonamiento multi-paso (mencionadas en la model card).
- Vision multimodal mediante el proyector `mmproj` (ingesta de imagenes en backends llama.cpp).
- Contexto largo de hasta 131k tokens segun la model card.
- Ausencia de rechazos categoricos por abliteracion (comportamiento "uncensored").
- Multilingue: no disponible (no se declara lista de idiomas).
- Modo thinking: no disponible.

## Casos de uso

- Generacion de ficcion y narrativa creativa: el calibrado iMatrix prioriza "character interiority" y "world-building pacing", y la abliteracion elimina rechazos que interrumpen tramas adultas o controvertidas. Adecuado para escritura asistida de novelas y guiones.
- Pipelines agenticos con tool calling: la calibracion con `tools_large` protege brackets, colons y JSON anidado, lo que permite integrar el modelo en flujos de parseo automatizado de archivos (la model card menciona el pipeline VaultForge).
- Despliegue local en hardware de consumo: las variantes IQ3_XS e IQ4_XS caben en 8-16 GB de VRAM, permitiendo inferencia en RTX 4070/4080 o laptops sin volcar a RAM del sistema.
- Atencion al cliente sin filtros categoricos: para dominios donde los rechazos por defecto degradan la utilidad (soporte tecnico especializado, analisis de contenido sensible), la variante abliterated evita respuestas evasivas.
- Analisis de imagenes en local: con el proyector `mmproj` cargado en llama.cpp, el modelo puede procesar imagenes junto a texto para tareas de descripcion o extraccion de informacion.
- Prototipado de agentes con contexto largo: la ventana de hasta 131k tokens permite mantener historiales extensos de conversacion o documentos largos en memoria sin truncar.
- Evaluacion comparativa de tecnicas de cuantizacion: la suite de seis niveles permite a investigadores medir el impacto de la iMatrix frente a cuantizacion estatica en tareas de razonamiento y formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun la tabla del autor:
  - Q8_0: ~24 GB VRAM (RTX 3090, RTX 4090, Mac Studio).
  - Q6_K: 20-24 GB VRAM (RTX 3090, doble GPU).
  - Q5_K_M: 16 GB+ VRAM (RTX 4080, 3090, 4090).
  - Q4_K_M: ~16 GB VRAM (RTX 4080, 4070 Ti Super).
  - IQ4_XS: 12-16 GB VRAM (RTX 4070, 4080).
  - IQ3_XS: 8-12 GB VRAM (graficas integradas, movil, laptops).
- GPU recomendadas: RTX 4090/3090 para Q8_0 y Q6_K; RTX 4080/4070 Ti Super para Q4_K_M y Q5_K_M; RTX 4070/4080 para IQ4_XS.
- Cabe en GPU de consumo: si, desde IQ3_XS (8-12 GB) hasta Q4_K_M (16 GB). Q8_0 requiere 24 GB.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio, AnythingLLM, Ollama (formato GGUF compatible). El proyector multimodal se carga como Vision Adapter en backends llama.cpp.
- Latencia y throughput: no disponible. La model card menciona que IQ4_XS maximiza el throughput de tokens y permite contexto de 131k+ sin volcar a RAM del sistema, pero no aporta cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| stobinet/gemma-4-12b-heretic-abliterated-GGUF | ~12B | Hasta 131k | Apache 2.0 | GGUF (6 cuants) | Variante abliterated con iMatrix y proyector vision |
| culturerevolt/gemma-4-12b-heretic-abliterated | ~12B | No disponible | No disponible | Pesos base | Modelo base del que derivan estas cuantizaciones |
| Gemma-4-12B-it (Google) | ~12B | No disponible | Gemma Terms | Safetensors, GGUF | Version oficial con filtros de seguridad, sin abliteracion |
| Gemma-3-12B-it | ~12B | 128k | Gemma Terms | Safetensors, GGUF | Generacion anterior de la familia Gemma |

La comparativa se limita a modelos de la misma familia porque no se dispone de datos de rendimiento medido para contrastar con alternativas de otros fabricantes. La diferencia clave frente a la version oficial es la abliteracion (sin rechazos categoricos) y la cuantizacion con iMatrix calibrada; frente a Gemma-3-12B-it, la arquitectura Gemma-4 introduce la proyeccion de imagen sin encoder.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos categoricos, lo que implica que el modelo puede generar contenido sensible, ofensivo o inseguro sin filtros; no es apto para despliegues orientados al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; las cuantizaciones de 3-4 bits, aunque protegidas por iMatrix, degradan la precision frente a Q8_0.
- La model card solo documenta calibracion en ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- La licencia Apache 2.0 declarada en el repositorio puede entrar en conflicto con los terminos del modelo base Gemma de Google; el autor no aclara la cadena de licencias. Verificar antes de uso comercial.
- El contexto de 131k tokens se menciona en la tabla de cuantizaciones, pero no se documenta si el modelo base fue entrenado para esa longitud o si requiere ajustes de RoPE.
- La model card advierte de que Gemma-4 es una arquitectura "precisa" que puede sufrir "text stuttering, formatting drops, or interface crashes" en LM Studio, AnythingLLM o llama-server si no se aplican los ajustes recomendados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del rendimiento real.
- El soporte de vision requiere cargar el proyector `mmproj` en el slot de Vision Adapter; sin el, las capacidades de imagen no funcionan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stobinet/gemma-4-12b-heretic-abliterated-GGUF
- Modelo base: https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated
- Framework Heretic (Philipp Emanuel Weidmann): no disponible en la informacion proporcionada
- Documentacion de Gemma-4 (Google DeepMind): no disponible en la informacion proporcionada
