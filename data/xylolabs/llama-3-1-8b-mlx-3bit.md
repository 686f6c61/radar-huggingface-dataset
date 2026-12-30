# Xylolabs/Llama-3.1-8B-MLX-3bit

## Resumen

Llama-3.1-8B-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs en formato MLX para ejecucion en hardware de Apple (silicon unificado) mediante la libreria mlx-lm. El modelo base es un transformer autorregresivo de 8.000 millones de parametros desarrollado por Meta, con 128.000 tokens de contexto y entrenado sobre mas de 15 billones de tokens.

La relevancia de esta release radica en el compromiso entre tamano y fidelidad: ocupa 4,16 GB en disco y consigue una tasa de coincidencia top-1 del 85,14 % en WikiText-2 y del 88,33 % en datos de chat respecto a la referencia BF16, con una divergencia KL de 0,129544. Es una opcion pensada para entornos con memoria muy limitada (Mac con 8-16 GB de RAM unificada) donde las variantes de 4, 6 u 8 bits no caben, aceptando una perdida de calidad notable frente a la cuantizacion de 4 bits (top-1 del 90,68 %).

La ficha se centra en la release cuantizada de Xylolabs; las capacidades del modelo original (licencia, idiomas, contexto) heredan del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA), modelo base Llama 3.1 |
| Parametros totales | 8B (modelo base); alcance del recuento no verificado en el repo cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (MLX); < 4,5 bits por peso segun la model card |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (modelo base); el repo no declara idiomas propios |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | MLX (safetensors); tamano del repo 4,2 GB, pesos 4,16 GB |

## Arquitectura y entrenamiento

El modelo base Llama 3.1 8B es un transformer autorregresivo con Grouped-Query Attention, entrenado por Meta sobre una mezcla de datos publicos online que supera los 15 billones de tokens, con fecha de corte de conocimiento en diciembre de 2023. Las versiones instruct se alinearon mediante SFT y RLHF. El repositorio de Xylolabs parte del checkpoint d04e592bb4f6 de meta-llama/Llama-3.1-8B y aplica cuantizacion a 3 bits en formato MLX, disenada para inferencia en Apple Silicon con mlx-lm.

La model card reporta mediciones de fidelidad frente a la referencia BF16 en tres conjuntos (WikiText-2, chat y held-out), con metricas de divergencia KL y acuerdo top-1. La release de 3 bits se posiciona explicitamente "por debajo de 4,5 bits por peso" y como opcion para uso con memoria limitada; el propio autor publica variantes de 4, 6 y 8 bits con perdidas mucho menores. No se detalla el algoritmo exacto de cuantizacion (grupo, calibracion, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto en modo chat y completado, heredadas del Llama 3.1 8B instruct.
- Razonamiento, matematicas y generacion de codigo segun las capacidades del modelo base.
- Capacidades multilingues en ocho idiomas declarados por Meta.
- Soporte de tool calling / function calling y uso en agentes, siempre que la aplicacion use la plantilla de chat adecuada del modelo base.
- Contexto largo de hasta 128.000 tokens (modelo base), sujeto a la memoria disponible en el dispositivo.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en esta release.

## Casos de uso

- Asistente conversacional local en Mac: con 4,16 GB de pesos cabe en equipos Apple con 8-16 GB de memoria unificada, permitiendo chat multi-turno sin conexion a la nube mediante mlx-lm.
- Prototipado rapido de aplicaciones de IA en Apple Silicon: ideal para validar prompts, plantillas de chat y flujos de codigo antes de pasar a una cuantizacion de mayor fidelidad o a un modelo mayor.
- Generacion de codigo en entornos con restricciones de memoria: util como asistente de autocompletado o documentacion en portatiles donde no caben variantes de 4 bits o superiores.
- Clasificacion y extraccion de informacion por lotes: procesamiento de documentos con contexto largo (hasta 128k tokens en el modelo base) en dispositivos locales, aceptando el sesgo de cuantizacion.
- Educacion y demostraciones offline: ejecucion de un LLM de 8B en aulas o entornos sin GPU, mostrando inferencia quantizada en hardware de consumo.
- Investigacion sobre cuantizacion: base para estudiar el impacto de 3 bits frente a 4/6/8 bits en tareas agente y de razonamiento, usando las metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

Mediciones de fidelidad frente a la referencia BF16 publicadas por Xylolabs:

| Version | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 4,16 GB | 0,129544 | 85,14 % | 0,075244 | 88,33 % | 0,102968 | 83,92 % |
| MLX 4-bit | 4,64 GB | 0,038611 | 90,68 % | 0,024559 | 92,86 % | 0,027745 | 90,04 % |
| MLX 6-bit | 6,90 GB | 0,002927 | 97,12 % | 0,001657 | 97,94 % | 0,002140 | 97,20 % |
| MLX 8-bit | 8,54 GB | 0,000621 | 98,10 % | 0,000415 | 98,69 % | 0,000571 | 98,10 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta release cuantizada.

## Requisitos de hardware

- VRAM/RAM unificada estimada: unos 4,16 GB solo para pesos; con cache KV para 128k tokens la memoria crece de forma sustancial, por lo que el contexto practico dependera del equipo.
- Hardware previsto: Apple Silicon (M1/M2/M3/M4 en adelante) mediante MLX; no es un formato para GPU NVIDIA/AMD sin conversion.
- Cabe en equipos de consumo Apple con 8 GB de memoria unificada, aunque 16 GB o mas es recomendable para contexto largo.
- Despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Llama-3.1-8B-MLX-3bit`), integrable en Python; el repo no incluye GGUF, por lo que llama.cpp/Ollama/vLLM no consumen estos pesos directamente.
- Latencia y throughput no publicados; el rendimiento dependera del chip Apple y del contexto usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / estado | Licencia | Fidelidad top-1 (WikiText-2) |
|---|---|---|---|---:|---:|
| Xylolabs Llama-3.1-8B-MLX-3bit | 8B | 128k | 3 bits MLX, 4,16 GB | Llama 3.1 Community | 85,14 % |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8B | 128k | 4 bits MLX, 4,64 GB | Llama 3.1 Community | 90,68 % |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8B | 128k | 8 bits MLX, 8,54 GB | Llama 3.1 Community | 98,10 % |
| meta-llama/Llama-3.1-8B | 8B | 128k | BF16 de referencia | Llama 3.1 Community | 100 % (referencia) |

## Limitaciones y advertencias

- Perdida de calidad relevante: el top-1 cae al 85,14 % en WikiText-2 y al 83,92 % en held-out; puede degradar el razonamiento y el codigo en tareas sensibles.
- Solo funciona en Apple Silicon con mlx-lm; no es portable a CUDA ni a frameworks GGUF sin conversion.
- Riesgo de alucinacion y sesgos heredados de Llama 3.1 8B, ademas del ruido introducido por la cuantizacion a 3 bits.
- Uso comercial sujeto a la Llama 3.1 Community License y su Acceptable Use Policy, incluida la clausula de nombrado "Built with Llama".
- Contexto teorico de 128k tokens pero limitado en la practica por la memoria del dispositivo y el impacto de la cuantizacion en contextos largos.
- Repositorio con pocas descargas (594) y sin likes; conviene validar la calidad de los pesos antes de usarlo en produccion.
- El recuento de parametros del repo cuantizado no esta verificado; los datos de parametros proceden del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Meta Llama: https://github.com/meta-llama/llama3
- Recetas Llama: https://github.com/meta-llama/llama-recipes
- Organizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- arXiv referenciado en tags: https://arxiv.org/abs/2204.05149
