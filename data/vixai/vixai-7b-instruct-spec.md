# Vixai/Vixai-7B-Instruct-Spec

## Resumen

Vixai-7B-Instruct-Spec es un repositorio publicado por Vixai que, segun su propia model card, no contiene pesos de un modelo entrenado sino la especificacion de arquitectura, la configuracion del tokenizador y los objetivos de evaluacion de referencia del modelo Vixai-7B-Instruct. Es decir, se trata de un documento tecnico versionado en Hugging Face con el tamano de repo a 0.0 GB, lo que confirma que no incluye ficheros de pesos (safetensors u otros) mas alla de configuracion.

La arquitectura descrita corresponde a un transformer decoder-only de tipo Llama con 7.000 millones de parametros, hidden size de 4096, 32 capas, FFN SwiGLU de 14336 y atencion con GQA en proporcion 4:1 (32 cabezas de query, 8 de key/value). La ventana de contexto declarada es de 32.768 tokens con RoPE theta de 500.000, y el vocabulario es de 128.256 entradas.

Su relevancia es limitada como artefacto desplegable: sirve como referencia de arquitectura y como perfil de evaluacion objetivo (GSM8K, MATH-500, HumanEval, IFEval) para quien quiera reproducir o comparar el modelo real. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama con GQA |
| Parametros totales | 7B (aproximado, segun nombre y configuracion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (RoPE theta=500000) |
| Tipos de cuantizacion | FP16, Q5_K_M, Q4_K_M (referenciados en el perfil de evaluacion) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tag declarado); el repo no contiene pesos (0.0 GB) |

Parametros adicionales de arquitectura: hidden size 4096, intermediate size 14336 (SwiGLU), 32 capas, 32 cabezas de query y 8 de key/value (GQA 4:1), vocabulario de 128.256 tokens.

## Arquitectura y entrenamiento

La especificacion describe un transformer decoder-only con las convenciones habituales de la familia Llama: normalizacion RMSNorm, activacion SwiGLU en la FFN, atencion con grouped-query attention en ratio 4:1 y embeddings rotatorios (RoPE) con theta de 500.000 para extender la ventana de contexto hasta 32.768 tokens. El vocabulario de 128.256 entradas es coherente con tokenizadores de tipo Llama 3.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruction tuning supervisado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido, pese a que el tag "reasoning" aparece en el repositorio. El tag "efficient-inference" probablemente hace referencia al uso de GQA para reducir el tamano de la cache KV durante la inferencia.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 32.768 tokens.
- Razonamiento matematico, segun los objetivos de evaluacion declarados (GSM8K, MATH-500).
- Generacion de codigo, segun el objetivo HumanEval declarado.
- Seguimiento de instrucciones, medido con IFEval en modo prompt strict.
- Inferencia eficiente gracias a GQA 4:1, que reduce la memoria de la cache KV frente a atencion multi-cabeza completa.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.

## Casos de uso

- Referencia de arquitectura para replicacion: el repositorio permite a un equipo de infraestructura reconstruir la configuracion exacta (hidden size, capas, GQA, RoPE) para dimensionar memoria y planificar el despliegue del modelo real.
- Evaluacion comparativa de cuantizaciones: el perfil de evaluacion objetivo incluye resultados para FP16, Q5_K_M y Q4_K_M, lo que sirve para estimar la perdida de calidad al comprimir el modelo antes de decidir el formato de despliegue.
- Validacion de pipelines de evaluacion: los objetivos de GSM8K, MATH-500, HumanEval e IFEval permiten comprobar que el harness interno de evaluacion reproduce cifras razonables antes de lanzar un benchmark a escala.
- Base para modelos derivados: con licencia Apache 2.0 y arquitectura Llama estandar, es un punto de partida documentado para fine-tuning sobre tareas en ingles, siempre que se disponga de los pesos del modelo real.
- Documentacion tecnica interna: sirve como ficha de referencia para equipos que integran el modelo en productos y necesitan conocer limites de contexto y vocabulario sin leer el codigo fuente.
- Planificacion de capacidad de inferencia: el detalle de GQA y contexto permite calcular el tamano de cache KV por secuencia y estimar cuantas peticiones concurrentes caben en una GPU dada.
- Razonamiento y matematicas en ingles: si se dispone del modelo real, los objetivos declarados (84.2 en GSM8K 8-shot en FP16) lo situan como candidato para asistentes de resolucion de problemas numericos en ese idioma.

