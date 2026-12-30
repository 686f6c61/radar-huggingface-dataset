# Xylolabs/Cosmos3-Nano-Text-MLX-8bit

## Resumen

Cosmos3-Nano-Text-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo de texto nvidia/Cosmos3-Nano, publicada por Xylolabs el 3 de diciembre de 2026. El paquete esta pensado para ejecutar inferencia de texto en Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio) mediante la libreria mlx-lm, sin necesidad de GPUs dedicadas.

El repositorio ocupa 8,70 GB y aplica una cuantizacion afim de 8 bits con grupo de 64 (g=64), manteniendo normas, escalas y sesgos en BF16. Segun la model card, la cuantizacion conserva una divergencia KL media de 0,00139 frente a la referencia BF16 y un 98,08% de acuerdo top-1 en WikiText-2. Es relevante porque permite ejecutar en memoria unificada de 16-256 GB un modelo derivado de nvidia/Cosmos3-Nano con una perdida de calidad medible y pequena, aunque la informacion publicada no detalla arquitectura, contexto maximo oficial ni idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como qwen3 en los tags del repositorio) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible oficialmente; la model card indica 8K en equipos de 16 GB y 32K en 24-256 GB |
| Tipos de cuantizacion | 8-bit affine con grupo 64 y normas, escalas y sesgos en BF16 (existe tambien variante 4-bit OBS de 4,72 GB) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

No se publica informacion sobre la arquitectura interna del modelo base (nvidia/Cosmos3-Nano) en la informacion disponible; los tags del repositorio incluyen qwen3, pero la model card no lo confirma. Se sabe que el modelo deriva de nvidia/Cosmos3-Nano como version cuantizada y que el proceso de cuantizacion aplica precision de 8 bits con cuantizacion affine y granularidad de grupo 64 (g=64), dejando en BF16 las capas de normalizacion, escalas y sesgos. Existe una variante complementaria de 4 bits con metodo OBS (Xylolabs/Cosmos3-Nano-Text-MLX-4bit, 4,72 GB).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La model card unicamente reporta metricas de fidelidad de la cuantizacion: divergencia KL media de 0,00139 y 98,08% de acuerdo top-1 en WikiText-2; 0,00120 y 98,31% en prosa retenida (held-out), comparadas con la referencia en BF16.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Generacion autoregresiva en mlx-lm con comandos de linea de comandos o API de Python.
- Ejecucion local en Apple Silicon con memoria unificada, sin GPU dedicada.
- Contexto de trabajo de hasta 32K tokens en equipos con 24 GB o mas de memoria unificada (segun la tabla de hardware de la model card).
- Capacidades multilingues: no disponible (idiomas no declarados en el repositorio).
- Tool calling, soporte de agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion publicada.

## Casos de uso

- Asistente conversacional local en Mac: genera respuestas en equipos Apple Silicon sin conexion a servicios en la nube, ejecutando `mlx_lm.generate` o la API de mlx-lm directamente sobre el modelo.
- Prototipado de aplicaciones de texto en desarrollo: permite iterar prompts y flujos conversacionales en un MacBook sin coste de inferencia en la nube.
- Procesamiento y resumen de documentos: con contexto de hasta 32K tokens en equipos de 24 GB o mas, puede resumir informes, articulos o transcripciones largas en local.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en flujos con datos sensibles.
- Evaluacion de calidad de cuantizacion: util para investigadores que quieran comparar la variante de 8 bits con la de 4 bits (OBS) y con la referencia BF16 usando las metricas de KL y acuerdo top-1 reportadas.
- Chatbots de bajo volumen y uso personal o interno: con 16 GB de memoria unificada el modelo cabe con contexto de 8K, suficiente para conversaciones multi-turno moderadas en un MacBook Air o Mac mini.
- Integracion en pipelines de mlx-lm: el modelo se invoca como cualquier modelo MLX, lo que permite encadenarlo con scripts de Python para generacion por lotes en estaciones de trabajo Apple.

## Benchmarks y rendimiento

Las unicas metricas publicadas son las de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 8,70 GB | 4,72 GB |
| WikiText-2 KL | 0,00139 | 0,02328 |
| WikiText-2 top-1 | 98,08% | 92,75% |
| Held-out KL | 0,00120 | 0,01960 |
| Held-out top-1 | 98,31% | 93,70% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8,70 GB, por lo que el modelo cabe en equipos Apple Silicon con 16 GB de memoria unificada o mas. La model card detalla:
  - MacBook Air / Mac mini, 16 GB: cabe el modelo de 8 bits con contexto de 8K.
  - MacBook Pro / Mac mini, 24 GB: contexto de 32K.
  - MacBook Pro, 36 GB; MacBook Pro / Mac mini, 48 GB; MacBook Pro / Mac Studio, 64 GB; Mac Studio, 128 GB; Mac Studio Ultra, 256 GB: contexto de 32K.
- GPUs NVIDIA (A100, H100, RTX 4090) o AMD: no disponibles para este formato; el modelo esta empaquetado en MLX para Apple Silicon.
- Opciones de despliegue: mlx-lm (repositorio oficial ml-explore/mlx-lm) con `pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Cosmos3-Nano-Text-MLX-8bit --prompt "Hello"`. vLLM, llama.cpp, Ollama y TGI no son formatos aplicables a un checkpoint MLX.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Cuantizacion | Licencia | Fidelidad frente a BF16 (WikiText-2 top-1) |
|---|---:|---|---|---|---:|
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | 8,70 GB | MLX safetensors | 8-bit affine g=64 | openmdw-1.1 | 98,08% |
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | 4,72 GB | MLX safetensors | 4-bit OBS | no disponible | 92,75% |
| nvidia/Cosmos3-Nano (referencia BF16) | no disponible | no disponible | BF16 | no disponible | referencia (100%) |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una pequena perdida de fidelidad frente a BF16 (KL 0,00139 en WikiText-2); no es un reemplazo exacto de la referencia.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento fuera de los benchmarks de fidelidad de cuantizacion.
- El contexto efectivo depende de la memoria unificada del equipo: en modelos de 16 GB se limita a 8K tokens segun la model card.
- Es un checkpoint en formato MLX, restringido a Apple Silicon; no puede desplegarse directamente en vLLM, llama.cpp, Ollama o TGI ni en GPUs NVIDIA.
- La licencia es openmdw-1.1; las condiciones concretas de uso comercial derivadas del modelo base nvidia/Cosmos3-Nano no se detallan en la informacion disponible y conviene verificarlas antes de productos de produccion.
- El recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse costes de memoria o rendimiento a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante 4-bit OBS: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Guia de ejecucion de la model zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
