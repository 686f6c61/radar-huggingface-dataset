# patrickbdevaney/MiMo-V2.6-Flash-REAP50

## Resumen

MiMo-V2.6-Flash-REAP50 es una version podada del modelo multimodal XiaomiMiMo/MiMo-V2.6-Flash-RL, publicada por el usuario patrickbdevaney. El autor elimina el 50% de los expertos enrutados (routed experts) de cada capa MoE, pasando de 256 a 128 expertos por capa, con el objetivo de que el modelo quepa y pueda servirse en una unica NVIDIA Jetson AGX Thor con 117 GiB de memoria unificada. El checkpoint ocupa 86,1 GiB repartidos en 65 shards.

La seleccion de expertos no se hizo por frecuencia de activacion, sino mediante un criterio de saliencia acumulada sobre un corpus de calibracion y un objetivo de optimizacion denominado HOPE, que minimiza el error de salida causado por el conjunto podado incluyendo los terminos de interaccion entre expertos. El resultado declarado por el autor es una retencion media de masa de salida de 0,9964 y una retencion en el peor dominio de 0,9935 (audio).

El modelo conserva las entradas de vision, audio y video, e incluye el `audio_tokenizer/` en el checkpoint. Es relevante porque muestra una via practica para reducir el coste de despliegue de un MoE multimodal grande sin perder capacidades de forma apreciable segun las metricas del autor, y porque documenta recetas de portabilidad a otro hardware (DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD, Intel Arc y CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (mimo_v2) con expertos enrutados podados |
| Parametros totales | no disponible (recuento sin verificar; no se infiere tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 (segun tags del repo) |
| Idiomas soportados | no disponibles (calibracion en ingles y chino) |
| Licencia | MIT |
| Formato de pesos | safetensors, 65 shards, 86,1 GiB |

## Arquitectura y entrenamiento

El modelo base es XiaomiMiMo/MiMo-V2.6-Flash-RL, un transformer MoE multimodal con 256 expertos enrutados por capa. La transformacion aplicada consiste en podar el 50% de esos expertos de forma uniforme en todas las capas, dejando 128 expertos por capa. La seleccion se realizo con el objetivo HOPE, que minimiza el error de salida inducido por el conjunto de poda incluyendo los terminos fuera de la diagonal (interacciones entre expertos); REAP es el mismo objetivo con la diagonal fuera de la diagonal anulada. El criterio de saliencia usado fue `reap_1_1_1`, con una proteccion por dominio que reserva el top 8% de cada dominio fuera del conjunto de poda.

Tras la poda, las columnas de los routers correspondientes a expertos eliminados quedan huerfanas. El autor reajusto los routers por coincidencia de salida contra el profesor sin podar, congelando todos los expertos: se reajustaron 47 routers y los 47 conservaron los pesos del profesor porque el ajuste no supero la linea base. El objetivo HOPE reportado es pᵀFp = 0,01624. La retencion de masa de salida por dominio es: audio 0,9935, imagen 0,9937, video 0,9938, ciencia 0,9973, matematicas 0,9974, finanzas 0,9974, ballast 0,9976, codigo 0,9983 y agentico 0,9983. La seleccion se puntua por dominio y se ordena por el peor dominio, no por la media.

## Capacidades

- Generacion de texto conversacional en un modelo multimodal con soporte de vision, audio y video como entrada.
- Razonamiento y resolucion de tareas de matematicas, ciencia, finanzas y codigo, segun los dominios de calibracion declarados.
- Trazas agenticas: el dominio "agentic" forma parte del corpus de calibracion y de la evaluacion de retencion.
- Capacidades multilingues: la calibracion cubre texto en ingles y chino; no se declaran otros idiomas.
- Tokenizador de audio incluido en el checkpoint (`audio_tokenizer/`).
- No se declara soporte explicito de tool calling o function calling en la informacion disponible.
- No se declara modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue en edge con memoria unificada: el modelo cabe en una Jetson AGX Thor con 117 GiB de memoria unificada (86,1 GiB de pesos en 65 shards), lo que permite servir un MoE multimodal grande en un unico dispositivo embebido sin cluster.
- Asistente multimodal en local: al conservar entrada de imagen, audio y video, puede usarse para descripcion de imagenes, transcripcion y analisis de video en entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Generacion de codigo asistida: el dominio de codigo tiene una retencion declarada de 0,9983, por lo que es adecuado para autocompletado y generacion de codigo en herramientas de desarrollo locales.
- Analisis de documentos financieros y cientificos: los dominios de finanzas y ciencia retienen 0,9974 y 0,9973 respectivamente, lo que lo hace util para extraccion y resumen de informes tecnicos.
- Investigacion sobre poda de MoE: el checkpoint y el repositorio asociado sirven como caso de estudio reproducible de poda selectiva con objetivo HOPE y reajuste de routers.
- Portabilidad a otro hardware: el repositorio incluye recetas investigadas (no probadas) para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU, utiles para equipos que quieran validar el despliegue en su infraestructura.
- Evaluacion comparativa de retencion por dominio: util para medir el impacto real de la poda en capacidades especificas antes de adoptar el modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de retencion de masa de salida por dominio y el valor del objetivo HOPE, sin comparaciones contra MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM/memoria estimada: 86,1 GiB de pesos en 65 shards; el autor indica que cabe en una Jetson AGX Thor con 117 GiB de memoria unificada. No se dispone de estimaciones para otras cuantizaciones.
- GPU recomendadas: el autor documenta recetas investigadas (no probadas) para DGX Spark, RTX 50/40/30-series, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct e Intel Arc.
- GPU de consumo: no se confirma que quepa en GPU de consumo; las recetas para RTX 50/40/30 estan investigadas pero no probadas.
- Opciones de despliegue: libreria transformers con custom_code; el autor no detalla soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota: el cabezal de decodificacion especulativa `dflash/` del repositorio original no esta incluido, porque fue entrenado contra el conjunto de expertos sin podar y no es valido para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiMo-V2.6-Flash-REAP50 | no disponible (MoE con 128 expertos por capa) | no disponible | MIT | Hugging Face (patrickbdevaney) |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | no disponible (MoE con 256 expertos por capa) | no disponible | MIT (heredada) | Hugging Face (XiaomiMiMo) |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento con terceros.

## Limitaciones y advertencias

- La calibracion cubrio texto en ingles y chino, codigo, matematicas, ciencia, finanzas, trazas agenticas y captions de imagen, audio y video; los dominios fuera de esa mezcla no fueron medidos.
- La poda de expertos MoE es una transformacion con perdida e irreversible: los expertos eliminados no se recuperan.
- El cabezal de decodificacion especulativa `dflash/` no esta incluido y no es valido para este checkpoint.
- Los routers se conservaron en los pesos del profesor porque el reajuste no supero la linea base; no hay mejora declarada en enrutamiento.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion: no se reportan evaluaciones especificas; al ser un modelo podado, el comportamiento en dominios no calibrados es incierto.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, heredada del modelo base, con atribucion a Xiaomi MiMo; no se declaran restricciones adicionales para uso comercial.
- Las recetas de portabilidad a otro hardware estan investigadas pero no probadas, por lo que el despliegue en plataformas distintas de la Jetson AGX Thor requiere validacion propia.
- Solo hay 170 descargas y 2 likes en el repositorio, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickbdevaney/MiMo-V2.6-Flash-REAP50
- Repositorio del proceso de poda: https://github.com/patrickbdevaney/xiaomi-2.6-flash-REAP
- Recetas de portabilidad: https://github.com/patrickbdevaney/xiaomi-2.6-flash-REAP/tree/main/PORTING
- Modelo base: XiaomiMiMo/MiMo-V2.6-Flash-RL (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
