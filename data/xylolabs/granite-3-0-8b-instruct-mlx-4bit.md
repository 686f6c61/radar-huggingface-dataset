# Xylolabs/granite-3.0-8b-instruct-MLX-4bit

## Resumen

Xylolabs/granite-3.0-8b-instruct-MLX-4bit es una cuantizacion 4-bit en formato MLX de ibm-granite/granite-3.0-8b-instruct, el modelo de lenguaje de 8.000 millones de parametros de IBM Granite 3.0 optimizado para instrucciones. La publica el usuario Xylolabs y esta pensada para ejecutarse en chips Apple Silicon mediante la libreria mlx y el ecosistema ml-explore/mlx-lm, que explota la memoria unificada de los Mac.

El modelo resuelve el problema de desplegar un LLM de 8B en equipos de consumo con memoria unificada limitada: la cuantizacion mixta 4/6/8-bit con grupo de cuantizacion g=64 reduce el peso a 5,99 GB manteniendo una fidelidad alta frente a la referencia BF16 (KL media de 0,0328 en WikiText-2 y 92,45 % de acuerdo top-1). Es relevante ahora porque permite inferencia local conversacional en portatiles con 16 GB o mas de RAM, con ventana de contexto de 32K segun la propia tabla de hardware del autor.

La ficha se basa en los datos de la model card del repositorio, que incluye metricas de divergencia KL y la relacion con la variante MLX 8-bit del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-3.0-8b-instruct); cuantizacion mixta 4/6/8-bit affine con g=64 y normas/escalas/sesgos en BF16 |
| Parametros totales | 8.000 millones (modelo base; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware del autor |
| Tipos de cuantizacion | 4-bit MLX con capas mixtas 4/6/8-bit (OBS); existe variante 8-bit del mismo autor |
| Idiomas soportados | No disponible en la model card (el modelo base Granite 3.0 soporta ingles y varios idiomas, pero no se detallan aqui) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx), tamano de repo 6,0 GB |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion post-entrenamiento, no a un modelo entrenado desde cero. El modelo base es ibm-granite/granite-3.0-8b-instruct (revision 5af56291). La cuantizacion aplica precision mixta 4-bit/6-bit/8-bit en capas seleccionadas por observacion (OBS) con cuantizacion affine por grupos de 64 elementos, manteniendo las normas, escalas y sesgos en BF16. Esta combinacion busca reducir el impacto de la cuantizacion en capas sensibles sin disparar el tamano del modelo.

No se dispone de datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO) en la informacion proporcionada; esos datos corresponderian al modelo base Granite 3.0 y no aparecen en la model card de esta cuantizacion. La innovacion tecnica destacable es la cuantizacion OBS con precision mixta documentada por el autor, acompanada de evaluacion de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prose held-out.

## Capacidades

- Generacion de texto conversacional con formato de instrucciones, heredada del modelo base instruct.
- Razonamiento y generacion de codigo segun las capacidades declaradas por el modelo base Granite 3.0 (no detalladas en esta model card).
- Contexto de 32K tokens segun la tabla de hardware del autor.
- Ejecucion local en Apple Silicon mediante mlx y mlx_lm.
- Emparejamiento documentado con la variante MLX 8-bit para escenarios que requieren mayor fidelidad.
- Funciones de tool calling, agentes y modo pensamiento: no disponibles en esta model card (heredables del modelo base, pero no verificadas aqui).

## Casos de uso

