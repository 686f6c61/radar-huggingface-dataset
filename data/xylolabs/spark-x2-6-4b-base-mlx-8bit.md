# Xylolabs/Spark-X2.6-4B-Base-MLX-8bit

## Resumen

Spark-X2.6-4B-Base-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base XHToken/Spark-X2.6-4B-Base (commit `ec7af5e1`), publicada por Xylolabs para ejecucion en Apple Silicon. El modelo original tiene 4.000 millones de parametros nominales segun su denominacion, y esta version emplea cuantizacion afina de 8 bits con grupo de 64 (`g=64`) y normas, escalas y sesgos mantenidos en BF16. El repositorio ocupa 4,37 GB.

El problema que resuelve es el despliegue local de un modelo de 4B en equipos Mac con memoria unificada de 16 GB o superior, manteniendo una fidelidad muy alta respecto a la referencia BF16: una divergencia KL media de 0,00158 y un 98,32 % de acuerdo top-1 en WikiText-2. Frente a la variante de 4 bits del mismo autor (2,4 GB), el 8 bits multiplica por 25 la fidelidad en KL (0,00158 frente a 0,03979) a cambio de casi duplicar el tamano en disco.

Es relevante porque ofrece una alternativa lista para `mlx-lm` en el ecosistema Apple, con una variante de 4 bits pareada y una guia de ejecucion en el Model Zoo de Xylolabs. La model card no documenta la arquitectura interna, los datos de entrenamiento ni las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia `spark2_5`; requiere `custom_code`) |
| Parametros totales | no disponible (denominacion 4B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: no indica si es un transformer denso, un MoE o un modelo hibrido, ni detalla el mecanismo de atencion. Los metadatos apuntan a una familia propia (`spark2_5`) y a la necesidad de codigo personalizado (`custom_code`), por lo que la carga requiere `mlx-lm` con soporte para esa implementacion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La intervencion tecnica de esta publicacion es exclusivamente de cuantizacion: pesos en 8 bits con cuantizacion afina de grupo 64, mientras que normas, escalas y sesgos se conservan en BF16. El autor reporta la fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out), con los valores de la tabla de benchmarks. La model card menciona ademas una variante de 4 bits con cuantizacion OBS (2,4 GB) como alternativa emparejada.

## Capacidades

- Generacion de texto autoregresiva, tarea declarada en el `pipeline_tag` (`text-generation`).
- Uso conversacional, segun la etiqueta `conversational` del repositorio.
- Cuantizacion de 8 bits con fidelidad alta frente a BF16 (98,32 % de acuerdo top-1 en WikiText-2).
- Ejecucion en Apple Silicon mediante `mlx-lm`.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso; no disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar `mlx_lm.generate` con el modelo en un MacBook Air o Mac mini de 16 GB para validar prompts y flujos antes de pasar a infraestructura GPU, con contexto de hasta 32K.
- Generacion de texto en aplicaciones de escritorio para macOS: integrar el modelo mediante `mlx-lm` en una app nativa que aproveche la memoria unificada y la Neural Engine/GPU de Apple sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: usar el par 8-bit/4-bit del mismo autor para medir el impacto de la cuantizacion en una tarea concreta antes de fijar el despliegue en produccion.
- Desarrollo de agentes de codigo con modelos locales: el flujo de la model card permite pedir a un agente de programacion que ejecute el modelo en `mlx-lm`, util para entornos de desarrollo sin acceso a GPU externa.
- Procesamiento de documentos de hasta 32K tokens en local: resumen, extraccion o reescritura de textos largos en equipos Apple con 24-48 GB de memoria unificada.
- Servicio de inferencia interno en Mac Studio: desplegar un endpoint de generacion de texto para un equipo pequeno, con 64-256 GB de memoria unificada disponibles para el modelo y el resto de procesos.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion frente a la referencia BF16, publicados en la model card (WikiText-2 y prosa reservada):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 en normas/escalas/sesgos) | 4,37 GB | 0,00158 | 98,32 % | 0,00067 | 98,87 % |
| Xylolabs MLX 4-bit (OBS) | 2,4 GB | 0,03979 | 89,26 % | 0,02956 | 90,62 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: la model card indica que el modelo de 8 bits cabe con contexto de 32K en equipos Apple desde 16 GB (MacBook Air / Mac mini), y lista tambien configuraciones de 24, 36, 48, 64, 128 y 256 GB.
- Tamano en disco: 4,37 GB para los pesos; el repositorio ocupa 4,4 GB.
- GPU: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon (M-series). No se documenta soporte en CUDA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-Base-MLX-8bit`), con instalacion previa via `pip install -U mlx-lm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Fidelidad vs BF16 |
|---|---|---:|---:|---|---|
| Spark-X2.6-4B-Base-MLX-8bit (este) | 4B nominales (no verificado) | 32K | 4,37 GB | Apache 2.0 | KL 0,00158 / top-1 98,32 % (WikiText-2) |
| Spark-X2.6-4B-Base-MLX-4bit (OBS) | 4B nominales (no verificado) | no disponible | 2,4 GB | no disponible en la informacion | KL 0,03979 / top-1 89,26 % (WikiText-2) |
| Spark-X2.6-4B-Base (BF16 original) | 4B nominales (no verificado) | no disponible | no disponible | no disponible en la informacion | referencia |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni evaluaciones de seguridad; el riesgo de alucinacion no esta medido.
- No hay resultados de benchmarks de tareas, por lo que no se puede acreditar su calidad en razonamiento, codigo o matematicas frente a otros modelos de 4B.
- El contexto maximo documentado es de 32K, pero solo aparece en la tabla de hardware; no se especifica el metodo de extension de contexto ni su calidad en posiciones lejanas.
- Requiere `custom_code`: la carga con herramientas que no soporten el codigo personalizado del modelo base puede fallar.
- El despliegue esta restringido al ecosistema MLX/Apple Silicon; no hay pesos GGUF ni safetensors estandar para vLLM o llama.cpp en este repositorio.
- El recuento de parametros de 4B no esta verificado; no debe usarse para estimar VRAM en otras plataformas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia y los terminos del modelo base XHToken/Spark-X2.6-4B-Base, no incluidos en esta informacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (assets del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: no disponible como URL absoluta en la informacion proporcionada
