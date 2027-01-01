# rezuca/arc-triangulum

## Resumen

Arc Triangulum (identificador `rezuca/arc-triangulum`) es un modelo de lenguaje de tipo decoder-only Transformer, desarrollado desde cero en PyTorch y Python por el autor rezuca. Cuenta con 99,50 millones de parámetros únicos (99.502.848), una ventana de contexto de 16.384 tokens con RoPE y un vocabulario byte-level BPE de 8.192 tokens. Su rasgo distintivo no es el tamano, sino el enfoque: es un agente conversacional compacto con invocacion nativa de herramientas —ejecucion de codigo Python restringida, busqueda web, recuperacion de memoria, hora y meteorologia— integrada dentro del propio modelo y no en una capa de orquestacion externa.

El modelo se presenta como un nucleo autorrecursivo ("Autonomous Recursive Core") con un bucle de mejora STaR que genera trazas, ejecuta herramientas reales, verifica la respuesta final y promueve checkpoints unicamente si superan una bateria held-out bloqueada de 12 tareas. El checkpoint ocupa 211,6 MB en FP16 y, selon la model card, alcanza 70,0 tokens por segundo con un pico de aproximadamente 1,84 GB de VRAM. Se distribuye con licencia Apache 2.0 y soporte declarado de ingles, hindi y castellano.

Es relevante ahora por el patron que representa: modelos de menos de 100 M que sustituyen el envelopamiento de APIs por protocolos de herramientas embebidos en el propio tokenizador y en trazas de entrenamiento enmascaradas, lo que permite ejecutar agentes en consumidoras con requisitos de memoria muy bajos. Al no haberse publicado datos de rendimiento comparativo, la ficha debe leerse con cautela en lo relativo a calidad real frente a modelos establecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con GQA, SwiGLU, RoPE y RMSNorm |
| Parametros totales | 99.502.848 (99,50 M), con embeddings de entrada y `lm_head` compartidos |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 16.384 tokens (`max_seq_len = 16,384`, `rope_theta = 500,000.0`) |
| Tipos de cuantizacion | No disponible (solo se documenta FP16 en la model card) |
| Idiomas soportados | Ingles (en), hindi (hi) y castellano (es); tokenizador byte-level válido para cualquier Unicode |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería `pytorch`); el repositorio ocupa 0,6 GB |

Detalle adicional de la arquitectura, segun la model card:

| Componente | Especificacion |
|---|---|
| Embeddings | 6.291.456 parametros (tied con `lm_head`) |
| Capas Transformer | 12 (7.767.552 parametros por capa) |
| Dimension oculta (`d_model`) | 768 |
| Atencion | GQA: 12 cabezas de consulta / 4 cabezas KV (1.572.864 parametros por capa) |
| Red feed-forward | SwiGLU con `d_ff = 2.688` (6.193.152 parametros por capa) |
| Normalizacion | RMSNorm (1.536 parametros por capa) |
| Vocabulario | 8.192 tokens |
| Cache de inferencia | Cache KV |
| Escalado opcional de profundidad | Soporte de `loop_count` para reutilizar bloques intermedios sin anadir parametros |
| Tokenizador | BPE byte-level puro en Python: bytes base 0-255, tokens especiales 256-276, tokens de herramientas vivenciales 277-288, 735 merges BPE aprendidos serializados en `tokenizer_bpe.json` |

## Arquitectura y entrenamiento

Arc Triangulum es un Transformer decoder-only denso de 12 capas, `d_model` de 768 y 12 cabezas de atencion de consulta sobre 4 cabezas KV (GQA), con FFN SwiGLU de dimension 2.688, codificacion posicional RoPE con `theta` 500.000 y normalizacion RMSNorm. Los embeddings de entrada y la proyeccion de salida estan compartidos, lo que mantiene el recuento total en 99.502.848 parametros. Una particularidad declarada es la opcion de `loop_count`, que recicla bloques intermedios del Transformer para aumentar la profundidad efectiva durante la inferencia sin incorporar parametros nuevos.

No se ha publicado informacion sobre el corpus de preentrenamiento: numero de tokens, composicion del dataset, filtros de calidad ni uso de RLHF o DPO. La unica informacion relevante sobre el entrenamiento procede del bucle de mejora autorrecursiva descrito en el repositorio (`rsi_loop.py`), que sigue un esquema generado-verificado-entrenado de estilo STaR: un checkpoint activo genera trazas sobre familias de tareas rotatorias; la generacion se detiene en la etiqueta de cierre de cualquier herramienta; el entorno ejecuta la herramienta solicitada e inyecta un bloque de resultado verificado; solo las trazas cuya respuesta final pasa el verificador se retienen como positivas; y el ajuste se realiza con tokens de resultado y de relleno enmascarados con `-100`. La promocion de candidatos es estricta: solo sube un checkpoint nuevo si mejora la puntuacion sobre una bateria held-out bloqueada de 12 tareas (`h01_mul` a `h12_lcm`), lo que evita la recompensa espuria.