- Asistente conversacional local en Mac: ejecutar mlx_lm.generate o mlx_lm.server en un MacBook con 16 GB y cargar el modelo cuantizado para chat multi-turno. El modelo cabe en memoria unificada segun la tabla del autor.
- Generacion de texto en portatiles Apple Silicon sin GPU dedicada: el formato MLX aprovecha el motor neural y la memoria unificada, y con 5,99 GB de peso cabe holgadamente en maquinas de 16 GB o mas.
- Prototipado de aplicaciones de IA en desarrollo local: usar el modelo como backend de pruebas en mlx-lm antes de mover la carga a servidores con GPU, reduciendo la dependencia de la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y acuerdo top-1 frente a BF16 y frente a la variante 8-bit, lo que permite elegir el equilibrio tamano/fidelidad adecuado para cada producto.
- Investigacion sobre cuantizacion OBS y precision mixta: el modelo sirve como caso de estudio reproducible para analizar como afectan las capas 4/6/8-bit a la divergencia de distribucion.
- Pipelines de procesamiento de texto en equipos personales: tareas de resumen, clasificacion o reescritura en lotes mediante scripts mlx-lm, aprovechando el contexto de 32K para documentos largos.
- Integracion en herramientas de desarrollo con agentes: la model card propone un prompt para que un agente de codigo ejecute el modelo en mlx-lm, util para entornos de desarrollo asistidos.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia BF16 publicadas por el autor (WikiText-2 y prose held-out):

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 5,99 GB | 0,032784 | 92,45 % | 0,026210 | 91,43 % |
| Xylolabs MLX 8-bit | 8,68 GB | 0,001185 | 98,24 % | 0,001221 | 97,99 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada): peso del modelo de 5,99 GB en la cuantizacion 4-bit; con 16 GB de memoria unificada el autor indica que cabe con contexto de 32K.
- Hardware recomendado segun el autor: MacBook Air, Mac mini y MacBook Pro desde 16 GB; Mac Studio desde 64 GB; Mac Studio Ultra hasta 256 GB.
- GPU consumer: no es un modelo CUDA; esta orientado exclusivamente a Apple Silicon (chips M de Apple), por lo que no se ejecuta de forma nativa en RTX, A100 o H100.
- Opciones de despliegue: libreria mlx y ml-explore/mlx-lm (comando mlx_lm.generate); el autor enlaza una guia de Model Zoo en modelzoo.xylolabs.com. No hay pesos GGUF, vLLM, llama.cpp ni Ollama publicados en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Xylolabs granite-3.0-8b-instruct MLX 4-bit | 8B (archivo 5,99 GB) | 32K | MLX safetensors | Apache-2.0 | KL 0,0328 / top-1 92,45 % (WikiText-2) |
| Xylolabs granite-3.0-8b-instruct MLX 8-bit | 8B (archivo 8,68 GB) | 32K | MLX safetensors | Apache-2.0 | KL 0,001185 / top-1 98,24 % (WikiText-2) |
| ibm-granite/granite-3.0-8b-instruct (base) | 8B | 32K | Safetensors BF16 | Apache-2.0 | Referencia BF16 |
| Otras cuantizaciones del mismo base (GGUF, etc.) | 8B | 32K | GGUF u otros | Apache-2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la fidelidad frente al BF16: KL media de 0,0328 y 7,55 % de desacuerdo top-1 en WikiText-2, lo que puede aumentar errores en tareas sensibles.
- El modelo solo se distribuye en formato MLX para Apple Silicon; no es ejecutable directamente en GPUs NVIDIA/AMD ni en entornos CUDA con las herramientas estandar.
- No se detallan idiomas soportados ni sesgos conocidos en la model card; el modelo base Granite 3.0 tiene avisos propios que aqui no se incluyen y deben consultarse en su repositorio.
- Riesgo de alucinacion propio de un LLM de 8B sin datos de benchmarking de tareas abiertas publicados en esta ficha.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse VRAM a partir de el.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de las dependencias mlx-lm.
- El aviso de la model card sobre el tamano del repo (6,0 GB) y las cifras de la tabla (5,99 GB) son coherentes, pero no incluyen el espacio necesario para el contexto KV cache; con 16 GB el margen para 32K puede ser ajustado en la practica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia Model Zoo del autor: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-mlx-4bit/
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas detalladas: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit/blob/main/BENCHMARKS.md
