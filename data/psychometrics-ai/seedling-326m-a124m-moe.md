# psychometrics-ai/seedling-326m-a124m-moe

## Resumen

Seedling 326M-A124M MoE es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por psychometrics-ai, disenado como parte de una suite controlada para investigacion psicometrica sobre arquitecturas de modelos de lenguaje. Cuenta con 326,6 millones de parametros totales, de los cuales 124,8 millones estan activos por token, y una ventana de contexto de 1.024 tokens.

El modelo emplea una arquitectura decoder de estilo Llama con atencion de queries agrupadas (GQA), embeddings posicionales rotatorios (RoPE), RMSNorm y SwiGLU. Cada capa enruta cada token a dos de ocho expertos. Se entreno sobre 20.000 millones de tokens mezclados a partes iguales entre FineWeb y FineWeb-Edu, con el mismo orden, tokenizador y semilla aleatoria (1974) que el resto de modelos de la suite Seedling, lo que permite comparaciones controladas entre arquitecturas.

Es relevante ahora porque ofrece checkpoints intermedios a lo largo del entrenamiento (desde inicializacion hasta 20B tokens) y datos detallados de validacion, lo que facilita estudiar la emergencia de capacidades durante el pretraining. No es un modelo instruido ni orientado a produccion general, sino una herramienta de investigacion con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Llama con MoE (mezcla de expertos) |
| Parametros totales | 326.560.512 (326,6M) |
| Parametros activos | 124,8M por token |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas del decoder | 12 |
| Dimensiones de embedding | 768 |
| Cabezas de atencion | 12 |
| Cabezas key/value | 4 |
| Expertos por capa | 8 (2 activos por token) |
| Tokenizador | BPE a nivel de byte entrenado en OpenWebText |
| Tamano del repo | 15,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de 12 capas con dimensiones de embedding de 768, 12 cabezas de atencion y 4 cabezas key/value (atencion de queries agrupadas). Utiliza embeddings posicionales rotatorios, RMSNorm y activacion SwiGLU. La capa MoE enruta cada token a dos de ocho expertos, resultando en aproximadamente 124,8 millones de parametros activos de los 326,6 millones totales.

El entrenamiento consumo 20.000 millones de tokens mezclados al 50% entre FineWeb y FineWeb-Edu (ambos bajo licencia ODC-By 1.0). Se realizaron 76.293 pasos de 262.144 tokens cada uno. Se uso el optimizador AdamW con weight decay de 0,1 y betas de 0,9 y 0,95; la tasa de aprendizaje subio linealmente hasta 0,0006 durante 200 pasos y luego siguio un schedule coseno hasta 0,00006. El entrenamiento se ejecuto en 1 GPU NVIDIA H100 80GB HBM3 durante 27,10 horas, con un coste estimado de 119,80 USD (119,80 dolares, excluyendo almacenamiento y benchmarks separados). No se menciona RLHF ni DPO; es un modelo exclusivamente preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y continuacion de secuencias (97,0% de acierto en "next in a sequence").
- Comprension gramatical segun BLiMP (80,7% de precision).
- Sentido fisico y fisica intuitiva (68,8% en PIQA).
- Conocimiento cientifico basico (53,6% en ARC-Easy).
- Capacidad limitada de matematicas y aritmetica (11,7% en matematicas graduadas escritas, 38,3% en opcion multiple).
- Modelo exclusivamente preentrenado: sin instruction tuning, sin tool calling, sin soporte de agentes ni function calling documentado.
- Soporte de checkpoints intermedios para estudiar la evolucion de capacidades durante el entrenamiento.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion psicometrica comparada: la suite Seedling esta disenada para estudiar cuando emergen patrones de respuesta a items de tests psicologicos durante el pretraining y como varian entre arquitecturas. Este checkpoint concreto permite comparar la arquitectura MoE frente a modelos densos de la misma suite con identico presupuesto de entrenamiento (20B tokens, misma semilla 1974).
- Estudio de la dinamica de entrenamiento: los 11 checkpoints disponibles (desde inicializacion hasta 20B tokens) permiten trazar curvas de aprendizaje y analizar la evolucion de comportamientos a lo largo del entrenamiento, algo inusual en modelos publicados.
- Evaluacion de arquitecturas MoE a pequena escala: con 326M parametros totales y 124,8M activos, sirve como banco de pruebas para tecnicas de enrutamiento de expertos, analisis de especializacion de expertos y comparacion de eficiencia computacional frente a modelos densos equivalentes.
- Prototipado de pipelines de evaluacion de modelos: por su tamano reducido y su licencia MIT, puede desplegarse en CPU o GPU de consumo para validar metodologias de evaluacion (perplejidad, bits per byte, benchmarks de cero y pocos ejemplos) antes de escalar a modelos mayores.
- Analisis de magnitudes de benchmarks en modelos pequenos: permite obtener referencias de rendimiento en WikiText-2 (0,907 bits per byte), LAMBADA (37,6%), HellaSwag (44,8%) y otros, utiles como linea base para investigaciones sobre scaling y arquitecturas.
- Docencia e investigacion sobre MoE: el modelo y su documentacion detallada de hiperparametros, coste de entrenamiento y verificacion de checkpoints lo hacen adecuado como material didactico para explicar el funcionamiento de mezclas de expertos.
- Generacion de texto exploratoria en ingles: pese a no estar instruido, puede usarse para continuacion de texto y generacion libre en tareas de investigacion con prompts simples, siempre consciente de la calidad limitada.

