# sraivante/LMLM_11m_PASSAGE_QA_5BT

## Resumen

LMLM_11m_PASSAGE_QA_5BT es un modelo de lenguaje de 11.014.400 parametros con arquitectura decoder-only tipo GPT, desarrollado por el usuario sraivante y publicado en Hugging Face. Se obtiene por ajuste fino del checkpoint `F` del modelo base sraivante/LMLM_11M sobre datos de question answering extractivo tipo pasaje (passage QA) derivados del dataset PAQ (Probably Asked Questions) de Facebook Research y sus pasajes de Wikipedia. La tarea objetivo es concreta: dada una frase de contexto en ingles y una pregunta factoid, devolver un span corto copiado literalmente del pasaje.

El modelo es relevante por su tamano extremadamente reducido (11M de parametros, unos 44 MB de pesos en fp16) combinado con un ajuste sobre 5.000.041.833 tokens de secuencias pregunta+pasaje+respuesta. Esto lo convierte en una opcion viable para despliegues en CPU, dispositivos edge o entornos con recursos muy limitados, donde modelos de QA extractivo clasicos requieren pipelines mas pesados. No es un modelo de conocimiento ni de chat: su utilidad depende por completo de que se le proporcione el pasaje relevante.

Arquitectura de 8 capas, dimension de modelo 256, 4 cabezas de atencion, dimension de feed-forward 1152, RoPE, RMSNorm en pre-norm, GELU y embeddings atados, con vocabulario BPE byte-level de 16.384 tokens y longitud de secuencia de entrenamiento maxima de 320 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (8 capas, d_model 256, 4 cabezas, d_ff 1152, RoPE, RMSNorm pre-norm, GELU, embeddings atados, sin sesgos) |
| Parametros totales | 11.014.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 320 tokens en entrenamiento; la utilidad `inference.py` rechaza prompts de mas de 272 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp16 en el entrenamiento; no se documentan cuantizaciones precalculadas) |
| Idiomas soportados | ingles (texto estilo Wikipedia; otros idiomas no probados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y PyTorch (custom code, sin integracion con `transformers`) |

Otros datos tecnicos: vocabulario de 16.384 tokens (BPE byte-level, pre-tokenizador `Digits(individual_digits=true)` y `ByteLevel(add_prefix_space=false)`), tokens especiales `<|endoftext|>` 0, `<|user|>` 1, `<|assistant|>` 2, `<|end|>` 3 y `<|pad|>` 4. Tamano del repositorio en el Hub: 0,5 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion causal, 8 capas y 256 dimensiones de modelo, equivalente a un LM pequeno de 11M de parametros. Usa RoPE para posiciones, RMSNorm en pre-norm, activacion GELU, embeddings atados entre entrada y salida y ninguna capa con sesgos. El tokenizador se hereda sin cambios del modelo base LMLM_11M (BPE byte-level de 16.384 tokens, con digitos tokenizados individualmente).

El punto de partida es el checkpoint `F` del experimento S4 del repositorio base ("S4 cumulative-data width stitching, fp32", `logit_scale_folded: 0.25`), accesible en la carpeta `experiments/s4_stitch_20261212` del Hub. El ajuste se realiza sobre PAQ v1 (`PAQ.metadata.jsonl.gz`) y los pasajes de Wikipedia de 100 palabras (`psgs_w100.tsv.gz`, unos 21M de pasajes). Para cada pregunta se usa la primera respuesta listada y su pasaje fuente, con filtros: la respuesta debe ser subcadena literal del pasaje, de como maximo 120 caracteres y 48 tokens, y la secuencia completa no puede superar los 320 tokens. Se emplean 600 shards de 10.240 ejemplos (6.144.000 ejemplos), recorridos unas 4,4 veces y rebarajados dentro de cada shard en cada pasada. La validacion retiene los pasajes cuyo id es divisible por 100.

El objetivo es modelado de lenguaje causal estandar con entropia cruzada unicamente sobre los tokens de respuesta (respuesta mas `<|end|>`); pasaje y pregunta actuan como contexto sin perdida. Optimizacion con AdamW, learning rate pico 1e-4, weight decay por defecto, calentamiento lineal de 500 pasos y decaimiento coseno hasta el 10% del pico. Batch de 256 (128 por GPU), clipping de norma de gradiente 1.0, autocast fp16 con gradient scaling y `DistributedDataParallel` en 2 Tesla T4 (Kaggle), unas 8,7 horas, 104.838 pasos y unos 161k tokens/s. Se hace checkpoint y validacion cada 15 minutos, con reanudacion desde `s4f_paq_resume.pt`.

## Capacidades

- Question answering extractivo de pasaje: responde preguntas factoid cuya respuesta sea un span literal del pasaje proporcionado (quien, que, cuando, donde, cuantos, a que distancia).
- Salidas cortas: nombres, fechas, numeros, lugares y frases breves; las respuestas de entrenamiento tenian un maximo de 48 tokens y 120 caracteres.
- Generacion de texto condicionada a un formato de prompt unico: `Passage: {pasaje}` + `Question: {pregunta}`, con decodificacion greedy y parada en `<|end|>`.
- Inferencia rapida en CPU: 44 MB de pesos, apto para dispositivos edge.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta modo pensamiento, vision ni audio.
- No es un modelo de chat y no dispone de capacidades multilingues (solo texto en ingles).

## Casos de uso

- Extraccion de respuestas sobre documentos de dominio publico: dado un fragmento de un articulo de Wikipedia o enciclopedia en ingles, el modelo localiza el span que responde a una pregunta factoid. Adecuado porque su entrenamiento replica exactamente esa distribucion (pasajes de unas 100 palabras, preguntas estilo PAQ en minusculas y sin signo de interrogacion).
- Busqueda de respuestas integrada en un pipeline RAG ligero: tras recuperar pasajes con un retriever (BM25 o un encoder pequeno), el modelo extrae la respuesta del pasaje en lugar de un modelo generativo mayor. Apropiado por su tamano (44 MB) y su bajo coste de inferencia en CPU.
- Extraccion de entidades y datos estructurados desde texto short: preguntas como "when was X founded" o "how many people" sobre pasajes ya recuperados permiten poblar campos de una ficha sin un modelo NER completo. Funciona porque las respuestas de entrenamiento estaban limitadas a 48 tokens.
- Ejecucion en dispositivos edge o entornos sin GPU: el modelo cabe en CPU y memoria reducida, por lo que puede desplegarse en lectores de documentos, asistentes de busqueda offline o entornos embebidos con conectividad limitada.
- Automatizacion de extraccion sobre corpus personales: dado un corpus de articulos o notas en ingles ya segmentado en fragmentos de aproximadamente 100 palabras (limite de 272 tokens de prompt), aplicar preguntas factoid predefinidas para extraer fechas, nombres y cifras.
- Evaluacion academica y educativa: como base compacta para experimentar con tecnicas de QA extractivo, comparacion de cuantizaciones, estudio de overfitting a la distribucion de PAQ o como componente en ejercicios de destilacion y ajuste fino de modelos pequenos.
- Prototipado rapido de servicio de QA sin infraestructura: con `torch`, `tokenizers` y `safetensors` es suficiente para levantar una API local de preguntas y respuestas sobre pasajes previamente filtrados por un retriever.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (SQuAD, Natural Questions, etc.) en la informacion disponible. La model card reporta exclusivamente metricas de validacion teacher-forced de la ejecucion de entrenamiento sobre 128 ejemplos retenidos:

| Tokens vistos | Perdida de validacion | Exactitud de token de respuesta |
|---|---|---|
| 0.15B | 0.210 | 94,8% |
| 1.03B | 0.127 | 96,9% |
| 2.51B | 0.087 | 96,9% |
| 4.00B | 0.097 | 96,7% |
| 5.00B (final) | 0.100 | 96,6% |

Aviso del autor: son exactitudes a nivel de token, no de exact-match ni F1, calculadas sobre una muestra pequena (el tercer digito debe tratarse como ruido). La validacion se estabiliza a partir de aproximadamente 1B de tokens mientras la perdida de entrenamiento sigue bajando hasta aproximadamente 0.06, lo que sugiere que los ultimos 4B de tokens aportaron poco.

Prueba manual tras el entrenamiento sobre tres pasajes nuevos: 7 de 10 respuestas correctas para preguntas factoid respondibles. No se reportan datos de exact-match global ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 22 MB con pesos fp16 (44 MB de archivo) mas la memoria del contexto (prompt maximo de 272 tokens y vocabulario de 16.384). Cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento se hizo en 2x Tesla T4, pero la inferencia es viable en CPU. Cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) ejecutaria el modelo sin problema, sobredimensionada para su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual y tambien en portatiles con graficos integrados o directamente en CPU.
- Opciones de despliegue: el modelo usa codigo personalizado y no es compatible con `transformers`; la model card proporciona `inference.py` con las funciones `load()` y `answer()` y una interfaz por linea de comandos. Requiere `torch`, `tokenizers` y `safetensors`. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, y no se han publicado pesos GGUF.
- Latencia y throughput estimados: no disponibles para inferencia. Durante el entrenamiento en 2x Tesla T4 con DDP el autor reporta unos 161.000 tokens por segundo, cifra que no equivale a rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato / integracion |
|---|---|---|---|---|---|
| LMLM_11m_PASSAGE_QA_5BT | 11M | 320 tokens (prompt maximo 272) | QA extractivo de pasaje en ingles | apache-2.0 | safetensors + codigo propio |
| sraivante/LMLM_11M (base) | 11M | no disponible | Modelo de lenguaje base | no disponible en la informacion proporcionada (ver Hub) | codigo propio |
| DistilBERT-base (no disponible como referencia en la informacion proporcionada) | 66M | 512 tokens | QA extractivo (SQuAD) | no disponible | transformers |
| T5-small (no disponible como referencia en la informacion proporcionada) | 60M | 512 tokens | Generativo, QA y otros | no disponible | transformers |

