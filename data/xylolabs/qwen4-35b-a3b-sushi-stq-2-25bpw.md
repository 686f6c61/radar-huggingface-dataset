# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantizacion de precision mixta (STQ, "Sushi STQ") del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por Xylolabs el 5 de diciembre de 2026 con ultima actualizacion el 24 de diciembre de 2026. Su objetivo es reducir la huella de memoria del modelo base hasta un rango de 16-24 GB de memoria unificada, lo que permite ejecutarlo en equipos Apple Silicon de gama alta. Se trata de una cuantizacion agresiva a baja precision media (2,25 bits por peso), por lo que esta pensada explicitamente para entornos con restricciones de memoria.

El modelo hereda la arquitectura Qwen4 del base: un hibrido de atencion lineal y atencion dispersa sobre una arquitectura MoE, con ventana de contexto nativa de 1.000.000 tokens y embeddings n-gram. El pack distribuido incluye el tronco linguistico, la torre de vision, un drafter MTP para decodificacion especulativa y un shard n-gram local; los shards n-gram restantes deben descargarse del repositorio upstream. La cuantizacion esta orientada a la implementacion `sushi` de `beamivalice/sushi` sobre Apple Silicon.

Su relevancia radica en que permite ejecutar localmente a baja precision un modelo MoE multimodal de Qwen4 en hardware con memoria unificada reducida, a costa de una perdida medible de fidelidad (KL medio de 0,130726 frente a BF16) y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa), multimodal con torre de vision y drafter MTP |
| Parametros totales | 35B (aprox., segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (aprox., segun nombre del modelo base; recuento no verificado) |
| Longitud de contexto | Hasta 1.000.000 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | Cuantizacion STQ a 2,25 bpw, precision mixta por clase de tensor; pack 8-bit indicado en etiquetas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 15,6 GB |
| Pesos en GPU (segun model card) | 12,106 GiB de pesos; shards enrutados 9,215 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (revision e45bb9529f2e6c3f4c2c91984926a3e1619f296d) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts construida sobre un hibrido de atencion lineal y atencion dispersa, disenado para escenarios de secuencia larga con una ventana de contexto nativa de 1.000.000 tokens. El cache de atencion se reduce de forma drastica y la inferencia es mas rapida en secuencias largas gracias a esa combinacion. Ademas incorpora embeddings n-gram para mejorar la calidad del modelo sin incrementar el computo ni la memoria del acelerador. El pack incluye la torre de vision (capacidad de entrada de imagen), un drafter MTP para decodificacion especulativa y un conjunto de shards n-gram (`ngram-00000` a `ngram-00009`), de los que solo uno esta incluido localmente y el resto debe obtenerse del repositorio upstream.

Esta variante concreta no ha sido reentrenada: es una conversion y cuantizacion del checkpoint BF16 del modelo base. La cuantizacion STQ (Sushi STQ) aplica precision mixta por clase de tensor a 2,25 bpw de media, con un pack especifico para Apple Silicon. El autor no detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO), por lo que esos datos no estan disponibles en esta ficha ni la cuantizacion introduce entrenamiento adicional.

## Capacidades

- Generacion de texto y conversacion multirrotacion.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante la torre de vision incluida en el pack.
- Razonamiento y capacidad agentica de largo horizonte heredados del modelo base Qwen4.
- Soporte nativo de contexto muy largo (hasta 1.000.000 tokens).
- Decodificacion especulativa mediante el drafter MTP incluido.
- Mejora de calidad mediante embeddings n-gram (requiere los shards upstream).
- Capacidades plurilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentado en la informacion disponible.

## Casos de uso

- Ejecucion local en Apple Silicon de gama alta: el pack ocupa 15,6 GB y el autor indica un objetivo de 16-24 GB de memoria unificada, por lo que permite inferencia local en Mac con memoria unificada en ese rango mediante `sushi serve`.
- Procesamiento de documentos largos y conversaciones extensas: la ventana nativa de 1.000.000 tokens del modelo base y la reduccion del cache de atencion del hibrido son adecuadas para tareas sobre corpus largos.
- Analisis multimodal de imagenes y texto en local: con la torre de vision incluida se pueden plantear tareas de descripcion de imagenes o extraccion de informacion en entornos sin GPU dedicada.
- Generacion de codigo asistida en portatiles: el modelo base destaca en tareas de codigo y el empaquetado ligero facilita su uso sin conexion en desarrollo local.
- Agentes de largo horizonte en entornos con memoria limitada: la capacidad agentica del modelo base puede experimentarse localmente gracias a la cuantizacion agresiva.
- Pruebas de despliegue y benchmarking de cuantizaciones: util para evaluar precision frente a ahorro de memoria con el paquete `sushi` y su suite de comparacion incluida en BENCHMARKS.md.
- Prototipado de asistentes conversacionales multirrotacion en entornos de demo: el modelo cubre el pipeline conversacional y se puede desplegar con pesos reducidos para demostraciones.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son de fidelidad frente a BF16 (divergencia KL y coincidencia top-1), no benchmarks estandar del modelo como MMLU o HumanEval. Para la cuantizacion de 2,25 bpw:

