# Xylolabs/Hy-MT3-30B-A3B-MLX-4bit

## Resumen

Hy-MT3-30B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo de traduccion tencent/Hy-MT3-30B-A3B, realizada por Xylolabs en formato MLX para su uso con `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, disenado especificamente para traduccion automatica y con soporte declarado para 102 idiomas.

La relevancia de esta version cuantizada radica en que reduce el peso del modelo a 17,76 GB (frente a los 31,96 GB de la version MLX 8-bit), lo que permite ejecutar un modelo MoE de 30B en equipos con memoria unificada de 32 GB o superior, como Mac con chip M-series. La cuantizacion mantiene una calidad de traduccion muy cercana a la version 8-bit, con una puntuacion chrF++ media de 43,77 frente a 43,91 en seis direcciones de WMT24++.

El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de traduccion tanto en entornos de desarrollo como de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), codigo `hy_v3.py` |
| Parametros totales | 30B |
| Parametros activos | 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); existe version 8-bit del mismo autor |
| Idiomas soportados | 102 idiomas (incluye es, en, zh, fr, de, it, pt, ja, ko, ar, hi, ru, entre otros) |
| Licencia | Apache 2.0 (codigo `hy_v3.py` bajo MIT) |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-30B-A3B emplea una arquitectura Mixture of Experts con 30.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de 3B manteniendo la capacidad de representacion de un modelo de 30B. El modelo esta especializado en traduccion automatica y cubre 102 idiomas.

Esta ficha corresponde a la cuantizacion 4-bit realizada por Xylolabs en formato MLX, que incluye el codigo del modelo (`hy_v3.py`) para cargarse con `mlx-lm --trust-remote-code`. Se dispone de datos de evaluacion de la cuantizacion: divergencia KL frente a BF16 en WikiText-2 (0,083759), chat (0,045647) y texto reservado (0,115990), con tasas de acierto top-1 del 91,824 %, 93,941 % y 91,588 % respectivamente. No se han proporcionado detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con evaluacion publicada en seis direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en) sobre WMT24++.
- Generacion de texto en el contexto de tareas de traduccion, con instrucciones de prompt del tipo "Translate the following text into English...".
- Soporte de idiomas de bajos recursos y escrituras no latinas (incluye km, my, bo, yue, ug, ckb, sd, entre otros).
- Ejecucion local en Apple Silicon mediante `mlx-lm` (version 0.32.2 recomendada).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales, guias y textos tecnicos entre los 102 idiomas soportados ejecutandose en un Mac con 32 GB de memoria unificada, sin enviar datos a servicios externos.
- Localizacion de productos y contenidos: con chrF++ de 52,27 en zh-en y 53,60 en ko-en, es adecuado para traducir fichas de producto, descripciones y textos de marketing hacia y desde el chino, coreano y japones.
- Traduccion en entornos con requisitos de privacidad: al ejecutarse localmente con MLX, permite traducir documentos sensibles (legal, sanitario, interno) sin salida de datos a la nube.
- Pipeline de traduccion por lotes en estaciones de trabajo Apple: la version 4-bit ocupa 17,76 GB, por lo que puede procesar lotes de segmentos WMT24++-style en un Mac Studio o MacBook Pro con memoria unificada suficiente.
- Traduccion de soporte al cliente multilingue: el modelo puede integrarse en un flujo que reciba tickets en cualquiera de los 102 idiomas y los traduzca al idioma del agente, con la ventaja de no requerir GPU dedicada.
- Prototipado e investigacion en traduccion automatica: util para evaluar el comportamiento de un MoE de 30B/3B activos en tareas de traduccion sin necesidad de infraestructura de servidor, comparando directamente con la version 8-bit del mismo autor.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (KL frente a BF16 y chrF++ medio en seis direcciones sobre 1.200 segmentos de WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 17,76 GB | 0,083759 | 91,824 % | 0,045647 | 93,941 % | 0,115990 | 91,588 % | 43,77 |
| Xylolabs MLX 8-bit | 31,96 GB | 0,035655 | 95,794 % | 0,022650 | 96,863 % | 0,066562 | 95,235 % | 43,91 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 36,42 | 52,27 | 36,40 | 53,60 | 34,28 | 49,62 |
| Xylolabs MLX 8-bit | 36,33 | 52,40 | 36,91 | 53,97 | 34,37 | 49,50 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 17,76 GB solo para los pesos en 4-bit, mas overhead de contexto y runtime; se recomienda un minimo de 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M-series) con `mlx-lm` 0.32.2 o superior; no es un formato para GPU NVIDIA/AMD.
- Cabe en equipos consumer Apple: MacBook Pro, Mac Studio y Mac mini con 32 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` con `--trust-remote-code`); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (6 dir.) | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-MLX-4bit | 30B totales / 3B activos | No disponible | 43,77 | Apache 2.0 | MLX 4-bit |
| Xylolabs/Hy-MT3-30B-A3B-MLX-8bit | 30B totales / 3B activos | No disponible | 43,91 | Apache 2.0 | MLX 8-bit |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Safetensors BF16 |

La comparativa con modelos de traduccion de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de calidad frente a BF16: KL de 0,083759 en WikiText-2 y 0,115990 en texto reservado, con top-1 del 91,8 % y 91,6 % respectivamente.
- La evaluacion de traduccion publicada se limita a seis direcciones (en/zh, en/ko, en/ja) sobre WMT24++, por lo que el rendimiento en el resto de los 102 idiomas declarados no esta cuantificado.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento en dominios especializados (legal, medico, tecnico).
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.
- El formato MLX esta restringido a hardware Apple Silicon; no es directamente desplegable en GPU NVIDIA/AMD ni en servidores x86 convencionales.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el codigo `hy_v3.py` se distribuye bajo MIT, por lo que conviene revisar `LICENSE.txt` y `NOTICE` antes de redistribuir.
- El modelo esta especializado en traduccion; su uso como modelo generalista de chat o razonamiento no esta respaldado por evaluaciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Benchmarks completos: ./BENCHMARKS.md (en el repositorio de Hugging Face)
