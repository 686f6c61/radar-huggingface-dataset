# umixer/Qwen4-35B-A3B-oQ4e-mix6-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mix6-mtp es una cuantizacion mixta de precisión del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. La build ha sido publicada por el usuario umixer y combina, mediante reensamblaje a nivel de byte sin recuantizacion, dos packs oficiales de la familia oQ (oQ4e y oQ6e) del proyecto mlx-community. El resultado es un checkpoint de 43,08 GB en disco con una media efectiva de 6,065 bits por peso en el checkpoint completo y 5,377 bits por peso en el backbone de lenguaje.

El objetivo de esta build es reducir la huella de memoria respecto al pack uniforme oQ6e (unos 5,6 GB menos) manteniendo la calidad del stack de atencion, a costa de comprimir a 4 bits unicamente los expertos enrutados de la capa intermedia (capas 6 a 33). El modelo esta pensado para ejecutarse en hardware Apple Silicon mediante el runtime oMLX 0.8.5 o superior, con soporte de decodificacion especulativa por MTP y de offload de la tabla n-gram a SSD.

La relevancia actual del modelo radica en su ventana de contexto de 984.000 tokens, su naturaleza multimodal image-text-to-text y su licencia Apache 2.0, que permite uso comercial. No obstante, se trata de una build de nicho con cero descargas y cero likes en el momento de la consulta, y su calidad no ha sido medida de forma independiente por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion, Gated DeltaNet, hyper-connections, shared expert y cabecera MTP; vision encoder integrado (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 984.000 tokens (modelo base) |
| Tipos de cuantizacion | Mixta: 4 bits/g64 (expertos enrutados capas 6-33), 6 bits/g64 (expertos de bordes, atencion, GDN, shared expert, embeddings, lm_head, MTP, vision encoder), 8 bits (esqueleto), 6 bits/g32 (tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, 3.260 claves), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Incorpora mecanismos propios de la familia Qwen4: atencion con Gated DeltaNet, hyper-connections entre bloques, un shared expert comun a todos los tokens y una cabecera MTP (Multi-Token Prediction) que habilita decodificacion especulativa. Ademas incluye un vision encoder para tareas image-text-to-text y una tabla de embeddings n-gram de 20.480 millones de parametros en la capa 2, orientada a mejorar la eficiencia de recuperacion de contexto largo.

Esta build concreta no ha sido reentrenada ni recuantizada: es un reensamblaje a nivel de byte de dos packs oficiales de oQ. Las 3.260 claves del checkpoint estan verificadas por SHA-256 contra sus fuentes. Las 252 claves de los trios `switch_mlp` de expertos enrutados de las capas 6 a 33 provienen del pack oQ4e (4 bits/g64), mientras que las 3.008 claves restantes (atencion, Gated DeltaNet, hyper-connections, shared expert, embeddings, lm_head, vision encoder, cabecera MTP y tabla n-gram) provienen del pack oQ6e (6 bits/g64 con esqueleto de 8 bits y n-gram a 6 bits/g32). El autor no detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se incluye en la model card.

## Capacidades

- Generacion de texto y razonamiento multietapa, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text) mediante vision encoder integrado.
- Decodificacion especulativa por cabecera MTP, que acelera la generacion al proponer varios tokens por paso.
- Manejo de contexto muy largo (hasta 984.000 tokens) gracias a la combinacion de atencion y tabla n-gram de 20.480 millones de parametros.
- Capacidades de codigo y matematicas del modelo base (no cuantificadas en la informacion disponible).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no confirmado explicitamente en la model card, aunque el modelo base Qwen4 suele incluirlo; debe verificarse contra la documentacion oficial.

## Casos de uso

