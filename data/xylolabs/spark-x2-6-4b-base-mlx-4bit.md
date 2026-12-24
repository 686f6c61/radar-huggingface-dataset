# Xylolabs/Spark-X2.6-4B-Base-MLX-4bit

## Resumen

Spark-X2.6-4B-Base-MLX-4bit es una cuantización en 4 bits preparada para MLX del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs el 3 de diciembre de 2026. MLX es el framework de Apple para aprendizaje automático en Apple Silicon, de modo que esta versión está pensada para ejecutar el modelo en Mac con memoria unificada (MacBook Air, MacBook Pro, Mac mini, Mac Studio) mediante la librería `mlx-lm`.

El modelo base tiene 4.000 millones de parámetros según su propio nombre comercial y una longitud de contexto documentada de 32K tokens en la tabla de hardware de la model card. La cuantización ocupa 2,4 GB en disco y emplea una mezcla de precisión (4, 6 y 8 bits con estelas afines de grupo 64) que, según el autor, mantiene un 89,26 % de coincidencia top-1 con la referencia BF16 en WikiText-2.

Es relevante porque demuestra cuantización agresiva con calibración OBS (Optimal Brain Surgeon) sobre un modelo de 4B, con métricas de degradación publicadas frente al BF16 y una alternativa en 8 bits, lo que permite a desarrolladores evaluar el compromiso entre huella de memoria y fidelidad antes de integrarlo en flujos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer decodificador por el pipeline `text-generation`, pero la model card no lo especifica) |
| Parametros totales | 4B segun el nombre del modelo base; no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX con mezcla 4/6/8 bits, afines de grupo g=64 y normas/escalas/sesgos en BF16; existe version hermana de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 2,4 GB en repositorio |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base XHToken/Spark-X2.6-4B-Base, ni el número de tokens de entrenamiento, ni si se aplicó RLHF o DPO. Lo único documentado es el proceso de cuantización: Xylolabs aplica un esquema mixto de 4, 6 y 8 bits con afines de grupo de 64 elementos, usando calibración OBS, y conserva normas, escalas y sesgos en BF16. La librería de ejecución es `mlx` y el modelo requiere `mlx-lm` de Apple.

El autor publica métricas de degradación respecto a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar el coste de la cuantización: con 4 bits la KL media en WikiText-2 es 0,039792 frente a 0,0015799540007298508 de la versión de 8 bits, y la coincidencia top-1 cae del 98,32 % al 89,26 %. En prosa reservada, la KL es 0,029558 y la coincidencia top-1 del 90,62 %. El repositorio cuenta con un archivo BENCHMARKS.md con datos adicionales, no incluido en la información proporcionada.

## Capacidades

- Generación de texto autorregresiva (pipeline `text-generation`).
- Conversacional (etiqueta `conversational` en los metadatos).
- Contexto de hasta 32K tokens, apto para documentos largos o diálogos extensos.
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- Tool calling, function calling, razonamiento o agentes: no especificado en la model card.
- Multilingüismo: no disponible; el autor no declara la lista de idiomas.
- Vision o audio: no disponibles; el pipeline es exclusivamente de texto.
- Mode de razonamiento o etiquetas think: no mencionado.

## Casos de uso

