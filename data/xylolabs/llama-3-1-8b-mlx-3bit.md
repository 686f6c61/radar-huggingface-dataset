# Xylolabs/Llama-3.1-8B-MLX-3bit

## Resumen

Xylolabs/Llama-3.1-8B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs. El modelo base es un transformer autorregresivo de 8.000 millones de parametros desarrollado por Meta, con una ventana de contexto de 128.000 tokens y Grouped-Query Attention. Esta version reduce el peso del repositorio a 4,16 GB para su uso en entornos con memoria limitada sobre Apple Silicon.

La relevancia de esta ficha radica en que cuantiza el modelo por debajo de 4,5 bits por peso, una zona poco habitual en la que el autor documenta metricas de degradacion frente a la referencia BF16: KL en WikiText-2 de 0,1295 con un 85,14% de coincidencia top-1, y KL en chat de 0,0752 con un 88,33% top-1. Frente a las versiones 4-bit (4,64 GB) y 6-bit (6,90 GB) del mismo autor, el 3-bit sacrifica fidelidad a cambio de ahorrar entre 0,48 y 2,74 GB de disco.

El modelo se distribuye con la licencia Llama 3.1 Community License y esta pensado para generacion de texto y dialogo multilingue en ingles, aleman, frances, italiano, portugues, hindi, espanol y thai, segun la documentacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA), cuantizado en MLX a 3 bits |
| Parametros totales | 8B (modelo base); el recuento de parametros del repositorio cuantizado no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128k tokens (modelo base) |
| Tipos de cuantizacion | 3-bit MLX (por debajo de 4,5 bits por peso) |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun el modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Llama 3.1 8B es un transformer autorregresivo con atencion por consultas agrupadas (GQA), entrenado sobre mas de 15 billones de tokens de una mezcla nueva de datos disponibles publicamente, con corte de conocimiento en diciembre de 2023. Las versiones ajustadas por instrucciones combinan SFT y RLHF para alinear el comportamiento con preferencias humanas de utilidad y seguridad.

Esta publicacion concreta no reentrena el modelo: convierte y cuantiza los pesos del checkpoint `meta-llama/Llama-3.1-8B` (revision `d04e592bb4f6`) al formato MLX con cuantizacion de 3 bits. El autor etiqueta el resultado como "below 4.5 bits per weight: for memory-limited use", es decir, un compromiso explicito entre tamano y fidelidad numerica. No se documenta en la informacion disponible ningun ajuste adicional, destilacion ni tecnica de decodificacion especulativa aplicada en esta conversion.

## Capacidades

