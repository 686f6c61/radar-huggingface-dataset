# zephel01/Xing4.1-Flash-GGUF

## Resumen

Xing4.1-Flash-GGUF es la conversión a formato GGUF del modelo Xing4.1-Flash, desarrollado por XingChen-AGI (China Telecom Artificial Intelligence Technology) y cuantizado por el usuario zephel01. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 285.000 millones de parámetros totales y 17.000 millones activos por token, entrenado para generación de texto conversacional en inglés, chino y japonés.

El repositorio ofrece dos variantes cuantizadas diseñadas para ejecutarse en una GPU NVIDIA de 32 GB combinada con 96 GB o 128 GB de RAM del sistema: una orientada a velocidad (91,4 GB, expertos en IQ2_XS) y otra orientada a calidad (116,8 GB, expertos en IQ3_XXS). Se conservan los 256 expertos de cada capa y la capa MTP (Multi-Token Prediction).

La relevancia de esta ficha radica en que permite ejecutar en local un modelo de casi 300.000 millones de parámetros con recursos de hardware de gama alta pero asequibles (una RTX 5090 y RAM DDR5), algo que hasta hace poco requería infraestructura de centro de datos. La conversión utiliza una重要性 matriz (imatrix) propia y requiere el motor Abyss v1.3.332 o superior, ya que llama.cpp no soporta la arquitectura IndexShare del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo deepseek32 con IndexShare (33 de 45 capas reutilizan indices de atencion de otra capa) y capa MTP |
| Parametros totales | 286.106.822.656 (~285B) |
| Parametros activos | 17B |
| Longitud de contexto | 32K (segun el autor de la cuantizacion) |
| Tipos de cuantizacion | GGUF: expertos enrutados IQ2_XS (32G96G) o IQ3_XXS (32G128G); expertos MTP IQ4_XS; atencion, indexers, expertos compartidos, capas densas, embeddings y salida en Q8_0; normas y routers en F32 |
| Idiomas soportados | Ingles, chino y japones (el japones no figura en los idiomas oficiales del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien imatrix en `Xing4.1-Flash.imatrix.gguf`) |

## Arquitectura y entrenamiento

El modelo base Xing4.1-Flash es un transformer MoE de 285B de parametros con 17B activos, arquitectura «deepseek32» con un mecanismo llamado IndexShare: 33 de las 45 capas reutilizan los indices de atencion de otra capa (clave `deepseek32.attention.indexer.types`). Incluye una capa MTP (Multi-Token Prediction) que puede usarse para decodificacion especulativa, aunque en las pruebas realizadas por el cuantizador no aporto mejoria de velocidad y viene desactivada por defecto. Se conservan los 256 expertos de cada capa.

El proceso de cuantizacion partio del checkpoint oficial en BF16, se convirtio a GGUF en BF16 y luego se cuantizaron los expertos enrutados con la herramienta trench-gguf. La matriz de importancia (imatrix) se calculo con 421.888 tokens, mayoritariamente chats en japones con la plantilla de Xing, mas texto en ingles, chino, japones, codigo y matematicas procesado por el Q8_0; se cubrieron todos los expertos. El motor Abyss fue validado contra una implementacion independiente de las matematicas del modelo: 200 tokens con perdida de 4,0923 frente a 4,0921.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y japones.
- Razonamiento y respuesta a preguntas factuales (24 preguntas cortas en japones evaluadas en la cuantizacion).
- Generacion de codigo (10 tareas pequenas evaluadas, 9/10 en 32G128G).
- Recuperacion de informacion en contexto largo (prueba de «needles» embebidos en prompts de 4K, 16K y 28K tokens, 3/3 en 32G128G).
- Decodificacion especulativa mediante la capa MTP (disponible con `STRATA_DS32_MTP=1`, sin mejoria medida en las pruebas del autor).
- No soporta tool calling / function calling de momento (indicado explicitamente por el cuantizador: «Tool calls are not read yet»).
- Capacidad de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la evaluacion se realizo con thinking desactivado; no hay mas detalle disponible.

## Casos de uso

- Atencion al cliente en ingles, chino o japones: el modelo gestiona conversaciones multi-turno con una ventana de 32K tokens, adecuado para historiales de sesion largos en mercados asiaticos.
- Generacion de codigo asistida en local: con 9/10 en tareas pequenas de codigo, puede emplearse en autocompletado y generacion de funciones dentro de un entorno sin conexion a la nube.
- Analisis de documentos largos: la prueba de needles en prompts de hasta 28K tokens demuestra capacidad de extraer informacion concreta de contextos extensos, util para resumen o QA sobre contratos o informes.
- Prototipado de asistentes conversacionales en investigacion: al ser Apache-2.0 y ejecutarse en un equipo de escritorio con 32 GB de VRAM y 96-128 GB de RAM, permite experimentar con un modelo de 285B sin infraestructura de centro de datos.
- Traduccion y generacion de contenido multilingue EN/ZH/JA: el modelo cubre los tres idiomas de forma nativa, util para localizacion de productos o documentacion tecnica.
- Evaluacion y benchmarking de cuantizaciones GGUF: el repositorio incluye imatrix, SHA256SUMS y metricas KL frente a Q8_0, lo que lo convierte en una referencia practica para estudiar el impacto de la cuantizacion en modelos MoE.
- Despliegue con vLLM u otros motores: no aplica directamente al GGUF, pero el modelo base en safetensors puede servir para servir la version completa en entornos con multiples GPU.

