# SLM-Records/nkthebass__tinybrainbot-350mV3-base

## Resumen

TinyBrainBot 350M V3 Base es un modelo de lenguaje decoder-only de 348.342.912 parametros (~348M) desarrollado por SLM-Records y entrenado desde cero sobre 22,7B de tokens. Se publica como modelo base (pretrained + fact-annealed), sin ajuste por instrucciones, por lo que su uso natural es la completacion de texto y no el dialogo instruccional. La arquitectura es un transformer pre-norm con RMSNorm, MLP SwiGLU, atencion por consultas agrupadas (GQA, 18 cabezas de consulta y 6 de clave/valor) y RoPE, con una ventana de contexto de 2048 tokens y un vocabulario de 32.000 tokens con embeddings atados.

El modelo resulta relevante por dos motivos. En rendimiento, supera al TinyBrainBot 100M V3 base en 5 de 7 benchmarks estandar (media de 43,2 frente a 42,2) y al Supra2-100M-Base en los 7 (media 40,0) bajo el mismo arnes de evaluacion, lm-eval-harness en modo 0-shot. En su historial de entrenamiento, aproximadamente 20B de los 22,7B tokens se procesaron con todos los pesos de RMSNorm congelados en 1,0 por un error de precision (bf16 sin copia maestra en fp32), lo que convierte al modelo en un caso de estudio sobre entrenamiento en precision reducida y recuperacion parcial de parametros de normalizacion.