Un elemento tecnico destacable es el enmascaramiento estricto de resultados de herramientas: los tokens dentro de las etiquetas de resultado no contribuyen a la perdida y la generacion se detiene en las etiquetas de cierre, de modo que el modelo aprende a solicitar la ejecucion en lugar de alucinar la salida. El tokenizador se implementa en Python puro con BPE byte-level sin dependencias externas, preservando el ida y vuelta UTF-8 sobre latin, devanagari y emojis.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, hindi y castellano.
- Razonamiento y calculo aritmetico mediado por herramientas: ejecucion de codigo Python en un entorno restringido que expone `gcd`, `lcm`, `isqrt`, `sqrt`, `factorial`, `comb` y `perm`.
- Invocacion nativa de herramientas mediante etiquetas especiales: ejecucion de Python, busqueda web (API de Wikipedia sin clave, con opcion de Google CSE), recuperacion de memoria persistente (`mneme_store.jsonl` con fallback local), hora del sistema y meteorologia (Open-Meteo sin clave).
- Ganchos externos opcionales activables por variable de entorno: `TITANIUM_BIN` para un runtime externo y `MNEME_BIN` para un binario de memoria externa.
- Transcripcion de YouTube mediante dependencia opcional `youtube-transcript-api`.
- Soporte de modo de razonamiento mediante etiquetas think y de etiquetas de respuesta dedicadas.
- Gestion de tono afectivo y uso de emojis, segun declara el autor.
- Capacidad declarada de agentes con razonamiento multiturno paso a paso, orientada a resolver tareas con verificacion ejecutiva.
- No se documentan capacidades de vision, audio ni embeddings multimodales.

## Casos de uso

- Agentes de calculo verificable en entornos educativos: el modelo delega la aritmetica exacta (LCM, factoriales, combinatoria) en el entorno Python restringido y usa la respuesta verificada para redactar la contestacion, lo que reduce errores de calculo tipicos en modelos de este tamano.
- Asistentes de memoria persistente para uso personal: mediante la etiqueta de recuperacion y un almacen JSONL o un binario externo, puede mantener notas y recuperar informacion previa en conversaciones largas sin salir de la ventana de 16.384 tokens.
- Automatizacion de tareas con acceso a informacion en vivo: consulta de hora, meteorologia por ciudad (Open-Meteo) y busqueda en Wikipedia permiten construir asistentes que responden con datos actuales y no solo parametricos.
- Integracion embebida en aplicaciones de escritorio o moviles con recursos limitados: con 211,6 MB en FP16 y un pico de 1,84 GB de VRAM, cabe en GPU de consumo y en portatiles con memoria unificada, lo que facilita desplegar un agente local sin depender de servicios en la nube.
- Prototipado de investigacion en mejora autorrecursiva: el repositorio incluye el bucle de generacion, verificacion, entrenamiento con mascara y compuerta de promocion, lo que lo convierte en una base reproducible para experimentar con STaR y evitar hacking de recompensa sobre una bateria bloqueada.
- Chat multilingue para mercados concretos: el soporte declarado de hindi y castellano con tokenizador byte-level permite construir bots de atencion en esos idiomas con un unico checkpoint y sin tokenizador externo.
- Tubo de extraccion de transcripciones con resumen y busqueda: la dependencia opcional de transcripciones de YouTube habilita un flujo de captura, resumen y recuperacion estructurada dentro de la misma pieza de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multilingues, y el unico dato cuantitativo de calidad es la existencia de una bateria held-out privada de 12 tareas usada como compuerta de promocion interna, sin puntuaciones publicadas. Tampoco se ofrecen metricas de comparacion con modelos de tamano similar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,84 GB de pico en FP16 segun la model card. Para cuantizaciones a 8 o 4 bits no hay cifras publicadas.
- GPU recomendadas: no se indican modelos concretos en la documentacion. Por tamano (99,50 M de parametros y 1,84 GB de pico), cualquier GPU con al menos 4 GB de VRAM disponible es suficiente; en la gama de centro de datos, A100, H100 o L40S quedan sobredimensionadas para este modelo.
- Aptitud para GPU de consumo: si cabe en tarjetas como RTX 3060, RTX 4060 Ti, RTX 4090 o incluso en iGPU con memoria unificada, siempre que se disponga de alrededor de 2 GB libres.
- Opciones de despliegue: el modelo se distribuye en formato PyTorch (`torch>=2.1.0`), por lo que la ruta natural es una carga directa con ese runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni conversion a GGUF.
- Latencia y throughput estimados: 70,0 tokens por segundo, dato declarado en la model card sin especificar el hardware de medicion.
- Dependencias: `torch>=2.1.0` obligatoria y `youtube-transcript-api` opcional; variables de entorno `TITANIUM_BIN` y `MNEME_BIN` para herramientas externas opcionales.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks publicados, por lo que la comparacion se limita a dimensiones estructurales objetivas. Los modelos de la misma categoria (decoder-only densos de entre 70 y 150 M de parametros) son mayoritariamente modelos base o de instrucciones sin invocacion nativa de herramientas.

