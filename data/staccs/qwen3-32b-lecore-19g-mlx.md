# staccs/Qwen3-32B-lecore-19g-mlx

## Resumen

Qwen3-32B-lecore-19g-mlx es una cuantizacion del modelo Qwen3-32B de Alibaba Qwen, publicada por el usuario staccs bajo el paraguas de su proyecto QwenCoin y su motor de conversion TensorFold. El objetivo declarado es reducir el peso de un modelo denso de 32.762 millones de parametros hasta unos 18,62 GB de pesos para que pueda ejecutarse en Apple Silicon mediante MLX, manteniendo una perplexity cercana a la del modelo en bf16. La seleccion de bits por tensor se realizo con una herramienta propia (leCore Unicron `requantize`) que mide el dano KL de cada tensor lineal a 2, 3 y 4 bits.

El resultado practico es menos ambicioso de lo que sugiere el nombre: el asignador mantuvo todos los tensores lineales a 4 bits, de modo que el export es en la practica una cuantizacion uniforme de 4 bits con grupo 64, embeddings a 4 bits y lm_head a 6 bits. El autor lo reconoce explicitamente en la model card. Aun asi, la perplexity medida en WikiText-2 (11,4757) es notablemente mejor que la de una cuantizacion MLX estandar de 3 bits (39,0780), aunque peor que bf16 (9,7287).

La relevancia del modelo es limitada y muy especifica: es un artefacto experimental de cuantizacion para MLX en Apple Silicon, con 148 descargas y sin likes, y con una regresion documentada y diagnosticada en GSM8K que lo desaconseja para matematicas few-shot. No es una alternativa general a Qwen3-32B en produccion, sino una pieza de un ecosistema de herramientas de cuantizacion en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con MLX affine |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (usado en el calculo de KV de la model card); contexto nativo de Qwen3-32B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 3-bit affine segun tags; en la practica uniforme 4-bit grupo 64, embeddings 4-bit, lm_head 6-bit (bpw efectivo 4,547) |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 18,62 GB), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es Qwen3-32B, un transformer denso de la familia Qwen3. La model card de esta cuantizacion no describe la arquitectura interna del base ni sus datos de entrenamiento (numero de tokens, composicion del corpus, fases de RLHF o DPO); esa informacion no esta disponible en el material proporcionado y deberia consultarse en la model card original de Qwen/Qwen3-32B.

La innovacion tecnica de este artefacto es el procedimiento de cuantizacion. Cada tensor lineal del decoder se cuantizo por separado con MLX affine (grupo 64) a 2, 3 y 4 bits, y se midio el dano como divergencia KL entre las distribuciones de siguiente token en fp16 y en la version cuantizada, sobre una mezcla de calibracion de 3.066 tokens de WikiText-2 de entrenamiento, 1.022 tokens de codigo Python y una sonda estructurada propia (prosa, codigo, SQL, markdown). Despues se asignaron bits de forma voraz: se parte de 4 bits en todos los tensores y se aplica la degradacion con menor dano medido por byte ahorrado hasta ajustar el presupuesto de tamano. En este presupuesto el asignador no aplico ninguna degradacion, por lo que el histograma de bits de los 448 tensores lineales es 4 bits en todos los casos. La conversion final se hizo con `mlx_lm.convert` y un `quant_predicate` por capa.

## Capacidades

- Generacion de texto y conversacion: pipeline text-generation con soporte de plantilla de chat (el repo incluye `chat_t...` en el listado de ficheros).
- Razonamiento en estilo "thinking" largo: el diagnostico de GSM8K indica que el modelo cuantizado razona correctamente pero genera cadenas de pensamiento extensas antes de la respuesta final.
- Generacion de codigo: la calibracion incluye codigo Python y la perplexity en codigo medida es 3,9427, cercana a la de bf16 (3,5031).
- Matematicas: capacidad presente pero degradada en el formato few-shot evaluado; ver la seccion de benchmarks.
- Tool calling y function calling: no disponible en la informacion proporcionada para esta cuantizacion; depende de las capacidades del base Qwen3-32B.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente `en`; el resto no disponible.
- Capacidades especiales: no se documentan vision ni audio en esta ficha.

## Casos de uso

- Prototipado local en Apple Silicon: cargar el modelo con mlx-lm en un Mac con memoria unificada suficiente para probar flujos de generacion de texto sin depender de GPU dedicada, dado que los pesos ocupan 18,62 GB y el total con KV a 8.192 tokens se estima en 19,35 GiB.
- Generacion y revision de codigo en local: la perplexity en codigo Python (3,9427 frente a 3,5031 en bf16) sugiere que la cuantizacion preserva razonablemente la distribucion en este dominio, lo que permite usarlo como asistente de codigo en entornos sin conexion.
- Experimentacion con tecnicas de cuantizacion: sirve como referencia reproducible para comparar el metodo leCore Unicron frente a cuantizaciones MLX estandar, ya que la model card publica perplexity y resultados de MMLU sobre los pesos exactos enviados.
- Evaluacion de calidad de cuantizaciones en pipelines de investigacion: util para medir el impacto de la cuantizacion en tareas de razonamiento con lm-eval-harness, replicando la configuracion documentada (MMLU 5-shot, GSM8K 5-shot).
- Chat conversacional de contexto medio: con 8.192 tokens de contexto y plantilla de chat, puede emplearse en asistentes de documento o resumen de conversaciones donde no se requiera matematicas few-shot.
- Base para futuras conversiones TensorFold: el autor indica que los loaders para ROCm, MLX y MPS estan en pull requests abiertos, por lo que este checkpoint puede servir como entrada para experimentar con ese motor cuando este disponible.

