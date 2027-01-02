# Wyvek/MiniCPM-o-5_5-NVFP4

## Resumen

MiniCPM-o 5.5 NVFP4 es una version cuantizada del modelo multimodal MiniCPM-o 5.5 de OpenBMB, preparada por el usuario Wyvek para su carga directa en vLLM-Omni 0.36.0. La cuantizacion se aplica unicamente al modelo de lenguaje: los expertos, los expertos compartidos y las capas de atencion completa del LLM se almacenan en NVFP4 (pesos y activaciones), mientras que el resto de componentes (encoders de audio y vision, sintetizador de voz, capas de atencion lineal, routers, embeddings y codigo) se conservan sin cambios respecto al checkpoint original de OpenBMB.

El modelo base es un modelo any-to-any con arquitectura MiniCPM-o y soporte de conversacion hablada en duplex completo (full-duplex), es decir, puede escuchar y hablar simultaneamente. Esta orientado a despliegues de asistencia por voz con entrada de audio, imagen y texto, y su interes principal es que reduce la huella de memoria del LLM a 4 bits manteniendo el rendimiento del BF16 original en las pruebas realizadas por el autor de la cuantizacion.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos del repositorio de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (transformer con capas de atencion lineal y atencion completa), multimodal any-to-any con modulo de voz full-duplex |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones) en expertos, expertos compartidos y capas de atencion completa del LLM; resto de componentes en precision original |
| Idiomas soportados | no disponible (la evaluacion del autor cubre ingles y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors, NVFP4; el repo incluye tambien contenido ONNX |

## Arquitectura y entrenamiento

El checkpoint parte de `openbmb/MiniCPM-o-5_5` (revision `360ce87c6f5b6d88a0744d1cf1c5e267f2ca91be`) y hereda su arquitectura MiniCPM-o, que combina capas de atencion lineal con capas de atencion completa en el modelo de lenguaje e integra modulos de percepcion (audio y vision) y de sintesis de voz para conversacion full-duplex. La cuantizacion NVFP4 fue realizada por tuevuong con llm-compressor (revision `8f1740d7836d`) sobre los expertos, los expertos compartidos y las capas de atencion completa, tanto en pesos como en activaciones.

Wyvek aplica tres ajustes sobre esa cuantizacion: reescribe `config.json` para listar por patrones las capas no comprimidas, evitando el error de vLLM-Omni `'MergedColumnParallelLinear' object has no attribute 'data'`; restaura 101 capas de normalizacion con los valores exactos de OpenBMB (la compresion las habia redondeado ligeramente); e incluye las dos muestras de voz originales en `assets`, necesarias para que vLLM-Omni pueda sintetizar voz. No se han publicado datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles y chino segun las pruebas del autor.
- Entrada de imagen: responde a preguntas sobre una imagen (14 de 14 correctas en la evaluacion del autor).
- Entrada y salida de voz: conversacion hablada en duplex completo, con escucha y habla simultaneas.
- Tool calling: llamada correcta a herramientas en 8 de 8 casos de la evaluacion.
- Interrupcion por voz: el modelo se detiene cuando se le pide (8 de 8 en la version cuantizada).
- Capacidad any-to-any (audio, imagen, texto como entrada; texto y voz como salida).
- Capacidad de seguir instrucciones conversacionales multi-turno con contexto de audio e imagen.

## Casos de uso

- Asistente de voz en tiempo real: el modelo mantiene conversaciones habladas en duplex completo con latencia inferior a un segundo por segundo de audio (0,30 s en RTX PRO 6000, 0,46 s en DGX Spark segun el autor), lo que permite interacciones naturales con interrupciones.
- Atencion al cliente telefonica automatizada: el soporte de full-duplex y de tool calling permite gestionar llamadas donde el usuario interrumpe y el modelo consulta sistemas externos (pedidos, reservas) durante la conversacion.
- Asistencia visual por voz: con una imagen enviada cada segundo y herramientas activas, el modelo responde en 0,37 s por segundo de audio en RTX PRO 6000, adecuado para asistencia a personas con discapacidad visual o soporte tecnico con camara.
- Despliegue en hardware de borde con memoria limitada: la cuantizacion NVFP4 reduce la memoria necesaria de 93 GiB (BF16 en DGX Spark, dos conversaciones) a 48 GiB en DGX Spark y 42 GiB en RTX PRO 6000, lo que permite ejecutar el modelo en una unica GPU profesional.
- Integracion en pipelines vLLM-Omni: el checkpoint carga tal cual en vLLM-Omni 0.36.0, por lo que encaja en infraestructuras de inferencia existentes basadas en ese servidor.
- Evaluacion e investigacion de modelos de voz cuantizados: sirve como referencia reproducible para medir el impacto de NVFP4 en tareas de habla (el autor documenta 89/92 en ingles frente a 88/92 en BF16 y 17/20 en chino frente a 18/20).

## Benchmarks y rendimiento

Evaluacion del autor con vLLM-Omni 0.36.0 (1 de enero de 2027) sobre 142 preguntas realizadas y respondidas en voz alta con voces artificiales:

| Tarea | BF16 de OpenBMB | MiniCPM-o 5.5 NVFP4 |
|---|---|---|
| Preguntas en ingles | 88 de 92 | 89 de 92 |
| Preguntas sobre una imagen | 14 de 14 | 14 de 14 |
| Preguntas en chino | 18 de 20 | 17 de 20 |
| Llamadas correctas a herramienta | 8 de 8 | 8 de 8 |
| Se detiene cuando se le pide | 7 de 8 | 8 de 8 |

Tiempo de trabajo por cada segundo de audio (mediana; debe permanecer por debajo de 1 s) y memoria con dos conversaciones:

| Metrica | DGX Spark, BF16 | DGX Spark, NVFP4 | RTX PRO 6000, NVFP4 |
|---|---|---|---|
| Habla | 0,56 s | 0,46 s | 0,30 s |
| Con una imagen por segundo y herramientas | 0,76 s | 0,59 s | 0,37 s |
| Memoria (dos conversaciones) | 93 GiB | 48 GiB | 42 GiB |

Transcripcion: Whisper large-v3-turbo difirio en un 4,5 % de las letras del texto propio del modelo y en un 5,5 % del texto de BF16, en su mayoria numeros escritos como digitos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor mide 48 GiB de memoria en DGX Spark y 42 GiB en RTX PRO 6000 con NVFP4 y dos conversaciones simultaneas; el checkpoint BF16 requirio 93 GiB en DGX Spark.
- GPU probadas por el autor: DGX Spark (compute capability 12.0) y RTX PRO 6000.
- No cabe en GPU de consumo convencionales de 24 GB segun los datos publicados; no hay mediciones con cuantizaciones adicionales.
- Despliegue: vLLM-Omni 0.36.0 (carga directa). El autor advierte de que la imagen de vLLM-Omni 0.36.0 en DGX Spark con driver 580 necesita una compilacion mas reciente de FlashAttention 2 de vLLM para compute capability 12.0 (vllm-project/vllm#74433) y carece de paquetes como `minicpmo-utils` y `librosa` necesarios para la sintesis de voz.
- Latencia: 0,46 s por segundo de audio en DGX Spark y 0,30 s en RTX PRO 6000 en modo habla; 0,59 s y 0,37 s respectivamente con una imagen por segundo y herramientas.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 NVFP4 (este) | no disponible | no disponible | 89/92 ingles, 17/20 chino, 48 GiB en DGX Spark, 0,46 s/s de audio | Apache-2.0 | Hugging Face (Wyvek) |
| MiniCPM-o 5.5 BF16 (OpenBMB) | no disponible | no disponible | 88/92 ingles, 18/20 chino, 93 GiB en DGX Spark, 0,56 s/s de audio | Apache-2.0 | Hugging Face (openbmb) |
| MiniCPM-o 5.5 NVFP4 (tuevuong) | no disponible | no disponible | no disponible (solo compresion del LLM, sin sintesis de voz ni normalizaciones restauradas) | Apache-2.0 | Hugging Face (tuevuong) |

No se dispone de datos para comparar con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no conviene inferir tamano ni VRAM a partir de el.
- La evaluacion es reducida (142 preguntas, voces artificiales) y realizada por el autor de la cuantizacion; no sustituye a benchmarks publicos independientes.
- Riesgo de alucinacion: no disponible; no se han publicado estudios especificos, aunque el modelo mantiene el riesgo propio de un LLM cuantizado y multimodal.
- Sesgos conocidos: no disponible; no se han publicado analisis de sesgo.
- Idiomas: la model card no declara lista de idiomas soportados; las pruebas solo cubren ingles y chino.
- Requisitos de despliegue: la version cuantizada exige vLLM-Omni 0.36.0 con los ajustes de `config.json` realizados por el autor; la imagen oficial en DGX Spark requiere una compilacion de FlashAttention 2 para compute capability 12.0 y faltan paquetes (`minicpmo-utils`, `librosa`) necesarios para la voz.
- Las muestras de voz en `assets` son necesarias; sin ellas vLLM-Omni no sintetiza voz.
- Licencia Apache-2.0 en este checkpoint, heredada del modelo base; el uso comercial esta permitido con las obligaciones habituales de atribucion.
- Repositorio recien creado (1 de enero de 2027) por un autor individual; utilidad y soporte comunitario limitados.

## Enlaces

- [Wyvek/MiniCPM-o-5_5-NVFP4 en Hugging Face](https://huggingface.co/Wyvek/MiniCPM-o-5_5-NVFP4)
- [Modelo base: openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- [tuevuong/MiniCPM-o-5.5-NVFP4](https://huggingface.co/tuevuong/MiniCPM-o-5.5-NVFP4)
- [Routey](https://routey.cc)
- [Issue relacionado con FlashAttention 2 en vLLM: vllm-project/vllm#74433](https://github.com/vllm-project/vllm/issues/74433)
