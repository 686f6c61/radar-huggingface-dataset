# sraivante/LMLM_11m_PASSAGE_QA_5BT

## Resumen

LMLM_11m_PASSAGE_QA_5BT es un modelo de lenguaje pequeno (11.014.400 parametros) desarrollado por el usuario sraivante, especializado en question answering extractivo sobre pasajes en ingles. Se trata de un ajuste fino del checkpoint F del modelo base sraivante/LMLM_11M, entrenado sobre pares pregunta-respuesta del dataset PAQ junto con sus pasajes de Wikipedia. El modelo lee un pasaje corto y responde a una pregunta copiando literalmente el fragmento que contiene la respuesta.

Arquitectonicamente es un transformer decoder-only tipo GPT con 8 capas, dimension de modelo 256, 4 cabezas de atencion, RoPE, RMSNorm con pre-norm, activacion GELU, embeddings atados y sin sesgos. El tokenizador es un BPE a nivel de byte con 16.384 tokens, donde cada digito es un token independiente. El ajuste fino se realizo durante 104.838 pasos con batch 256, acumulando 5.000.041.833 tokens en 2x Tesla T4 durante aproximadamente 8,7 horas.

Su relevancia practica radica en que con solo 44 MB de pesos puede ejecutarse en CPU con latencias de 0,1 a 0,2 segundos por respuesta, lo que lo hace adecuado para escenarios de extraccion de respuestas en entornos con recursos muy limitados. La licencia Apache-2.0 facilita su uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only GPT: 8 capas, d_model 256, 4 cabezas, d_ff 1152, RoPE, RMSNorm (pre-norm), GELU, embeddings atados, sin sesgos |
| Parametros totales | 11.014.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 320 tokens; inference.py rechaza prompts superiores a 272 tokens (aproximadamente 200 palabras) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; el modelo es lo bastante pequeno para ejecutarse en CPU sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con codigo custom, requiere torch, tokenizers y safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only tipo GPT de 8 capas con dimension de modelo 256, 4 cabezas de atencion y dimension feed-forward de 1152. Utiliza embeddings posicionales rotatorios (RoPE) en lugar de embeddings posicionales absolutos, normalizacion RMSNorm en configuracion pre-norm, activacion GELU, embeddings de entrada y salida atados y ninguna capa con sesgos. El tokenizador es un BPE a nivel de byte con 16.384 tokens, con la particularidad de que cada digito recibe su propio token. El modelo requiere codigo custom y no se carga directamente con `transformers`.

El ajuste fino parte del checkpoint F del experimento "S4 width-stitching" del modelo base sraivante/LMLM_11M. El entrenamiento se realizo sobre pares pregunta-respuesta del dataset PAQ junto con sus pasajes de Wikipedia, durante 104.838 pasos con batch 256, procesando un total de 5.000.041.833 tokens en 2x Tesla T4 en aproximadamente 8,7 horas. El checkpoint publicado corresponde al paso final (104.838). No se indica en la informacion disponible si se aplico RLHF, DPO o alguna otra tecnica de alineacion.

## Capacidades

- Question answering extractivo sobre pasajes en ingles: responde preguntas factoides (quien, que, cuando, donde, cuantos, cuanto, cuanto tiempo) copiando el fragmento de respuesta presente en el pasaje.
- Desambiguacion de entidades: selecciona la fecha, numero o nombre correcto cuando el pasaje contiene varios candidatos.
- Resolucion de correferencia pronominal: enlaza pronombres con nombres mencionados anteriormente en el pasaje.
- Robustez ante parafraseo: maneja preguntas formuladas de manera distinta al texto del pasaje (por ejemplo, "who bought the firm" frente a "was acquired by").
- Respuestas cortas: devuelve nombres, fechas, numeros con unidades, lugares y frases breves de hasta 48 tokens.
- Formato de prompt unico: `<|user|>Passage: {passage}\nQuestion: {question}<|assistant|>` con decodificacion greedy y parada en `<|end|>` (id 3).
- No soporta tool calling ni function calling.
- No soporta modo de razonamiento extendido ni etiquetas think.
- No es un modelo de chat: solo responde al formato de prompt especifico.

## Casos de uso

