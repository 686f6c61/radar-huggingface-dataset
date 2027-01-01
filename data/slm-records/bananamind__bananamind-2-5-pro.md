# SLM-Records/BananaMind__BananaMind-2.5-Pro

## Resumen

BananaMind-2.5-Pro es un modelo de lenguaje decoder-only de 138.971.520 parámetros (aproximadamente 139M) desarrollado por SLM-Records (denominación de la familia BananaMind). Se obtiene a partir del checkpoint final de BananaMind-2-Pro, que originalmente se entrenó desde cero sobre 99.999.449.088 tokens, aplicando una fase de destilación de 300 pasos de optimizador con SmolLM2-360M (versión base) como profesor y etiquetas de entrenamiento supervisadas. El resultado es un checkpoint base de continuación, no un chatbot ajustado por instrucciones, que alcanza un 28,92 en el INT Index según la propia model card.

El modelo conserva la arquitectura del original BananaMind2Pro: un transformer causal con 24 capas, dimensión oculta de 640, atención con grouped-query attention (8 cabezas de consulta y 4 de clave/valor), normalización QK, RoPE con theta de 100.000, SwiGLU, RMSNorm con epsilon 1e-6 y embeddings de entrada/salida ligados. Mantiene una ventana de contexto de 3.072 tokens y su propio tokenizador BPE de nivel byte y 32.768 entradas con tratamiento especial de dígitos, ambos heredados del modelo base.

Su relevancia práctica es acotada pero clara: ocupa el nicho de los SLM de ~135M-150M parámetros donde se compara con GPT-2, GPT-X2.5-135M y GPT-X3-150M, con una licencia comunitaria propia (bananamind-community-license-1.0) y soporte de código personalizado (`trust_remote_code`). El repo pesa aproximadamente 0,6 GB en safetensors, lo que permite ejecutarlo en un portátil y marcar Dinero. El checkpoint registra 0 descargas y 0 likes en el Hub en la fecha de creación (31 de diciembre de 2026), por lo que su ecosistema práctico es todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BananaMind2ProForCausalLM, tipo `bananamind2_pro`) con grouped-query attention, QK norm, RoPE, SwiGLU y RMSNorm |
| Parametros totales | 138.971.520 (139M) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 3.072 tokens |
| Tipos de cuantizacion | No disponible en la informacion suministrada; los pesos se publican en safetensors (formato sin cuantizar) |
| Idiomas soportados | Ingles (`en`) exclusivamente |
| Licencia | bananamind-community-license-1.0 (identificador Hub: `other`) |
| Formato de pesos | safetensors |

Detalles adicionales: 24 capas, dimension oculta 640, dimension intermedia 1.920, 8 cabezas de atencion y 4 cabezas KV con dimension de cabeza 80, theta de RoPE 100.000, RMSNorm con epsilon 1e-6, vocabulario de 32.768 tokens, embeddings ligados de entrada y salida, soporte de KV cache en generacion.

## Arquitectura y entrenamiento

El modelo mapea tokens a traves de un embedding de entrada ligado, 24 bloques transformer con pre-normalizacion, un RMSNorm final y la cabeza de lenguaje ligada al mismo embedding. Cada bloque contiene atencion causal con grouped-query attention seguida de una red feed-forward SwiGLU, con conexiones residuales alrededor de ambas subcapas. Las ocho cabezas de consulta comparten cuatro cabezas de clave/valor, lo que reduce el tamano del KV cache sin eliminar capacidad multi-cabeza en las consultas. La normalizacion QK estabiliza los logits de atencion y RoPE aporta la informacion posicional sin embeddings absolutos aprendidos.

El entrenamiento tiene dos fases documentadas. La primera es el preentrenamiento original de BananaMind-2-Pro desde cero sobre 99.999.449.088 tokens en 184.954 pasos de optimizador (checkpoint final en el paso 184.953). La segunda es la destilacion de BananaMind-2.5-Pro: 300 pasos de optimizador, 9.600 ejemplos de entrenamiento muestreados y 1.454.022 tokens procesados en pases de forward, usando SmolLM2-360M base como profesor y etiquetas supervisadas. La destilacion solo modifica los pesos aprendidos: no anade capas, no incrementa el numero de parametros ni sustituye el tokenizador. La model card no detalla el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni la composicion exacta por porcentaje de los datasets; los conjuntos declarados son HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/smollm-corpus y HuggingFaceTB/finemath.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion de prompt (base model, sin ajuste por instrucciones ni formato de chat).
- Razonamiento de sentido comun y tareas de conocimiento general, evaluado en ARC Easy y ARC Challenge en modo zero-shot.
- Inferencia de sentido comun sobre continuaciones de frases (HellaSwag) y plausibilidad fisica de sentido comun (PIQA).
- Aritmetica basica y comparacion numerica gracias a un tokenizador consciente de digitos de 32.768 entradas (evaluado con ArithMark-3 y ArithMark-2).
- Generacion de codigo en el marco de la evaluacion Code Elo (1453), aunque el modelo no esta entrenado especificamente para tool calling.
- Multilingue: no; el modelo declara unicamente ingles.
- Soporte de tool calling / function calling: no disponible en la informacion suministrada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un base model de 3.072 tokens de contexto y sin ajuste instruccional, no esta orientado a ese uso.
- Capacidades especiales: soporte de KV cache para generacion autoregresiva, carga con `trust_remote_code=True` y codigo de arquitectura personalizado.

