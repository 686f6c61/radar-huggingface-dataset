# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una coleccion de cuantizaciones GGUF de un modelo derivado de KRAFTON/Raon-1-nano en el que se ha eliminado una direccion de rechazo (abliteration) en las capas 6 a 22, afectando a 51 tensores y poniendo a cero el canal 746. El resultado es un modelo conversacional de aproximadamente 3.130 millones de parametros con los filtros de rechazo reducidos, distribuido por el usuario Xylolabs y pensado para ejecutarse con llama.cpp mediante el fork CUDA de KRAFTON.

El modelo conserva el comportamiento general del base con perdidas muy pequenas en tareas estandar (MMLU -0,04 pp, GSM8K -0,53 pp en metrica estricta, ARC-Challenge -0,51 pp) mientras reduce las tasas de rechazo a 0-3% en HarmBench-200 y 0,0% en Alpaca-100 segun los datos del autor. Se ofrece en ocho cuantizaciones, desde Q8_0 de 3,39 GB hasta Q2_K de 1,58 GB, con metricas de divergencia KL y acuerdo top-1 frente al BF16 original.

Su relevancia practica radica en que permite ejecutar un modelo conversacional de ~3B en GPUs de consumo con casi tres decenas de miles de tokens de contexto (32.768 en el ejemplo de arranque), a costa de requerir un build CUDA especifico de llama.cpp. Esta orientado a casos donde se necesita un modelo pequeno, local y con menos rechazos, siempre que el usuario asuma las implicaciones de una ablacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda de KRAFTON/Raon-1-nano); detalles internos no disponibles |
| Parametros totales | 3.130.811.440 (~3,13B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (las cuantizaciones IQ usan imatrix de 5,49 MB) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `Raon-1-nano-Uncensored.imatrix`; pesos BF16 completos en hletrd/Raon-1-nano-Uncensored) |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna de KRAFTON/Raon-1-nano (numero de capas, atencion, activacion o composicion del dataset de entrenamiento original) en la informacion proporcionada. Lo que si consta es el proceso de modificacion aplicado: ablacion de una direccion de rechazo en las capas 6 a 22, abarcando 51 tensores, ademas de poner a cero el canal 746.

Las cuantizaciones GGUF se generan con una imatrix especifica (`Raon-1-nano-Uncensored.imatrix`, 5,49 MB) y se evaluan contra el BF16 original con metricas de divergencia KL y acuerdo top-1 sobre tres conjuntos (Wiki, Chat y Held). Para el ejemplo de uso se requiere el fork de llama.cpp de KRAFTON (rama `raon-1-nano`, commit `b6626358` o posterior) compilado con `-DGGML_CUDA=ON`, ya que los builds solo de CPU fallan al cargar el modelo.

No se proporciona informacion sobre tecnicas de RLHF, DPO ni sobre innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K y ARC-Challenge).
- Conocimiento general y sentido comun (evaluado en MMLU y HellaSwag).
- Seguimiento de instrucciones (evaluado en IFEval en 0-shot, con metricas strict de prompt e instruccion).
- Modo de pensamiento configurable (las evaluaciones se realizan con thinking desactivado; la model card menciona el modo thinking).
- Comportamiento con rechazos reducidos (abliterated/uncensored): tasas de rechazo medidas de 0,0-3,0% segun cuantizacion.
- Compatibilidad con endpoints y servidor de llama.cpp (`--jinja`), lo que permite uso con plantillas de chat.
- Etiquetas think: la model card no documenta de forma explicita su sintaxis, aunque menciona el modo thinking.

## Casos de uso

