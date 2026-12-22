# Xylolabs/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una cuantizacion en 4 bits del modelo de traduccion automatica tencent/Hy-MT3-1.8B (1.800 millones de parametros, 102 idiomas), convertida al formato MLX por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base emplea la arquitectura `hunyuan_v1_dense`, un transformer denso orientado especificamente a traduccion multilingue, y esta pensado para ejecutarse en portatiles y equipos de sobremesa con chip M de Apple sin necesidad de GPU dedicada.

La relevancia de esta variante radica en su relacion tamano-calidad: con un repositorio de 1,0 GB (1,04 GB de pesos), conserva una fidelidad alta frente al modelo en BF16 (KL de 0,0706 en WikiText-2 y 85,3 % de coincidencia top-1) y un chrF++ medio de 40,91 en seis direcciones de WMT24++. Frente a la variante de 8 bits del mismo autor (1,90 GB, chrF++ 41,64), sacrifica menos de un punto de chrF++ a cambio de reducir casi a la mitad el espacio en disco y la memoria necesaria.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y su pipeline declarado es `translation`. La cuantizacion se reconstruyo el 2 de diciembre de 2026 con un metodo de dos pasadas basado en Hessian OBS y un reajuste posterior de escalas y sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`), segun el modelo base tencent/Hy-MT3-1.8B |
| Parametros totales | 1,8 mil millones (modelo base); el recuento de parametros de esta cuantizacion no esta verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien una variante de 8 bits |
| Idiomas soportados | 102 idiomas, entre ellos zh, en, es, fr, de, it, pt, ja, ko, ru, ar, hi, vi, th, tr, nl, pl, uk, ca, eu, gl y yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-1.8B utiliza la arquitectura `hunyuan_v1_dense`, un transformer denso de 1,8 mil millones de parametros especializado en traduccion automatica multilingue. Al tratarse de una cuantizacion, esta ficha no aporta informacion nueva sobre el entrenamiento del modelo original: no se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste por preferencias (RLHF/DPO) o refuerzo.

La innovacion tecnica de esta publicacion concreta reside en el proceso de cuantizacion: los pesos de 4 bits se reconstruyeron con un metodo de dos pasadas basado en Hessian OBS (Optimal Brain Surgeon) y posteriormente se reajustaron escalas y sesgos, lo que segun el autor mejora la fidelidad respecto a cuantizaciones ingenuas. El resultado se distribuye en el formato nativo de MLX para su carga directa con `mlx-lm` version 0.32.2.

## Capacidades

- Traduccion automatica entre 102 idiomas, incluidos pares de baja y muy baja representacion como km, my, bo, ug, sd, ckb, yi, lo o war.
- Traduccion bidireccional verificada en seis direcciones de WMT24++ (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en).
- Instrucciones en lenguaje natural para controlar la direccion de traduccion y el formato de salida (por ejemplo, "Translate the following text into English...").
- Generacion de texto condicionada por prompt; el pipeline declarado es exclusivamente de traduccion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Traduccion local en portatiles Apple Silicon: con 1,04 GB de pesos, el modelo cabe holgadamente en la memoria unificada de cualquier Mac con chip M, permitiendo traducir documentos sin conexion y sin enviar datos a servicios externos.
- Traduccion de documentacion tecnica multilingue: el soporte de 102 idiomas permite mantener un mismo corpus en espanol, ingles, chino, japones o coreano con un unico modelo en lugar de varios pares especializados.
- Internacionalizacion de interfaces y contenidos: integracion en pipelines de CI/CD que traduzcan cadenas de recursos (JSON, YAML, PO) antes de cada despliegue, con la ventaja de ejecutarse en el propio equipo de desarrollo.
- Atencion al cliente en mercados secundarios: traduccion de conversaciones en idiomas como tailandes, vietnamita, malayo o hindi, donde los modelos grandes suelen tener coberturas mas desiguales.
- Procesamiento por lotes de subtitulos y transcripciones: el bajo consumo de memoria permite ejecutar varias instancias en paralelo en un mismo equipo para traducir grandes volumenes de texto.
- Traduccion de contenido de comercio electronico y catalogos: generacion de fichas de producto en decenas de idiomas a partir de una fuente en espanol o ingles, con chrF++ superior a 30 en las direcciones evaluadas.
- Prototipado e investigacion en traduccion automatica: el modelo sirve como linea base ligera para comparar tecnicas de cuantizacion o de decodificacion sin requerir GPU de centro de datos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. KL se mide frente al modelo en BF16 sobre WikiText-2, chat y texto reservado; chrF++ es la media de seis direcciones sobre 1.200 segmentos de WMT24++.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,04 GB | 0,070610 | 85,275 % | 0,070797 | 87,020 % | 0,080821 | 85,294 % | 40,91 |
| Xylolabs MLX 8-bit | 1,90 GB | 0,000859 | 98,225 % | 0,000559 | 98,961 % | 0,000940 | 98,529 % | 41,64 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 33,54 | 50,47 | 33,09 | 51,20 | 30,36 | 46,83 |
| Xylolabs MLX 8-bit | 34,25 | 50,27 | 34,14 | 51,73 | 31,86 | 47,58 |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 1,04 GB para los pesos en 4 bits, mas la memoria de trabajo del runtime MLX (KV cache y activaciones), que depende de la longitud de contexto no especificada.
- Hardware objetivo: chips Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada; el formato MLX no se ejecuta en GPU NVIDIA o AMD.
- Cabe en cualquier Mac con 8 GB de memoria unificada o superior, incluidos modelos de gama de entrada.
- Despliegue: `mlx-lm` version 0.32.2 mediante `mlx_lm.generate`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no soportan el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1,8B (base) | No disponible | chrF++ 40,91 (6 direcciones WMT24++) | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1,8B (base) | No disponible | chrF++ 41,64; KL 0,000859 en WikiText-2 | Apache 2.0 | Hugging Face, formato MLX |
| tencent/Hy-MT3-1.8B | 1,8B | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de traduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible: el KL frente a BF16 sube de 0,000859 (8 bits) a 0,070610 (4 bits) en WikiText-2, y la coincidencia top-1 baja de 98,225 % a 85,275 %. Para produccion con requisitos estrictos de fidelidad, la variante de 8 bits es preferible.
- La perdida de calidad es mas acusada en las direcciones hacia japones y coreano (chrF++ 30,36 en en-ja y 33,09 en en-ko) que en las direcciones hacia chino o desde idiomas asiaticos hacia ingles.
- Riesgo de alucinacion en traduccion: no se han publicado evaluaciones especificas de fidelidad semantica ni de omisiones en textos largos.
- La longitud de contexto no esta documentada, por lo que no se recomienda su uso con documentos extensos sin validacion previa.
- El modelo esta restringido al formato MLX y a hardware Apple Silicon; no es desplegable en infraestructura NVIDIA sin reconversion.
- El modelo esta especializado en traduccion; no debe emplearse como modelo generalista de razonamiento, codigo o conversacion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base proviene de Tencent y conviene revisar el archivo NOTICE incluido en el repositorio.
- El recuento de parametros de esta cuantizacion no esta verificado por la plataforma; el tamano de 1,8B corresponde al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
