# Xylolabs/Llama-3.1-8B-MLX-8bit

## Resumen

Llama-3.1-8B-MLX-8bit es una conversión cuantizada a 8 bits del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs y empaquetada específicamente para la librería mlx-lm de Apple. No se trata de un modelo nuevo ni de un fine-tune: es el mismo checkpoint denso de 8.030.261.248 parámetros de Meta, con los pesos transformados a cuantización afín de 8 bits (group size 64) y escalas, sesgos y normas en bfloat16, para ejecutarse de forma nativa sobre el framework MLX en hardware Apple Silicon.

El problema que resuelve es de despliegue: permite correr un modelo de 8B en Macs con memoria unificada limitada manteniendo una fidelidad muy alta respecto al BF16 original. Según la model card, la versión de 8 bits ocupa 8,53 GB y alcanza una divergencia KL de 0,001399 y un 98,06% de acuerdo top-1 frente al BF16 en WikiText-2, muy por encima de la variante de 4 bits del mismo autor (90,66% top-1). Es relevante para desarrolladores que quieren inferencia local en Mac sin renunciar prácticamente a la calidad del modelo original.

Al derivar del checkpoint base (no instruction-tuned), el modelo es un generador de texto puro: no incorpora ajuste por instrucciones ni plantilla de chat propia. La ventana de contexto heredada de Llama 3.1 es de 128.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no verificada en la model card) |
| Tipos de cuantizacion | 8-bit afín, group size 64, escalas/sesgos/normas en bfloat16 |
| Idiomas soportados | no disponible (la model card no detalla idiomas) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |
| Tamano del repo | 8,5 GB (pesos cuantizados: 8,53 GB) |
| Modelo base | meta-llama/Llama-3.1-8B (relación: quantized) |
| Versión de mlx-lm | 0.32.2 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B original de Meta: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, sin mezcla de expertos. Xylolabs no ha reentrenado ni ajustado el modelo; su aportación es la conversión de pesos a MLX y la cuantización afín de 8 bits con group size 64, manteniendo escalas, sesgos y capas de normalización en bfloat16 para preservar precisión. No hay información en la model card sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF ni DPO, porque el entrenamiento corresponde íntegramente a Meta y no se documenta en esta ficha.

La innovación destacable es la evaluación de fidelidad que publica el autor: compara la salida del modelo cuantizado contra el BF16 del mismo commit (d04e592b) midiendo divergencia KL y acuerdo top-1 sobre 80 chunks de 512 tokens de WikiText-2 y 40 chunks de texto retenido, con token BOS 128000 por chunk. Los resultados sitúan la pérdida de calidad del 8-bit en un orden de magnitud inferior a la de la cuantización de 4 bits.

## Capacidades

- Generación de texto autoregresiva con el modelo base Llama 3.1 8B.
- Razonamiento general y conocimiento enciclopédico heredados del checkpoint base.
- Generación de código y matemáticas a nivel del modelo original (sin ajuste específico).
- Capacidad multilingüe del Llama 3.1 base (la model card no enumera idiomas concretos).
- No incluye modo de razonamiento explícito ni etiquetas think.
- No dispone de plantilla de chat ni ajuste por instrucciones: al ser pesos base, requiere prompting de completado o un fine-tune posterior para uso conversacional.
- No soporta visión ni audio.
- Tool calling y comportamiento agéntico: no documentados ni garantizados en esta conversión; dependen de la variante instruct, no de estos pesos base.
- Ejecución nativa en Apple Silicon mediante mlx-lm.

## Casos de uso

