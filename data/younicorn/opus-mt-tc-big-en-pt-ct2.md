# Younicorn/opus-mt-tc-big-en-pt-CT2

## Resumen

opus-mt-tc-big-en-pt-CT2 es una conversion a CTranslate2 del modelo de traduccion automatica Helsinki-NLP/opus-mt-tc-big-en-pt, publicada por el usuario Younicorn. Se trata de un modelo de traduccion neuronal ingles-portugues (y viceversa, segun la familia OPUS-MT) que hereda la arquitectura y los pesos del modelo original de Helsinki-NLP y los empaqueta en el formato optimizado de CTranslate2 para inferencia de baja latencia y bajo consumo de memoria.

El repositorio, de 0,7 GB, incluye dos carpetas con pesos almacenados en distintas precisiones: `float16/` (471 MB) e `int8_float16/` (240 MB). En ambas, el tipo de computo puede seleccionarse en tiempo de carga entre un conjunto amplio de opciones (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16). La version int8 reduce aproximadamente a la mitad el espacio en disco y la memoria en ejecucion con una perdida minima de calidad medida en chrF sobre FLEURS.

Es relevante para desarrolladores que necesiten desplegar traduccion ingles-portugues en entornos con recursos limitados (GPU de consumo, CPU o servidores con multiples instancias simultaneas) sin renunciar a la calidad del modelo original de OPUS-MT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de traduccion neuronal (heredada de OPUS-MT, familia Marian) |
| Parametros totales | no disponible (el modelo base OPUS-MT tc-big ronda los 230M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Helsinki-NLP/opus-mt-tc-big-en-pt, un transformer encoder-decoder de traduccion neuronal de la familia OPUS-MT (implementacion Marian), disenado para traduccion ingles-portugues. Esta publicacion no reentrena ni modifica los pesos: realiza una conversion a CTranslate2, un motor de inferencia que aplica optimizaciones como fusion de operadores, cuantizacion de pesos y planificacion de grafos para reducir latencia y huella de memoria.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo tecnicas de alineacion como RLHF o DPO. La unica innovacion tecnica documentada en esta publicacion es el empaquetado dual: dos carpetas con precisiones almacenadas distintas, permitiendo escoger el tipo de computo en tiempo de carga segun la plataforma (CUDA o CPU, incluyendo int16 para CPUs Intel).

## Capacidades

- Traduccion automatica neuronal entre ingles y portugues, en el sentido cubierto por el modelo base.
- Inferencia sobre GPU (CUDA) y CPU mediante CTranslate2.
- Seleccion flexible de tipo de computo en tiempo de carga: float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16.
- Soporte de cuantizacion int8 con calidad practicamente identica a float16 (71,60 frente a 71,74 chrF en FLEURS en-pt).
- Rendimiento medido de 241,3 frases/s en float16 y 174,7 frases/s en int8_float16 sobre una RTX 4070 Ti.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Localizacion de documentacion tecnica de ingles a portugues: el modelo traduce texto de forma directa y puede desplegarse en servidores modestos gracias a que la version int8 ocupa 240 MB en disco y unos 633 MB de memoria en ejecucion.
- Traduccion en tiempo real de formularios y mensajes en aplicaciones web: con 241,3 frases/s en GPU, es adecuado para traducir interacciones cortas con baja latencia.
- Procesamiento por lotes de corpus en CPU: la carpeta `float16/` admite tipos de computo int16 para CPUs Intel y float32, lo que permite ejecutar traduccion masiva sin GPU.
- Doblaje y subtitulado automatizado: la alta tasa de frases por segundo permite traducir guiones completos en minutos, aunque el modelo base solo cubre en-pt y el sentido inverso segun corresponda.
- Integracion en pipelines de comercio electronico para traducir fichas de producto, descripciones y resenas del ingles al portugues de forma continua.
- Atencion al cliente en portugues: permite traducir mensajes de usuarios y respuestas de agentes o bots en tiempo real sobre infraestructura GPU de consumo.
- Servicio de traduccion multi-instancia: el reducido consumo de memoria (633-921 MB por proceso) permite alojar varias instancias simultaneas en una sola GPU de 12 GB.

## Benchmarks y rendimiento

La model card proporciona mediciones propias sobre FLEURS en-pt (chrF), velocidad y memoria:

| Carpeta | Tamano | Plataformas | Calidad (FLEURS en-pt, chrF) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `float16/` | 471 MB | CUDA, CPU | 71,74 | 241,3 frases/s (GPU) | 921 MB |
| `int8_float16/` | 240 MB | CUDA, CPU | 71,60 | 174,7 frases/s (GPU) | 633 MB |

Medido sobre una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera. No se publican otras metricas de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada en ejecucion: 921 MB con `float16/` y 633 MB con `int8_float16/`, con carga ligera; lotes mayores incrementan el consumo.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA; la model card cita mediciones en una RTX 4070 Ti (12 GB), pero el modelo cabe holgadamente en GPUs de consumo inferiores.
- Cabe en GPU de consumo: si, dado su bajo consumo de memoria (menos de 1 GB), en cualquier tarjeta NVIDIA consumer con CUDA.
- Despliegue: CTranslate2 es el motor nativo (libreria `ctranslate2`); tambien puede servirse mediante wrappers que usen CTranslate2, aunque no se documentan ejemplos concremos de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 241,3 frases/s en float16 y 174,7 frases/s en int8_float16 sobre RTX 4070 Ti con CUDA.
- CPU: compatible con ejecucion en CPU mediante tipos float32, int8 y int16 (este ultimo para CPUs Intel).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-en-pt-CT2 | no disponible | no disponible | 71,74 chrF (FLEURS en-pt, float16) | CC-BY-4.0 | Hugging Face (CTranslate2) |
| Helsinki-NLP/opus-mt-tc-big-en-pt | no disponible | no disponible | no disponible en esta informacion | no disponible en esta informacion | Hugging Face (formato original) |
| Otros modelos OPUS-MT en-pt | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base Helsinki-NLP/opus-mt-tc-big-en-pt, del que esta publicacion es una conversion cuantizada a CTranslate2. No hay datos de benchmarks ni de otros competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre el par de idiomas ingles-portugues; no realizara traducciones a otros idiomas.
- Riesgo de alucinacion inherente a los modelos de traduccion neuronal en textos ambiguos o fuera de dominio.
- No se proporcionan datos sobre sesgos del modelo base ni sobre el conjunto de entrenamiento original.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base Helsinki-NLP.
- La calidad medida solo se reporta en FLEURS en-pt; el rendimiento en dominios especializados (legal, medico, tecnico) no esta documentado.
- El autor del repositorio tiene 0 descargas y 0 likes en la fecha de consulta; la conversion no cuenta con validacion de la comunidad.
- La longitud de contexto no esta documentada; los modelos de la familia OPUS-MT suelen limitarse a secuencias cortas, por lo que textos largos deben dividirse en segmentos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-pt-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