- Generacion de texto y dialogo multilingue en ocho idiomas del modelo base (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai).
- Generacion de codigo, dado que el modelo base soporta "multilingual text and code" segun su documentacion.
- Razonamiento y tareas de comprension general heredadas del modelo base Llama 3.1 8B instruido.
- Uso como modelo base para ajuste fino o generacion de datos sinteticos y destilacion, dentro de los terminos de la licencia.
- Ejecucion en el runtime MLX mediante `mlx-lm`, con el comando `mlx_lm.generate`.
- Capacidades de tool calling y uso en agentes: no disponibles de forma especifica en la informacion facilitada para esta publicacion cuantizada; dependen de las del modelo base y del arnes de aplicacion.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Ejecucion local en Mac con memoria unificada limitada: con 4,16 GB de pesos, el modelo cabe en equipos Apple Silicon de 8 GB o 16 GB y permite generacion de texto offline mediante `mlx_lm.generate` sin GPU dedicada.
- Prototipado rapido de chatbots: el modelo base instruido esta disenado para chat tipo asistente, por lo que sirve para validar flujos conversacionales en desarrollo antes de migrar a una cuantizacion mayor (4-bit, 6-bit o 8-bit) o al modelo BF16.
- Procesamiento de documentos largos en local: la ventana de 128k tokens del modelo base permite resumir o extraer informacion de documentos extensos en un portatil, aceptando la perdida de fidelidad propia del 3-bit.
- Generacion de codigo asistida en entornos sin conexion: util para autocompletado y explicacion de fragmentos en maquinas con recursos reducidos, con revision humana dado el nivel de degradacion.
- Evaluacion de calidad de cuantizaciones: las metricas publicadas (KL y top-1 frente a BF16) convierten al modelo en una referencia practica para comparar el impacto de 3 bits frente a las variantes 4, 6 y 8 bits del mismo autor.
- Generacion de datos sinteticos y destilacion: la licencia Llama 3.1 permite usar las salidas para mejorar otros modelos, y esta variante ligera reduce el coste de ejecutar ese proceso en local.
- Traduccion y tareas multilingues ligeras: los ocho idiomas del modelo base permiten traducciones y clasificaciones basicas en aplicaciones personales o de investigacion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 para cuatro cuantizaciones de Llama-3.1-8B:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,16 GB | 0,129544 | 85,14% | 0,075244 | 88,33% | 0,102968 | 83,92% | 6/7 |
| Xylolabs MLX 4-bit | 4,64 GB | 0,038611 | 90,68% | 0,024559 | 92,86% | 0,027745 | 90,04% | no disponible |
| Xylolabs MLX 6-bit | 6,90 GB | 0,002927 | 97,12% | 0,001657 | 97,94% | 0,002140 | 97,20% | 6/7 |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000621 | 98,10% | 0,000415 | 98,69% | 0,000571 | 98,10% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion. Las cifras anteriores miden divergencia respecto al modelo BF16, no rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM/peso estimado para inferencia: 4,16 GB de pesos en 3-bit, mas la memoria de la cache KV, que escala con los 128k tokens de contexto del modelo base.
- Caben en GPU de consumo: en Apple Silicon, 8 GB de memoria unificada resultan justos; 16 GB o mas dejan margen para el contexto. El formato MLX esta orientado a chips de Apple (M1, M2, M3, M4) y no a GPU NVIDIA directamente.
- Para GPU NVIDIA: esta publicacion no es directamente utilizable; equivaldria a buscar una cuantizacion en formato GGUF o similar.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), libreria MLX y el runbook del Model Zoo de Xylolabs. No consta soporte directo de vLLM, TGI ni Ollama para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Fidelidad documentada |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-3bit | 8B | 128k | MLX, 4,16 GB | Llama 3.1 Community | top-1 85,14% (WikiText-2) |
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8B | 128k | MLX, 4,64 GB | Llama 3.1 Community | top-1 90,68% |
| Xylolabs/Llama-3.1-8B-MLX-6bit | 8B | 128k | MLX, 6,90 GB | Llama 3.1 Community | top-1 97,12% |
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8B | 128k | MLX, 8,54 GB | Llama 3.1 Community | top-1 98,10% |
| meta-llama/Llama-3.1-8B | 8B | 128k | safetensors BF16 | Llama 3.1 Community | referencia |

La comparativa relevante es con las propias variantes de cuantizacion del autor: cada paso de 3 a 4 bits reduce el tamano solo 0,48 GB pero eleva el top-1 de 85,14% a 90,68%; el salto de 3 a 6 bits cuesta 2,74 GB adicionales y sube el top-1 a 97,12%. No se dispone de datos de modelos comparables de terceros en la informacion facilitada.

## Limitaciones y advertencias

- Degradacion medible: la KL de 0,1295 en WikiText-2 y el 85,14% de coincidencia top-1 implican errores numericos frecuentes; no es adecuado para tareas que exijan precision estricta sin verificacion posterior.
- El propio autor recomienda esta cuantizacion solo "para entornos limitados en memoria"; las variantes 4-bit o superiores son preferibles cuando haya margen de disco.
- El "answer check" de 6/7 indica que al menos una de las comprobaciones de respuesta falla frente a la referencia BF16.
- Riesgo de alucinacion: heredado del modelo base y amplificado por la cuantizacion agresiva, especialmente en razonamiento matematico y datos factuales.
- Sesgos: no hay evaluacion de sesgos especifica para esta cuantizacion; los sesgos del modelo base Llama 3.1 8B persisten.
- Licencia: Llama 3.1 Community License, con politica de uso aceptable separada (USE_POLICY.md). Conviene revisar los terminos antes de uso comercial, especialmente la atribucion "Built with Llama".
- Restriccion de plataforma: el formato MLX esta orientado a hardware de Apple; no es portable directamente a CUDA.
- Cutoff de conocimiento: diciembre de 2023. No hay capacidades de vision ni audio; el modelo es solo texto.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el consumo de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Model card de meta-llama/Llama-3.1-8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de recetas: https://github.com/meta-llama/llama-recipes
- Repositorio de modelos: https://github.com/meta-llama/llama3
- Paper citado en el repositorio: https://arxiv.org/abs/2204.05149