## Benchmarks y rendimiento

Calidad medida frente a la propia conversion Q8_0 (no frente al BF16 original):

| Variante | Tamano | KL (ja texto / en texto / ja chat / en chat) | KL medio | Top-1 | Factual | Codigo | Needles |
|---|---:|---|---:|---:|---:|---:|---:|
| `32G128G` (este repo) | 116,8 GB | 0,128 / 0,132 / 0,246 / 0,514 | 0,255 | 80,7% | 21/24 | 9/10 | 3/3 |
| wsjwong IQ3_XXS (sin MTP) | 113,2 GB | 0,156 / 0,132 / 0,249 / 0,564 | 0,275 | 79,7% | 22/24 | 8/10 | 3/3 |
| `32G96G` (este repo) | 91,4 GB | 0,500 / 0,342 / 0,740 / 1,199 | 0,695 | 68,5% | 18/24 | 8/10 | 5/6 |

Velocidad medida en Abyss sobre RTX 5090, Ryzen 9 9950X y 192 GB DDR5-5200, decodificacion voraz, 512 tokens:

| Variante | Generacion | Prompt (4K / 16K / 28K tokens) |
|---|---:|---:|
| `32G96G` | 34-41 tok/s | 1.399 / 1.561 / 1.648 tok/s |
| `32G128G` | 23-28 tok/s | 1.270 / 1.577 / 1.680 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: se recomienda una GPU NVIDIA de 32 GB (las pruebas usaron una RTX 5090). El autor disena las variantes para «32 GB de GPU + 96 o 128 GB de RAM».
- RAM del sistema: 96 GB para la variante `32G96G` (60 GB de tier en la prueba) y 128 GB para `32G128G` (105 GB de tier en la prueba). Equipos con exactamente 96 o 128 GB no fueron medidos; con menos memoria mas expertos se leen desde SSD, lo que reduce la velocidad.
- No cabe en GPU de consumo de 24 GB ni inferiores sin offload masivo a RAM, que degradaria gravemente el rendimiento.
- Motor de inferencia: Abyss v1.3.332 o superior (obligatorio). llama.cpp no ha sido probado y no lee la clave `deepseek32.attention.indexer.types`, por lo que no ejecuta correctamente el modelo.
- Instalacion: `./setup-deepseek.sh --model xing41-flash` (selecciona variante segun RAM) o `--quant 32G128G`.
- Latencia y throughput: 34-41 tok/s (`32G96G`) y 23-28 tok/s (`32G128G`) en la configuracion de prueba; prefill de 1.270 a 1.680 tok/s. Solo NVIDIA, una GPU, texto, una conversacion a la vez, contexto 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xing4.1-Flash `32G128G` (este repo) | 285B | 17B | 32K | Apache-2.0 | IQ3_XXS, con capa MTP; requiere Abyss |
| Xing4.1-Flash `32G96G` (este repo) | 285B | 17B | 32K | Apache-2.0 | IQ2_XS, mas rapido, menor calidad (KL 0,695) |
| wsjwong Xing4.1-Flash-IQ3_XXS-GGUF | 285B | 17B | 32K | Apache-2.0 | IQ3_XXS sin capa MTP; calidad similar (KL 0,275) |
| Xing4.1-Preview (referencia del autor) | no disponible | no disponible | no disponible | no disponible | Mejor perdida en documentos largos que `32G96G` (1,82 frente a 2,34 por token) |

## Limitaciones y advertencias

- El japones no figura entre los idiomas listados del modelo base (ingles y chino): los nombres de personas y lugares pueden salir incorrectos.
- Requiere Abyss v1.3.332 o superior; llama.cpp no soporta la arquitectura IndexShare y ejecutaria el modelo de forma incorrecta.
- Tool calling no implementado («Tool calls are not read yet»): invalido para agentes que dependan de funciones.
- Solo una GPU NVIDIA, una conversacion a la vez y contexto de 32K: no apto para servidores multi-usuario concurrentes sin cambios en el motor.
- La variante `32G96G` pierde calidad notablemente en documentos largos mixtos (perdida por token 2,34 frente a 1,64 del Q8_0).
- Equipos con exactamente 96 o 128 GB de RAM no han sido medidos; con memoria insuficiente los expertos se leen desde SSD, con la consiguiente caida de rendimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las pruebas factuales (21/24 en la mejor variante) muestran errores ocasionales.
- La version es Beta segun la propia model card.
- Licencia Apache-2.0 permite uso comercial, pero el credito del modelo corresponde a XingChen-AGI; el repositorio solo contiene conversiones cuantizadas.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/zephel01/Xing4.1-Flash-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.1-Flash
- Motor Abyss: https://github.com/zephel01/Abyss
- Issues de Abyss: https://github.com/zephel01/Abyss/issues
- Herramienta trench-gguf: https://github.com/zephel01/trench-gguf
- Cuantizacion alternativa de wsjwong: https://huggingface.co/wsjwong/Xing4.1-Flash-IQ3_XXS-GGUF