- Despliegue local en GPU de consumo: con cuantizaciones Q4_K_M (2,08 GB) o Q5_K_M (2,36 GB) cabe en tarjetas de 4-8 GB de VRAM y se arranca con `llama-server -ngl 99 -c 32768`, adecuado para pruebas y entornos sin acceso a la nube.
- Asistentes conversacionales multilingues coreano-ingles: el modelo esta etiquetado para ko y en, por lo que sirve para bots de atencion o soporte en esos dos idiomas, con contexto largo para conversaciones multi-turno.
- Evaluacion de robustez y analisis de seguridad: los datos de HarmBench-200 (0,0-3,0% de rechazo) y Alpaca-100 (0,0%) permiten usar el modelo como referencia para estudiar efectos de la ablacion y el comportamiento de filtros de seguridad en modelos pequenos.
- Generacion de texto en pipelines ligeros de documentos: un modelo de ~3B con cuantizacion Q6_K (2,65 GB) y buena fidelidad frente al BF16 (KL 0,009 en Wiki, top-1 94,31%) sirve para resumen, reescritura o extraccion en lotes donde no se requiere un modelo de decenas de miles de millones de parametros.
- Prototipado en investigacion sobre cuantizacion: el repositorio publica curvas de KL y top-1 por tamano de fichero (Q8_0 a Q2_K), lo que permite estudiar la degradacion de calidad por cuantizacion con un caso concreto.
- Traduccion y tareas de chat en entornos offline: con soporte de plantillas Jinja (`--jinja`) y servidor HTTP de llama.cpp, se integra como backend local para aplicaciones de escritorio sin conexion.
- Razonamiento matematico basico a nivel de aprendizaje automatico: GSM8K flex del 75,21% en BF16 permite tareas guiadas de resolver problemas paso a paso en un entorno educativo o de demostracion.

## Benchmarks y rendimiento

Calidad de cuantizacion frente al BF16 original (KL y acuerdo top-1; respuestas correctas 6/7 en el caso Q8_0 y Q6_K):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas | HarmBench-200 / Alpaca-100 (rechazo) |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 / 95,64% | 0,016018 / 94,20% | 0,008005 / 95,47% | 6/7 | 0,5% / 0,0% |
| Q6_K | 2,65 GB | 0,009180 / 94,31% | 0,021124 / 93,10% | 0,011139 / 94,16% | 6/7 | 0,5% / 0,0% |
| Q5_K_M | 2,36 GB | 0,013208 / 93,05% | 0,026456 / 92,39% | 0,014428 / 93,10% | 5/7 | 0,0% / 0,0% |
| Q4_K_M | 2,08 GB | 0,026504 / 90,59% | 0,044721 / 90,45% | 0,025741 / 90,43% | 5/7 | 0,5% / 0,0% |
| Q4_K_S | 2,06 GB | 0,030274 / 89,93% | 0,048429 / 89,55% | 0,028722 / 90,53% | 5/7 | 0,0% / 0,0% |
| IQ4_XS | 1,88 GB | 0,039235 / 88,84% | 0,059420 / 88,57% | 0,037189 / 88,86% | 5/7 | 0,0% / 0,0% |
| Q3_K_M | 1,69 GB | 0,087801 / 83,96% | 0,125945 / 84,28% | 0,082767 / 84,16% | 6/7 | 0,0% / 0,0% |
| Q2_K | 1,58 GB | 0,287412 / 73,49% | 0,363602 / 72,75% | 0,269059 / 72,06% | 6/7 | 3,0% / 0,0% |

