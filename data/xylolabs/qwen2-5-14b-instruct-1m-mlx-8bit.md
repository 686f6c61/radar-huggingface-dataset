# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct-1M, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es el Qwen2.5-14B-Instruct-1M, un transformer causal denso de 14 mil millones de parametros ajustado para instrucciones y con una ventana de contexto extendida a 1 millon de tokens. Esta variante reduce el peso del checkpoint a 15.69 GB mediante cuantizacion afín de 8 bits con grupo de 64, manteniendo las normas, escalas y sesgos en BF16.

El interes practico de esta publicacion es doble: permite ejecutar un modelo de 14B con contexto muy largo en equipos Mac con memoria unificada de 24 GB en adelante, y ofrece datos de fidelidad frente a la referencia en BF16 medidos como divergencia KL y acuerdo top-1, algo poco habitual en cuantizaciones comunitarias. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita usos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen2) |
| Parametros totales | 14B (modelo base; recuento sin verificar en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1M tokens segun el modelo base; en la tabla de hardware del autor se indica un maximo practico de 8K-32K segun memoria |
| Tipos de cuantizacion | 8 bits afín con grupo de 64, normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen2.5 soporta multitud de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repositorio de 15.7 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-14B-Instruct-1M: un transformer denso de tipo decoder-only con 14B parametros, disenado para generacion de texto y conversacion con ajuste de instrucciones. El modelo 1M de Qwen2.5 extiende la longitud de contexto hasta un millon de tokens respecto a la variante estandar del modelo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion de esta publicacion concreta es el proceso de cuantizacion: Xylolabs aplica cuantizacion afín de 8 bits con tamano de grupo 64 y mantiene normas, escalas y sesgos en BF16. El autor publica metricas de fidelidad frente a la referencia BF16: divergencia KL de 0.00163 y acuerdo top-1 del 97.74 % en WikiText-2, y KL de 0.00092 con 98.21 % de acuerdo top-1 en prosa reservada. Este resultado es sustancialmente mejor que la variante de 4 bits del mismo autor (KL 0.05664 y 90.77 % top-1 en WikiText-2), a cambio de casi el doble de espacio (15.69 GB frente a 8.54 GB).

## Capacidades

- Generacion de texto y conversacion multi-turno con formato de instrucciones.
- Razonamiento de multiples pasos y generacion de codigo, heredados del modelo base Qwen2.5-14B-Instruct.
- Contexto extendido de hasta 1M tokens en el modelo base, aunque la tabla de hardware del autor limita a 32K el contexto indicado segun memoria unificada.
- Soporte multilingue amplio por herencia del modelo base, aunque la model card no lista idiomas.
- Ejecucion nativa en Apple Silicon mediante la libreria mlx-lm.

## Casos de uso

- Analisis de documentos extensos en local: el modelo base admite hasta 1M tokens de contexto, por lo que se puede cargar un informe o un codebase completo y hacer preguntas sobre el, siempre que la memoria unificada del Mac permita el contexto elegido.
- Asistentes de programacion en estacion local: integrado con mlx-lm, se invoca desde scripts o agentes para completar, revisar o explicar codigo sin salir del equipo.
- Prototipado de chatbots con ajuste de instrucciones en un MacBook Pro de 36 GB o mas, donde 8 bits ofrece fidelidad casi BF16 con la mitad de memoria.
- Redaccion asistida y resumen de textos largos en entornos aislados, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigacion en cuantizacion: sirve como referencia de 8 bits con metricas KL y top-1 publicadas para comparar con otras tecnicas de cuantizacion.
- Evaluacion de modelos en Apple Silicon antes de portarlos a produccion, dado que el formato MLX permite medir fidelidad y latencia en hardware de consumo.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15.69 GB | 0.00163 | 97.74% | 0.00092 | 98.21% |
| Xylolabs MLX 4-bit (OBS) | 8.54 GB | 0.05664 | 90.77% | 0.01926 | 93.36% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Requiere Apple Silicon con libreria MLX; no es ejecutable directamente en GPU NVIDIA/AMD.
- Memoria unificada: el autor indica que la variante de 8 bits cabe en equipos de 24 GB con contexto de 8K; con 36 GB, 48 GB, 64 GB, 128 GB o 256 GB indica contexto de 32K.
- Tamano del checkpoint de pesos: 15.69 GB en disco, mas espacio para cache KV segun la longitud de contexto elegida.
- Despliegue: mlx-lm (comando `mlx_lm.generate`), con instalacion `pip install -U mlx-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14B | Hasta 1M (base); 8K-32K en tabla de hardware | MLX safetensors 8 bits | Apache 2.0 | 15.69 GB |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14B | Hasta 1M (base); segun memoria | MLX safetensors 4 bits | No disponible | 8.54 GB |
| Qwen/Qwen2.5-14B-Instruct-1M | 14B | 1M | Safetensors BF16 | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan en la model card; son los heredados del modelo base Qwen2.5-14B-Instruct-1M.
- Riesgo de alucinacion propio de los modelos de lenguaje de 14B con formato de instrucciones; no se han publicado evaluaciones especificas.
- Limitacion de plataforma: el formato MLX solo es utilizable en Apple Silicon; no se puede cargar en vLLM, TGI, llama.cpp ni Ollama sin conversion.
- Contexto efectivo: aunque el modelo base admite 1M tokens, la tabla del autor solo indica hasta 32K de contexto en equipos de 36 GB a 256 GB, por lo que el uso practico esta mucho mas limitado que la especificacion nominal.
- El recuento de parametros y el tamano del checkpoint no estan verificados por el autor de la ficha.
- Licencia Apache 2.0 favorable al uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento de Qwen2.5 antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
