# Xylolabs/Spark-X2.6-4B-Base-MLX-8bit

## Resumen

Spark-X2.6-4B-Base-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo original es un transformer de 4.112.079.360 parametros (aproximadamente 4B) orientado a generacion de texto y conversacion, con una ventana de contexto de 32K tokens segun la tabla de hardware de la model card. La cuantizacion 8-bit reduce el peso del repositorio a 4,4 GB, lo que permite ejecutarlo en equipos con 16 GB de memoria unificada.

El interes de esta ficha reside en que es una cuantizacion, no un modelo nuevo: preserva el comportamiento del checkpoint BF16 de referencia con una divergencia KL media de 0,001580 sobre WikiText-2 y un 98,32% de acuerdo top-1, lo que la convierte en una opcion practica para desplegar el modelo en portatiles y equipos de sobremesa de Apple sin renunciar practicamente a la fidelidad del original. Se publica junto a una variante de 4 bits calibrada con OBS (Hessian) para escenarios con menor presupuesto de memoria.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantizacion MLX con calibracion y evaluacion KL contra BF16; por otro, ofrece un punto de entrada de bajo coste para experimentar con el modelo base Spark-X2.6-4B en hardware consumer de Apple. La licencia Apache 2.0 facilita su uso comercial, aunque la model card no detalla el entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); formato MLX |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine (group size 64, normas/escalas/sesgos en BF16); existe variante 4-bit OBS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineacion. Lo unico confirmado es que se trata de un modelo de generacion de texto con tag `spark2_5`, que el repositorio incluye codigo personalizado (`custom_code`) y que la cuantizacion se ha realizado en el ecosistema MLX de Apple.

La innovacion tecnica documentada esta en la propia cuantizacion: 8 bits con esquema affine y group size 64, manteniendo normas, escalas y sesgos en BF16. La variante de 4 bits utiliza calibracion OBS (Optimal Brain Surgeon) basada en la matriz Hessiana. El autor publica metricas de fidelidad frente a la referencia BF16: divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada, lo que permite evaluar objetivamente la perdida por cuantizacion.

## Capacidades

- Generacion de texto autoregresiva y conversacion (pipeline `text-generation`, tag `conversational`).
- Ejecucion nativa en Apple Silicon mediante la libreria MLX (`mlx_lm.generate`).
- Contexto de hasta 32K tokens segun la tabla de hardware del autor.
- Cuantizacion de 8 bits con fidelidad casi identica al BF16 de referencia (98,32% top-1 en WikiText-2).
- Variante de 4 bits disponible para entornos con menos memoria.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB para probar prompts y flujos conversacionales sin GPU dedicada, gracias a los 4,4 GB de pesos y al contexto de 32K.
- Asistente de escritorio offline: integrar el modelo en una aplicacion nativa de macOS que procese documentos largos (hasta 32K tokens) sin enviar datos a la nube, aprovechando la licencia Apache 2.0.
- Investigacion sobre cuantizacion: usar esta ficha como referencia para comparar la perdida KL y el acuerdo top-1 entre las variantes 8-bit y 4-bit OBS del mismo modelo base en tareas de evaluacion de compresion.
- Generacion de texto en lote sobre Apple Silicon: procesar resumenes o reescrituras de corpus en un Mac Studio con 64-128 GB de memoria unificada, donde el modelo cabe holgadamente y puede mantener contextos largos.
- Base para fine-tuning ligero: partir del checkpoint cuantizado o del base para adaptaciones con LoRA en entornos MLX, dado el soporte de `custom_code` y el formato safetensors.
- Evaluacion comparativa de modelos de 4B: emplear el modelo como linea base en pruebas de calidad de generacion frente a otras alternativas del mismo tamano en hardware consumer.
- Despliegue en entornos educativos: laboratorios con equipos Apple que necesiten un modelo de generacion de texto con licencia permisiva y sin dependencia de servicios externos.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 4,37 GB | 2,4 GB |
| WikiText-2 KL | 0,001580 | 0,039792 |
| WikiText-2 top-1 | 98,32% | 89,26% |
| Held-out KL | 0,000673 | 0,029558 |
| Held-out top-1 | 98,87% | 90,62% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,4 GB de pesos; en la practica el autor indica que cabe en equipos con 16 GB de memoria unificada manteniendo contexto de 32K.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 16, 24, 36, 48, 64, 128 o 256 GB segun la tabla del autor (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra).
- Cabe en GPU consumer de Apple: si, desde 16 GB de memoria unificada. No se documenta soporte para GPU NVIDIA o AMD en esta variante MLX.
- Opciones de despliegue: `mlx_lm` (libreria MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Spark-X2.6-4B-Base-MLX-8bit | 4,11B | 32K | MLX safetensors 8-bit | Apache 2.0 | 4,37 GB; KL 0,001580 |
| Xylolabs/Spark-X2.6-4B-Base-MLX-4bit | 4,11B | 32K | MLX safetensors 4-bit OBS | Apache 2.0 | 2,4 GB; KL 0,039792 |
| XHToken/Spark-X2.6-4B-Base | 4,11B | no disponible | BF16 | Apache 2.0 (segun modelo derivado) | Referencia de fidelidad |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otros autores; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantizacion: introduce una perdida pequena pero medible frente al BF16 (KL 0,001580 en WikiText-2), que puede acumularse en generaciones largas o tareas sensibles.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el comportamiento tipico de un modelo de 4B sin datos de alineacion documentados.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue fuera del idioma o idiomas del entrenamiento original.
- La variante esta pensada exclusivamente para MLX y Apple Silicon; no es portable directamente a CUDA sin conversion.
- El tag `custom_code` implica que la carga requiere `trust_remote_code` en algunos entornos, con el riesgo asociado de ejecutar codigo del repositorio.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base XHToken/Spark-X2.6-4B-Base antes de un uso comercial.
- El contexto de 32K figura en la tabla de hardware, no en una especificacion formal del modelo base; conviene validarlo empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repo): no disponible como enlace absoluto en la informacion proporcionada.