Nota: la model card no incluye comparativas frente a otros modelos; las dos ultimas filas se mencionan unicamente como referencias de categoria y sus datos no provienen de la informacion proporcionada, por lo que no debe asumirse una comparacion directa de rendimiento. No hay datos de exact-match que permitan contrastar LMLM_11m_PASSAGE_QA_5BT con alternativas de QA extractivo.

## Limitaciones y advertencias

- No es un modelo de conocimiento: sin pasaje, la salida es basura. Toda la informacion de la respuesta debe estar contenida en el pasaje.
- No puede responder "no esta en el pasaje": todos los ejemplos de entrenamiento tenian respuesta en el pasaje, por lo que ante preguntas sin respuesta devuelve con confianza algun span, aunque no proceda.
- No hace preguntas de si/no, aritmetica, razonamiento multi-paso ni resumen. Solo copia spans.
- Limite de contexto estricto: secuencias de entrenamiento de 320 tokens, pasajes de unas 100 palabras y `inference.py` rechaza prompts de mas de 272 tokens. Pasajes mas largos quedan fuera de rango.
- Solo ingles y estilo Wikipedia. Otros idiomas, Hinglish, chat, codigo y tablas no estan probados o fallan.
- No es un modelo de chat; solo reconoce el formato de prompt documentado. Se recomienda decodificacion greedy, parada en `<|end|>` (id 3) y preguntas en minusculas sin signo de interrogacion, como en PAQ.
- Tiende a devolver solo una parte de respuestas de varias partes y puede elegir el span equivocado cuando existen varios candidatos del mismo tipo cercanos.
- Riesgo de alucinacion: al generar libremente (sin restriccion a spawns del pasaje) no hay garantia de copia literal; en la practica el riesgo principal es seleccionar un span incorrecto del propio pasaje.
- Sesgos: los derivados de los datos de entrenamiento PAQ y de los pasajes de Wikipedia (sesgos de representacion y cobertura de Wikipedia), no analizados en la model card.
- No apto para uso medico, legal, financiero ni para cualquier ambito donde una respuesta erronea tenga consecuencias.
- Licencia apache-2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; sin embargo, no existen datos de formalizacion en produccion, y la falta de compatibilidad con `transformers` obliga a mantener codigo de inferencia propio.
- La validacion se calculo sobre 128 ejemplos, por lo que las metricas son orientativas y no garantizan rendimiento out-of-distribution.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sraivante/LMLM_11m_PASSAGE_QA_5BT
- Modelo base: https://huggingface.co/sraivante/LMLM_11M
- Checkpoint de partida (experimento S4, carpeta `experiments/s4_stitch_20261212`): https://huggingface.co/sraivante/LMLM_11M/tree/main/experiments/s4_stitch_20261212
- Repositorio de PAQ: https://github.com/facebookresearch/PAQ
- Paper de referencia asociado a las etiquetas del Hub (arXiv:2102.07033): https://arxiv.org/abs/2102.07033
- Descargas del modelo (0 descargas, 0 likes en el momento de la consulta): https://huggingface.co/sraivante/LMLM_11m_PASSAGE_QA_5BT
