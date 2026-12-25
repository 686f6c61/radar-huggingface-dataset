# Sankar-2910/genz-translator

## Resumen
GenZ Translator es un modelo de lenguage compacto de 29.653.568 parametros desarrollado por Sankar-2910 y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito es traducir jerga de la Generacion Z y abreviaturas de internet al ingles estandar conversacional, conservando el significado, la emocion y el contexto originales. Es un modelo decoder-only de estilo Llama, con 7 capas, dimension oculta de 448 y una ventana de contexto muy limitada de 384 tokens.

Es relevante porque demuestra que un modelo de apenas 30 millones de parametros puede especializarse en una tarea concreta de traduccion de slang con latencia muy baja: la demostracion publicada en su model card reporta menos de 50 ms de latencia en un dispositivo movil con 4 GB de RAM en segundo plano. El tokenizador es un Byte-Level BPE personalizado con un vocabulario de 8.000 tokens, y el modelo se encuentra en su version v2, una segunda fase de fine-tuning continuado orientada a mejorar abreviaturas frecuentes y preguntas sobre significados.

No es un asistente generalista: la propia documentacion delimita su uso a frases cortas, mensajes de redes sociales y expresiones de internet, excluyendo conversacion general, razonamiento matematico, generacion de codigo o recuperacion de conocimiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un Transformer decoder-only de 7 capas con dimension oculta de 448, 7 cabezas de atencion y 7 cabezas KV (atencion multi-cabeza sin GQA), tamano intermedio de 1.792 y vocabulario de 8.000 tokens con un tokenizador Byte-Level BPE personalizado. Las embeddings de entrada y la cabeza de salida no comparten pesos (`tie_word_embeddings=False`). El framework es PyTorch/Transformers.

El fine-tuning se realizo sobre el dataset propio `Sankar-2910/genz-to-english`. La version v2 anade una etapa de ajuste continuado centrada en abreviaturas comunes (WYD, tbh, omw, ty, np), preguntas sobre significados de jerga y ejemplos curados de validacion. No se documenta en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La documentacion registra la evolucion de la perdida de validacion durante el ajuste: la perdida general pasa de 0,5268 a 0,5241, la curada de 1,3334 a 0,2168 y la combinada de 0,9301 a 0,3704; el conjunto de validacion curado contaba con solo 82 ejemplos.

## Capacidades
- Traduccion de jerga Gen Z y abreviaturas de internet (WYD, tbh, omw, ty, np) al ingles estandar.
- Reformulacion de mensajes informales y leyendas cortas de redes sociales preservando significado y tono.
- Respuesta a preguntas sobre el significado de expresiones de jerga (categoria "meaning questions" evaluada).
- Traduccion de parrafos cortos (evaluada en la categoria "paragraphs").
- Capacidad de passthrough: devolver la entrada sin modificar cuando no contiene jerga.
- Robustez ante entradas ruidosas y trastocadas (categoria "robustness").
- No soporta tool calling, function calling, agentes ni multi-step reasoning.
- No soporta vision, audio ni modo de razonamiento.
- Monolingue: solo ingles.

## Casos de uso
- Moderacion y normalizacion de contenido en foros y redes sociales: el modelo traduce mensajes llenos de abreviaturas a ingles claro para que moderadores humanos o sistemas de clasificacion downstream puedan revisarlos. Su context de 384 tokens es suficiente para mensajes individuales, y su tamano permite ejecutarlo en linea sin coste apreciable.
- Accesibilidad para hablantes no nativos o usuarios mayores: integrado en una app de mensajeria, convierte automaticamente expresiones como "omw" o "tbh" en ingles estandar. La demo de la model card muestra latencia inferior a 50 ms en un movil de 4 GB de RAM, lo que lo hace apto para traduccion en tiempo real.
- Analisis de sentimiento y encuestas de mercado: pipelines que procesan opiniones sociales pueden normalizar la jerga antes de aplicar clasificadores entrenados sobre lenguaje estandar, reduciendo el vocabulario fuera de distribucion.
- Generacion de datasets de traduccion: usando el modelo como etiquetador heredado (*teacher*) para sintetizar pares de slang-to-English y ampliar corpus de entrenamiento o evaluacion.
- Educacion lingüistica: aplicaciones para estudiantes de ingles que quieran entender expresiones informales; el modelo responde preguntas directas sobre significados (categoria evaluada al 100% en v2 con 11 ejemplos).
- Prototipado de despliegue en dispositivos: por su tamano (~30M parametros, 3,4 GB de repo aunque los pesos reales seran mucho menores en float16), es util como banco de pruebas para medir latencia, cuantizacion y despliegue con Transformers y TGI.
- Investigacion sobre modelos pequenos especializados: sirve de linea base para estudiar el efecto de fine-tuning continuado en tareas acotadas, dado que el autor publica curvas de perdida y comparativas v1/v2.

