# Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit

## Resumen

Llama-3.1-8B-Instruct-MLX-4bit es una cuantizacion en 4 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo base es un transformer decoder-only de 8.030.261.248 parametros entrenado por Meta, y esta version reduce el peso a 4,64 GB manteniendo una fidelidad alta respecto al original en BF16 (KL de 0,049026 en WikiText-2 y 88,53 % de acuerdo top-1).

La relevancia de esta ficha esta en que permite ejecutar un modelo de 8B con contexto de 128K en equipos Mac con memoria unificada, algo que la version BF16 dificulta. La model card incluye una tabla de fidelidad frente a BF16 y otra de seleccion de fichero segun hardware, con recomendaciones de la version 8-bit para contextos largos.

Es una conversion de pesos, no un modelo nuevo: hereda las capacidades, los idiomas y las limitaciones del Llama 3.1 8B Instruct original. La licencia es la Llama 3.1 Community License, con su Acceptable Use Policy asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado en MLX |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128K en el modelo base; la model card indica 122K–128K segun hardware |
| Tipos de cuantizacion | 4-bit (esta version); el autor publica tambien 3-bit, 6-bit y 8-bit |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (MLX), repositorio de 4,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Meta con 8B parametros, attention por cabezas agrupadas (GQA) y ventana de contexto de 128K tokens, afinado con instrucciones mediante SFT y RLHF/DPO (proceso documentado por Meta para la familia Llama 3.1). Esta publicacion no reentrena ni modifica la arquitectura: aplica cuantizacion de pesos en 4 bits y los convierte al formato MLX, la libreria de Apple para inferencia en silicio propio.

La model card detalla el proceso de validacion de la cuantizacion: compara la salida del modelo 4-bit contra la del BF16 original midiendo divergencia KL y acuerdo top-1 sobre tres conjuntos (WikiText-2, un conjunto de chat y un conjunto held-out). Los resultados (KL 0,049026 / top-1 88,53 % en WikiText-2; KL 0,045901 / top-1 91,61 % en chat; KL 0,046646 / top-1 89,28 % en held-out) indican una degradacion moderada pero medible respecto a BF16, coherente con una cuantizacion de 4 bits. No se documentan datos de entrenamiento adicionales ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del Llama 3.1 8B Instruct.
- Razonamiento y matematicas de nivel medio, con el rendimiento propio del modelo base de 8B.
- Generacion de codigo, sin garantias de calidad equivalentes a modelos especializados.
- Soporte de tool calling y function calling segun el formato de plantilla de Llama 3.1.
- Capacidad multilingue en ocho idiomas declarados: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- No incluye vision, audio ni modo de razonamiento explicito; no se mencionan etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 4,64 GB de pesos cabe en equipos con memoria unificada moderada y permite chat multi-turno sin conexion, usando `mlx_lm.chat`.
- Procesamiento de documentos largos: el modelo base admite 128K tokens de contexto, util para resumir contratos, informes o transcripciones en local; la model card recomienda la version 8-bit para contextos de 122K–128K.
- Prototipado rapido de aplicaciones de IA en macOS: al estar en formato MLX, se integra directamente en el ecosistema de Apple sin conversion adicional.
- Generacion de codigo en entornos de desarrollo locales: sirve para autocompletado y explicacion de fragmentos en un portatil o sobremesa Mac.
- Traduccion y atencion multilingue entre los ocho idiomas declarados, con calidad decreciente en idiomas menos representados como el tailandes.
- Filtrado y clasificacion de texto por lotes en local: el bajo peso del modelo permite ejecutar varias instancias en paralelo en un Mac Studio con memoria amplia.
- Evaluacion y experimentacion academica: util para comparar el efecto de la cuantizacion 4-bit frente a BF16 usando las metricas KL y top-1 publicadas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Si presenta metricas de fidelidad de la cuantizacion frente a BF16:

| Version | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 4,64 GB | 0,049026 | 88,53 % | 0,045901 | 91,61 % | 0,046646 | 89,28 % |
| MLX 8-bit | 8,53 GB | 0,000373 | 99,147 % | 0,000300 | 99,020 % | 0,000483 | 98,588 % |
| MLX 6-bit | 6,52 GB | 0,002071 | 97,995 % | no disponible | no disponible | 0,002190 | 97,569 % |
| MLX 3-bit | 4,22 GB | 0,098257 | 86,025 % | no disponible | no disponible | 0,103999 | 84,873 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,64 GB solo para los pesos en 4-bit; el contexto de 128K requiere memoria adicional para la cache KV.
- Hardware objetivo: Apple Silicon con memoria unificada (Mac Studio M5 Max y M5 Ultra en la tabla del autor).
- La model card recomienda el fichero 8-bit (8,53 GB) para contextos de 122K–128K en equipos de 36 GB a 512 GB de memoria unificada.
- No se documenta soporte para GPU NVIDIA ni CUDA; el formato MLX es especifico de Apple.
- Despliegue: `mlx-lm` version 0.32.2 (fijada en la model card), con los comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-MLX-4bit | 8,03B | 128K | MLX safetensors 4-bit | Llama 3.1 | 4,64 GB; top-1 88,53 % vs BF16 |
| Xylolabs Llama-3.1-8B-Instruct-MLX-8bit | 8,03B | 128K | MLX safetensors 8-bit | Llama 3.1 | 8,53 GB; top-1 99,147 %, recomendado para contexto largo |
| Xylolabs Llama-3.1-8B-Instruct-MLX-3bit | 8,03B | 128K | MLX safetensors 3-bit | Llama 3.1 | 4,22 GB; top-1 86,025 %, mayor perdida de fidelidad |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | safetensors BF16 | Llama 3.1 | Referencia original; mayor peso y sin optimizar para MLX |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion medible: 88,53 % de acuerdo top-1 en WikiText-2 frente a BF16, con divergencia KL de 0,049026.
- Para contextos cercanos a 128K el autor recomienda explicitamente el fichero 8-bit, no el 4-bit.
- Hereda los sesgos y el riesgo de alucinacion del Llama 3.1 8B Instruct original; no se documentan evaluaciones de seguridad propias.
- Calidad multilingue desigual: el tailandes y el hindi estan menos representados que el ingles en el entrenamiento original.
- Uso comercial sujeto a la Llama 3.1 Community License y su Acceptable Use Policy, con las restricciones habituales de la familia Llama.
- Dependencia de hardware Apple Silicon y de `mlx-lm` 0.32.2; no es portable a CUDA sin conversion adicional.
- El repositorio tiene 249 descargas y 0 likes, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Version 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Version 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
