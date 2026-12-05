# occ-ai/Qwen3.5-9B-Unloop

## Resumen

Qwen3.5-9B-Unloop es un ajuste fino (fine-tune) del modelo Qwen3.5-9B desarrollado por OCC AI (occ-ai). Su objetivo es corregir uno de los problemas mas persistentes de los modelos de razonamiento: los bucles de repeticion y el razonamiento ineficiente que consume tokens sin avanzar hacia la respuesta. Para ello, el autor introduce LoopScore, una metrica que detecta frases repetidas e identifica el punto donde comienza el bucle, y entrena con Direct Preference Optimization (DPO) para que el modelo prefiera continuaciones que abandonen el bucle y avancen hacia la solucion.

El modelo mantiene la arquitectura y capacidades del Qwen3.5-9B original (multimodal image-text-to-text, 9.653 millones de parametros, licencia Apache 2.0) pero reduce el looping un 39,5% y las respuestas que agotan el limite de tokens un 71,5% sobre prompts reales seleccionados para provocar bucles. Ademas, consume de media un 29,2% menos de tokens de salida en siete benchmarks con puntuaciones practicamente identicas (media 74,7 frente a 74,2 del modelo base).

Es relevante ahora porque el coste de inferencia de los modelos de razonamiento esta dominado por los tokens generados: eliminar bucles reduce latencia, coste por peticion y fallos en produccion sin sacrificar calidad medible. El modelo funciona sin presence penalty y es menos sensible a los parametros de muestreo que el base, lo que simplifica su despliegue. Existe una version GGUF para inferencia local y una familia completa (0.8B, 2B, 4B y 9B) con el mismo tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos de capas y atencion no disponibles |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 para evaluacion; version GGUF disponible (niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de los checkpoints de Qwen3.5-9B, un transformer multimodal de 9,65B parametros con capacidad image-text-to-text y modo de razonamiento (thinking). El ajuste fino no cambia la arquitectura: se aplica DPO sobre el modelo base para modificar la distribucion de continuaciones en puntos donde el modelo tiende a entrar en bucles.

La innovacion central es LoopScore, una metrica que cuenta frases repetidas y marca donde comienza el bucle; a diferencia del detector `find_inner_repetition` de LiquidAI (Antidoom), tambien detecta frases que se repiten con otro texto intercalado, no solo repeticiones consecutivas. Esto explica que LoopScore detecte bucles en el 6,45% de las respuestas del modelo base frente al 0,35% del detector de LiquidAI. El pipeline de entrenamiento corta la respuesta en el punto de inicio del bucle y entrena con DPO para preferir una continuacion que avance hacia la respuesta. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF adicional) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable.
- Capacidad multimodal image-text-to-text (entrada de imagen y texto), heredada del modelo base.
- Razonamiento eficiente en tokens: reduccion media del 29,2% en tokens de salida en siete benchmarks.
- Resistencia a bucles de repeticion: 39,5% menos respuestas con bucle segun LoopScore.
- Menor tasa de respuestas que agotan el limite de tokens (71,5% menos).
- Funciona sin presence penalty y es menos sensible a los parametros de muestreo que el base.
- Soporte de conversacion multi-turno (tag conversational).
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible; se asume herencia del base pero no esta documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el modo thinking del base las habilita en principio.
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno y, gracias a la reduccion de bucles, evita respuestas que se repiten o agotan el limite de tokens, un fallo frecuente en produccion con modelos de razonamiento.
- Generacion de codigo en pipelines: el modo thinking permite razonar sobre el problema, y la menor verbosidad reduce el coste por peticion en tareas de generacion y revision de codigo dentro de CI/CD.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas combinados con instrucciones textuales.
- Agentes autonomos de varios pasos: la menor tasa de agotamiento de tokens y la insensibilidad a parametros de muestreo reducen fallos intermitentes en cadenas de razonamiento largas.
- Analisis de datos y matematicas con presupuesto de tokens ajustado: el ahorro del 29,2% en tokens de salida con calidad equivalente permite servir mas peticiones por GPU.
- Despliegue en local o edge con GGUF: la version cuantizada permite ejecutar el modelo en hardware de consumo para prototipos, asistentes personales o entornos sin GPU de datacenter.
- Evaluacion comparativa de razonamiento: util como referencia para medir el impacto del looping en benchmarks de razonamiento, ya que el autor publica comparaciones directas contra el base.