## Casos de uso

- Prototipado rapido de pipelines de generacion en local: al pesar apropiadamente 0,6 GB en safetensors y tener ~139M parametros, se puede cargar en cualquier portatil o en una unica GPU de entrada para experimentar con prompts de continuacion sin costes de nube.
- Educacion e investigacion sobre destilacion: el checkpoint documenta profesor (SmolLM2-360M base), numero de pasos, ejemplos muestreados y tokens de forward, lo que lo convierte en un caso de estudio reproducible para medir el efecto de la destilacion en un base model de 139M (subida de 24,96 a 28,92 en INT Index respecto a BananaMind-2-Pro).
- Evaluacion comparativa de SLMs en el rango 100M-150M: encaja en el harness `lm-evaluation-harness 0.4.12` con `acc_norm,none` y sirve como linea base frente a GPT-2, GPT-X2.5-135M y GPT-X3-150M en tareas de sentido comun.
- Clasificacion y puntuacion por probabilidad de continuacion: la model card describe la metrica ArithMark-3 como comparacion de verosimilitud de finalizaciones con prefijo, por lo que el modelo se puede usar para tareas de ranking, eleccion multiple o discriminacion de continuaciones en lugar de generacion libre.
- Aplicaciones de texto breve en ingles con prompts de continuacion: resumenes de pasajes cortos, autocompletado en editores y generacion de respuestas en plantillas deterministicas donde encajan los 3.072 tokens de contexto.
- Experimentacion con tokenizacion consciente de digitos: el tokenizador BPE de 32.768 entradas con tratamiento de digitos permite probar modelos internos de aritmetica y comparacion numerica en pipelines de validacion.
- Entrenamiento posterior a bajo coste: al ser un base model de 139M con checkpoint y licencia comunitaria, se puede usar como punto de partida para fine-tuning especifico (SFT o DPO) en tareas de dominio en ingles, mucho mas barato que partir de un modelo de miles de millones.

## Benchmarks y rendimiento

Datos publicados por la model card, evaluacion zero-shot, `lm-evaluation-harness 0.4.12` con `acc_norm,none` para ARC, HellaSwag y PIQA, y `bencharithmark-3.py` sin modificar para ArithMark-3 con normalizacion por numero de tokens.

| Benchmark | BananaMind-2.5-Pro | BananaMind-2-Pro | GPT-X3-150M | GPT-X2.5-135M | BananaMind-2-Medium | GPT-2 |
|---|---:|---:|---:|---:|---:|---:|
| Parametros | 139M | 139M | 150M | 135M | 49,6M | 124M |
| ARC Easy | 62,79% | 53,58% | 59,64% | 51,81% | 43,81% | 39,35% |
| ARC Challenge | 31,96% | 27,82% | 31,31% | 29,18% | 25,34% | 22,35% |
| PIQA | 69,02% | 67,52% | 71,33% | 69,42% | 61,86% | 62,08% |
| HellaSwag | 44,60% | 42,78% | 46,16% | 40,57% | 32,43% | 31,26% |
| ArithMark-3 | 38,60% | 38,20% | 50,90% | 38,10% | 36,20% | 35,70% |
| ArithMark-2 | 31,1% | 32,08% | 68,52% | no disponible | 28,20% | 26,48% |
| INT Index | 28,92 | 24,96 | 33,05 | 25,17 | 15,37 | no disponible |
| Code Elo | 1453 | 1407 | no disponible | 1253 | 1034 | 996 |
| Base Bench 1.1 Elo | 1135 | 1124 | no disponible | 1106 | 1034 | 996 |

El INT Index normaliza por azar HellaSwag, la media de ARC Easy y ARC Challenge, PIQA y ArithMark-3, con la formula `INT = [N(HellaSwag,25) + N(ARC,25) + N(PIQA,50) + 0,65*N(ArithMark3,25)] / 3,65` y `N(score, chance) = 100 * (score - chance) / (100 - chance)`. La propia model card indica que la puntuacion de ArithMark-3 en este checkpoint es 39,30% en bruto y 38,70% normalizada por tokens (esta ultima es la que alimenta el INT). El split publicado de ArithMark-3 se llama `train`, pero la model card afirma que ninguno de sus ejemplos se uso para destilacion. La precision maxima de ArithMark-3 declarada y la media de la cabecera (38,60%) no coinciden; se reproducen ambas tal y como aparecen en la documentacion del autor.

## Requisitos de hardware

