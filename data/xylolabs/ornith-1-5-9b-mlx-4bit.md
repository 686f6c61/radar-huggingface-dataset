# Xylolabs/Ornith-1.5-9B-MLX-4bit

## Resumen

Ornith-1.5-9B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs el 3 de diciembre de 2026. El modelo base pertenece a la familia qwen3_5, segun las etiquetas del repositorio, y esta orientado a generacion de texto y uso conversacional. La cuantizacion emplea calibracion Hessian OBS de 4 bits y se distribuye en safetensors con la libreria mlx.

El problema que resuelve es el despliegue de un modelo de 9B de parametros en equipos Apple Silicon con memoria unificada limitada: el repositorio ocupa 5,5 GB, lo que permite ejecutarlo en MacBook Air o Mac mini de 16 GB con una ventana de contexto de 32K segun la tabla de hardware del autor. La ficha se centra en esta variante cuantizada; los datos del modelo base (entrenamiento, capacidades exactas, benchmarks) no estan disponibles en la informacion proporcionada.

La relevancia actual radica en que ofrece una alternativa local y con licencia MIT para inferencia en macOS, con soporte de decodificacion especulativa MTP en oMLX 0.8.6rc1 o superior y evaluacion de divergencia KL frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas del repositorio); detalles no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit (MLX), calibracion Hessian OBS; existen variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es ornith-ai/Ornith-1.5-9B, de arquitectura qwen3_5 segun las etiquetas del repositorio, aunque no se dispone de detalles sobre numero de capas, atencion, datos de entrenamiento, tokens vistos ni si se aplico RLHF o DPO. Esta variante es una cuantizacion post-entrenamiento en 4 bits para el framework MLX de Apple, calibrada con el metodo Hessian OBS (segundo orden) y evaluada frente a la referencia BF16 mediante divergencia KL en WikiText-2, conversacion y prosa reservada.

La innovacion tecnica destacable es la evaluacion cuantitativa de la perdida de precision: la variante 4-bit (por debajo de 4,5 bpw) alcanza una KL media de 0,046265 en WikiText-2 con un 90,18 % de acuerdo top-1, y 0,032751 de KL en chat con 92,47 % de acuerdo top-1. El autor indica que esta pensada para entornos con memoria limitada, mientras que la variante 8-bit (9,805 GB) logra 0,002737 de KL y 97,41 % de acuerdo top-1. Tambien se menciona decodificacion especulativa MTP en oMLX >= 0.8.6rc1, activable con `mtp_enabled = true`.

## Capacidades

- Generacion de texto y uso conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidad especial: decodificacion especulativa MTP en oMLX >= 0.8.6rc1.
- Compatibilidad con el ecosistema ml-explore/mlx-lm para ejecucion en Apple Silicon.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB con contexto de 32K, adecuado para prototipos y uso personal sin conexion.
- Chat multi-turno con contexto largo: la ventana de 32K permite mantener historiales extensos de conversacion o documentos adjuntos en aplicaciones de escritorio.
- Inferencia en entornos con memoria restringida: al ocupar 5,5 GB, cabe junto al sistema operativo en equipos de 16 GB, a diferencia de la variante 8-bit que requiere 9,8 GB.
- Procesamiento de texto en lote en local: util para resumir, clasificar o reescribir documentos en flujos de trabajo que no pueden enviar datos a la nube.
- Desarrollo de aplicaciones MLX: sirve como modelo de referencia para integrar inferencia en apps nativas de macOS mediante mlx-lm u oMLX.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y acuerdo top-1 que permiten decidir entre 3, 4, 6 y 8 bits segun el presupuesto de memoria y la tolerancia a perdida de precision.
- Generacion asistida en editores locales: con 32K de contexto y ejecucion en Apple Silicon, puede usarse para autocompletado o reescritura de fragmentos de texto en herramientas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta variante) | 5,431 | 0,046265 | 90,18 % | 0,032751 | 92,47 % | 0,046145 | 90,61 % | 6/7 |
| MLX 8-bit | 9,805 | 0,002737 | 97,41 % | 0,001107 | 98,42 % | 0,001484 | 98,12 % | no disponible |
| MLX 6-bit | 7,566 | 0,005471 | 96,83 % | 0,003193 | 97,86 % | 0,004809 | 97,25 % | 6/7 |
| MLX 3-bit | 4,126 | 0,171576 | 81,87 % | 0,137884 | 85,07 % | 0,176864 | 82,12 % | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 5,5 GB; la tabla del autor indica que la variante 4-bit cabe en equipos Apple Silicon con 16 GB de memoria unificada o superior, con contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra) con MLX; no se indica soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 16 GB en adelante; no aplica a GPU NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX (>= 0.8.6rc1 para MTP), y descarga con `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-4bit | no disponible (base 9B) | 32K | KL WikiText-2 0,046265; top-1 90,18 % | MIT | Hugging Face (493 descargas) |
| Ornith-1.5-9B-MLX-8bit | no disponible (base 9B) | no disponible | KL WikiText-2 0,002737; top-1 97,41 % | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-6bit | no disponible (base 9B) | no disponible | KL WikiText-2 0,005471; top-1 96,83 % | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-3bit | no disponible (base 9B) | no disponible | KL WikiText-2 0,171576; top-1 81,87 % | MIT | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision significativa frente a BF16: con 4 bits el acuerdo top-1 baja al 90,18 % en WikiText-2 y la KL sube a 0,046265, frente a 0,002737 de la variante 8-bit.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Formato MLX: no es directamente ejecutable en GPU NVIDIA ni en servidores Linux con CUDA sin conversion previa.
- Idiomas soportados no especificados; el comportamiento multilingue no esta documentado.
- Capacidades de tool calling, agentes y razonamiento no documentadas en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas en la ficha.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del modelo base ornith-ai/Ornith-1.5-9B, no incluida en la informacion proporcionada.
- El modelo tiene 493 descargas y 1 like, por lo que la validacion comunitaria es limitada.
- La decodificacion especulativa MTP requiere oMLX >= 0.8.6rc1, una version candidata.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