- Asistente de escritura local en Mac: el modelo cabe en 2,4 GB y se carga con `mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-Base-MLX-4bit`, lo que permite completar texto y redactar en un portátil con 16 GB de memoria unificada sin conexión a la nube.
- Resumen de documentos largos: con 32K tokens de contexto puede ingerir informes extensos o transcripciones y condensarlos, siempre evaluando la degradación de calidad frente al BF16 por la cuantización en 4 bits.
- Prototipado de aplicaciones conversacionales en Apple Silicon: la etiqueta `conversational` y `mlx` permiten integrar el modelo en apps de macOS o iOS con el backend de MLX, antes de decidir si se pasa a la versión de 8 bits para producción.
- Comparativa de fidelidad de cuantización: el par 4-bit/8-bit con métricas KL publicadas sirve como banco de pruebas para investigar esquemas de cuantización mixta 4/6/8 bits con calibración OBS.
- Generación de texto en entornos con restricciones de memoria: MacBook Air de 16 GB o Mac mini pueden ejecutar el modelo mientras mantienen memoria libre para el sistema y otras apps, según la tabla del autor.
- Evaluación de licencia permisiva: al ser Apache-2.0, el modelo puede servir de base para prototipos comerciales o experimentos académicos sin restricciones de uso comercial, comprobando antes el rendimiento real en la tarea objetivo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de cuantización frente a la referencia BF16, no de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (mixto 4/6/8 bits, g=64) | 2,40 GB | 0,039792 | 89,26 % | 0,029558 | 90,62 % |
| Xylolabs MLX 8-bit | 4,37 GB | 0,0015799540007298508 | 98,31862745098039 % | 0,0006734519791567371 | 98,87254901960785 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio pesa 2,4 GB, por lo que la inferencia en MLX requiere aproximadamente esa cantidad más el estado KV (que crece con el contexto hasta 32K tokens).
- Según la tabla del autor, el modelo cabe con contexto de 32K en equipos Apple Silicon con memoria unificada desde 16 GB (MacBook Air/Mac mini) hasta 256 GB (Mac Studio Ultra), pasando por 24, 36, 48, 64 y 128 GB.
- GPU recomendadas: específico para Apple Silicon; no se documenta compatibilidad con NVIDIA ni AMD en la model card.
- Consumer GPU: no aplica aquí; el formato MLX no se ejecuta en GPUs de PC. Para GPUs de consumo habría que buscar el modelo base en formatos GGUF u otros, no disponibles en la información proporcionada.
- Despliegue: `mlx-lm` (`mlx_lm.generate`); otros motores como vLLM, llama.cpp, Ollama o TGI no son compatibles con el formato MLX y no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-MLX-4bit (este) | 4B (no verificado) | 32K | 4-bit MLX mixto 4/6/8 bits | Top-1 89,26 % en WikiText-2 frente a BF16 | Apache-2.0 | Hugging Face, cooperación con Xylolabs/Spark-X2.6-4B-Base-MLX-8bit y el base XHToken/Spark-X2.6-4B-Base |
| Spark-X2.6-4B-Base-MLX-8bit | 4B (no verificado) | 32K | 8-bit MLX | Top-1 98,32 % en WikiText-2 frente a BF16 | Apache-2.0 | Hugging Face |
| Spark-X2.6-4B-Base (BF16) | 4B (no verificado) | 32K (según MAE de la variante) | sin cuantizar | referencia | no disponible | Hugging Face, `XHToken/Spark-X2.6-4B-Base` |
| Otros modelos 4B cuantizados para Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la información suministrada |

## Limitaciones y advertencias

- La cuantización en 4 bits introduce una degradación medible: la coincidencia top-1 en WikiText-2 cae a 89,26 % y la KL media es 0,039792, frente a 98,32 % y 0,0015799540007298508 de la versión de 8 bits. Para tareas sensibles puede ser preferible la variante de 8 bits.
- No se ha evaluado el modelo en benchmarks de tareas como MMLU, HumanEval o GSM8K en la información disponible; cualquier afirmación de calidad debe medirse empíricamente.
- Idiomas soportados no disponibles; no asumir buen rendimiento en castellano sin prueba previa.
- Riesgo de alucinación no cuantificado; serán los modelos conversacionales típicos, agravados por la cuantización.
- Licencia Apache-2.0: permite uso comercial, redistribución y modificación siempre que se respeten los términos (aviso de licencia, indicación de cambios, etc.).
- El modelo depende de `mlx-lm` y código personalizado (`custom_code`); no es portable a otros motores sin reconvertir.
- La model card etiqueta el modelo como `base`, no como `instruct`; el pipeline `text-generation` y la etiqueta `conversational` no garantizan instrucciones alineadas sin aplicar plantillas o fine-tuning adicional.
- El tamaño del repositorio (2,4 GB) no debe confundirse con la VRAM real: el estado KV y las métricas de contexto pueden elevar los requisitos.
- El recuento de parámetros de 4B proviene del nombre del modelo base y no del repositorio; no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante de 8 bits: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-mlx-4bit/
- Repositorio de MLX-LM: https://github.com/ml-explore/mlx-lm
- Herramienta de cuantización referenciada: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg (repositorio tensix-bfp-gptq de XylolabsInc)
- Archivo de benchmarks del repositorio: ./BENCHMARKS.md