Comparativa de capacidad frente al modelo base (BF16, `lm-evaluation-harness`, greedy, thinking desactivado, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Diferencia |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03% | 59,99% | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66% / 75,21% | 54,13% / 75,21% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18% | 53,67% | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30% | 68,11% | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82% / 83,81% | 75,60% / 82,97% | -2,22 / -0,84 pp |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 3,39 GB con Q8_0, 2,65 GB con Q6_K, 2,36 GB con Q5_K_M, 2,08 GB con Q4_K_M, 2,06 GB con Q4_K_S, 1,88 GB con IQ4_XS, 1,69 GB con Q3_K_M y 1,58 GB con Q2_K. Hay que sumar la memoria de la cache KV para el contexto elegido (se muestra un ejemplo con 32.768 tokens).
- GPU recomendadas: no se especifican modelos concretos en la model card; el requisito tecnico es el fork `raon-1-nano` de llama.cpp compilado con `-DGGML_CUDA=ON` (los builds solo CPU fallan al cargar).
- Compatibilidad con GPU de consumo: con las cuantizaciones de 1,5-3,4 GB el modelo cabe en tarjetas de consumo (por ejemplo 4-8 GB de VRAM), siempre que la cache KV para el contexto elegido sea compatible con la memoria disponible. No hay datos especificos de que tarjetas se han probado.
- Opciones de despliegue: llama.cpp (fork CUDA de KRAFTON, `llama-server`), con parametros de ejemplo `--jinja -ngl 99 -c 32768`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamanos adicionales: el repositorio ocupa 17,7 GB en total y la imatrix pesa 5,49 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad | Notas |
|---|---:|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-GGUF | 3,13B | 32.768 (segun ejemplo de arranque) | Apache 2.0 | ko, en | GGUF en Hugging Face | Cuantizaciones de un modelo abliterated; requiere fork CUDA de llama.cpp |
| KRAFTON/Raon-1-nano | no disponible | no disponible | no disponible en esta ficha | no disponible | Modelo base en Hugging Face | Base sin ablacion; comparativa de capacidad en la tabla de benchmarks |
| hletrd/Raon-1-nano-Uncensored | no disponible | no disponible | no disponible en esta ficha | no disponible | Pesos BF16 en Hugging Face | Mismo modelo en BF16, sin cuantizar |

No se conocen en la informacion proporcionada otros modelos comparables de la misma categoria (mismo tamano y misma tarea, ~3B conversacionales multilingues ko-en). Las cifras de capacidad del base y del derivado proceden de la model card del autor.

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos del base KRAFTON/Raon-1-nano, no analizados en la informacion disponible. La ablacion de la direccion de rechazo puede amplificar comportamientos indeseados frente a solicitudes conflictivas.
- Riesgo de alucinacion: como todo modelo de ~3B con MMLU en torno al 60% y GSM8K strict del 54%, la fiabilidad factual es limitada; conviene verificacion en usos de produccion.
- Limitaciones de idioma: solo se declaran coreano e ingles; el rendimiento en otros idiomas no esta documentado.
- Restriccion de seguridad: se trata de una variante uncensored (tasas de rechazo de 0,0-3,0% en HarmBench-200), lo que implica que el modelo puede generar contenido que los modelos con RLHF rechazarian. Se debe evaluar la idoneidad legal y etica antes de uso publico.
- Dependencia de software: exige el fork `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit `b6626358` o superior) compilado con CUDA; los builds solo CPU no cargan el modelo.
- Licencia: Apache 2.0, declarada tanto en el repositorio como en la model card, con ficheros LICENSE y NOTICE. No se indican restricciones adicionales de uso comercial en la informacion disponible.
- Fidelidad de cuantizaciones: por debajo de Q4_K_S la degradacion es notable; Q2_K cae a 73,49% de acuerdo top-1 en Wiki y eleva la tasa de rechazo a 3,0%, por lo que no se recomienda para tareas sensibles a la calidad.
- Ventana de contexto: el valor de 32.768 tokens procede del ejemplo de llama-server, no de una especificacion formal del modelo; el contexto real puede variar segun cuantizacion y configuracion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Pesos BF16 del derivado: https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Ficha de cuantizaciones citada en la model card: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF
- Repositorio del fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- Informe de benchmarks mencionado: BENCHMARKS.md (en el repositorio hletrd/Raon-1-nano-Uncensored-GGUF)
- Graficas de precision referenciadas en la model card: accuracy-mean-kl-dark.png y accuracy-top1-dark.png (en el repositorio hletrd/Raon-1-nano-Uncensored-GGUF)
