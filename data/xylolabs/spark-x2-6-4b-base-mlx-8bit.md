# Xylolabs/Spark-X2.6-4B-Base-MLX-8bit

## Resumen

Spark-X2.6-4B-Base-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs. El modelo original es un transformer de 4.000 millones de parametros orientado a generacion de texto y conversacion, y esta version cuantizada reduce su huella en memoria hasta 4,37 GB manteniendo una fidelidad muy alta respecto al modelo de referencia en BF16: una divergencia KL media de 0,001580 y un 98,32 % de acuerdo en top-1 sobre WikiText-2.

Su relevancia radica en que permite ejecutar un modelo de 4B en portatiles y equipos de escritorio con chip de Apple (MacBook Air, Mac mini, MacBook Pro) con 16 GB o mas de memoria unificada, con una ventana de contexto de 32K tokens. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y se integra con la libreria ml-explore/mlx-lm mediante una unica linea de comandos. El autor publica tambien una variante en 4 bits (Xylolabs/Spark-X2.6-4B-Base-MLX-4bit) para entornos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia spark2_5; detalles de capas y atencion no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8-bit affine con grupo de 64 (g=64), normas, escalas y sesgos en BF16; existe variante 4-bit (OBS) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx; tamano del repo 4,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B de parametros de la familia spark2_5, orientado a generacion de texto y conversacion, con soporte de contexto de 32K tokens. Esta publicacion es exclusivamente una cuantizacion: no se ha reentrenado el modelo, sino que se han cuantizado los pesos del checkpoint XHToken/Spark-X2.6-4B-Base (commit ec7af5e1) a 8 bits con esquema affine y tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para minimizar la perdida de precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO.

La innovacion tecnica destacable de esta ficha es la evaluacion de fidelidad de la cuantizacion: el autor publica divergencia KL media y acuerdo top-1 frente a la referencia BF16 tanto en WikiText-2 como en prosa reservada (held-out), lo que permite comparar objetivamente el coste de cuantizar. La variante 8-bit alcanza un 98,87 % de acuerdo top-1 en held-out, frente al 90,62 % de la variante 4-bit, a cambio de casi duplicar el tamano (4,37 GB frente a 2,4 GB).

## Capacidades

- Generacion de texto en modo autoregresivo (pipeline text-generation).
- Conversacion multi-turno (tag conversational), con ventana de contexto de 32K tokens.
- Razonamiento y generacion de codigo: no se documenta de forma especifica en la model card, por lo que no se puede confirmar su rendimiento en estas tareas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no estan indicados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLX, con integracion directa en mlx-lm.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en un MacBook Air o Mac mini de 16 GB, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generacion de texto en aplicaciones de escritorio: integrable en apps nativas de macOS mediante mlx-lm, con una sola llamada (`mlx_lm.generate`) y un consumo de memoria de 4,37 GB, compatible con equipos de gama media.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de contratos, informes o articulos extensos en local, manteniendo coherencia en pasajes largos.
- Prototipado rapido de aplicaciones de IA: al ser un modelo base cuantizado con Apache 2.0, sirve para experimentar con prompts y flujos conversacionales antes de escalar a modelos mayores o a infraestructura en la nube.
- Fine-tuning ligero o adaptacion en local: al estar bajo Apache 2.0 y en formato MLX, es una base razonable para LoRA o adaptaciones especificas de dominio en equipos Apple, aunque no se documenta soporte de entrenamiento en la model card.
- Evaluacion comparativa de cuantizacion: el par 8-bit/4-bit del mismo autor permite medir el impacto de la cuantizacion en tareas reales antes de decidir el despliegue, con metricas KL y top-1 ya publicadas.
- Despliegue en entornos sin GPU dedicada: sirve como alternativa a servidores con GPU para cargas de generacion de texto de baja concurrencia en oficinas o laboratorios con equipos Mac.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval, que no estan disponibles):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 en normas/escalas/sesgos) | 4,37 GB | 0,001580 | 98,32 % | 0,000673 | 98,87 % |
| Xylolabs MLX 4-bit (OBS) | 2,4 GB | 0,039792 | 89,26 % | 0,029558 | 90,62 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,37 GB de pesos en 8-bit; con overhead de ejecucion y contexto de 32K, el autor indica que cabe desde 16 GB de memoria unificada.
- GPU recomendadas: chips de Apple Silicon (series M). El autor lista MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada; no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-Base-MLX-8bit --prompt "Hello"`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-MLX-8bit (este) | 4B | 32K | MLX 8-bit, Apple Silicon | Apache 2.0 | KL 0,001580 en WikiText-2; 4,37 GB |
| Spark-X2.6-4B-Base-MLX-4bit | 4B | 32K | MLX 4-bit, Apple Silicon | Apache 2.0 | KL 0,039792 en WikiText-2; 2,4 GB |
| XHToken/Spark-X2.6-4B-Base | 4B | 32K | BF16 (referencia) | no disponible en la informacion | Modelo base sin cuantizar |
| Otros modelos de 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al ser un modelo base, no se garantiza un comportamiento alineado en conversacion sin ajuste posterior.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de benchmarks de tareas; el modelo es base y no se indica si ha recibido RLHF o DPO.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base XHToken/Spark-X2.6-4B-Base no indica su licencia en la informacion disponible, por lo que conviene verificarla antes de un despliegue comercial.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es directamente portable a GPU NVIDIA o AMD sin reconversion.
- El recuento de parametros de 4B procede del nombre del modelo y no esta verificado; el tamano del repo (4,4 GB) es coherente con pesos en 8 bits pero no debe usarse para inferir VRAM exacta.
- La cuantizacion 8-bit introduce una perdida pequena pero medible (KL 0,001580 en WikiText-2); para tareas sensibles a la precision conviene validar frente al modelo BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
