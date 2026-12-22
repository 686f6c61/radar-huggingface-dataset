# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-2bit es una cuantizacion en 2 bits para MLX del modelo Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) de 422,1B parametros totales y 24,1B activos desarrollado por Mistral AI en pretraining conjunto con NVIDIA a traves de la Nemotron Coalition. Esta publicada por Xylolabs y empaqueta los pesos en formato MLX safetensors junto con un cargador Metal independiente (`mlx_mistral_large5.py`), ya que el soporte nativo de `mistral_large5` en `mlx-lm` todavia no esta disponible.

El modelo base esta orientado a cargas de trabajo agenticas y de programacion, con ventana de contexto de 1M tokens, entrada multimodal (texto e imagen) y tres niveles de esfuerzo de razonamiento (low, high, max). La cuantizacion reduce el peso a 125,4 GB, lo que permite ejecutarlo en memoria unificada de Apple Silicon de 128 GB, un caso de uso impensable en precision nativa para un modelo de este tamano.

Su relevancia actual radica en que demuestra que un modelo fronterizo de 422B puede ejecutarse en hardware de consumo profesional (Mac Studio con 128 GB) con una degradacion medida y documentada, aunque con limitaciones claras de calidad y latencia que conviene evaluar antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia `mistral_large5` |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2 bits afines en expertos enrutados (`group_size=128`), 4 bits en atencion y FFN compartido, 8 bits en embeddings/cabeza/capas latentes; 2,38 bpw efectivos |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | MLX safetensors + `tekken.json` (tokenizador n4-v6, ~262k vocabulario) |
| Tamano del repositorio | 125,4 GB |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B parametros totales y 24,1B activos por token, lo que le permite mantener capacidad de modelo fronterizo con un coste de inferencia mucho menor que un denso equivalente. Mistral 5 Flash Preview fue preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition; no se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La cuantizacion de Xylolabs aplica una estrategia mixta: los expertos enrutados usan cuantizacion afin de 2 bits con `group_size=128`, mientras que atencion y FFN compartido se mantienen en 4 bits y embeddings, cabeza y capas latentes en 8 bits. El resultado son 2,38 bits por peso efectivos y un total de 125,39 GB. La model card reporta una divergencia KL media de 0,30885 frente a la referencia nativa MXFP4 + BF16, con un 81,60% de acuerdo top-1 y 7/7 en comprobaciones de respuesta. El repositorio incluye un cargador Metal independiente porque `mlx-lm` aun no soporta la arquitectura `mistral_large5`.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables por peticion (low, high, max).
- Programacion y tareas agenticas de horizonte largo, con enfasis declarado en uso multi-paso de herramientas.
- Soporte de tool calling / function calling y flujos de agentes multi-paso.
- Entrada multimodal: texto e imagen, con salida solo de texto.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tokenizador n4-v6 con vocabulario de aproximadamente 262k tokens.

## Casos de uso

- Copilotos de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD y editores para generar, revisar y refactorizar codigo, aprovechando su soporte de tool calling y su ventana de 1M tokens para incluir repositorios completos en el contexto.
- Agentes autonomos multi-paso: con esfuerzo de razonamiento alto o max, el modelo puede descomponer tareas largas, invocar herramientas y mantener estado a lo largo de sesiones extensas gracias al contexto de 1M tokens.
- Analisis de documentos extensos: informes, contratos o bases de codigo que superan ampliamente el contexto de modelos tipicos; la ventana de 1M tokens permite ingestas completas sin troceado agresivo.
- Asistentes con entrada visual: extraccion de informacion de capturas, diagramas o documentos escaneados combinada con razonamiento textual, ya que el modelo acepta imagenes como entrada.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y llamadas a herramientas (consultas a CRM, gestion de pedidos) con esfuerzo low para minimizar latencia.
- Investigacion y prototipado en Apple Silicon: equipos con Mac Studio de 128 GB pueden ejecutar un modelo fronterizo de 422B en local sin GPU dedicada, util para experimentacion con privacidad de datos.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de 2 bits frente a precision nativa en tareas de chat y texto.

## Benchmarks y rendimiento

Unicos datos publicados en la informacion disponible (evaluacion de la cuantizacion frente a la referencia nativa MXFP4 + BF16, 160x512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-2bit (2-bit + 4/8-bit) | 125,39 GB | 2,38 | 0,30885 | 0,43403 | 0,14865 | 0,34386 | 81,60% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni para el modelo base ni para la cuantizacion.

## Requisitos de hardware

- Memoria: 116,78 GiB en memoria unificada de Apple Silicon; el repositorio ocupa 125,4 GB en disco.
- Hardware de referencia del modelo base (precision nativa): 8xH100, 4xH200, 2xB200 o 2xB300.
- Esta cuantizacion esta pensada para Apple Silicon con 128 GB de memoria unificada (Mac Studio, MacBook Pro de gama alta).
- No cabe en GPUs de consumo con VRAM independiente (RTX 4090, 24 GB) ni en configuraciones de 64 GB.
- Despliegue: exclusivamente MLX en Apple Silicon mediante el cargador incluido `mlx_mistral_large5.py`; no hay soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-MLX-2bit | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | MLX, Apple Silicon 128 GB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | 8xH100 / 4xH200 / 2xB200 / 2xB300 |
| Modelos fronterizos open-weight comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card del base afirma que iguala el rendimiento de otros modelos fronterizos open source con un numero total de parametros menor, pero no se proporcionan nombres ni cifras concretas de comparacion en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce degradacion medible: KL media de 0,30885 y acuerdo top-1 del 81,60% frente a la referencia nativa; el KL en WikiText-2 (0,43403) es notablemente peor que en chat (0,14865), lo que sugiere mayor perdida en texto generico.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado tasas especificas.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Licencia "Mistral 5 Ecosystem Open-Weight License" con restricciones no detalladas en la informacion disponible; revisar `LICENSE.md` antes de uso comercial.
- Soporte de `mlx-lm` pendiente; el cargador incluido es una solucion provisional mantenida por Xylolabs.
- Solo funciona en Apple Silicon con Metal; no es portable a CUDA ni a otros backends.
- El pipeline declarado es `image-text-to-text`, pero la model card de la cuantizacion describe los pesos como "text-only", lo que genera ambiguedad sobre si la entrada de imagen funciona en esta version cuantizada.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM a partir del tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-2bit/
- ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit/blob/main/BENCHMARKS.md
