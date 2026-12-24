# Xylolabs/Qwen3-1.7B-MLX-8bit

## Resumen

Xylolabs/Qwen3-1.7B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3-1.7B (commit `70d244cc`), publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. No es un modelo nuevo, sino una version comprimida del base que preserva la fidelidad numerica del original con una divergencia KL media de 0,003646 sobre WikiText-2 y una tasa de acuerdo top-1 del 97,16 % respecto a la referencia en BF16.

El modelo base Qwen3-1.7B pertenece a la familia Qwen3 de Alibaba, orientada a generacion de texto conversacional y razonamiento con soporte de modo think. Esta cuantizacion ocupa 1,828 GB en disco, lo que permite ejecutarlo en equipos con 16 GB de memoria unificada y una ventana de contexto de 32K, algo relevante para desarrolladores que quieren probar o desplegar modelos de este tamano en local sin GPU dedicada.

Su relevancia practica radica en el equilibrio entre tamano y fidelidad: frente a las variantes de 4 y 3 bits del mismo autor, que caen a un 85,87 % y un 74,52 % de acuerdo top-1, la version de 8 bits mantiene la precision practicamente intacta con un coste de solo 1,8 GB de almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, modelo base Qwen/Qwen3-1.7B); no se detalla informacion adicional sobre atencion o innovaciones del base en la informacion disponible |
| Parametros totales | 1,7B (segun nombre del modelo base; el dato de recuento de parametros del repo Hugging Face no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (variantes hermanas del mismo autor en 6, 4 y 3 bits) |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a 8 bits, en formato MLX, de Qwen/Qwen3-1.7B. La model card no describe la arquitectura interna del base (tipo de atencion, uso de RoPE, dimensiones de cabezas, etc.) ni los datos de entrenamiento del modelo original, por lo que no se dispone de informacion sobre numero de tokens, composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta ficha es la evaluacion de fidelidad de la cuantizacion: el autor reporta divergencia KL media y acuerdo top-1 contra la referencia BF16 en tres dominios (WikiText-2, chat y prosa reservada), con resultados de 0,003646 / 97,16 %, 0,002889 / 97,57 % y 0,003697 / 97,17 % respectivamente. La variante de 8 bits no dispone de resultado en la prueba "answer check" (aparece "-"), mientras que las de 6, 4 y 3 bits reportan 6/7 aciertos.

## Capacidades

- Generacion de texto conversacional multirrondo, segun el pipeline declarado (`text-generation` y etiqueta `conversational`).
- Razonamiento en modo think, heredado de la familia Qwen3 (la model card no detalla la sintaxis de las etiquetas think, pero son propias del base Qwen3).
- Generacion de codigo y matematicas: capacidades esperables del base Qwen3, aunque la informacion proporcionada no incluye evaluaciones especificas para esta cuantizacion.
- Soporte de contexto largo de hasta 32K tokens, segun la tabla de hardware del autor.
- No se confirma en la informacion disponible soporte de tool calling, function calling, vision, audio ni agentes multi-paso para esta ficha concreta.

## Casos de uso

- Asistente conversacional local en macOS: con 1,828 GB de pesos y 32K de contexto, el modelo puede sostener hilos de conversacion largos en un MacBook Air de 16 GB usando `mlx_lm.generate`, sin necesidad de GPU dedicada ni conexion a la nube.
- Prototipado de aplicaciones de texto en Apple Silicon: desarrolladores que quieran integrar un LLM en una app macOS o en scripts de Python con MLX pueden cargar la version de 8 bits como sustituto casi exacto del base en BF16, con una pérdida top-1 inferior al 3 %.
- Generacion de codigo en el editor: el modelo cabe en memoria unificada junto con el IDE y utilidades del sistema, permitiendo autocompletado y explicaciones de codigo sin salir del portatil; conviene validar la calidad de codigo con evaluaciones propias, ya que la ficha no aporta benchmarks de codigo.
- Analisis de documentos largos: con 32K de contexto se pueden procesar informes, articulos o transcripciones de hasta ese tamano en una sola pasada, algo util para resumenes y extraccion de informacion en entornos offline.
- Evaluacion comparativa de cuantizaciones: investigadores que estudien el impacto de la cuantizacion pueden usar esta ficha junto con las variantes de 6, 4 y 3 bits del mismo autor, que publican metricas KL y top-1 homogeneas contra la referencia BF16.
- Despliegue en Mac mini o Mac Studio como servidor interno: con 16 GB o mas de memoria unificada el modelo cabe holgadamente y puede servir peticiones de texto a traves de `mlx_lm` para pruebas internas o demos.
- Generacion de texto en prototipos de razonamiento con modo think: util para experimentar con cadenas de razonamiento en local antes de escalar a modelos mayores de la familia Qwen3.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Prosa reservada KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,828 | 0,003646 | 97,16 % | 0,002889 | 97,57 % | 0,003697 | 97,17 % | No disponible |
| Xylolabs MLX 6-bit | 1,504 | 0,005933 | 96,69 % | 0,005041 | 96,99 % | 0,006148 | 96,39 % | 6/7 |
| Xylolabs MLX 4-bit | 0,990 | 0,095176 | 85,87 % | 0,085936 | 87,73 % | 0,095957 | 85,58 % | 6/7 |
| Xylolabs MLX 3-bit | 0,749 | 0,379982 | 74,52 % | 0,350496 | 76,42 % | 0,388331 | 72,34 % | 6/7 |

Lectura practica: la variante de 8 bits reduce la divergencia KL de forma marcada frente a la de 4 bits (0,003646 frente a 0,095176 en WikiText-2), con un coste de 0,84 GB adicionales. El autor advierte que las variantes por debajo de 4,5 bits por peso estan pensadas para configuraciones con memoria muy limitada.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 1,828 GB para la variante de 8 bits. El autor no publica una cifra de VRAM adicional para el contexto KV cache; con 16 GB de memoria unificada el modelo cabe con 32K de contexto segun su tabla.
- Equipos Apple Silicon recomendados por el autor: MacBook Air y Mac mini de 16 GB, MacBook Pro y Mac mini de 24 GB, MacBook Pro de 36 GB, MacBook Pro y Mac mini de 48 GB, MacBook Pro y Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB, todos con 32K de contexto.
- GPU consumer: no disponible para CUDA; el formato MLX es especifico de Apple Silicon. En GPUs NVIDIA, AMD o CPU convendria recurrir a una cuantizacion alternativa del base en GGUF u otro formato compatible con llama.cpp.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Qwen3-1.7B-MLX-8bit` segun la model card), y en general las herramientas del ecosistema MLX como `mlx-lm`. No se confirma soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Siguiendo la advertencia del repo de Hugging Face, el recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,7B (base) | 32K | 97,16 % top-1 en WikiText-2 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3-1.7B-MLX-6bit | 1,7B (base) | 32K | 96,69 % top-1 en WikiText-2 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,7B (base) | 32K | 85,87 % top-1 en WikiText-2 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-1.7B (base BF16) | 1,7B | 32K (segun contexto de la ficha) | Referencia | Apache 2.0 | Hugging Face |

La comparativa significativa es entre cuantizaciones del mismo base, ya que la informacion disponible no incluye otros modelos de 1,7B comparables con las mismas metricas. La 8-bit es la opcion fiel del grupo; la 4-bit y 3-bit priorizan memoria a costa de precision.

## Limitaciones y advertencias

- Sesgos: la informacion disponible no documenta sesgos del base ni de la cuantizacion; los sesgos heredados de Qwen3-1.7B no estan analizados en esta ficha.
- Alucinacion: al ser una cuantizacion fiel (97 % de acuerdo top-1), el riesgo de alucinacion es comparable al del base BF16, no mitigado; conviene validar respuestas factuales.
- Contexto e idioma: la ventana es de 32K segun el autor; los idiomas soportados no estan listados en la informacion disponible, por lo que no se garantiza cobertura multilingue concreta.
- Licencia: Apache 2.0 permitiria uso comercial, aunque la ficha no detalla condiciones adicionales del base Qwen3; conviene revisar la licencia del modelo original antes de uso en produccion.
- Solo Apple Silicon: el formato MLX no se ejecuta en GPUs CUDA ni en CPU convencional sin conversion previa a otro formato; esto limita su uso a macOS con chips M-series.
- Variantes por debajo de 4,5 bpw: el autor advierte que las versiones de 4 y 3 bits pierden precision de forma notable (hasta 74 % de acuerdo top-1), por lo que no se recomiendan salvo con restricciones de memoria.
- datos sin verificar: el recuento de parametros del repo Hugging Face no esta verificado; el tamano de pesos no debe inferirse de el.
- Fechas y trazabilidad: el commit del base citado es `70d244cc`; conviene fijar la version al desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks del autor: BENCHMARKS.md en el repositorio del modelo en Hugging Face