La ficha se apoya unicamente en la informacion del Hub y de la model card; los apartados sin datos publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, RMSNorm, SwiGLU MLP, RoPE, GQA |
| Parametros totales | 348.342.912 (~348M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF (formato publicado, cuantizaciones concretas no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y gguf |

Detalles adicionales de arquitectura recogidos en la model card: hidden size 1152, 22 capas, 18 cabezas de consulta y 6 de clave/valor con head_dim 64, vocabulario de 32.000 tokens (tokenizer `tbb-32k-v2`, embeddings atados), RoPE theta 10.000, entrenamiento de 22,70B tokens y precision fp16 con pesos maestros en fp32 en la fase final.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 22 capas y 1152 dimensiones ocultas, con normalizacion previa al bloque mediante RMSNorm, MLP SwiGLU, RoPE para codificar posiciones relativas y atencion por consultas agrupadas (GQA) con 18 cabezas de consulta repartidas en 6 grupos de clave/valor, un ratio 3:1 que reduce el coste de memoria en los tensores de clave y valor durante la decodificacion. Los embeddings de entrada y salida estan atados, con un vocabulario de 32.000 tokens.

El entrenamiento se dividio en tres fases. La primera fue un preentrenamiento en nube de aproximadamente 20B de tokens sobre un nodo arrendado de 8x RTX 5090 con bf16/fp8, `torch.compile` y DDP, con un coste declarado de unos 90 dolares; la mezcla, de 20 fuentes, estaba dominada por `fineweb-edu-100bt` (49,3%), `gutenberg-clean2` (8,0%) y `bookcorpus-clean` (6,1%), con aportaciones menores de `dclm-clean` (5,6%), `wiki-dense` (4,2%), `wikipedia-english` (3,8%) y conjuntos sinteticos de las familias Cosmopedia, ademas de datos de codigo (`the-stack-smol` 2,1%, `code-pyjs` 0,9%), matematicas y destilaciones de razonamiento. La segunda fase continuo el entrenamiento de forma local sobre 2x Tesla V100 de 16 GB en fp16 con planificador WSD, secuencia de 2048 y 262.144 tokens por paso (micro-batch 2, acumulacion de gradiente 32, 2 GPU). La tercera fue un fact anneal de dos pasadas sobre una mezcla densa en conocimiento, con 1,23B de tokens y tasa de aprendizaje decreciente de 5e-5 a 1e-5.

La innovacion tecnica mas destacada del autor es el episodio de las normas congeladas: durante los primeros ~20B de tokens, todos los 45 pesos de RMSNorm permanecieron fijados en exactamente 1,0 porque el paso en bf16 sin copia maestra en fp32 no podia representar actualizaciones del orden de 1e-4 cerca de 1,0 (el ULP en esa magnitud es ~0,0078). Se detecto comparando dos checkpoints consecutivos: 111 de 111 tensores no-norm cambiaron y 0 de 45 normas. Tras el cambio a fp16 con copias maestras, los pesos se descongelaron pero solo recorrieron un 2,5% de la distancia observada en modelos sanos: la media de |w - 1| es de 0,017 en este modelo frente a 0,697 en el 100M V3 base y 0,694 en el 320M V2 base.

## Capacidades

- Generacion de texto libre y completacion: el modelo es un modelo base sin ajuste instructivo, orientado a continuar prefijos en place y completar plantillas.
- Razonamiento de sentido comun y conocimiento escolar basico en ingles: evaluado en ARC-Easy, ARC-Challenge, HellaSwag, OpenBookQA, PIQA, WinoGrande y MMLU.
- Codigo a nivel basico: la mezcla de entrenamiento incluye `the-stack-smol` (2,1%) y `code-pyjs` (0,9%), aunque no se han publicado benchmarks de programacion.
- Matematicas basicas: datos de `cosmopedia-auto-math` (2,8%) y `math-v3` (0,2%) en la mezcla de preentrenamiento.
- Contexto conversacional limitado: 2048 tokens permiten estructurar prompts de plantilla con un par de turnos cortos, pero no hay plantilla de chat ni instrucciones definidas.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no; solo ingles segun los metadatos del Hub y la model card.
- Capacidades especiales (modo think, vision, audio): no disponibles.

## Casos de uso

- Autocompletado local en aplicaciones de escritorio y editores: con 348M parametros y pesos en GGUF, el modelo cabe en memoria de CPU y puede completar frases o parrafos en un editor con 2048 tokens de contexto, sin depender de servicios en la nube ni de GPUs dedicadas.
- Generacion de texto en entornos sin GPU: gracias al formato GGUF publicado, permite inferencia en CPU en equipos de desarrollo o portatiles, util para prototipos de texto y pruebas de integracion.
- Base para ajuste fino supervisado (SFT): al ser un modelo base sin tuning, sirve como punto de partida barato para tareas especificas de dominio en ingles, como clasificacion mediante prompts de completacion o generacion de respuestas cortas.
- Investigacion sobre entrenamiento en precision reducida: su historial de RMSNorm congelada y las metricas de |w - 1| publicadas lo hacen directamente util para reproducir problemas de precision bf16/fp16 y para validar estrategias de copias maestras en fp32.
- Filtrado y puntuacion de corpus en pipelines pequenos: en evaluacion 0-shot con log-likelihood (por ejemplo, con el arnes lm-eval) puede usarse para puntuar continuaciones y filtrar muestras de bajo coste.
- Evaluacion comparativa de modelos pequenos: se ha publicado con un arnes y unas condiciones comparables a los modelos 100M V3 base y Supra2-100M-Base, lo que lo hace adecuado como referencia reproducible en estudios de escalado de SLM.
- Generacion de texto en ingles para prototipos de chatbots con plantilla simple: poder completar en few-shot hasta 2048 tokens permite construir demos de pregunta-respuesta sin ajuste adicional, siempre que se asuma que no hay alineamiento instruccional.

## Benchmarks y rendimiento

Resultados publicados por el autor con EleutherAI `lm-eval-harness`, 0-shot, conjuntos de test completos. Se usa `acc_norm` para HellaSwag, ARC, OpenBookQA y PIQA, y `acc` para WinoGrande y MMLU.

| Benchmark | 350M V3 base | 100M V3 base | Supra2-100M-Base |
|---|:--:|:--:|:--:|
| ARC-Easy | 56,6 | 54,7 | 47,8 |
| ARC-Easy (acc bruto) | 62,2 | 58,6 | 54,3 |
| ARC-Challenge | 33,3 | 30,1 | 24,8 |
| ARC-Challenge (acc bruto) | 30,4 | 26,6 | 22,4 |
| HellaSwag | 35,9 | 32,6 | 36,0 |
| HellaSwag (acc bruto) | 31,6 | 30,0 | 31,7 |
| OpenBookQA | 34,6 | 34,0 | 32,0 |
| OpenBookQA (acc bruto) | 23,6 | 22,6 | 19,0 |
| PIQA | 67,0 | 66,2 | 65,5 |
| PIQA (acc bruto) | 65,8 | 65,7 | 65,4 |
| WinoGrande | 51,5 | 53,0 | 50,7 |
| MMLU | 23,8 | 25,0 | 23,3 |
| Media | 43,2 | 42,2 | 40,0 |

Conviene senalar dos advertencias metodologicas declaradas por el autor. Primero, la mezcla final incluye dos conjuntos construidos a partir de particiones de entrenamiento oficiales de benchmarks (`sci-qa-train`, 0,5%, con SciQ, ARC y OpenBookQA train; `hellaswag-train`, 1,2%, con HellaSwag y SWAG train), de modo que las ventajas en ARC, OpenBookQA y HellaSwag no son una comparacion de receta estrictamente equivalente con el 100M V3 base. Segundo, no se han publicado resultados de HumanEval, GSM8K, MBPP ni otros benchmarks de codigo o matematicas.

## Requisitos de hardware

- VRAM estimada en fp16/bf16 para inferencia: alrededor de 0,7 GB para los pesos (348M parametros x 2 bytes) mas la memoria de activaciones y clave/valor, que con 2048 tokens de contexto es pequena; en la practica es viable en cualquier GPU con 1-2 GB libres.
- VRAM estimada cuantizado: en 8 bits, aproximadamente 0,35 GB solo para pesos; en 4 bits, alrededor de 0,18 GB. Los archivos concretos GGUF publicados no se detallan en la informacion disponible.
- GPU recomendadas: cualquier GPU moderna de consumo sirve; no se han publicado medidas de latencia ni throughput por modelo de GPU. El autor entreno en 8x RTX 5090 y 2x Tesla V100 de 16 GB, ambos muy por encima de lo necesario para inferencia.
- Cabida en GPU de consumo: si, en practicamente todas (RTX 3060, RTX 4060, RTX 4090 y anteriores), y tambien en CPU mediante GGUF.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp y Ollama/GUI compatibles con GGUF; los metadatos del Hub indican compatibilidad con text-generation-inference y endpoints. vLLM y TGI son tecnicamente posibles, aunque no hay configuracion publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en benchmarks | Licencia | Formatos |
|---|---|---|---|---|---|
| TinyBrainBot 350M V3 base | ~348M | 2048 | 43,2 (7 benchmark, lm-eval 0-shot) | Apache 2.0 | safetensors, GGUF |
| TinyBrainBot 100M V3 base | no disponible en la ficha | no disponible | 42,2 | no disponible | no disponible |
| Supra2-100M-Base | no disponible en la ficha | no disponible | 40,0 | no disponible | no disponible |
| Modelos base de 360M del ecosistema mas amplio (por ejemplo la familia GPT-2 de 355M) | ~355M | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

La comparativa se limita a los dos modelos de la familia con resultados publicados en la model card. En el resto de terrigenos de talla similar de otros autores no hay datos de evaluacion en la informacion proporcionada que permitan una comparacion homogenea.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones de forma fiable ni mantiene formato de conversacion; los metadatos lo etiquetan como `conversational`, pero la model card indica explicitamente que no hay instruction tuning.
- Idioma: solo ingles. No se garantiza cualidad en castellano u otros idiomas.
- Contexto limitado a 2048 tokens: inadecuado para documentos largos, recuperacion aumentada con muchas muestras o dialogos extensos.
- Riesgo de alucinacion alto: con 348M parametros y 22,7B tokens, el conocimiento factual es muy limitado; la media de MMLU es 23,8 y WinoGrande 51,5, por encima del azar pero lejos de un uso fiable.
- Datos de benchmark en la mezcla: `sci-qa-train` y `hellaswag-train` provienen de particiones de entrenamiento de benchmarks oficiales, lo que puede inflar las puntuaciones en ARC, OpenBookQA y HellaSwag frente a modelos entrenados sin esos datos.
- Normas RMSNorm casi constantes: la media de |w - 1| es 0,017 frente a ~0,695 en modelos sanos, asi que el modelo no dispone de escalado por canal aprendido; puede comportarse de forma distinta a lo esperado al ajustarlo o combinarlo con tecnicas que asuman normalizacion entrenada.
- Licencia Apache 2.0: permite uso comercial y modificacion, con la obligacion habitual de conservar avisos y declarar cambios. Conviene revisar la procedencia de las fuentes de datos (FineWeb-Edu, Cosmopedia, The Stack smol y otras) para usos sujetos a restricciones adicionales de sus respectivos origenes, aunque esto no modifica la licencia del modelo.
- Madurez del repositorio: creado y actualizado el 31 de diciembre de 2026, con cero descargas y cero derechos, sin plantilla de chat, sin datos de latencia y sin guia de despliegue detallada. En produccion deberia tratarse como un modelo experimental.
- No publicados: resultados de generacion de codigo (HumanEval, MBPP), matematicas (GSM8K), verdad documental o seguridad. Tampoco se detallan los sesgos del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/nkthebass__tinybrainbot-350mV3-base
- No se han encontrado otros enlaces en la busqueda web (paper, blog, repositorio o demo) para este modelo.