## Benchmarks y rendimiento

Los datos siguientes son objetivos de evaluacion declarados por el autor en la model card, no resultados verificados de forma independiente. Ademas, el repositorio no contiene pesos, por lo que no son reproducibles a partir de este artefacto.

| Benchmark | FP16 | Q5_K_M | Q4_K_M |
|---|---|---|---|
| GSM8K (8-shot) | 84.2 | 83.9 | 82.8 |
| MATH-500 | 58.6 | 58.1 | 56.9 |
| HumanEval (pass@1) | 71.3 | 70.7 | 69.5 |
| IFEval (prompt strict) | 76.8 | 76.4 | 75.1 |

## Requisitos de hardware

- VRAM en FP16: aproximadamente 14 GB solo para pesos, mas cache KV. Con 32.768 tokens de contexto y GQA 4:1 (8 cabezas KV, dimension de cabeza 128, 32 capas), la cache KV ronda 2 GB por secuencia completa en FP16, por lo que se recomienda al menos 24 GB para contexto largo.
- VRAM en Q4_K_M: en torno a 4,5-5 GB de pesos, lo que permite contexto moderado en GPUs de 8-12 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia con contexto completo; RTX 4090 (24 GB) para FP16 con contexto largo o Q4/Q5 con alta concurrencia; RTX 3090/4080 (16-24 GB) para cuantizaciones de 4-5 bits.
- Cabe en GPU de consumo: si, en formato Q4_K_M o Q5_K_M en GPUs de 8 GB o mas, y en FP16 en GPUs de 24 GB con contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), llama.cpp/Ollama para GGUF (formatos Q4_K_M y Q5_K_M referenciados), vLLM como alternativa compatible con arquitectura Llama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Vixai-7B-Instruct-Spec | 7B | 32.768 | Apache 2.0 | No (solo especificacion) |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community License | Si |
| Mistral 7B Instruct v0.3 | 7,3B | 32.768 | Apache 2.0 | Si |
| Qwen2.5 7B Instruct | 7,6B | 32.768 (128K en variantes) | Apache 2.0 | Si |

La comparacion de rendimiento con estas alternativas no esta disponible: el autor no publica resultados frente a terceros y los objetivos declarados no son verificables de forma independiente. En cuanto a contexto, Vixai-7B-Instruct-Spec iguala a Mistral 7B v0.3 y Qwen2.5 7B en 32.768 tokens, pero queda por debajo de Llama 3.1 8B (128.000). La diferencia principal es la disponibilidad: los tres comparables ofrecen pesos descargables, mientras que este repositorio solo contiene la especificacion.

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamano 0.0 GB): no es posible ejecutar inferencia descargandolo directamente.
- Los benchmarks son objetivos declarados por el autor, no resultados verificados; no deben citarse como rendimiento real.
- Idioma limitado al ingles segun la model card; no hay evidencia de capacidades multilingues.
- No se documenta la composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO), por lo que los sesgos son desconocidos.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factualidad ni de calibracion.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, pese al tag "reasoning".
- Aunque la licencia es Apache 2.0, esta se aplica a la especificacion publicada; el uso comercial de los pesos del modelo real deberia verificarse contra la licencia del artefacto que los contenga.
- La fecha de creacion del repositorio (2026-12-09) y la ausencia de pesos sugieren que puede tratarse de un artefacto preliminar o de referencia; conviene confirmar el estado del proyecto antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vixai/Vixai-7B-Instruct-Spec
- Perfil del autor en Hugging Face: https://huggingface.co/Vixai
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
