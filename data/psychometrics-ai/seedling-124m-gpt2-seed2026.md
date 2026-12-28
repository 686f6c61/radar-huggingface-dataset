# psychometrics-ai/seedling-124m-gpt2-seed2026

## Resumen

Seedling-124m-gpt2-seed2026 es un modelo de lenguaje decoder-only de tipo GPT-2 con 124,5 millones de parámetros, desarrollado por psychometrics-ai como parte de la suite Seedling, un conjunto de modelos disenados para investigacion psicometrica comparada. El modelo se entrena sobre 20.000 millones de tokens procedentes de FineWeb y FineWeb-Edu, con el mismo orden de datos y el mismo tokenizador que el resto de modelos de la suite, diferenciandose unicamente en la semilla aleatoria de inicializacion de pesos (2026).

La relevancia del modelo no reside en su rendimiento como asistente, sino en su valor como herramienta de investigacion: permite estudiar como emergen patrones de respuesta propios de tests psicometricos durante el preentrenamiento y como varian entre semillas y arquitecturas. Ademas, el repositorio conserva 87 checkpoints a lo largo del entrenamiento, lo que facilita analisis longitudinales del comportamiento del modelo. El checkpoint final alcanza una perdida de validacion de 3,160 y una perplejidad de 23,562.

Es un modelo exclusivamente preentrenado, sin ajuste por instrucciones, orientado a la investigacion y no al despliegue como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 con embeddings posicionales aprendidos y atencion multi-cabeza |
| Parametros totales | 124.475.904 (124,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion a realizar por el usuario) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (via Hugging Face transformers) |

Especificaciones adicionales de arquitectura:

| Caracteristica | Valor |
|---|---|
| Capas decoder | 12 |
| Dimension de embedding | 768 |
| Cabezas de atencion | 12 |
| Cabezas clave/valor | 12 |
| Tokenizador | BPE a nivel de byte, entrenado sobre OpenWebText |
| Checkpoints retenidos | 87 (desde inicializacion hasta 20B tokens) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: un decoder de 12 capas, dimension de embedding de 768, 12 cabezas de atencion (con 12 cabezas clave/valor, es decir, atencion multi-cabeza estandar sin agrupacion) y embeddings posicionales aprendidos. La longitud de contexto es de 1.024 tokens. El tokenizador, compartido por toda la suite Seedling, es un BPE a nivel de byte entrenado sobre OpenWebText.

El entrenamiento consumio 20.000 millones de tokens mezclados en proporciones iguales de FineWeb y FineWeb-Edu, ambos bajo licencia ODC-By 1.0. Se realizaron 76.293 pasos de 262.144 tokens cada uno, con el optimizador AdamW (weight decay 0,1; betas 0,9 y 0,95). La tasa de aprendizaje subio linealmente hasta 0,0006 en 200 pasos y despues siguio un esquema coseno hasta 0,00006. El entrenamiento se ejecuto en una unica NVIDIA A100-SXM4-80GB durante 30,44 horas registradas, con un coste estimado de 66,66 dolares en GPU (64,43 dolares correspondientes solo a los pasos de entrenamiento). No se aplico RLHF ni DPO: es un modelo puramente preentrenado.

La innovacion metodologica principal es el diseno controlado: cuatro modelos seedling-124m-gpt2 comparten datos, orden, tokenizador y configuracion, difiriendo solo en la semilla de inicializacion (1974, 2012, 2015 y 2026). Este modelo (semilla 2026) conserva 87 checkpoints distribuidos a lo largo del entrenamiento, lo que permite estudiar la evolucion del comportamiento del modelo token a token.

## Capacidades

- Generacion de texto autoregresiva en ingles, sin ajuste por instrucciones.
- Modelado de lenguaje y puntuacion de secuencias (perplejidad, bits por byte).
- Razonamiento basico de secuencias y completado de patrones (81,8% de acierto en "next in a sequence").
- Comprension gramatical limitada: 79,9% de precision en BLiMP.
- Conocimiento fisico y de sentido comun elemental: 65,8% en PIQA y 42,6% en HellaSwag.
- Capacidades matematicas muy limitadas: 0,0% en la tabla del 9, 13,3% en matematicas escritas y 35,0% en matematicas de opcion multiple.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (solo ingles).
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion psicometrica comparada: el modelo permite estudiar como emergen patrones de respuesta a items de tests psicologicos durante el preentrenamiento, comparando su comportamiento con el resto de modelos de la suite Seedling (misma arquitectura y datos, distintas semillas).
- Analisis longitudinal del entrenamiento: los 87 checkpoints permiten trazar la evolucion de metricas y comportamientos desde la inicializacion hasta los 20.000 millones de tokens, identificando fases de aprendizaje.
- Estudios de variabilidad por semilla: al comparar con seed2012, seed2015 y seed1974, se puede cuantificar cuanto de un comportamiento observado se debe a la inicializacion aleatoria frente a los datos o la arquitectura.
- Evaluacion de tecnicas de interpretabilidad: al ser un modelo pequeno (124,5M) y bien documentado, es adecuado para experimentos de analisis de activaciones, sondas y atribucion de caracteristicas con bajo coste computacional.
- Baseline para modelos de lenguaje en ingles de escala similar: sirve como referencia controlada frente a GPT-2 124M, Pythia-160M y SmolLM2-135M en tareas de modelado de lenguaje y benchmarks de sentido comun.
- Docencia e investigacion academica sobre preentrenamiento: su coste de entrenamiento documentado (66,66 dolares en GPU) y su configuracion conocida lo hacen util para replicar experimentos de entrenamiento a pequena escala.