## Benchmarks y rendimiento
El autor publica dos evaluaciones propias. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Benchmark hecho a mano (pass rate por categoria):

| Categoria | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Overflow | 1 | 100% | 100% |
| Parrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservacion de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Slang | 34 | 91% | 88% |
| **Total categorias puntuadas** | — | **80,2%** | **92,4%** |

Benchmark sobre dataset held-out:

| Metrica | v1 | v2 (este modelo) |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Slang residual en la salida | 0,0% | 0,1% |
| Salidas tipo definicion | 0,1% | 0,0% |
| Latencia, batch de 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Perdida de validacion durante el fine-tuning v2:

| Metrica | Antes | Checkpoint seleccionado |
|---|---:|---:|
| Perdida general | 0,5268 | 0,5241 |
| Perdida curada | 1,3334 | 0,2168 |
| Perdida combinada | 0,9301 | 0,3704 |

## Requisitos de hardware
- VRAM estimada: para ~30M de parametros, el modelo en float32 ocupa aproximadamente 118 MB; en float16, unos 60 MB; en cuantizacion 4 bits, en torno a 15-20 MB (estimacion basada en el numero de parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer, incluso integradas; no requiere A100, H100 ni RTX 4090. Cabe con holgura en cualquier tarjeta con 1 GB de VRAM y en CPU.
- Cabe en consumer GPU: si, en cualquier modelo (GTX, RTX, Apple Silicon, incluso moviles, segun la demo del autor).
- Opciones de despliegue: Transformers, Text Generation Inference (TGI, el tag `text-generation-inference` esta presente y el modelo es `endpoints_compatible`), inferencia en CPU via PyTorch; no se documenta soporte GGUF, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: 4,7 ms/prompt con batch de 32 segun la evaluacion del autor; inferior a 50 ms en movil segun la demo. El throughput en GPU no se documenta.
- Almacenamiento: el repo ocupa 3,4 GB, aunque los pesos del modelo son mucho menores; el grueso del repo corresponde probablemente a artefactos de demostracion (video, imagenes).

## Comparativa con modelos similares
No se dispone de datos de benchmarks publicados de modelos comparables en la informacion proporcionada. La tabla siguiente recoge unicamente las diferencias estructurales conocidas frente a alternativas de tamano comparable en el ecosistema open source, con la advertencia de que el rendimiento no es comparable sin benchmarks homogeneos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Sankar-2910/genz-translator | 29,65M | 384 tokens | Apache 2.0 | Hugging Face (1.914 descargas, 5 likes) |
| Modelos generalistas de ~30-100M | variable | no disponible | variable | Hugging Face |
| Modelos de traduccion especializados en jerga | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Ventana de contexto de 384 tokens: no admite conversaciones multi-turno ni documentos largos. Cualquier prompt que exceda ese limite se trunca o se desborda (categoria "overflow" evaluada con un unico ejemplo).
- Rendimiento en held-out practicamente identico a v1 (exact match 14,5% frente a 15,2%), pese a la mejora en el benchmark hecho a mano (80,2% a 92,4%). El autor advierte explicitamente de que los resultados del benchmark manual no deben interpretarse como precision universal.
- Limitaciones reconocidas por el autor: ortografias inusuales, caracteres repetidos, texto mezclado con varios idiomas, URLs y perdida de detalles fieles respecto a la entrada.
- La categoria de preservacion de significado obtiene solo un 71% en v2, y slang residual en salida sube de 0,0% a 0,1%: riesgo real de alterar el matiz emocional.
- Monolingue en ingles: no traduce a castellano ni a otros idiomas, y las expresiones regionales en otros idiomas no estan soportadas.
- No apto para razonamiento, matematicas, codigo, recuperacion de conocimiento ni como asistente conversacional general.
- Riesgo de alucinacion en preguntas de conocimiento general: el modelo no fue entrenado para ello.
- Sets de evaluacion muy pequenos (validacion curada de 82 ejemplos; algunas categorias con 1, 5 o 7 ejemplos), lo que reduce la significancia estadistica de los resultados.
- Licencia Apache 2.0 permite uso comercial y redistribucion sin restricciones, pero el autor desaconseja usos fuera del proposito declarado.
- El repo ocupa 3,4 GB por artefactos auxiliares (video, imagenes); los pesos son de ~30M parametros, por lo que el consumo de disco real de los pesos es minimo.
- Modelo no revisado por terceros: disponibilidad de 1.914 descargas y 5 likes; no se documenta evaluacion independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de fine-tuning: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Paper referenciado en los tags (arxiv:2302.13971): https://arxiv.org/abs/2302.13971
- Demo en video del autor (movil): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Tarjeta de especificaciones (imagen en el repo): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/genz-spec-card.png
- Benchmark v1 vs v2 (imagen en el repo): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/genz-benchmark.png
