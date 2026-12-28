# Pret6/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF

## Resumen

Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF es una distribucion en cuantizacion GGUF publicada por Pret6 a partir del modelo base DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP. Parte de la familia Qwen 3.5 de 9B parametros (8.953.803.264 pesos segun metadatos del Hub) y se distribuye como GGUF en variantes "Regular" y MTP (Multi-Token Prediction), con cuantizacion mediante imatrix NEO y disponible en bfloat16 y formatos cuantizados.

Se trata de un fine-tune multi-etapa y multi-modelo sobre la base Qwen 3.5 9B, entrenado por DavidAU y Nightmedia con el objetivo declarado de elevar la inteligencia general y el seguimiento de instrucciones. El modelo ha sido tratado como "heretic" (abliterado y sin censura) despues del proceso de abliteracion, y anade soporte de razonamiento en bloque think compactado, modo instruct y modo razonamiento, con capacidades de codigo, escritura creativa, ficcion y roleplaying. El pipeline declarado en el Hub es image-text-to-text, y los idiomas soportados son 16.

Su relevancia actual radica en que, segun el autor, un modelo de 9B cuantizado a 4 y 8 bits supera en 7 benchmarks clave a modelos de 27B y 35B-A3B de la misma familia (ARC-C, ARC-Easy, BoolQ, HellaSwag, OpenBookQA, PIQA y WinoGrande), lo que lo hace interesante para despliegues con recursos de GPU limitados. El repositorio ocupa 204,9 GB y contiene, por tanto, multiples variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.5, con soporte de MTP (Multi-Token Prediction) en las variantes MTP; no se detallan mas capas, dimensiones ni atencion |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en variantes "Regular" y MTP; bfloat16, mxfp8 y mxfp4 verificados en benchmarks; imatrix NEO; cuantizaciones Q6 y Q8 citadas para la version MTP con modos de razonamiento |
| Idiomas soportados | 16: arabe (ar), chino (zh), ingles (en), frances (fr), aleman (de), hindi (hi), indonesio (id), italiano (it), japones (ja), coreano (ko), polaco (pl), portugues (pt), ruso (ru), espanol (es), tailandes (th) y vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors/bfloat16 del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen 3.5 de 9B, sobre el que se ha aplicado un fine-tune multi-etapa y multi-modelo desarrollado en hardware local por DavidAU y Nightmedia. El proceso combina varios fine-tunes propios de 9B Qwen 3.5 para elevar tanto la inteligencia general como el seguimiento de instrucciones. Adicionalmente, el modelo ha sido sometido a una fase de "abliteracion" y tuning posterior ("post Heretic'ing"), de manera que el modelo resultante elimina las negativas y restricciones tipicas, con el lema explicito de "hace lo que pides sin preguntas".

Se anuncian modos de razonamiento e instruct conmutable en tiempo de ejecucion mediante API, directo y a nivel de chat/mensaje ("in chat"), con hasta cinco modos de razonamiento y cinco modos de instruct en variantes descritas como "Qwen 3.8 Reasoning Modes" (incluidos los modos Spoon y Einstein, con cero tokens de razonamiento en instruct). El bloque think se describe como compactado y en muchos casos "mucho mas fuerte". Las variantes MTP introducen Multi-Token Prediction para acelerar la decodificacion. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto general con enfasis en seguimiento de instrucciones y razonamiento de nivel alto para su tamano.
- Modo razonamiento (bloque think) y modo instruct, conmutables en caliente por API o a nivel de chat; descripcion de zero reasoning tokens en los modos instruct.
- Generacion de codigo y asistencia en tareas de programacion (etiquetas "coder" y "all use cases").
- Escritura creativa, ficcion y roleplaying, favorecido por el ajuste "uncensored" y "heretic".
- Capacidades multimodales: el pipeline declarado es image-text-to-text y se mencionan modos de entrada de imagen/vision en las variantes MTP con modos de razonamiento (segun descripcion del autor).
- Soporte multilingue en 16 idiomas, con cobertura de espanol.
- Conversacion multi-turno ("conversational").
- Funcionamiento en modo instruct optimizado para arneses de evaluacion automatica y en modo razonamiento para tareas complejas.
- Etiquetas yes/no de thinking no disponibles de forma explicita mas alla del bloque think.