## Benchmarks y rendimiento

Perplexity medida sobre los pesos enviados (tensores MLX dequantizados con `mx.dequantize`, ejecutados en bf16 en GPU), secuencia 512:

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32.704 tok) | Python-code ppl (8.176 tok) |
|---|---|---|---|---|
| bf16 referencia | - | 16 | 9,7287 | 3,5031 |
| Este repo (leCore Unicron) | 18,62 | 4,547 | 11,4757 | 3,9427 |
| MLX 3-bit estandar, grupo 64 | 14,33 | 3,500 | 39,0780 | 7,4644 |

Benchmarks con lm-eval-harness 0.4.9 sobre los pesos enviados dequantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de +-2 a 4 puntos:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 85,3% | 27,0% | 34,0% |
| MLX 3-bit affine estandar, grupo 64 (simulado) | 80,9% | 83,0% | 78,0% |

Diagnostico de la regresion en GSM8K sobre los primeros 20 problemas:

| Variante | strict | flexible |
|---|---|---|
| bf16 | 70% | 80% |
| Este export | 25% | 30% |
| Este export con MLP en bf16 | 75% | 75% |
| Este export con embeddings en bf16 | 25% | 25% |
| Este export con lm_head en bf16 | 20% | 15% |

El autor atribuye la caida a que el modelo cuantizado razona en estilo "thinking" largo y agota el limite de 320 tokens antes de escribir la linea `#### answer`, y localiza la deriva en los pesos MLP a 4 bits.

## Requisitos de hardware

- VRAM/memoria estimada: 19,35 GiB en total con pesos de 17,35 GiB y KV en fp16 a 8.192 tokens (2,00 GiB), sin contar el estado de atencion lineal.
- Cabe en GPUs de 24 GB y 36 GB segun la tabla de fit tier del autor (siempre que se use el runtime MLX correspondiente).
- Cabe en el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB.
- GPU recomendadas: el autor indica que corre en mlx-lm sobre Apple Silicon; no se documentan GPU NVIDIA ni AMD para este checkpoint (los loaders TensorFold para ROCm, MLX y MPS estan en pull requests abiertos y, segun la model card, todavia no se ha generado ningun token desde ningun checkpoint con ellos).
- Opciones de despliegue: mlx-lm (soporte confirmado); vLLM, llama.cpp, Ollama y TGI no estan documentados para este formato MLX en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-lecore-19g-mlx (este repo) | 32,76 B | 8.192 (usado en calculo KV) | WikiText-2 ppl 11,4757; MMLU 85,3%; GSM8K strict 27,0% | apache-2.0 | MLX en Apple Silicon |
| Qwen/Qwen3-32B (bf16) | 32,76 B | no disponible | WikiText-2 ppl 9,7287; GSM8K strict 70% (20 problemas) | apache-2.0 | safetensors, multiple runtime |
| MLX 3-bit estandar grupo 64 (simulado) | 32,76 B | no disponible | WikiText-2 ppl 39,0780; MMLU 80,9%; GSM8K strict 83,0% | apache-2.0 | MLX |

La comparativa se limita a las variantes medidas en la propia model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre y los tags sugieren 3 bits y precision mixta, pero el export real es uniforme a 4 bits (grupo 64) con lm_head a 6 bits; el autor lo advierte y senala que la linea base justa es MLX 4-bit estandar, no 3-bit.
- Regresion severa en GSM8K few-shot (27,0% strict frente a 83,0% de la cuantizacion 3-bit estandar), diagnosticada como consecuencia del estilo de razonamiento largo combinado con el limite de 320 tokens y de la deriva en los pesos MLP a 4 bits. No usar para matematicas few-shot en este formato.
- La perplexity corta no garantiza calidad en tareas downstream; el propio autor recomienda verificar las salidas en el caso de uso concreto.
- Idiomas: solo se declara `en`; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia apache-2.0, que permite uso comercial, pero el artefacto depende de herramientas propias del autor (leCore Unicron, TensorFold) cuyo estado de madurez es experimental; los loaders de TensorFold no han generado ningun token segun la propia model card.
- El repo incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, lo que anade incertidumbre sobre el contenido exacto del paquete.
- Descargas muy bajas (148) y cero likes: no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
