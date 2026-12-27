# Xylolabs/Qwen4-35B-A3B-MLX-3bit

## Resumen

Qwen4-35B-A3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por Xylolabs el 4 de diciembre de 2026. El modelo base lo desarrolla Qwen (Alibaba) y pertenece a la serie Qwen4, construida sobre una arquitectura híbrida de atención lineal y atención dispersa con mezcla de expertos (MoE). El identificador indica 35 000 millones de parámetros totales y 3000 millones activos por token, aunque el recuento de parámetros no está verificado en la ficha de Hugging Face.

La versión de Xylolabs traslada los pesos de texto a MLX y los cuantiza a 3 bits, reduciendo el repositorio a 28,7 GB para que el modelo pueda ejecutarse en equipos Apple Silicon con memoria unificada. El objetivo es hacer viable la inferencia local de un modelo MoE de gran tamaño en un MacBook Pro o Mac Studio con 48 GB de memoria, a cambio de una pérdida de fidelidad medible respecto a la referencia en BF16.

Su relevancia actual radica en que el ecosistema MLX permite ejecutar modelos de contexto muy largo (hasta 256K según la tabla de hardware del autor) con un tamaño de archivo muy contenido, y en que incluye un drafter MTP de 8 bits de 913 MB para decodificación especulativa dentro de `oMLX`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención híbrida lineal + dispersa; arquitectura Qwen4 |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 1 000 000 de tokens en el modelo base; el autor recomienda 32K, 128K o 256K según la memoria disponible |
| Tipos de cuantizacion | 3 bits (MLX); el autor también publica variantes de 4, 6 y 8 bits |
| Idiomas soportados | No disponible en la ficha del autor; la evaluación del autor incluye coreano, código y prosa |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX; incluye `model-mtp.safetensors` (913 MB, 76 tensores `mtp.*`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de atención lineal y atención dispersa combinada con mezcla de expertos, diseñada para reducir el coste del KV cache en secuencias largas y habilitar una ventana nativa de 1 000 000 de tokens. La serie Qwen4 incorpora además n-gram embeddings, que mejoran la calidad sin añadir cómputo ni memoria de acelerador, según la documentación de Qwen.

La versión de Xylolabs no reentrena el modelo: convierte los pesos de texto de Qwen/Qwen4-35B-A3B (revisión `e45bb9529f`) a MLX y los cuantiza a 3 bits. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Como innovación práctica, el repositorio incluye un drafter MTP (multi-token prediction) de 8 bits con 76 tensores, destinado a decodificación especulativa en `oMLX` cuando se activa `mtp_enabled = true`.

## Capacidades

- Generación de texto y conversación multi-turno mediante `text-generation`.
- Razonamiento y código: el autor evalúa el modelo en cadenas de código y prosa además de WikiText-2.
- Capacidades agénticas de largo horizonte, heredadas del modelo base Qwen4 (la model card de Qwen destaca su enfoque en flujos de trabajo de conocimiento).
- Ejecución local en Apple Silicon mediante `mlx-lm` y `oMLX`.
- Decodificación especulativa con el drafter MTP incluido (913 MB, 8 bits).
- Capacidades multilingües inferidas de la evaluación del autor (coreano incluido), pero la ficha no lista los idiomas soportados.
- Sin capacidades de visión, audio ni tool calling documentadas en la información disponible.

## Casos de uso

- Asistente local en MacBook Pro con 48 GB de memoria unificada: el repositorio de 28,7 GB cabe holgadamente y, según el autor, permite 32K de contexto en un M4/M5 Max con 48 GB.
- Trabajo con documentos largos en Mac Studio M5 Max (128 GB): el autor garantiza 128K de contexto y hasta 256K en M5 Ultra con 256 GB, útil para análisis de contratos, código o memorias extensas.
- Generación de código asistida en local: los datos de evaluación del autor incluyen código y coreano, y el modelo base está orientado a tareas agénticas; se usaría vía `mlx_lm.generate` o `omlx serve` en un flujo de editor.
- Agentes de largo horizonte en autoalojamiento: la ventana nativa de 1M tokens del modelo base y el soporte agéntico documentado por Qwen permiten ejecutar tareas de múltiples pasos sin salir del equipo.
- Servidor de inferencia personal con `oMLX`: `omlx serve --model-dir ./models` habilita un endpoint HTTP local con decodificación especulativa activada por la opción `mtp_enabled`.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con las variantes de 4, 6 y 8 bits, útil para decidir el equilibrio entre huella de memoria y calidad.
- Chat conversacional con baja latencia en hardware limitado: el drafter MTP de 8 bits reduce la penalización propia de un modelo de 35B en cuantización tan agresiva de 3 bits.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización (KL y acuerdo top-1 frente a la referencia en BF16), no benchmarks de tarea estándar (MMLU, HumanEval, GSM8K).

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 held-out | Check 7-Q |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| **Xylolabs MLX-3bit** | 28,67 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 7/7 |

Las métricas se midieron en `mlx-lm` con 80 bloques de WikiText-2, 40 de Chat y 40 de un conjunto reservado de coreano, código y prosa. En la prueba de 7 preguntas, la variante 3 bits corrigió inicialmente su respuesta en la última pregunta; la puntuación evalúa la respuesta final.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: 28,7 GB para los pesos en 3 bits; el autor recomienda 48 GB, 64 GB, 128 GB y 256 GB en función del contexto (32K, 32K, 128K y 256K respectivamente).
- Hardware Apple Silicon: MacBook Pro / Mac Studio con M4 Max o M5 Max (48 GB y 64 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB).
- Cabe en un MacBook Pro con 48 GB de memoria unificada; no está pensado para GPUs NVIDIA o CUDA, ya que los pesos están en formato MLX.
- Despliegue: `mlx_lm.generate` (requiere `mlx >= 0.32.5` y `mlx-lm` con soporte Qwen4, PR #2140) u `oMLX >= 0.8.6rc1` mediante `omlx serve --model-dir ./models` con `mtp_enabled = true`.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio en Hugging Face: 28,7 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Rendimiento de cuantización (KL en WikiText-2) |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-3bit | 35B totales / 3B activos | Hasta 1M (32K–256K en local) | 3 bits MLX | Apache 2.0 | 0,116015 |
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 35B / 3B | Igual | 4 bits MLX | Apache 2.0 | 0,053613 |
| Xylolabs Qwen4-35B-A3B-MLX-6bit | 35B / 3B | Igual | 6 bits MLX | Apache 2.0 | 0,029675 |
| Xylolabs Qwen4-35B-A3B-MLX-8bit | 35B / 3B | Igual | 8 bits MLX | Apache 2.0 | 0,026875 |

Estas cuatro variantes son del mismo autor y familia; no se dispone en la información proporcionada de comparativas con modelos de 30–40B de otros desarrolladores (por ejemplo, serie Llama o Mixtral) ni de sus métricas de benchmark estándar, por lo que esos datos se indican como no disponibles.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada notablemente la fidelidad: KL de 0,116 en WikiText-2 frente a 0,027 en 8 bits, con una caída del acuerdo top-1 de 93,37 % a 86,54 %.
- El modelo base incluye avisos de que los pesos están en formato Hugging Face Transformers; las herramientas habituales (vLLM, SGLang) no pueden cargar directamente la versión MLX, que requiere `mlx-lm` u `oMLX`.
- Soporte de `oMLX` y `mlx-lm` sujeto a requisitos de versión concretos (`mlx >= 0.32.5`, PR #2140, `oMLX >= 0.8.6rc1`); versiones antiguas fallarán.
- No se documentan los idiomas soportados ni restricciones de licencia para uso comercial en la ficha del autor; la licencia Apache 2.0 del modelo base permite uso comercial, pero el modelo base (Qwen) debería consultarse para advertencias adicionales.
- Riesgo de alucinación inherente a los LLM; la cuantización agresiva de 3 bits puede aumentar la probabilidad de respuestas incorrectas o incoherentes en tareas de precisión (código, matemáticas).
- La verificación de la tabla de hardware se basa únicamente en las cifras publicadas por el autor; el usuario debe validar el contexto máximo real con la memoria disponible en su equipo.
- El autor advierte de que el recuento de parámetros no está verificado, por lo que el tamaño efectivo debe inferirse del peso de los archivos (28,7 GB).
- El drafter MTP añade 913 MB extra y solo funciona con la ruta de decodificación especulativa de `oMLX`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-3bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- PR de soporte Qwen4 en `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio `tensix-bfp-gptq` de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado de Qwen: https://www.qwencloud.com/models/qwen4-35b-a3b