- Inferencia local en Mac para prototipado: cargar el modelo con mlx-lm y generar completados en un Mac con memoria unificada suficiente, aprovechando los 8,53 GB de pesos y la aceleración Metal de MLX.
- Evaluación de cuantizaciones: usar esta variante como referencia de alta fidelidad (98,06% top-1 frente a BF16) al comparar esquemas de cuantización en pipelines propios.
- Generación de texto por completado en investigación: tareas de continuación, análisis de corpus y generación de datos sintéticos donde no se necesita un modelo ajustado a instrucciones.
- Base para fine-tuning ligero: al ser pesos base, sirve como punto de partida para LoRA o ajuste completo orientado a una tarea concreta antes de cuantizar de nuevo.
- Experimentación educativa con MLX: ejemplo práctico de cómo convertir y cuantizar un modelo de 8B para el ecosistema Apple sin salir del framework.
- Pruebas de regresión de calidad: medir KL y acuerdo top-1 de otras conversiones contra esta referencia de 8 bits documentada por el autor.
- Despliegue en estaciones de trabajo Apple para tareas batch de generación de texto donde prima la privacidad y no hay GPU NVIDIA disponible.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente al BF16 del mismo modelo, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Texto retenido KL | Texto retenido top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,53 GB | 0,001399 | 98,06% | 0,001207 | 98,20% |
| MLX 4-bit | 4,64 GB | 0,037686 | 90,66% | 0,025261 | 91,38% |
| GGUF Q4_K_M (referencia) | 4,92 GB | 0,029846 | 92,16% | 0,026917 | 91,72% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 8,53 GB; se recomienda al menos 16 GB de memoria unificada para dejar margen a la caché KV y al contexto, y 24-32 GB para contextos largos.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; el repo está empaquetado para mlx-lm, no para CUDA.
- GPU NVIDIA: no es el destino de esta conversión; para A100, H100 o RTX 4090 conviene usar los pesos originales en safetensors o la variante GGUF del mismo autor.
- Cabe en Mac consumer con memoria unificada de 16 GB o superior; en equipos de 8 GB no es viable.
- Despliegue: `mlx_lm.generate --model Xylolabs/Llama-3.1-8B-MLX-8bit` con mlx-lm 0.32.2. No está pensado para vLLM, TGI ni llama.cpp; para llama.cpp existe la variante GGUF de Xylolabs.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8,03B | 128.000 (heredado) | 8-bit MLX | Llama 3.1 Community | Hugging Face, 39 descargas |
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8,03B | 128.000 (heredado) | 4-bit MLX | Llama 3.1 Community | Hugging Face |
| Xylolabs/Llama-3.1-8B-GGUF | 8,03B | 128.000 (heredado) | GGUF (Q4_K_M y otras) | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B (BF16) | 8,03B | 128.000 | BF16 | Llama 3.1 Community | Hugging Face |

La diferencia clave frente a las alternativas es el equilibrio tamaño/fidelidad: el 8-bit MLX ofrece un 98,06% de acuerdo top-1 con 8,53 GB, mientras que el 4-bit MLX baja al 90,66% con 4,64 GB y el GGUF Q4_K_M se queda en 92,16% con 4,92 GB. Frente al BF16 original, la pérdida es marginal a cambio de aproximadamente la mitad del espacio.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones multi-turno sin un fine-tune o prompting adecuado.
- Riesgo de alucinación inherente al Llama 3.1 8B original; no se documentan mitigaciones adicionales en esta conversión.
- La cuantización introduce una pérdida pequeña pero medible (KL 0,001399 en WikiText-2); en tareas sensibles a la precisión conviene validar contra el BF16.
- La model card no documenta sesgos, idiomas soportados ni evaluación de seguridad; se heredan las características del checkpoint de Meta.
- Licencia Llama 3.1 Community: uso comercial permitido con condiciones (atribución, política de uso aceptable y restricciones para empresas con más de 700 millones de usuarios mensuales); revisar LICENSE y USE_POLICY.md antes de producción.
- Dependencia de mlx-lm 0.32.2 y de hardware Apple Silicon; no es portable a CUDA sin reconvertir los pesos.
- El repo tiene muy poca tracción (39 descargas, 0 likes) y una única release del 2 de diciembre de 2026; no hay historial de mantenimiento.
- No hay datos publicados de latencia, throughput ni rendimiento en tareas, lo que dificulta planificar capacidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
