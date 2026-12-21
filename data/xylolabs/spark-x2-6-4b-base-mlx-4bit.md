# Xylolabs/Spark-X2.6-4B-Base-MLX-4bit

## Resumen

Spark-X2.6-4B-Base-MLX-4bit es una cuantizacion en 4 bits para Apple MLX del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs. Resuelve el problema de ejecutar un modelo de 4.000 millones de parametros en hardware Apple Silicon con memoria unificada limitada, manteniendo una fidelidad razonable frente a la referencia en BF16.

La cuantizacion emplea calibracion Hessian OBS con precision mixta (4, 6 y 8 bits) y escalas, sesgos y normalizaciones en BF16. El repositorio ocupa 2,4 GB y la model card reporta que encaja en equipos con 16 GB de memoria unificada con una ventana de contexto de 32K.

Es relevante para desarrolladores que quieren desplegar inferencia local en Mac sin depender de GPU dedicadas, y para investigadores que necesitan una version ligera del modelo base para pruebas de generacion de texto en entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia `spark2_5` en los tags; el modelo base es un transformer de 4B segun el nombre) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit con precision mixta 4/6/8-bit, afina con grupo g=64, calibracion Hessian OBS; escalas, sesgos y normalizaciones en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-4B-Base ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La etiqueta `spark2_5` sugiere una familia denominada Spark 2.5, pero no se aporta informacion tecnica adicional.

La innovacion destacable de esta publicacion es el proceso de cuantizacion: se aplica calibracion Hessian OBS (Optimal Brain Surgeon) con asignacion de precision mixta (4, 6 y 8 bits) y grupo de cuantizacion g=64, manteniendo normalizaciones, escalas y sesgos en BF16. La evaluacion se realiza mediante divergencia KL media y acuerdo top-1 frente a la referencia en BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Modelo base: no se documentan capacidades especificas de razonamiento, codigo o matematicas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible. No se mencionan etiquetas think en la model card.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini de 16 GB: el modelo cabe en memoria unificada con contexto de 32K, lo que permite ejecutar generacion de texto sin GPU dedicada usando `mlx_lm.generate`.
- Prototipado de aplicaciones conversacionales en Apple Silicon: la etiqueta `conversational` y el pipeline `text-generation` permiten integrar el modelo en un chat de desarrollo con `ml-explore/mlx-lm`.
- Evaluacion de cuantizacion en pipelines de investigacion: la model card publica metricas de divergencia KL y acuerdo top-1 frente a BF16, utiles para comparar tecnicas de cuantizacion (OBS, precision mixta) sobre el mismo modelo base.
- Despliegue en estaciones de trabajo Mac Studio con 64-256 GB: el modelo puede convivir con otros procesos en memoria y mantener la ventana de 32K para tareas de generacion de documentos largos.
- Base para ajuste fino o destilacion en entornos con recursos limitados: al ser una version cuantizada del modelo base, sirve como punto de partida para experimentos que no requieren pesos completos en BF16.
- Servicio de generacion de texto en local para pruebas de regresion: el tamano de 2,4 GB facilita distribuir el modelo en imagenes de contenedor o entornos de CI en macOS.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia en BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, g=64, BF16 norms/scales/biases) | 2,40 GB | 0,039792 | 89,26% | 0,029558 | 90,62% |
| Xylolabs MLX 8-bit | 4,37 GB | 0,001580 | 98,32% | 0,000673 | 98,87% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,4 GB en disco; la model card indica que encaja en equipos con 16 GB de memoria unificada con contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra) segun la tabla de hardware de la model card.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada. No se documenta compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx_lm.generate` (libreria `mlx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Spark-X2.6-4B-Base-MLX-4bit | 4B (segun nombre) | 32K | MLX safetensors 4-bit | apache-2.0 | 2,40 GB; KL WikiText-2 0,0398; top-1 89,26% |
| Xylolabs/Spark-X2.6-4B-Base-MLX-8bit | 4B (segun nombre) | 32K | MLX safetensors 8-bit | apache-2.0 | 4,37 GB; KL WikiText-2 0,00158; top-1 98,32% |
| XHToken/Spark-X2.6-4B-Base | 4B (segun nombre) | no disponible | BF16 (referencia) | no disponible | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo base, no se documenta alineacion (RLHF/DPO).
- Limitaciones de contexto o idioma: el contexto se limita a 32K segun la model card; los idiomas soportados no estan especificados.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion y sin garantias; verificar los terminos del modelo base XHToken/Spark-X2.6-4B-Base, cuya licencia no se indica en la informacion disponible.
- Caveats para produccion: la cuantizacion 4-bit introduce una perdida notable frente a BF16 (top-1 de 89,26% frente a 98,32% en la version 8-bit); para tareas sensibles a la fidelidad exacta conviene usar la version 8-bit. El modelo esta empaquetado exclusivamente para MLX, por lo que no es directamente desplegable en ecosistemas CUDA.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Version 8-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