## Casos de uso

- Atencion al cliente y asistentes conversacionales: el modelo soporta conversacion multi-turno y seguimiento de instrucciones reforzado, lo que lo hace idoneo para flujos de soporte automatizado con contexto largo en entornos con GPU limitada.
- Generacion de codigo en herramientas internas: con etiquetas de coder y seguimiento de instrucciones reforzado, puede integrarse en editores y pipelines de asistencia al desarrollador, ademas de formatos GGUF ligeros para ejecucion local.
- Escritura creativa y ficcion: el ajuste uncensored/heretic elimina restricciones de contenido, pensado para roleplay, novelas y juegos de texto.
- Investigacion sobre abliteracion y seguridad de modelos: util como caso de estudio de modelos "unfiltered" y para comparar el efecto de la ablacion sobre benchmarks estandar (ARC, HellaSwag, PIQA).
- Despliegue en portatiles y estaciones de trabajo con GPU de consumo: al existir cuantizaciones Q4/Q8/mxfp4/mxfp8 en GGUF, puede ejecutarse con llama.cpp o Ollama en hardware modesto.
- Evaluacion comparativa de cuantizaciones: las variantes Regular y MTP permitidas en 4 y 8 bits permiten medir degradacion por cuantizacion y velocidad de decodificacion con MTP.
- Traduccion y tareas multilingues ligeras: con 16 idiomas y espanol entre ellos, resulta apropiado para prototipos de traduccion y generacion de contenido en varios idiomas.
- Procesamiento de tareas con entrada de imagen (image-text-to-text) en aplicaciones de vision basica, segun el pipeline declarado.

## Benchmarks y rendimiento

El autor incluye una tabla comparativa en modo instruct (el modelo se evalua en instruct, no en razonamiento). Se muestran los resultados de ARC-C, ARC-Easy, BoolQ, HellaSwag, OpenBookQA, PIQA y WinoGrande:

| Modelo (modo) | ARC-C | ARC-E | BoolQ | HellaSwag | OBKQA | PIQA | WinoGrande |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic, bf16 | 0.649 | 0.832 | 0.895 | 0.713 | 0.482 | 0.783 | 0.699 |
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic, mxfp8 | 0.647 | 0.836 | 0.895 | 0.706 | 0.460 | 0.784 | 0.695 |
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic, mxfp4 | 0.640 | 0.824 | 0.886 | 0.703 | 0.468 | 0.780 | 0.691 |
| Qwen3.5-9B-Instruct (base, no heretic), mxfp8 | 0.571 | 0.719 | 0.895 | 0.683 | 0.426 | 0.770 | 0.671 |
| Qwen3.8-27B (base, no heretic), mxfp8 | 0.591 | 0.782 | 0.896 | 0.746 | 0.448 | 0.801 | 0.711 |
| Qwen3.8-27B (base, no heretic), mxfp4 | 0.581 | 0.771 | 0.889 | 0.738 | 0.442 | 0.798 | 0.713 |
| Qwen3.6-27B-Instruct (base, no heretic), mxfp8 | 0.647 | 0.803 | 0.910 | 0.773 | 0.450 | 0.806 | 0.742 |
| Qwen3.5-27B-Instruct (base, no heretic), mxfp8 | 0.557 | 0.711 | 0.868 | 0.533 | 0.452 | 0.706 | 0.695 |
| Qwen3.6-35B-A3B-Instruct (base, no heretic), mxfp8 | 0.581 | 0.757 | 0.892 | 0.751 | 0.428 | 0.803 | 0.688 |