| Modelo | Parametros | Contexto | Licencia | Enfoque principal | Datos comparativos |
|---|---|---|---|---|---|
| Arc Triangulum (`rezuca/arc-triangulum`) | 99,50 M | 16.384 tokens | Apache 2.0 | Agente con invocacion nativa de herramientas y bucle RSI | Sin benchmarks publicados |
| GPT-2 small | 124 M | 1.024 tokens | MIT (pesos abiertos) | Modelo base de generacion | Contexto y licencia documentados; sin benchmark comparativo propio en esta ficha |
| Pythia-160M | 160 M | 2.048 tokens | Apache 2.0 | Modelo base de investigacion | Serie con checkpoints intermedios; sin benchmark comparativo propio en esta ficha |
| SmolLM-135M | 135 M | 2.048 tokens | Apache 2.0 | Instrucciones y codigo en tamano minimo | Sin datos de comparacion recogidos en la informacion disponible |

Nota: los datos de GPT-2, Pythia y SmolLM se incluyen como referencia estructural de categoria; no se ha realizado comparacion de calidad por ausencia de resultados publicados para Arc Triangulum. Si se requiere una comparativa de rendimiento, no disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no es posible validar calidad, alucinacion ni capacidad de razonamiento frente a modelos de referencia.
- Tamano limitado (99,50 M): la model card no documenta datos de preentrenamiento ni volumen de tokens, lo que impide estimar el grado de saturacion del modelo en tareas abiertas.
- Contexto nominal de 16.384 tokens: es el maximo de la arquitectura RoPE, pero no se publica evaluacion de degradacion con longitudes largas ni de calidad de recuperacion en el contexto.
- Riesgo de alucinacion en las salidas de herramientas: aunque el entrenamiento enmascara los tokens de resultado para enseñar a invocar herramientas, no hay evaluacion publicada de la tasa de invocacion correcta ni de fallos de parseo de etiquetas.
- Dependencia de ejecucion local de herramientas: la ejecucion de Python s'expose en un entorno restringido documentado, pero no se detallan mecanismos de aislamiento (sandbox de sistema, limites de tiempo o de memoria). Advertencia importante si se integra en produccion expuesta a entradas de terceros.
- Herramientas de red sin garantia de disponibilidad: la busqueda en Wikipedia y la meteorologia dependen de servicios externos sin clave, sujetos a limites de tasa y cambios de API.
- Idiomas: el soporte se declara para ingles, hindi y castellano, pero no se especifica el volumen de datos por idioma ni evaluacion por idioma; el comportamiento en hindi puede ser desequilibrado.
- Tokenizador propio de 8.192 tokens con 735 merges: las tasas de compresion publicadas estan medidas sobre un corpus de dominio muy especifico del proyecto; el texto general comprimira peor, segun reconoce la propia model card.
- Adopcion: el repositorio registra 0 descargas y 1 me gusta en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no se proporciona aviso de patentes distinto del estandar de la licencia ni garantias de idoneidad para produccion.
- No se documenta ni el proceso de cuantizacion ni soporte en runtimes de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita su despliegue en pilas estandar de servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rezuca/arc-triangulum
- Repositorio de codigo: no disponible (no se enlaza repositorio externo en la model card)
- Paper tecnico: no disponible
- Demo interactiva: no disponible
- Blog del autor: no disponible
- Ficheros mencionados en el repositorio del modelo: `model.py`, `bpe_tokenizer.py`, `tokenizer.py`, `tokenizer_bpe.json`, `tools.py`, `app_tools.py`, `rsi_loop.py`, `tasks_v2.py`, `mneme_store.jsonl`