## Benchmarks y rendimiento

Resultados reportados en la model card (rama `best`, paso 76.250):

| Tarea | Shots | Items | Precision |
|---|---|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 11,7% |
| Matematicas graduadas, opcion multiple | 3 | 60 | 38,3% |
| Siguiente en una secuencia | 3 | 33 | 97,0% |
| Siguiente primo | 3 | 21 | 14,3% |
| Gramatica (BLiMP) | 0 | 3.350 | 80,7% |
| Ultima palabra (LAMBADA) | 0 | 500 | 37,6% |
| Final de historia (HellaSwag) | 0 | 500 | 44,8% |
| Sentido fisico (PIQA) | 0 | 500 | 68,8% |
| Ciencia (ARC-Easy) | 0 | 500 | 53,6% |

| Metrica | Valor |
|---|---|
| Perdida de validacion (paso final) | 2,995 |
| Perplejidad de validacion (paso final) | 19,978 |
| WikiText-2 bits per byte (zero-shot) | 0,907 |
| Perdida de validacion (mejor paso 76.250) | 2,994 |
| Perplejidad de validacion (mejor paso 76.250) | 19,975 |

La model card incluye una figura comparativa con dos tamanos de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas de precision, pero los valores numericos de esa comparativa no estan disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 326,6M parametros en float32 se requieren aproximadamente 1,3 GB; en float16/bfloat16 unos 0,65 GB; en cuantizacion de 8 bits unos 0,33 GB y en 4 bits unos 0,17 GB. Los tipos de cuantizacion concretos soportados no estan documentados en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en precision media; una RTX 4090, A100 o H100 lo ejecutan sin problema y permiten procesar lotes grandes.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU, dado que el repo indica verificacion con Transformers 5.12.0 en CPU.
- Opciones de despliegue: Transformers (la libreria indicada por el autor), text-generation-inference (tag presente), endpoints compatibles. No se documenta explicitamente soporte para vLLM, llama.cpp, Ollama ni TGI, aunque el tag de TGI sugiere compatibilidad.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El coste de entrenamiento reportado (27,10 horas en H100 80GB) corresponde al entrenamiento, no a inferencia.
- El tamano del repo es de 15,7 GB, sustancialmente mayor que el de un unico checkpoint, debido a los 11 checkpoints y a la rama de estado de entrenamiento.

## Comparativa con modelos similares

La model card menciona una comparativa con seis modelos abiertos: dos tamanos de GPT-2, dos de SmolLM2 y dos de Pythia, evaluados en WikiText-2 y nueve pruebas de precision. Sin embargo, los valores numericos concretos de esa comparativa no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Seedling 326M-A124M MoE | 326,6M totales / 124,8M activos | 1.024 tokens | MIT | Hugging Face |
| GPT-2 | No disponible en la informacion | No disponible | No disponible | No disponible |
| SmolLM2 | No disponible en la informacion | No disponible | No disponible | No disponible |
| Pythia | No disponible en la informacion | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado sin instruction tuning: no sigue instrucciones de forma fiable y puede generar texto inexacto o sesgado.
- Ventana de contexto muy limitada (1.024 tokens), lo que restringe tareas que requieran contexto largo.
- Solo soporta ingles.
- Rendimiento bajo en matematicas y aritmetica (0,0% en la tabla del 9, 11,7% en matematicas escritas), lo que lo hace inadecuado para tareas cuantitativas.
- Los resultados en tareas de comprension son modestos (LAMBADA 37,6%, HellaSwag 44,8%).
- Las respuestas del modelo no establecen que posea rasgos psicologicos humanos y no ha sido validado para evaluar personas, segun el propio autor.
- El modelo esta pensado para investigacion psicometrica y comparacion de arquitecturas, no para despliegue en produccion en aplicaciones de cara al usuario.
- Aunque la licencia MIT permite uso comercial, la ausencia de instruction tuning y el bajo rendimiento en tareas practicas limitan su utilidad fuera de investigacion.
- Riesgo de alucinacion presente como en cualquier modelo preentrenado de este tamano; no se han publicado evaluaciones especificas de sesgo o seguridad.
- La comparativa con modelos similares solo esta disponible en forma de figura; no se proporcionan cifras numericas para contrastar directamente.
- Los tipos de cuantizacion soportados no estan documentados explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe
- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-training
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebText Corpus: http://Skylion007.github.io/OpenWebTextCorpus
- Psicometrics.ai: https://psychometrics.ai/
- Paper de referencia (arXiv 2406.17557): https://arxiv.org/abs/2406.17557