No se publican en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de razonamiento matematico o de codigo en sentido estricto. El autor advierte que superar 7 benchmarks del Qwen 3.5 27B no implica superarlo en todas las tareas, y que el modo razonamiento muestra metricas distintas.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: aproximadamente 6-7 GB, suficiente para modelos de 9B con cuantizacion Q4/mxfp4 y overhead de contexto.
- VRAM estimada en 8 bits: del orden de 10-12 GB; en bf16 completo, alrededor de 18-20 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX 4090 24 GB, RTX 3090 24 GB para cuantizaciones 8 bits y bf16; GPUs de 8 a 12 GB (RTX 4070, RTX 3060 12 GB) para 4 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4090 en cuantizaciones 4 y 8 bits; las variantes MTP reducen latencia.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF o safetensors), TGI si se convierte a formato adecuado, y backends compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia de Hugging Face.
- Latencia y throughput: no disponibles. El uso de MTP y de imatrix NEO se presenta como optimizacion de velocidad y calidad, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun datos del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic (este, 9B) | 8,95B | no disponible | 0.649 ARC-C, 0.832 ARC-E, 0.895 BoolQ, 0.713 HellaSwag, 0.482 OBKQA, 0.783 PIQA, 0.699 WinoGrande (bf16) | Apache 2.0 | GGUF en este repo |
| Qwen3.5-9B-Instruct (base, no heretic) | ~9B | no disponible | 0.571 ARC-C, 0.719 ARC-E, 0.895 BoolQ, 0.683 HellaSwag, 0.426 OBKQA, 0.770 PIQA, 0.671 WinoGrande (mxfp8) | Apache 2.0 | Hub de Qwen |
| Qwen3.5-27B-Instruct | ~27B | no disponible | 0.557 ARC-C, 0.711 ARC-E, 0.868 BoolQ, 0.533 HellaSwag, 0.452 OBKQA, 0.706 PIQA, 0.695 WinoGrande (mxfp8) | Apache 2.0 | Hub de Qwen |
| Qwen3.6-35B-A3B-Instruct | ~35B (A3B MoE) | no disponible | 0.581 ARC-C, 0.757 ARC-E, 0.892 BoolQ, 0.751 HellaSwag, 0.428 OBKQA, 0.803 PIQA, 0.688 WinoGrande (mxfp8) | Apache 2.0 | Hub de Qwen |
| Qwen3.6-27B-Instruct | ~27B | no disponible | 0.647 ARC-C, 0.803 ARC-E, 0.910 BoolQ, 0.773 HellaSwag, 0.450 OBKQA, 0.806 PIQA, 0.742 WinoGrande (mxfp8) | Apache 2.0 | Hub de Qwen |

## Limitaciones y advertencias

- Es un modelo abliterado y "uncensored" ("heretic"): se le ha eliminado el comportamiento de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado sin filtros; no se recomienda en produccion sin capas de moderacion adicionales.
- Riesgo de alucinacion propio de un modelo de 9B, agravado por el ajuste agresivo de instrucciones; conviene verificar salidas en tareas factuales.
- El autor advierte que superar benchmarks de modelos mayores no garantiza ser mejor en todas las tareas; los benchmarks publicados se limitan a un conjunto de evaluacion generalista y no cubren codigo, matematicas ni razonamiento complejo.
- Los benchmarks se midieron en modo instruct, no en modo razonamiento, y no hay datos de MMLU, HumanEval o GSM8K.
- Longitud de contexto no disponible; no debe asumirse contexto extendido sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero debe cumplirse la atribucion; el uso de pesos derivados de Qwen puede requerir revisar tambien la licencia del modelo base.
- La correspondencia entre idiomas soportados (16) y calidad real no esta cuantificada; es un modelo entrenado principalmente sobre datos en ingles.
- El tamano del repo (204,9 GB) implica que la descarga completa no es practica; conviene seleccionar solo la cuantizacion deseada.
- El modelo declara pipeline image-text-to-text, pero no se detallan capacidades de vision dentro de este repo concreto, lo que puede variar segun la cuantizacion elegida.

## Enlaces

- Repositorio principal (HF): https://huggingface.co/Pret6/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Modelo base cuantizado: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelo relacionado citado (Qwen3.6-27B-Fable-Fusion-711): https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Coleccion Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Paper o blog de Qwen 3.5: no disponible en la informacion proporcionada
