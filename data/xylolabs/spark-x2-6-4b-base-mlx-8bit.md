# Xylolabs/Spark-X2.6-4B-Base-MLX-8bit

## Resumen

Spark-X2.6-4B-Base-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs (revision del modelo base `ec7af5e1`). El modelo original es un transformer de tipo base con aproximadamente 4.000 millones de parametros (segun la convencion de nombres del modelo base), orientado a generacion de texto y conversacion. La cuantizacion esta pensada para ejecutarse en Apple Silicon mediante mlx-lm.

Su relevancia practica reside en la eficiencia: el checkpoint de 8 bits ocupa 4,37 GB (el repositorio completo, 4,4 GB) y mantiene una divergencia KL media de 0,001580 frente a la referencia BF16 en WikiText-2, con un 98,32 % de acuerdo top-1, muy por encima de la variante de 4 bits del mismo autor (KL 0,0398, top-1 89,26 %). Es, por tanto, una opcion viable para inferencia local en equipos Mac con 16 GB o mas de memoria unificada y ventanas de contexto declaradas de 32K.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors con codigo personalizado y libreria MLX. No se dispone de informacion detallada sobre datos de entrenamiento, idiomas ni resultados de benchmarks de tarea en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `spark2_5`, codigo personalizado); detalles internos no disponibles |
| Parametros totales | No disponible (el identificador indica 4B; el recuento figura como no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8 bits afin de grupo g=64, con normas/escalas/sesgos en BF16; existen variantes MLX 4-bit (OBS) y BF16 del mismo modelo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base (tipo de atencion, uso de RoPE, normalizacion, si emplea Mixture of Experts o mecanismos hibridos). Lo unico documentado es la etiqueta de arquitectura `spark2_5` en los metadatos de la libreria MLX y que se trata de un modelo `base`, es decir, sin ajuste instructivo o conversacional documentado, aunque el pipeline es `text-generation` y aparece la categoria conversacional en los tags.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF, DPO o SFT. El unico procedimiento tecnico documentado es el propio proceso de cuantizacion: cuantizacion afin de 8 bits con grupo de 64, manteniendo en BF16 las normas, escalas y sesgos. La model card compara el resultado con la variante 4-bit (OBS) mediante divergencia KL media y acuerdo top-1 frente a BF16.

## Capacidades

- Generacion de texto autoregresiva en un paso, con ventana declarada de 32K tokens.
- Uso como modelo base para ajuste fino o para servir de punto de partida a tareas derivadas.
- Inferencia en Apple Silicon mediante `mlx-lm` (CLI `mlx_lm.generate`).
- Cuantizacion de 8 bits con perdida de precision muy baja respecto a BF16 (KL 0,001580, top-1 98,32 % en WikiText-2).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue ni idiomas concretos.

## Casos de uso

- Prototipado local en Mac: ejecutar generacion de texto con `mlx_lm.generate` en un MacBook Air de 16 GB, aprovechando que el checkpoint ocupa 4,37 GB y cabe holgadamente en memoria unificada.
- Evaluacion comparativa de cuantizaciones: usar la tabla de KL y top-1 de la model card para decidir entre la variante de 8 bits (4,37 GB) y la de 4 bits (2,4 GB) segun el presupuesto de memoria y la tolerancia a perdida de precision.
- Ajuste fino posterior en Apple Silicon: servir de base cuantizada o de referencia BF16 para experimentos de LoRA o research sobre MLX en equipos de escritorio.
- Procesamiento de documentos largos hasta 32K tokens: resumen, extraccion y reescritura de textos extensos en local sin dependencia de la nube, dentro del limite de contexto declarado.
- Generacion offline en entornos sin conectividad o con requisitos de privacidad: al ejecutarse con mlx-lm sobre hardware propio, el contenido de las peticiones no sale del dispositivo.
- Pipeline de investigacion reproducible: fijar la revision `ec7af5e1` y el formato MLX para comparar resultados con el modelo base XHToken/Spark-X2.6-4B-Base en los mismos prompts.
- Base para demos y pruebas de concepto de agentes: emplearlo como motor de generacion en un flujo mayor, aunque sin garantias documentadas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin g=64, normas/escalas/sesgos BF16) | 4,37 GB | 0,001580 | 98,32 % | 0,000673 | 98,87 % |
| Xylolabs MLX 4-bit (OBS) | 2,4 GB | 0,0398 | 89,26 % | 0,0296 | 90,62 % |

## Requisitos de hardware

- Tamano de pesos: 4,37 GB en el checkpoint de 8 bits; repositorio de 4,4 GB.
- Memoria unificada recomendada: 16 GB o mas en Apple Silicon segun la tabla de hardware de la model card (MacBook Air, Mac mini, MacBook Pro, Mac Studio).
- Contexto declarado en la tabla de hardware: 32K en todos los equipos listados (16, 24, 36, 48, 64, 128 y 256 GB).
- GPU: el formato MLX esta orientado a Apple Silicon; no se menciona soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CPU generica.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-Base-MLX-8bit --prompt "Hello"`); no se documenta vLLM, llama.cpp, Ollama ni TGI. Existe una guia en Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Spark-X2.6-4B-Base-MLX-8bit | ~4B (no verificado) | 32K | 8 bits afín g=64, MLX safetensors | KL 0,001580 / top-1 98,32 % (WikiText-2) | Apache 2.0 |
| Xylolabs/Spark-X2.6-4B-Base-MLX-4bit | ~4B (no verificado) | No disponible | 4 bits (OBS), MLX | KL 0,0398 / top-1 89,26 % (WikiText-2) | Apache 2.0 |
| XHToken/Spark-X2.6-4B-Base | ~4B (no verificado) | No disponible | BF16 original (referencia) | Referencia de comparacion | Apache 2.0 (segun metadatos) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo `base`: no hay documentacion de ajuste instructivo, RLHF, DPO ni alineacion conversacional, por lo que la calidad de seguimiento de instrucciones no esta garantizada.
- Riesgo de alucinacion: inherente a un modelo de lenguaje base; no se han publicado evaluaciones de factualidad.
- Idiomas: no se dispone de lista de idiomas soportados ni de evaluaciones por idioma.
- Contexto limitado a 32K segun la model card; no se especifica la calidad del modelo en el limite de la ventana.
- Dependencia de Apple Silicon: el formato MLX no es directamente portable a otros entornos sin conversion.
- El recuento de parametros figura como no verificado en los metadatos; el tamano 4B proviene unicamente del nombre del modelo.
- La cuantizacion introduce degradacion respecto a BF16; la variante de 8 bits es de baja perdida segun la KL publicada, pero no hay garantias por tarea.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; revisar los metadatos de la libreria `mlx` y el codigo personalizado incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (BENCHMARKS.md del repositorio): https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit/blob/main/BENCHMARKS.md