- VRAM para inferencia en el formato publicado: con 138,97M parametros en safetensors (fp32 de referencia, ~556 MB de pesos) caben en cualquier GPU con 1 GB o mas de VRAM, y el repo completo ocupa unos 0,6 GB.
- Cuantizacion: no disponible en la informacion suministrada. No se documentan variantes GGUF, AWQ, GPTQ ni de cuantizacion de la propia familia; convertir a GGUF es una opcion de terceros no contemplada por el autor.
- GPU recomendadas: no se publican recomendaciones oficiales. Por tamano y por el KV cache en fp16 (24 capas, 4 cabezas KV con dimension 80, contexto 3.072 tokens), el modelo es adecuado para GPU de entrada (T4, L4, RTX 3060, RTX 4090) y para ejecucion en CPU.
- GPU de consumo: cabe sin reservas en cualquier GPU de consumo; el cuello de botella real es la latencia, no la memoria.
- Despliegue: la unica via documentada es `transformers` con `trust_remote_code=True` y el codigo de arquitectura personalizado (`BananaMind2ProForCausalLM`). No se mencionan vLLM, TGI, llama.cpp ni Ollama en la informacion disponible; su uso exige verificar el soporte de la arquitectura personalizada.
- Latencia y throughput: no disponible en la informacion suministrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | INT Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| BananaMind-2.5-Pro | 139M | 3.072 | 28,92 | bananamind-community-license-1.0 | Hub, safetensors, requiere `trust_remote_code` |
| BananaMind-2-Pro | 139M | 3.072 | 24,96 | no disponible en la informacion suministrada | Hub |
| GPT-X3-150M | 150M | no disponible | 33,05 | no disponible en la informacion suministrada | referenciado como baseline en la model card |
| GPT-X2.5-135M | 135M | no disponible | 25,17 | no disponible en la informacion suministrada | referenciado como baseline en la model card |
| BananaMind-2-Medium | 49,6M | no disponible | 15,37 | no disponible en la informacion suministrada | referenciado como baseline en la model card |
| GPT-2 | 124M | 1.024 | no disponible | MIT (OpenAI) | ampliamente disponible en el Hub |

En el conjunto evaluado, BananaMind-2.5-Pro supera a su predecesor BananaMind-2-Pro en todas las metricas publicadas y obtiene el mejor Code Elo (1453) y Base Bench 1.1 Elo (1135) del grupo. Queda por detras de GPT-X3-150M en PIQA, HellaSwag, ArithMark-3, ArithMark-2 e INT Index, y gana en ARC Easy y ARC Challenge frente a GPT-X3-150M por margenes de 3,15 y 0,65 puntos respectivamente.

## Limitaciones y advertencias

- Es un base model de continuacion, no un asistente: no responde de forma fiable a instrucciones y no incluye plantilla de chat. Los prompts deben ser de continuacion.
- Ventana de contexto de solo 3.072 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de recuperacion con muchas evidencias.
- Unico idioma: ingles. Cualquier uso en castellano u otros idiomas dara resultados no evaluados y previsiblemente pobres.
- Riesgo de alucinacion: al ser un modelo base de 139M entrenado principalmente con corpus educativos y matematicos, puede generar afirmaciones plausibles pero falsas. No hay datos publicados de tasas de alucinacion.
- Sesgos: no se documentan analisis de sesgo ni evaluacion de toxicidad en la informacion disponible. Los datasets fuente (fineweb-edu, dclm-baseline-1.0, smollm-corpus, finemath) heredan sus propios sesgos y sesgos de idioma.
- Licencia comunitaria propia (`bananamind-community-license-1.0`): no es una licencia estandar abierta. Antes de cualquier uso comercial es obligatorio revisar el texto de `LICENSE` en el repositorio; no se han podido confirmar en la informacion suministrada las condiciones de atribucion, redistribucion ni restricciones de uso.
- Requiere `trust_remote_code=True` y codigo de arquitectura personalizado: la ejecucion implica cargar codigo no residente en la libreria `transformers`, con el riesgo de seguridad y mantenimiento que ello conlleva. La libreria `transformers` debera soportar la version de `transformers` en la que se publico el modelo.
- Destilacion de 300 pasos: el modelo hereda la arquitectura y peso base de BananaMind-2-Pro y solo 1.454.022 tokens de forward en la fase de destilacion, por lo que las mejoras son acotadas en las tareas evaluadas.
- Sin descargas ni likes en el Hub en la fecha de creacion: no hay evidencias publicas de uso en produccion, ni issues resueltos, ni informes de terceros que validen el rendimiento fuera del harness del autor.
- No se documentan variantes cuantizadas ni soporte verificado en motores de inferencia comunes (vLLM, TGI, llama.cpp, Ollama), lo que limita el despliegue en produccion.
- En las puntuaciones publicadas hay una discrepancia interna en ArithMark-3 (39,30% bruto, 38,70% normalizado en el texto; 38,60% en la tabla), por lo que conviene recalcular antes de comparar.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/BananaMind__BananaMind-2.5-Pro
- Modelo base: https://huggingface.co/BananaMind/BananaMind-2-Pro
- Modelo profesor (SmolLM2-360M base): https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Codigo de arquitectura: no disponible como repositorio independiente; se carga mediante `trust_remote_code=True` desde el repositorio del modelo
- Articulo o blog del autor: no disponible en la informacion suministrada
- Demo: no disponible en la informacion suministrada
