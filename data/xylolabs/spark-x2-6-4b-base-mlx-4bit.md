# Xylolabs/Spark-X2.6-4B-Base-MLX-4bit

## Resumen
Spark-X2.6-4B-Base-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo base Spark-X2.6-4B-Base, publicado por Xylolabs a partir del checkpoint original de XHToken. El modelo subyacente tiene 4B parametros nominales y esta disenado para generacion de texto y uso conversacional en local, sin depender de GPUs dedicadas ni de servicios en la nube. La version del autor ocupa 2,40 GB en disco, lo que permite ejecutarla en Mac con 16 GB de memoria unificada.

Su relevancia practica esta en el esquema de cuantizacion: en lugar de una conversion 4-bit uniforme, emplea cuantizacion mixta (4-bit/6-bit/8-bit con grupo de 64 y escalas, sesgos y normas en BF16), con lo que conserva un 89,26 % de coincidencia top-1 con la referencia BF16 en WikiText-2. Es un fallback sensato cuando se quiere correr un 4B en un portatil Apple y la version 8-bit (4,37 GB, 98,32 % top-1) no cabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, cuantizado para MLX; detalles finos del modelo base no disponibles |
| Parametros totales | 4B (nominal, segun el identificador del modelo base; el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixto: 4-bit/6-bit/8-bit affine con grupo g=64, normas, escalas y sesgos en BF16 (OBS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2,40 GB en disco |

## Arquitectura y entrenamiento
El repositorio contiene unicamente el artefacto cuantizado; la model card no describe la arquitectura ni el proceso de entrenamiento del modelo base XHToken/Spark-X2.6-4B-Base (checkpoint `ec7af5e1`). Se sabe que es un transformer de la familia `spark2_5` con `custom_code` requerido por MLX, con un contexto de 32K segun la tabla de compatibilidad de memoria de Apple Silicon.

La innovacion documentada esta en el proceso de cuantizacion de Xylolabs: cuantizacion mixta (4-bit, 6-bit y 8-bit segun la capa) con precision reducida en pesos y BF16 para escalas, sesgos y normas. El repositorio referencia una herramienta interna de cuantizacion (`tensix-bfp-gptq`) y una version 8-bit hermana. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva y uso conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Ejecucion local en Apple Silicon mediante `mlx-lm` (compatible con `mlx_lm.generate`).
- Integracion con agentes de codigo mediante el `Slowstart for humans` de la model card.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Asistente de texto en local sobre Mac: ejecutar `mlx_lm.generate` o `mlx-lm` para generacion de texto y tareas conversacionales offline, aprovechando que el repo ocupa 2,40 GB y cabe en 16 GB de memoria unificada.
- Prototipado de agentes en portatil: usar el modelo como motor local para agents de codigo o scripts que enlazan a la API `mlx-lm`, sin enviar datos a servidores externos.
- Procesamiento de documentos largos en local: con 32K de contexto, resumir o extraer informacion de ficheros individuales sin necesidad de contexto mayor.
- Evaluacion de cuantizacion: usar este repo como referencia para medir el impacto de una cuantizacion 4-bit mixta (KL 0,039792 en WikiText-2) frente a BF16 o a la version 8-bit (KL 0,001579) antes de decidir el formato de despliegue.
- Desarrollo de aplicaciones de macOS con MLX: integrar el modelo con `ml-explore/mlx-lm` en proyectos que priorizan el consumo en Apple Silicon frente al rendimiento en GPU dedicada.
- Uso en entornos con restricciones de conectividad o privacidad: al ser Apache 2.0 y ejecutarse en local, permite despliegues con datos internos en estaciones de trabajo Mac sin salida a internet.
- Comparativa de calidad por cuantizacion en pipelines: comparar la salida de esta version 4-bit frente a la 8-bit en tareas concretas, ya que la model card proporciona metricas de fidelidad frente a BF16.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de cuantizacion (KL media y coincidencia top-1 frente a BF16), no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Xylolabs MLX 4-bit OBS (2,40 GB) | Xylolabs MLX 8-bit (4,37 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,039792 | 0,0015799540007298508 |
| WikiText-2 top-1 | 89,26 % | 98,31862745098039 % |
| Held-out KL | 0,029558 | 0,0006734519791567371 |
| Held-out top-1 | 90,62 % | 98,87254901960785 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: la model card solo especifica un minimo de 16 GB de memoria unificada en MacBook Air o Mac mini para el 4-bit.
- Hardware recomendado segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16 GB a 256 GB de memoria unificada.
- Cabe en Mac consumer con 16 GB o mas (unified memory, no VRAM dedicada); el modelo 8-bit hermano ocupa 4,37 GB.
- Despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-Base-MLX-4bit --prompt "Hello"`). vLLM, llama.cpp, Ollama o TGI serian compatibles solo si hay soporte para pesos MLX, no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Spark-X2.6-4B-Base-MLX-4bit (Xylolabs) | 4B nominal | 32K | MLX, 4-bit mixto, 2,40 GB | Apache 2.0 | Hugging Face, 454 descargas |
| Spark-X2.6-4B-Base-MLX-8bit (Xylolabs) | 4B nominal | 32K | MLX, 8-bit, 4,37 GB | Apache 2.0 | Hugging Face |
| Spark-X2.6-4B-Base (XHToken) | 4B nominal | no disponible | safetensors (BF16, segun referencia) | no disponible | Hugging Face |

Rendimiento: la version 4-bit queda ligeramente por debajo de la 8-bit en fidelidad top-1 (89,26 % frente a 98,32 % en WikiText-2) a cambio de ocupar casi la mitad de espacio. No hay datos comparativos frente a modelos de terceros de tamano similar.

## Limitaciones y advertencias
- Sesgos: no disponibles en la informacion proporcionada; al ser un modelo base sin tarjeta de model card completa, no se documentan sesgos ni filtros.
- Riesgo de alucinacion: presente de forma inherente en modelos generativos; la model card no aporta datos sobre mitigaciones.
- Idiomas: no documentados; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero conviene revisar terminos del modelo base original (`XHToken/Spark-X2.6-4B-Base`) por si difieren.
- Dependencia de MLX: el repo es `custom_code` y usa la libreria MLX; no se puede cargar en ecosistemas estandar (PyTorch, vLLM, llama.cpp) sin conversion adicional.
- El recuento de parametros del repo esta sin verificar; no se debe inferir el tamano de pesos ni la VRAM a partir de ese dato.
- La cuantizacion 4-bit mixta degrada la fidelidad frente a BF16 (89,26 % top-1 en WikiText-2); para tareas sensibles a precision conviene usar la version 8-bit o la referencia BF16.
- No hay datos de rendimiento, latencia ni benchmarks de capacidades en la model card.

## Enlaces
- Repo Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Version 8-bit hermana: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Herramienta de cuantizacion (repo de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-MLX-4bit/blob/main/BENCHMARKS.md
