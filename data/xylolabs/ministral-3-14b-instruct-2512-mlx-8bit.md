# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-8bit es una cuantizacion en 8 bits, en formato MLX, del modelo Mistral 3 14B Instruct en BF16 de Mistral AI. La publica Xylolabs, un tercero que produce versiones cuantizadas optimizadas para Apple Silicon mediante la libreria MLX de Apple. El modelo original es un transformer denso de 14.000 millones de parametros orientado a generacion de texto conversacional e instrucciones.

El problema que resuelve esta version concreta es el despliegue de un modelo de 14B en hardware Apple Silicon con memoria unificada limitada. Con cuantizacion afine de 8 bits y grupo de 64, el checkpoint ocupa 14,35 GB (frente a los aproximadamente 28 GB del BF16) y mantiene una divergencia KL media de 0,013 frente a la referencia BF16 en WikiText-2, con un 95,48 % de coincidencia top-1. Es relevante para desarrolladores que quieren ejecutar inferencia local en MacBook Pro, Mac mini o Mac Studio sin depender de GPU dedicadas.

La ficha describe la version cuantizada; los datos de arquitectura, entrenamiento y capacidades del modelo base no estan detallados en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (mistral3) denso, segun tag de arquitectura del repo |
| Parametros totales | 14B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware del autor; 8K en configuracion de 24 GB de memoria unificada |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 14,4 GB de tamano de repo |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16 (commit e4cc0348), etiquetado con arquitectura mistral3. La cuantizacion aplica 8 bits de precision afine con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la fidelidad numerica. El autor reporta evaluacion de divergencia KL media y coincidencia top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de decodificacion del modelo base en la informacion proporcionada. El autor publica tambien una version en 4 bits con cuantizacion OBS (7,82 GB), lo que permite elegir entre fidelidad y huella de memoria.

## Capacidades

- Generacion de texto conversacional e instrucciones, segun los tags `text-generation` y `conversational`.
- Razonamiento y codigo: capacidades esperables del modelo base Ministral 3 14B Instruct, aunque no se detallan en la informacion disponible.
- Soporte multilingue: no disponible.
- Tool calling y function calling: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.chat` en un MacBook Pro de 36 GB o superior permite mantener conversaciones multi-turno con hasta 32K de contexto sin conexion a la nube, gracias a la cuantizacion 8-bit que reduce el peso a 14,35 GB.
- Prototipado de agentes en Apple Silicon: la ventana de 32K y el formato MLX permiten iterar sobre flujos de razonamiento multi-paso en local antes de desplegar en infraestructura GPU.
- Generacion de codigo asistida en el editor: el modelo de 14B puede integrarse en extensiones de IDE que consumen MLX en macOS, ofreciendo autocompletado y explicaciones de codigo con huella de memoria contenida.
- Resumen y analisis de documentos largos: con 32K de contexto en configuraciones de 36 GB o mas, admite resumir informes, contratos o articulos tecnicos de varias decenas de miles de tokens.
- Evaluacion comparativa de cuantizaciones: el par 8-bit/4-bit del autor con metricas KL y top-1 publicadas sirve para medir el impacto de la cuantizacion en tareas propias antes de elegir una version.
- Despliegue en Mac mini o Mac Studio como servicio interno: con 48 GB o mas de memoria unificada se puede servir el modelo a equipos de desarrollo mediante un endpoint local, evitando costes de GPU en cloud.
- Educacion e investigacion sin GPU: estudiantes e investigadores con Mac pueden reproducir experimentos de prompting y evaluacion de modelos de 14B en local.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 14,35 GB | 0,013054 | 95,48 % | 0,007901 | 96,58 % |
| Xylolabs MLX 4-bit (OBS) | 7,82 GB | 0,028965 | 91,38 % | 0,023139 | 92,43 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,35 GB de pesos en 8-bit; el autor recomienda 24 GB de memoria unificada como minimo para contexto de 8K y 36 GB o mas para 32K.
- GPU recomendadas: hardware Apple Silicon (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra) con memoria unificada de 24 a 256 GB segun la tabla del autor.
- Compatibilidad con GPU consumer NVIDIA: el formato MLX es especifico de Apple Silicon; para RTX 4090 u otras GPU se requeriria una conversion a otro formato (no disponible en este repo).
- Opciones de despliegue: `mlx_lm` (libreria ml-explore/mlx-lm), con ejemplo `mlx_lm.generate --model Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit --prompt "Hello"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B-Instruct-2512-MLX-8bit | 14B | 32K | MLX safetensors 8-bit | Apache 2.0 | 14,35 GB, KL 0,013 en WikiText-2 |
| Xylolabs Ministral-3-14B-Instruct-2512-MLX-4bit | 14B | 32K | MLX safetensors 4-bit OBS | Apache 2.0 | 7,82 GB, KL 0,029 en WikiText-2 |
| mistralai Ministral-3-14B-Instruct-2512-BF16 | 14B | No disponible | safetensors BF16 | Apache 2.0 | Modelo base de referencia |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una divergencia KL media de 0,013 y un 4,52 % de desacuerdo top-1 frente al BF16 en WikiText-2; en tareas sensibles a precision puede degradar la calidad.
- El formato MLX solo es ejecutable en Apple Silicon; no es portable a CUDA ni a CPU x86 sin conversion.
- El recuento de parametros del repo esta marcado como sin verificar; el tamano de 14B procede del nombre del modelo.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones idiomaticas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Mistral 3 14B Instruct antes de desplegar en produccion.
- El modelo es un derivado de terceros (Xylolabs), no una publicacion oficial de Mistral AI; la mantenibilidad y soporte dependen del autor del repo.
- La tabla de hardware del autor limita el contexto a 8K en configuraciones de 24 GB, por debajo de los 32K nominales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Version 4-bit del mismo autor: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-mlx-8bit/
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- Repositorio del autor con assets: https://github.com/XylolabsInc/tensix-bfp-gptq
