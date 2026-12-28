# psychometrics-ai/seedling-326m-a124m-moe-seed2012

## Resumen

Seedling 326M-A124M MoE (seed 2012) es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos disenados para investigacion psicometrica comparativa de arquitecturas. Todos los modelos de la suite se entrenaron con exactamente los mismos 20.000 millones de tokens, en el mismo orden y con el mismo tokenizador, variando unicamente la arquitectura o, en este caso, la semilla aleatoria de inicializacion de los pesos.

El modelo cuenta con 326,6 millones de parametros totales, de los cuales 124,8 millones estan activos por token, gracias a un enrutamiento que dirige cada token a dos de ocho expertos en cada capa. Su longitud de contexto es de 1.024 tokens y esta orientado exclusivamente al idioma ingles.

Su relevancia radica en el caracter controlado del entrenamiento: al compartir datos, orden, tokenizador e hiperparametros con los otros modelos de la suite, permite estudiar el efecto de la semilla de inicializacion sobre el comportamiento del modelo a lo largo del entrenamiento, con 87 checkpoints retenidos desde la inicializacion hasta los 20.000 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama con MoE (2 de 8 expertos por token) |
| Parametros totales | 326.560.512 (326,6M) |
| Parametros activos | 124,8M |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

Detalles arquitectonicos adicionales:

| Caracteristica | Valor |
|---|---:|
| Capas del decoder | 12 |
| Dimensiones de embedding | 768 |
| Cabezas de atencion | 12 |
| Cabezas key/value | 4 |
| Tokenizador | BPE a nivel de byte (entrenado en OpenWebText) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer estilo Llama que emplea atencion con query agrupadas (GQA, 12 cabezas de atencion y 4 de key/value), embeddings posicionales rotatorios (RoPE), RMSNorm y activacion SwiGLU. La innovacion principal es la capa MoE: cada capa enruta cada token a dos de ocho expertos, lo que reduce los parametros activos por token a aproximadamente 124,8 millones frente a los 326,6 millones totales.

El entrenamiento utilizo una mezcla a partes iguales de FineWeb y FineWeb-Edu (ambos bajo licencia ODC-By 1.0), con un total de 20.000 millones de tokens en 76.293 pasos de 262.144 tokens cada uno. Se optimizo con AdamW (weight decay 0,1; betas 0,9 y 0,95), con una tasa de aprendizaje que subio linealmente hasta 0,0006 en 200 pasos y luego siguio un decaimiento coseno hasta 0,00006. El entrenamiento se ejecuto en una unica NVIDIA H100 80GB HBM3 durante 27,76 horas, con un coste estimado de 121,89 USD (117,41 USD correspondientes solo a los pasos de entrenamiento). El modelo final reporta una perdida de validacion de 2,990 y una perplejidad de validacion de 19,878.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico de secuencias y patrones (90,9% de acierto en "siguiente en una secuencia").
- Comprension gramatical en ingles (80,4% en BLiMP).
- Sentido fisico comun y sentido comun (67,6% en PIQA, 47,4% en HellaSwag).
- Conocimiento cientifico basico (49,8% en ARC-Easy).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion psicometrica de modelos de lenguaje: el modelo forma parte de una suite controlada con 87 checkpoints que permiten estudiar como evolucionan las habilidades del modelo durante el entrenamiento y como la semilla de inicializacion afecta al resultado final. Es el uso principal para el que fue disenado.
- Estudio de la dinamica de entrenamiento: los checkpoints intermedios (desde `step1` hasta `20B`) permiten trazar curvas de aprendizaje, analizar fases de transicion y comparar con los otros modelos de la suite (semillas 1974, 2015 y 2026).
- Experimentos de replicabilidad: al existir cuatro modelos identicos salvo por la semilla, se puede medir la varianza de resultados de benchmarks debida unicamente a la inicializacion.
- Investigacion educativa sobre arquitecturas MoE: su tamano reducido (326,6M totales, 124,8M activos) permite estudiar el comportamiento de mezclas de expertos en un entorno de coste de entrenamiento de ~122 USD en una sola GPU.
- Prototipado de pipelines de generacion de texto en ingles: con licencia MIT y pesos en safetensors, se puede integrar en transformers para experimentos de continuacion de texto y evaluacion de perplejidad.
- Base para experimentos de ajuste fino y continuacion de entrenamiento: el repositorio hermano `seedling-326m-a124m-moe-seed2012-training` proporciona el estado final del entrenamiento para reanudarlo.
- Evaluacion de metricas de bajo nivel: util como referencia para medir bits per byte en WikiText-2 (0,908) y perplejidad en tareas de modelado del lenguaje.

## Benchmarks y rendimiento