- Analisis de documentos extensos con imagen y texto: la ventana de 984.000 tokens permite procesar informes, contratos o expedientes completos junto con sus figuras y tablas en una sola pasada, sin fragmentacion.
- Asistentes de investigacion multimodal: el modelo puede recibir articulos con graficos y responder preguntas cruzando el contenido visual con el textual, aprovechando el vision encoder y el contexto largo.
- Procesamiento local en Apple Silicon: con 23,74 GB residentes observados en un M5 Max de 128 GB y offload de la tabla n-gram a SSD, es viable desplegar un asistente privado en un portatil de gama alta sin enviar datos a la nube.
- Generacion de codigo asistida en estaciones de trabajo macOS: la decodificacion de 94 a 158 tok/s y un TTFT de 0,17 s permiten integraciones interactivas en editores o pipelines locales, siempre que se valide el soporte de tool calling del modelo base.
- Prototipado rapido de aplicaciones multimodales: la API `omlx.load` simplifica la carga del modelo y procesador, lo que facilita experimentar con pipelines image-text-to-text antes de invertir en infraestructura mayor.
- Evaluacion comparativa de estrategias de cuantizacion: al ser un reensamblaje verificable de dos packs oficiales, sirve como referencia para estudiar el impacto de precision mixta en calidad y memoria en entornos MLX.
- Transcripcion y resumen de reuniones con soporte visual (pizarras, diapositivas): el contexto largo y la entrada de imagen permiten resumir sesiones completas con material grafico asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que la calidad no fue remedida de forma independiente y que la estimacion es de tipo ingenieril, basada en la estructura de la receta.

Los unicos datos de rendimiento disponibles son de inferencia en un host M5 Max de 128 GB con oMLX 0.8.5:

| Metrica | Valor |
|---|---|
| Decode speed | 94-158 tok/s (muestras de 80 y 300 tokens) |
| TTFT | 0,17 s |
| Memoria residente con SSD N-gram Offload | 23,74 GB observados |
| Memoria residente con tabla n-gram en memoria | 42,13 GB estimados |
| Tamano del paquete | 43,080 GB / 40,12 GiB (10 shards) |
| Bits efectivos medios (checkpoint completo) | 6,065 bits/peso |
| Bits efectivos medios (backbone de lenguaje) | 5,377 bits/peso |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 42,13 GB con la tabla n-gram en memoria; 23,74 GB con SSD N-gram Offload activado. El KV cache y los buffers de runtime se suman a estas cifras.
- GPU recomendadas: hardware Apple Silicon; el autor reporta pruebas en un M5 Max con 128 GB de memoria unificada. No se documenta soporte para A100, H100 ni RTX 4090, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con al menos 48-64 GB de memoria unificada para el modo con offload; el modo con tabla n-gram en memoria requiere aproximadamente 42 GB mas overhead.
- Opciones de despliegue: exclusivamente oMLX 0.8.5 o superior (runtime MLX). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Requisito adicional: es obligatorio activar Trust Remote Code, ya que el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Latencia y throughput: TTFT de 0,17 s y decodificacion de 94-158 tok/s en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Runtime |
|---|---|---|---|---|---|
| umixer/Qwen4-35B-A3B-oQ4e-mix6-mtp | 35B (3B activos) | 984k | Mixta 4/6/8 bits | Apache 2.0 | oMLX |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B (3B activos) | 984k | 4 bits/g64 uniforme | Apache 2.0 | oMLX |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) | 984k | 6 bits/g64 uniforme | Apache 2.0 | oMLX |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 984k | BF16 (presumiblemente) | Apache 2.0 | Multiples |

La build mixta ocupa 5,637 GB menos que el pack oQ6e uniforme y 7,86 GB mas que el oQ4e uniforme. La comparativa de calidad entre las tres variantes no esta disponible, ya que el autor no publico mediciones independientes. No se dispone de datos de benchmarks frente a modelos de otras familias con tamano o tarea comparable.

## Limitaciones y advertencias

- La calidad no ha sido verificada de forma independiente; la afirmacion de "calidad oQ6e o superior en el stack de atencion" es una estimacion del autor, no una medicion.
- Requiere Trust Remote Code, lo que implica ejecutar codigo Python del repositorio; debe auditarse antes de usar en entornos sensibles.
- Dependencia exclusiva del runtime oMLX 0.8.5 o superior; no es portable a otros motores de inferencia sin conversion.
- El modelo base puede presentar sesgos y alucinaciones habituales en modelos de lenguaje; no se documentan mitigaciones especificas en esta build.
- Idiomas soportados no declarados en la model card; debe verificarse contra la documentacion del modelo base.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion.
- La ventana de 984.000 tokens es la del modelo base; el rendimiento real con contextos muy largos puede degradarse y no esta medido en esta build.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base y de los packs oQ de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umixer/Qwen4-35B-A3B-oQ4e-mix6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack oQ4e de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pack oQ6e de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Repositorio del cuantizador y runtime oMLX: https://github.com/jundot/omlx
