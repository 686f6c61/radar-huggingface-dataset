# uchicagobooth/SWE-Decision-Routing-Soft-CE

## Resumen

SWE-Decision Routing (Soft CE) es un conjunto de cabezas de proyeccion entrenadas sobre embeddings congelados de CLM-v0.1-8B (derivado de Qwen3-8B) para la tarea de enrutamiento del benchmark SWE-Decision. Lo desarrollan Giulio Frey y Kawin Ethayarajh (University of Chicago) y se publica bajo licencia Apache 2.0. No es un modelo generativo: es un modulo de decision que, dado un estado (entorno y objetivo) y una lista ordenada de opciones, devuelve una distribucion de probabilidad sobre esas opciones.

El repositorio contiene 42 checkpoints (14 escalas de entrenamiento x 3 semillas: 11, 22 y 33), cada uno de aproximadamente 75,6 MB, con dos cabezas de proyeccion y un parametro escalar de escala de logits. El checkpoint por defecto es el entrenado con el conjunto completo (3.441.674 ejemplos) y semilla 11. La relevancia actual reside en su enfoque de calibracion: el objetivo de entropia cruzada contra distribuciones de un ensamblado produce probabilidades bien calibradas (ECE relativo al objetivo de 0,62% en el checkpoint completo) y un rendimiento que escala de forma monotona con el numero de ejemplos de entrenamiento, de 55,97% a 71,83% de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de proyeccion MLP (profundidad 3, anchura 1.536, GELU, LayerNorm oculta, proyeccion a 512 dimensiones) sobre embeddings congelados de Qwen3-8B |
| Parametros totales | 18.887.680 (cabezas de proyeccion y escala de logits; el encoder de 8B se carga aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por cadena codificada (limite del encoder, sin truncamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el encoder se usa en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un fichero por checkpoint; 42 checkpoints en total) |

## Arquitectura y entrenamiento

El modelo no entrena el encoder: congela Qwen/Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`, pesos en bfloat16, atencion SDPA, configuracion posicional original sin escalado RoPE) y entrena dos cabezas de proyeccion sobre sus embeddings. Las cabezas reciben vectores de 4.096 dimensiones, tienen anchura 1.536, profundidad 3, activacion GELU, LayerNorm oculta y proyeccion final a 512 dimensiones; se inicializan desde CLM-v0.1-8B. El pipeline exacto de embeddings: concatenar `env` y `objective` con dos saltos de linea tras eliminar espacios externos, codificar cada opcion de forma independiente sin plantilla de chat ni IDs, sin tokens especiales anadidos y sin truncamiento, aplicar padding a la derecha, hacer pooling del ultimo token no relleno, convertir a float32, normalizar L2, aplicar la cabeza correspondiente, volver a normalizar L2 y calcular `exp(logit_scale).clamp(max=100) x similitud coseno`, seguido de softmax sobre las opciones en su orden almacenado.

El objetivo de entrenamiento es entropia cruzada contra las distribuciones de probabilidad de un ensamblado (`target`), de ahi el sufijo Soft CE. La seleccion de checkpoint se hace por entropia cruzada de validacion de cada objetivo. Se entrenaron 14 escalas de datos (de 500 a 3.441.674 ejemplos) con tres semillas cada una, lo que permite analizar el escalado y la varianza entre semillas. El conjunto de datos es uchicagobooth/SWE-Decision, con esquema de `env`, `objective` y `options`.

## Capacidades

- Clasificacion y enrutamiento entre opciones: devuelve un diccionario opcion-a-probabilidad y el ID de la opcion predicha.
- Calibracion de probabilidades: ECE relativo al objetivo de 0,62% en el checkpoint completo, con 15 bins de igual recuento por semilla.
- Reutilizacion de embeddings: los mismos vectores de estado y opcion pueden compartirse entre los 42 checkpoints sin recalcular.
- Soporte de banco de opciones compartido (`[options, 4096]`) ademas de vectores por ejemplo.
- Procesamiento por lotes con padding a la derecha y pooling del ultimo token no relleno.
- Interfaz Python (`DecisionModel`, `FrozenEncoder`) y script CLI con soporte de JSON y JSONL.
- Prueba de humo sin descargar el encoder (`--self-test --device cpu`) con vectores sinteticos y probabilidades esperadas para cada checkpoint.
- No es un modelo generativo: no produce texto, codigo ni razonamiento libre; su salida es una distribucion sobre opciones.

## Casos de uso

- Enrutamiento de decisiones en agentes de software: dado un entorno de repositorio y un objetivo, elegir entre opciones candidatas (por ejemplo, que accion tomar o que parche aplicar) con probabilidades calibradas que permiten fijar umbrales de confianza.
- Seleccion de checkpoint segun presupuesto de datos: las 14 escalas permiten escoger un modelo entrenado con 8.000 o 32.000 ejemplos si el dominio dispone de pocos datos etiquetados, aceptando la perdida de precision correspondiente (63,76% o 66,37% frente a 71,83%).
- Analisis de escalado y varianza: las tres semillas por escala permiten estimar la incertidumbre del enrutador y decidir si merece la pena anadir mas datos antes de desplegar.
- Filtrado previo en pipelines de evaluacion: usar las probabilidades para descartar opciones con baja probabilidad antes de invocar un modelo generativo costoso, reduciendo el numero de llamadas.
- Investigacion en calibracion: el objetivo de entropia cruzada contra un ensamblado sirve como referencia para comparar metodos de calibracion (ECE, entropia cruzada en bits) en tareas de decision con opciones multiples.
- Deteccion de casos ambiguos: cuando la distribucion de salida es casi uniforme, el sistema puede derivar la decision a revision humana o a un modelo mayor, aprovechando la calibracion del checkpoint.
- Reutilizacion de embeddings en produccion: calcular una vez los vectores de estado y opciones con Qwen3-8B y evaluar varios checkpoints o semillas sobre los mismos vectores, sin coste adicional de encoding.

## Benchmarks y rendimiento

Medias de tres semillas sobre los objetivos de test publicados. La precision se mide contra `gold_label`; la entropia cruzada de test puntua `target`. El ECE relativo al objetivo usa 15 bins de igual recuento por semilla.

| Ejemplos de entrenamiento | Precision en test | Entropia cruzada en test (bits) | ECE relativo al objetivo |
|---:|---:|---:|---:|
| 500 | 55,97% | 1,6206 | 3,89% |
| 1.000 | 57,98% | 1,6054 | 2,81% |
| 2.000 | 60,42% | 1,5902 | 1,96% |
| 4.000 | 62,11% | 1,5800 | 1,10% |
| 8.000 | 63,76% | 1,5721 | 0,98% |
| 16.000 | 64,98% | 1,5653 | 0,75% |
| 32.000 | 66,37% | 1,5593 | 0,68% |
| 64.000 | 67,16% | 1,5539 | 0,81% |
| 128.000 | 68,07% | 1,5490 | 0,61% |
| 256.000 | 69,06% | 1,5438 | 0,63% |
| 512.000 | 69,98% | 1,5386 | 0,65% |
| 1.024.000 | 70,78% | 1,5337 | 0,59% |
| 2.048.000 | 71,13% | 1,5286 | 0,60% |
| 3.441.674 | 71,83% | 1,5252 | 0,62% |

Los resultados por semilla estan en `results.csv` y `checkpoints.json` registra cada tamano de entrenamiento, semilla, epoca seleccionada, metricas y checksum del fichero. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para las cabezas: aproximadamente 75,6 MB por checkpoint en safetensors; el coste dominante es el encoder.
- Encoder Qwen3-8B en bfloat16: alrededor de 16 GB de VRAM para los pesos, mas memoria para activaciones segun la longitud de las cadenas (hasta 32.768 tokens por cadena).
- GPU recomendadas: A100 40GB o H100 para encoding con cadenas largas; RTX 4090 (24 GB) es suficiente para el encoder en bfloat16 con cadenas moderadas.
- Ejecucion solo de cabezas: posible en CPU con `--self-test --device cpu` usando vectores sinteticos; con embeddings precalculados, las cabezas caben en cualquier GPU consumer o incluso en CPU.
- Despliegue: el repositorio proporciona `inference.py` con interfaz Python y CLI; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no son aplicables al tratarse de cabezas de proyeccion y no de un modelo generativo.
- Latencia y throughput: no disponibles. El cuello de botella es el encoding con Qwen3-8B; las cabezas anaden un coste despreciable frente a este.
- Almacenamiento: el repositorio ocupa 3,2 GB, correspondientes a los 42 checkpoints y ficheros auxiliares; el encoder se descarga por separado.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo se apoya en Qwen/Qwen3-8B y en Contrastive-LM/CLM-v0.1-8B, pero no hay datos de rendimiento de otros enrutadores o cabezas de decision en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SWE-Decision Routing (Soft CE) | 18,9 M (cabezas) + encoder 8B | 32.768 tokens por cadena | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado en ingles; el rendimiento en otros idiomas no esta caracterizado.
- Dependencia fuerte del encoder: los resultados solo son validos si se reproduce exactamente la receta de embeddings (revision del tokenizer y del modelo, pooling del ultimo token no relleno, normalizacion L2, sin plantilla de chat, sin truncamiento). Cualquier desviacion invalida las probabilidades.
- Precision limitada: incluso con 3,44 millones de ejemplos, la precision en test es del 71,83%, por lo que no es adecuado como unico mecanismo de decision en tareas de alto riesgo.
- No es generativo: no puede explicar sus decisiones ni generar texto; solo devuelve probabilidades sobre opciones predefinidas.
- Orden de las opciones: el softmax se aplica sobre las opciones en su orden almacenado, de modo que el orden forma parte de la entrada y debe mantenerse consistente.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero si de sobreconfianza en opciones fuera de distribucion; la calibracion reportada es frente a las distribuciones objetivo del conjunto SWE-Decision, no frente a datos arbitrarios.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el encoder base Qwen3-8B y CLM-v0.1-8B tienen sus propias condiciones que deben verificarse por separado.
- Checkpoints pequenos: las escalas bajas (500 a 4.000 ejemplos) muestran precision entre 55,97% y 62,11% y ECE de hasta 3,89%; no son recomendables para produccion sin validacion en el dominio objetivo.
- El repositorio no incluye el encoder ni los embeddings del conjunto de datos; deben descargarse aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uchicagobooth/SWE-Decision-Routing-Soft-CE
- Conjunto de datos SWE-Decision: https://huggingface.co/datasets/uchicagobooth/SWE-Decision
- Esquema del conjunto de datos: https://huggingface.co/datasets/uchicagobooth/SWE-Decision#schema
- Proyecto Contrastive Language Models: https://contrastive-lm.notion.site/
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base CLM-v0.1-8B: https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
- Articulo (Mecha-nudges for Machines, NeurIPS 2026): https://openreview.net