## Benchmarks y rendimiento

Metricas del checkpoint final (20B):

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,160 |
| Perplejidad de validacion | 23,562 |
| WikiText-2 bits per byte (zero-shot, 62 articulos) | 0,959 (menor es mejor) |

Precision en tareas de evaluacion (mayor es mejor):

| Tarea | Shots | Items | Precision |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 13,3% |
| Matematicas graduadas, opcion multiple | 3 | 60 | 35,0% |
| Siguiente elemento de una secuencia | 3 | 33 | 81,8% |
| Siguiente numero primo | 3 | 21 | 19,0% |
| Gramatica (BLiMP) | 0 | 3.350 | 79,9% |
| Ultima palabra (LAMBADA) | 0 | 500 | 33,4% |
| Final de historia (HellaSwag) | 0 | 500 | 42,6% |
| Sentido fisico (PIQA) | 0 | 500 | 65,8% |
| Ciencia (ARC-Easy) | 0 | 500 | 53,6% |

Notas metodologicas: BLiMP cubre 50 pares de frases por subtest en 67 subtests. LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items. HellaSwag se limita a ActivityNet. HellaSwag y PIQA usan precision normalizada por longitud. La comparacion con seis modelos abiertos (dos tamanos cada uno de GPT-2, SmolLM2 y Pythia) se publica en una figura del repositorio, sin tabla numerica disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos mas overhead de activaciones y cache KV.
- VRAM estimada en FP16/BF16: aproximadamente 0,25 GB de pesos; cabe comodamente con el overhead del runtime.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,13 GB; en 4 bits, aproximadamente 0,07 GB.
- El modelo cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4070, RTX 4090) e incluso en CPU con suficiente RAM; tambien cabe en GPUs integradas con cuantizacion.
- Opciones de despliegue: transformers (nativo), text-generation-inference (compatible segun los tags del Hub), llama.cpp y Ollama si se convierte a GGUF (conversion no verificada en la informacion proporcionada), y vLLM (compatible en principio con arquitectura GPT-2, no verificado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| seedling-124m-gpt2-seed2026 | 124,5M | 1.024 | MIT | Hugging Face (transformers) |
| GPT-2 124M | 124M | 1.024 | MIT | Hugging Face (transformers) |
| Pythia-160M | 160M | 2.048 | Apache 2.0 | Hugging Face (transformers) |
| SmolLM2-135M | 135M | 2.048 | Apache 2.0 | Hugging Face (transformers) |

La comparacion de rendimiento concreto con estos modelos se presenta en una figura del repositorio ("benchmark-comparison.png") que compara seedling-124m-gpt2-seed2026 con dos tamanos cada uno de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve tests de precision. Los valores numericos de esa comparativa no estan disponibles en la informacion proporcionada. La principal diferencia frente a los alternativos es el proposito: los otros son modelos de proposito general, mientras que este forma parte de una suite experimental con semillas controladas y 87 checkpoints.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado, sin ajuste por instrucciones: no debe usarse como asistente conversacional ni para seguir instrucciones complejas.
- Riesgo alto de alucinacion: con 124,5M de parametros y 20B tokens, el conocimiento factual es muy limitado (33,4% en LAMBADA, 53,6% en ARC-Easy).
- Capacidades matematicas practicamente nulas (0,0% en la tabla del 9) y de razonamiento limitadas.
- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de contexto muy limitada (1.024 tokens), lo que restringe tareas que requieran contexto largo.
- Sesgos conocidos: al entrenarse sobre FineWeb y FineWeb-Edu, hereda los sesgos y la distribucion de esos corpus; no se han publicado analisis de sesgo especificos.
- Licencia MIT, permisiva para uso comercial, aunque el proposito declarado es la investigacion; los datasets de origen (FineWeb y FineWeb-Edu) estan bajo ODC-By 1.0 y requieren atribucion.
- En produccion, el modelo no es adecuado para tareas de generacion fiable sin ajuste previo; su valor esta en la investigacion controlada.
- No se ha verificado la compatibilidad con vLLM ni con formatos GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2026
- Checkpoint de continuacion de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2026-training
- Modelo con semilla 1974: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2
- Modelo con semilla 2012: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2012
- Modelo con semilla 2015: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-seed2015
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Paper de referencia (identificador arXiv en los tags, arXiv:2406.17557): https://arxiv.org/abs/2406.17557