## Benchmarks y rendimiento

Los datos publicados comparan Qwen3.5-9B y Qwen3.5-9B-Unloop en BF16 con thinking activado, cada uno con sus ajustes de muestreo recomendados.

| Metrica | Base | Unloop | Reduccion relativa |
|---|---|---|---|
| Respuestas con bucle (LoopScore) | 6,45% | no disponible en el extracto | 39,5% |
| Respuestas que agotan el limite de tokens | no disponible | no disponible | 71,5% |
| Tokens de salida (media en 7 benchmarks) | referencia | -29,2% | 29,2% |
| Puntuacion media en 7 benchmarks | 74,2 | 74,7 | +0,5 puntos |

La evaluacion de bucles se realizo sobre 6.000 prompts reales del dataset Antidoom-mix de LiquidAI, con un maximo de 8.192 tokens por respuesta. El desglose por benchmark individual no esta disponible en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda GPU con 24 GB o mas.
- VRAM estimada en cuantizacion GGUF: no disponible el detalle de niveles; en Q4 el orden de magnitud seria de unos 5-6 GB, pero no se confirma en la informacion.
- GPU recomendadas: A100 40/80 GB, H100, L40S para BF16 en produccion; RTX 4090 (24 GB) puede ejecutar BF16 con contexto limitado o cuantizaciones.
- GPU de consumo: probable en cuantizaciones GGUF (RTX 3060 12 GB, RTX 4070, RTX 4090); niveles concretos no confirmados.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama mediante el repo GGUF, y servidores compatibles con endpoints (tag endpoints_compatible). vLLM y TGI no se mencionan explicitamente.
- Latencia y throughput: no disponibles; la reduccion del 29,2% en tokens de salida implica una mejora proporcional en coste y latencia respecto al base con la misma calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Unloop | 9,65B | no disponible | Fine-tune DPO anti-bucle sobre Qwen3.5-9B | Apache 2.0 | HF + GGUF |
| Qwen3.5-9B (base) | 9,65B | no disponible | Modelo original multimodal con thinking | Apache 2.0 | HF |
| Qwen3.5-4B-Unloop | ~4B | no disponible | Mismo tratamiento anti-bucle, menor tamano | Apache 2.0 | HF + GGUF |
| Qwen3.5-0.8B / 2B-Unloop | 0,8B / 2B | no disponible | Variantes ligeras para edge | Apache 2.0 | HF + GGUF |

La comparativa principal es contra el propio modelo base: Unloop mantiene la puntuacion media (74,7 frente a 74,2) con un 29,2% menos de tokens de salida y un 39,5% menos de bucles. Frente a alternativas de otros fabricantes del mismo tamano, no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Los datos de evaluacion los publica el propio autor del fine-tune; no hay validacion independiente en la informacion disponible.
- La evaluacion de bucles se limita a 6.000 prompts de Antidoom-mix, seleccionados precisamente por provocar bucles; el comportamiento en dominios muy distintos no esta medido.
- El desglose por benchmark individual y los resultados en benchmarks estandar no se publican en el extracto disponible.
- Idiomas soportados no documentados; el rendimiento multilingue puede diferir del base.
- Riesgo de alucinacion inherente a los modelos de razonamiento; la reduccion de bucles no elimina errores factuales.
- Longitud de contexto no documentada en la informacion proporcionada; verificar en la configuracion del modelo antes de disenar flujos con contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repo y los terminos del modelo base.
- El DPO puede alterar el estilo de razonamiento; aunque las puntuaciones medias son equivalentes, conviene validar en el dominio concreto de produccion.
- No se confirma soporte explicito de tool calling ni de agentes; verificar empiricamente antes de depender de ello.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop
- Version GGUF: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop-GGUF
- Coleccion Qwen3.5-Unloop: https://huggingface.co/collections/occ-ai/qwen35-unloop
- GitHub de OCC AI: https://github.com/optimal-cognitive-core
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Antidoom-mix (LiquidAI): https://huggingface.co/datasets/LiquidAI/antidoom-mix-v1.0
- Repo Antidoom (detector de repeticiones): https://github.com/Liquid4All/antidoom
- Licencia: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop/blob/main/LICENSE
