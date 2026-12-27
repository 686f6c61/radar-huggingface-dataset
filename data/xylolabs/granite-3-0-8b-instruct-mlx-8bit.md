# Xylolabs/granite-3.0-8b-instruct-MLX-8bit

## Resumen

`Xylolabs/granite-3.0-8b-instruct-MLX-8bit` es una cuantizacion en 8 bits, en formato MLX, del modelo instructivo `ibm-granite/granite-3.0-8b-instruct` de IBM Granite, publicada por Xylolabs. El objetivo es ofrecer una version reducida y ejecutable de forma nativa en Apple Silicon mediante la biblioteca MLX que preserve casi exactamente el comportamiento del modelo de referencia en BF16.

El modelo original de IBM es un transformer denso de aproximadamente 8.000 millones de parametros, orientado a generacion de texto conversacional y casos empresariales. Esta variante mantiene la licencia Apache 2.0 y el pipeline de text-generation, pero empaqueta los pesos en safetensors compatibles con MLX, con una cuantizacion afina de 8 bits (grupo de 64, normas, escalas y sesgos en BF16), lo que da un repositorio de 8,7 GB.

Su relevancia practica radica en que permite desplegar localmente un modelo instruccional de 8B en equipos Apple con memoria unificada desde 16 GB, manteniendo una divergencia KL media muy baja frente a la referencia BF16 (0,001185 en WikiText-2 y 0,001221 en prosa reservada). El autor indica contextos de hasta 8K tokens con 16 GB y hasta 32K con 24 GB o mas. No se ha publicado informacion sobre idiomas soportados en la ficha de esta variante; el dato figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 3.0 8B instruct); formato de pesos MLX cuantizado |
| Parametros totales | No disponible en la informacion proporcionada (modelo base granite-3.0-8b-instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens segun el autor (8K recomendado con 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits afina con grupo g=64; normas, escalas y sesgos en BF16. El autor tambien publica una variante de 4 bits (OBS) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX); biblioteca `mlx` / `mlx-lm` |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. La arquitectura subyacente es la del modelo base `ibm-granite/granite-3.0-8b-instruct` (revision `5af56291` indicada en la model card), un transformer denso instruccional de IBM Granite 3.0. La variante de Xylolabs aplica cuantizacion de 8 bits en formato MLX: pesos afinos de 8 bits con tamano de grupo 64, y normas, escalas y sesgos conservados en BF16. El repositorio ocupa 8,7 GB.

Xylolabs reporta metricas de fidelidad frente a la referencia en BF16 sobre WikiText-2 y un conjunto de prosa reservada: divergencia KL media de 0,001185 y acuerdo top-1 del 98,24 % en WikiText-2, y KL media de 0,001221 con acuerdo top-1 del 97,99 % en prosa reservada. La variante de 4 bits del mismo autor (OBS) reduce el tamano a 5,99 GB pero empeora notablemente la fidelidad (KL 0,0328, top-1 92,45 % en WikiText-2). No se detalla en la informacion disponibles datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto instruccional y conversacional, segun el pipeline declarado (`text-generation`, tag `conversational`).
- Uso como modelo de chat en tareas generales de asistencia, redaccion y resumen, heredado del modelo base instruct.
- Ejecucion nativa en Apple Silicon mediante MLX y `mlx-lm`.
- Capacidad de razonamiento y generacion de codigo: caracteristica del modelo base IBM Granite 3.0 instruct; no se aportan detalles especificos en la model card de esta variante.
- Soporte de tool calling / function calling y agentes: no confirmado expresamente en la informacion disponible; dependera de las capacidades del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think), vision o audio: no disponibles en esta variante, que solo declara generacion de texto.

## Casos de uso