| Pack | Pesos GPU | Shards enrutados | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| 4 bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |
| 3 bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72 % | 0,042563 / 90,48 % | 0,083656 / 86,00 % |
| 2,25 bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91 % | 0,084552 / 87,54 % | 0,146374 / 80,66 % |

El autor senala que las cuantizaciones por debajo de 4,5 bpw estan destinadas a configuraciones limitadas en memoria. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada, segun el autor: 16-24 GB para el pack de 2,25 bpw; `sushi` y las herramientas necesarias son especificos de Apple Silicon.
- Repositorio de 15,6 GB en disco, mas los shards `ngram-00000` a `ngram-00009` del repositorio upstream para la ejecucion completa.
- GPU dedicadas recomendadas: no disponible; esta cuantizacion esta orientada a Apple Silicon y no documenta GPUs tipo A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no documentada en la informacion disponible; por diseno se apunta a equipos Apple con memoria unificada en el rango indicado.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi) sobre Apple Silicon; el modelo base menciona compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, pero la cuantizacion STQ esta pensada para el runtime `sushi`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en la ficha |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B totales / 3B activos aprox. | 1.000.000 tokens | Apache 2.0 | HF, Apple Silicon (`sushi`) | KL medio 0,130726 frente a BF16 |
| Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B totales / 3B activos aprox. | 1.000.000 tokens | Apache 2.0 | HF, Apple Silicon | KL medio 0,072025 frente a BF16 |
| Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B totales / 3B activos aprox. | 1.000.000 tokens | Apache 2.0 | HF, Apple Silicon | KL medio 0,044292 frente a BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos aprox. | 1.000.000 tokens | Apache 2.0 | HF, Transformers, vLLM, SGLang | Referencia BF16 |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion muy agresiva: 2,25 bpw supone una penalizacion notable de calidad frente a BF16 (KL medio 0,130726; coincidencia top-1 de 83,91 % en WikiText-2 y 80,66 % en held-out), la mayor de las tres variantes del pack Sushi.
- Pensada para configuraciones limitadas en memoria: el autor recomienda su uso unicamente cuando la memoria es el factor restrictivo principal.
- Dependencia de runtime especifico: requiere `sushi` en Apple Silicon y la descarga y verificacion de los shards `ngram-00000` a `ngram-00009` del repositorio upstream; sin ellos el pack no funciona correctamente.
- Sin benchmarks academicos publicados: no hay datos de MMLU, HumanEval, GSM8K u otros por lo que no se recomienda asumir rendimiento en tareas concretas sin evaluacion propia.
- Idiomas soportados no disponibles: no se puede confirmar la cobertura lingüistica del modelo en esta ficha.
- Riesgo de alucinacion y sesgos: no documentados por el autor; inherentes a los modelos generativos y no mitigados por la cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el modelo derivado de Qwen4-35B-A3B; conviene revisar atribuciones y avisos del modelo base.
- El recuento de parametros del la etiqueta no esta verificado y no debe usarse para inferir tamano de pesos o memoria; el tamano de pesos reales figura en la model card (12,106 GiB en GPU, 9,215 GB de shards enrutados).
- Los archivos de cuantizacion pueden requerir un runtime compatible con STQ PAIR1/SPEC1; no se garantiza la carga directa en otros frameworks.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Guia de ejecucion del Model Zoo](https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-2.25bpw/)
- [Repositorio beamivalice/sushi](https://github.com/beamivalice/sushi)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Variante 3 bpw](https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw)
- [Variante 4 bpw](https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Qwen Cloud, modelo qwen4-35b-a3b](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Qwen Cloud](https://www.qwencloud.com)
