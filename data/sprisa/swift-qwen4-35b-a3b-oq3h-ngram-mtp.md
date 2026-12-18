# sprisa/Swift-Qwen4-35B-A3B-oQ3h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ3h-ngram-mtp es un checkpoint cuantizado a 3 bits en formato oQh trellis (oQh v2) del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune orientado a razonamiento eficiente de Qwen/Qwen4-35B-A3B. Lo publica el usuario sprisa y esta pensado para ejecutarse en Apple Silicon mediante oMLX 0.8.6rc2 o posterior, ya que ni mlx-lm ni mlx-vlm ni versiones anteriores de oMLX pueden cargarlo.

El modelo conserva la arquitectura MoE de Qwen4 (35B parametros totales, 3B activos segun el nombre del checkpoint) e incluye el modelo de lenguaje, el codificador de vision, la cabeza de prediccion multi-token (MTP) y la tabla de embeddings n-gram sin cuantizar en BF16. Esa tabla n-gram, de 41 GB en disco, es la diferencia clave frente a la variante oQ3h estandar: con la opcion SSD N-gram Offload activada, el modelo ocupa 17,8 GB en memoria (los mismos que oQ3h) y reduce la divergencia KL respecto a BF16 de 0,097 a 0,089, a cambio de 28 GB adicionales de disco.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B con razonamiento y MTP en equipos con memoria unificada limitada, manteniendo la tabla n-gram a precision completa sin penalizacion de memoria en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe) con tabla de embeddings n-gram y cabeza MTP; multimodal image-text-to-text |
| Parametros totales | 35B (segun denominacion del checkpoint; recuento no verificado) |
| Parametros activos | 3B (segun denominacion del checkpoint; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit oQh trellis (oQh v2); expertos enrutados a 4, 3,5 y 3 bits segun capa; atencion, expertos compartidos y proyecciones densas mayoritariamente a 6 bits; cabeza MTP a 4-8 bits; tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato oQh trellis v2, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, al que Qwen4 anade una tabla de lookup n-gram de 20.500 millones de valores junto al embedding de tokens habitual. Para cada token, el modelo consulta varias filas indexadas por pares y triples de tokens recientes y las suma al estado oculto cerca del inicio de la red. Como ninguna operacion multiplica contra la tabla, oMLX puede dejarla en SSD y leer solo las filas necesarias: cada consulta lee 256 bytes en este build, lo que supone menos de 1 MB/s de lecturas a velocidades normales de decodificacion y no desgasta el SSD. La tabla es identica a la del Qwen4-35B-A3B base, ya que el fine-tune de UkisAI no la modifico.

La cuantizacion se genero con el cuantizador oQ de oMLX v0.8.6rc2 (nivel oQ3, precision oQh), proceso que requirio 4 horas y 15 minutos en una M5 Ultra. El plan de bits se calculo midiendo sensibilidad sobre ukisai/Swift-Qwen4-35B-A3B-MLX-8bit, de modo que sigue los pesos del fine-tune y no los del modelo base. La calibracion empleo la matriz de importancia `oqe_code_multilingual` (384 muestras de 512 tokens, 31.473 de 31.488 expertos enrutados activos). Los expertos enrutados de las 10 capas mas sensibles (0, 12, 13, 17, 21, 22, 23, 25, 26 y 36) usan codigos trellis de 4 bits, 20 capas usan 3,5 bits y 10 capas usan 3 bits. La cabeza MTP se conserva a 4-8 bits; como Swift mantiene la cabeza MTP del modelo base sin cambios, la tasa de aceptacion del draft puede ser algo menor que en el base. El informe completo de calibracion se distribuye como `oq_imatrix_report.json`.

## Capacidades

- Generacion de texto y razonamiento (el modelo base es un fine-tune orientado a razonamiento eficiente).
- Procesamiento multimodal image-text-to-text mediante el codificador de vision incluido.
- Prediccion multi-token (MTP) para decodificacion especulativa tipo Lightning MTP en oMLX.
- Consulta de contexto n-gram mediante la tabla de embeddings de pares y triples de tokens.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo thinking o etiquetas think: el tag `reasoning` esta presente, pero no se detalla su funcionamiento.

## Casos de uso

- Inferencia local en Apple Silicon con memoria limitada: con SSD N-gram Offload activado el modelo carga en 17,8 GB de pesos, lo que permite ejecutar un MoE de 35B en equipos con memoria unificada de 24-32 GB, sumando KV cache y buffers de ejecucion.
- Asistente multimodal en escritorio: al incluir el codificador de vision y el pipeline image-text-to-text, puede atender consultas sobre imagenes junto con texto en aplicaciones locales de oMLX.
- Decodificacion especulativa con MTP: la cabeza MTP incluida habilita Lightning MTP en oMLX para acelerar la generacion, util en cargas interactivas de chat o generacion larga.
- Evaluacion de cuantizacion y drift: el checkpoint sirve como referencia para estudiar el impacto de mantener la tabla n-gram en BF16 frente a 4 bits (KL 0,089 frente a 0,097 respecto a BF16), con el informe de calibracion incluido.
- Prototipado de razonamiento en local: el fine-tune de UkisAI esta orientado a razonamiento eficiente, adecuado para experimentar con cadenas de razonamiento sin depender de servicios en la nube.
- Pruebas de pipelines con codigo Python embebido: requiere Trust Remote Code por el tokenizer y el renderizado de chat incluidos en el repositorio, escenario tipico de entornos de investigacion controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion (GPQA-Diamond) que aparece truncada, sin cifras utilizables. Los unicos datos cuantitativos publicados son de fidelidad de cuantizacion:

| Build | Disco | Memoria con offload | Memoria sin offload | KL respecto a BF16 |
|---|---|---|---|---|
| oQ8e | 62,1 GB | 38,1 GB | 61,1 GB | 0,023 |
| oQ6h-ngram | 71,6 GB | 30,1 GB | 71,1 GB | 0,024 |
| oQ6h | 48,5 GB | 30,1 GB | 48,1 GB | 0,026 |
| oQ3h-ngram (este modelo) | 59,0 GB | 17,8 GB | 58,8 GB | 0,089 |
| oQ3h | 30,9 GB | 17,8 GB | 30,6 GB | 0,097 |

## Requisitos de hardware

- Memoria de pesos medida en oMLX: 17,8 GB con SSD N-gram Offload activado; 58,8 GB con la tabla n-gram en memoria. KV cache y buffers de ejecucion se suman aparte.
- Hardware de referencia: las mediciones se realizaron en una M5 Ultra con 96 GB de memoria unificada.
- Compatibilidad: requiere oMLX 0.8.6rc2 o posterior; mlx-lm, mlx-vlm y versiones anteriores de oMLX no pueden cargarlo. No hay soporte documentado para GPU NVIDIA ni para llama.cpp, vLLM, Ollama o TGI.
- Trust Remote Code obligatorio: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Almacenamiento: 59,0 GB de disco para el checkpoint; el offload de la tabla n-gram exige SSD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria (offload on) | KL vs BF16 | Formato / runtime | Licencia |
|---|---|---|---|---|---|---|
| oQ3h-ngram (este) | 35B totales / 3B activos | no disponible | 17,8 GB | 0,089 | oQh v2 / oMLX 0.8.6rc2+ | apache-2.0 |
| oQ3h | 35B totales / 3B activos | no disponible | 17,8 GB | 0,097 | oQh v2 / oMLX 0.8.6rc2+ | apache-2.0 |
| oQ6h-ngram | 35B totales / 3B activos | no disponible | 30,1 GB | 0,024 | oQh v2 / oMLX 0.8.6rc2+ | apache-2.0 |
| oQ8e | 35B totales / 3B activos | no disponible | 38,1 GB | 0,023 | MLX estandar | apache-2.0 |

Frente a oQ3h, este build reduce el drift un 8 % (13 % en codigo) sin coste extra de memoria con offload activado, a cambio de 28 GB mas de disco. Frente a oQ6h-ngram, deriva aproximadamente 3,7 veces mas respecto a BF16 pero usa 12,3 GB menos de memoria.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2 o posterior: no funciona en mlx-lm, mlx-vlm ni versiones antiguas de oMLX.
- Requiere activar Trust Remote Code, lo que implica ejecutar codigo Python del repositorio; riesgo de seguridad en entornos no controlados.
- Si se desactiva SSD N-gram Offload, el modelo necesita unos 59 GB de memoria, lo que lo inviabiliza en equipos pequenos.
- Mayor drift de cuantizacion que los builds oQ6h y oQ8e (KL 0,089 frente a 0,024 y 0,023); con 3 bits el riesgo de degradacion en tareas sensibles es mayor.
- La cabeza MTP proviene del modelo base sin cambios, por lo que la aceptacion del draft puede ser inferior a la del base.
- La tabla n-gram en BF16 anade 28 GB de disco frente a oQ3h.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse VRAM del tamano del repo.
- Idiomas soportados no declarados; no hay datos de sesgos, alucinacion ni benchmarks de calidad.
- Licencia apache-2.0: permite uso comercial, pero deben verificarse las condiciones del modelo base Qwen4 y del fine-tune de UkisAI.

## Enlaces

- Hugging Face: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-ngram-mtp
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 8 bits del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Build hermano oQ3h: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ3h-mtp
- Build oQ6h-ngram: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-ngram-mtp
- Build oQ6h: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp
- Build oQ8e: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