Resultados publicados en la model card (rama `best`, paso 76.000, 293 pasos antes de `20B`). Se reporta accuracy (mayor es mejor):

| Tarea | Shots | Items | Resultado |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 10,0% |
| Matematicas graduadas, opciones | 3 | 60 | 35,0% |
| Siguiente en una secuencia | 3 | 33 | 90,9% |
| Siguiente primo | 3 | 21 | 14,3% |
| Gramatica (BLiMP) | 0 | 3.350 | 80,4% |
| Ultima palabra (LAMBADA) | 0 | 500 | 36,8% |
| Final de historia (HellaSwag) | 0 | 500 | 47,4% |
| Sentido fisico (PIQA) | 0 | 500 | 67,6% |
| Ciencia (ARC-Easy) | 0 | 500 | 49,8% |

Metricas adicionales del modelo final y del checkpoint `best`:

| Metrica | Valor |
|---|---:|
| Perdida de validacion (final) | 2,990 |
| Perplejidad de validacion (final) | 19,878 |
| WikiText-2 bits per byte (best, zero-shot) | 0,908 |

Notas de evaluacion indicadas por el autor: BLiMP cubre 50 pares de frases por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items; HellaSwag cubre solo ActivityNet; HellaSwag y PIQA usan accuracy normalizada por longitud. La model card no incluye la tabla comparativa con modelos similares (aparece truncada en la informacion disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 326,6M parametros en fp32 se estiman aproximadamente 1,3 GB de pesos, y en fp16/bf16 aproximadamente 0,65 GB, mas el overhead de activaciones y cache KV (contexto de 1.024 tokens).
- GPU recomendadas por el autor para entrenamiento: 1 x NVIDIA H100 80GB HBM3 (27,76 horas). Para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: si, por el tamano del modelo es apto para GPU de consumo, aunque el fabricante no publica requisitos concretos.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`, `AutoTokenizer`); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de inferencia. Otras opciones (vLLM, llama.cpp, Ollama) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card menciona una seccion de comparacion con modelos similares ("Comparison with si..."), pero aparece truncada en la informacion disponible y no se dispone de sus datos. Se compara a continuacion con los otros modelos de la suite Seedling, que comparten datos, orden de entrenamiento, tokenizador e hiperparametros:

| Modelo | Parametros | Contexto | Seed | Checkpoints | Licencia |
|---|---|---:|---:|---:|---|
| seedling-326m-a124m-moe-seed2012 (este) | 326,6M totales / 124,8M activos | 1.024 | 2012 | 87 | MIT |
| seedling-326m-a124m-moe (seed 1974) | 326,6M totales / 124,8M activos | 1.024 | 1974 | 11 | MIT |
| seedling-326m-a124m-moe-seed2015 | 326,6M totales / 124,8M activos | 1.024 | 2015 | 87 | MIT |
| seedling-326m-a124m-moe-seed2026 | 326,6M totales / 124,8M activos | 1.024 | 2026 | 87 | MIT |

Comparacion con modelos de terceros de categoria similar (mismo tamano o tarea): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion psicometrica: su proposito es el estudio controlado de arquitecturas y semillas, no el despliegue en produccion.
- Solo ingles: no soporta otros idiomas.
- Contexto corto: 1.024 tokens, insuficiente para conversaciones largas, documentos extensos o razonamiento multi-paso.
- Rendimiento debil en matematicas y conocimiento: 0,0% en la tabla del 9, 10,0% en matematicas escritas, 14,3% en el siguiente primo y 36,8% en LAMBADA.
- Alto riesgo de alucinacion: el modelo se entreno con 20.000 millones de tokens sin etapas de RLHF o DPO documentadas, por lo que no esta alineado y puede generar contenido factualmente incorrecto.
- Sesgos: no se documentan analisis de sesgos; al entrenarse sobre FineWeb y FineWeb-Edu cabe esperar los sesgos propios de datos web, aunque no hay cuantificacion publicada.
- No hay soporte documentado de tool calling, agentes ni modo think.
- Licencia MIT: permisiva para uso comercial e investigacion, pero sin garantia del autor; conviene citar el modelo y el paper asociado en trabajos derivados.
- El repositorio ocupa 115,0 GB debido a los 87 checkpoints en ramas, por lo que descargar el repo completo es muy costoso; conviene descargar solo la revision o rama necesaria.
- No se han publicado datos de cuantizacion ni de latencia/throughput, por lo que conviene validar el comportamiento en produccion antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2012
- Estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2012-training
- Modelo de la suite (seed 1974): https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe
- Modelo de la suite (seed 2015): https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2015
- Modelo de la suite (seed 2026): https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2026
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Paper citado (arXiv 2406.17557): https://arxiv.org/abs/2406.17557