- Asistente local en Mac para desarrollo: desplegar un modelo instructivo de 8B con `mlx-lm` en un MacBook Air o Mac mini de 16 GB, util para generacion de codigo y explicaciones sin conexion a la nube.
- Prototipado de aplicaciones RAG en Apple Silicon: con contextos de hasta 32K en equipos de 24 GB o mas, se pueden manejar documentos largos como contexto para preguntas y respuestas.
- Chat conversacional de atencion al cliente en local: el formato instruct y la licencia Apache 2.0 permiten integrar un asistente multi-turno en entornos controlados sin friccion de licencias.
- Generacion de texto en aplicaciones de escritorio macOS: su integracion con MLX permite incrustar inferencia en apps nativas con memoria unificada compartida.
- Evaluacion de calidad frente a la version BF16: sus metricas de fidelidad (KL y top-1) permiten comparar comportamientos antes de adoptar la cuantizacion en produccion.
- Sustitucion ligera de la version de 4 bits: cuando se necesita mayor calidad que la variante 4 bits (KL 0,0328) y se dispone de 24 GB o mas de memoria unificada.
- Experimentacion docente o de investigacion: un modelo de 8B cuantizado en 8 bits en un equipo de consumo (Mac) con herramientas abiertas y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,68 GB | 0,001185 | 98,24 % | 0,001221 | 97,99 % |
| Xylolabs MLX 4-bit (OBS) | 5,99 GB | 0,032784 | 92,45 % | 0,026210 | 91,43 % |

No hay comparativas de rendimiento frente a otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Memoria unificada estimada: 8,68 GB de pesos; con 16 GB cabe a contexto 8K y con 24 GB o mas se recomienda para 32K segun el autor.
- Equipos Apple recomendados: MacBook Air y Mac mini (16 GB, contexto 8K); MacBook Pro y Mac mini (24 GB, 36 GB, 48 GB y 64 GB, contexto 32K); Mac Studio (128 GB) y Mac Studio Ultra (256 GB) para 32K con margen amplio.
- GPU compatibles: esta variante MLX esta pensada para Apple Silicon (M-series) con memoria unificada; para NVIDIA/AMD habria que recurrir a la version original en Hugging Face o a formatos alternativos no incluidos en esta ficha.
- Consumer GPU: en el ecosistema Mac entra en MacBooks desde 16 GB; en ecosistema PC no es aplicable directamente porque el formato es MLX.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/granite-3.0-8b-instruct-MLX-8bit --prompt "Hello"`, o integracion en `ml-explore/mlx-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-MLX-8bit | 8B (base) | Hasta 32K (8K con 16 GB) | MLX 8-bit afina (8,68 GB) | Apache 2.0 | Hugging Face, 303 descargas, 0 likes |
| Xylolabs/granite-3.0-8b-instruct-MLX-4bit | 8B (base) | No disponible | MLX 4-bit OBS (5,99 GB) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-instruct | 8B | No disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face (modelo base) |

Ademas, equivaldria en tarea a otros modelos instructivos de 8B del ecosistema abierto, pero no se dispone de datos comparativos en la informacion proporcionada para citarlos.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce una pequena degradacion respecto al modelo BF16 (KL media 0,001185/0,001221; top-1 98,24 %/97,99 %), apreciable en tareas de razonamiento o codigo segun el caso de uso.
- Solo funciona en entornos Apple Silicon con MLX y `mlx-lm`; no es portable a CUDA, ROCm ni a frameworks como vLLM o llama.cpp sin reconvertir.
- No se han publicado capacidades multilingues ni evaluaciones especificas para esta variante; el soporte de idiomas debe validarse antes de usarla en produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni mitigaciones del modelo base en la ficha consultada.
- El contexto maximo practico depende de la memoria unificada: con 16 GB se limita a 8K, y usar 32K con menos de 24 GB puede provocar presion de memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene consultar tambien los terminos y atribuciones del modelo base.
- El recuento de parametros de la etiqueta de Hugging Face no esta verificado; no debe usarse para inferir tamano de archivos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Modelo base IBM Granite: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio y guia de ejecucion: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-mlx-8bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