- Extraccion de respuestas en buscadores internos: dado un fragmento de documentacion corporativa y una pregunta del usuario, el modelo devuelve el span exacto que contiene la respuesta en 0,1-0,2 segundos en CPU, sin necesidad de GPU.
- Procesamiento de formularios estructurados desde texto libre: extraer fechas de finalizacion, importes o nombres de responsables a partir de parrafos descriptivos de proyectos o contratos, aprovechando la robustez del modelo ante la presencia de multiples fechas y cifras en el pasaje.
- Enriquecimiento de bases de conocimiento: automatizar la conversion de pasajes de Wikipedia o articulos internos en pares pregunta-respuesta para construir datasets de entrenamiento o indices de busqueda semantica.
- Evaluacion rapida de pipelines RAG: como componente extractivo de bajo coste para validar si el pasaje recuperado contiene efectivamente la respuesta antes de invocar un modelo mayor, reduciendo el consumo de tokens en la fase generativa.
- Despliegue en dispositivos perifericos o entornos sin GPU: con 44 MB de pesos y ejecucion en CPU, es viable integrarlo en aplicaciones de escritorio, herramientas CLI o servicios con restricciones severas de memoria (por ejemplo, contenedores de 256 MB).
- Filtrado y anotacion de corpus: localizar automaticamente el fragmento de un texto que responde a una pregunta de control, util para validacion de calidad de datasets o para auditoria de respuestas en sistemas de monitorizacion.

## Benchmarks y rendimiento

| Test | Answer next-token accuracy | Exact match | F1 |
|---|---:|---:|---:|
| PAQ held-out passages, checkpoint final, 128 ejemplos (del entrenamiento) | 96,57 % | no medido | no medido |
| SQuAD v1.1 dev, zero-shot, 3.000 preguntas | 85,08 % | 57,37 % | 66,17 % |
| Hand-written probes, in scope, 41 preguntas | no medido | 34/41 (83 %) | no medido |
| Hand-written probes, out of scope, 7 preguntas | no medido | 0/7 | no medido |

La "answer next-token accuracy" mide la frecuencia con la que el modelo predice correctamente el siguiente token de la respuesta (incluido `<|end|>`), dado el pasaje, la pregunta y la respuesta verdadera hasta ese punto. Se evalua unicamente sobre tokens de respuesta, que son los unicos que el modelo fue entrenado para predecir. La model card advierte que estas cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 11 millones de parametros y safetensors en precision de entrenamiento, la huella de pesos es de aproximadamente 44 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican requisitos; el entrenamiento se realizo en 2x Tesla T4. Para inferencia, cualquier GPU consumer (GTX, RTX) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, en cualquier modelo disponible (incluidas iGPU modernas y CPU).
- Opciones de despliegue: el autor proporciona scripts propios (`inference.py`, `app.py` con servidor local en localhost:7860, `demo.py`). Requiere `torch`, `tokenizers` y `safetensors`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al usar codigo custom y no `transformers`, la integracion con esos motores no esta documentada.
- Latencia y throughput estimados: 0,1 a 0,2 segundos por respuesta en CPU de portatil segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_11m_PASSAGE_QA_5BT | 11,0 M | 320 tokens de entrenamiento; 272 tokens de prompt maximo | QA extractivo en ingles | Apache-2.0 | Hugging Face |
| Modelos QA extractivos tipo BERT-base | aproximadamente 110 M | 512 tokens | QA extractivo | variable (MIT, Apache-2.0) | Hugging Face |
| Modelos QA tipo DistilBERT | aproximadamente 66 M | 512 tokens | QA extractivo | Apache-2.0 | Hugging Face |
| Modelos QA tipo RoBERTa-base | aproximadamente 125 M | 512 tokens | QA extractivo | MIT | Hugging Face |

No se han proporcionado en la informacion disponible datos comparativos directos de rendimiento frente a estos alternativas; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- No puede responder sin pasaje: no es un modelo de conocimiento; con un pasaje vacio produce salida incoherente.
- No puede indicar "no esta en el pasaje": todos los ejemplos de entrenamiento tenian respuesta, por lo que ante una pregunta sin respuesta devuelve algun span con seguridad.
- No realiza preguntas de si/no, aritmetica, comparaciones ni resumenes: solo copia spans.
- Las respuestas de multiples partes suelen quedar truncadas (por ejemplo, "ATP" en lugar de "ATP and NADPH", o un solo fundador en lugar de dos).
- Los pasajes largos estan fuera de rango: las secuencias de entrenamiento fueron de hasta 320 tokens (pasajes de unas 100 palabras) e `inference.py` rechaza prompts superiores a 272 tokens (aproximadamente 200 palabras).
- Solo ingles: el hinglish y otros idiomas fallan.
- No es un modelo de chat: solo reconoce el formato de prompt documentado.
- No debe usarse en contextos medicos, legales, financieros ni en cualquier situacion donde una respuesta erronea tenga consecuencias.
- La cifra de 96,57 % de next-token accuracy en PAQ proviene de pasajes held-out del propio entrenamiento, por lo que no es una medida independiente.
- Los resultados en probes fuera de alcance son 0/7, lo que confirma la ausencia de capacidad para rechazar preguntas sin respuesta.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico ni restricciones adicionales de licencia mas alla de las derivadas de Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_11m_PASSAGE_QA_5BT
- Modelo base: https://huggingface.co/sraivante/LMLM_11M
- Paper de PAQ (referenciado en los tags): https://arxiv.org/abs/2102.07033
- Repositorio de PAQ: https://github.com/facebookresearch/PAQ
