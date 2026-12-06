# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B IT GGUF es una distribucion cuantizada en formato GGUF del modelo google/gemma-4-E2B-it, publicada por Xylolabs para su uso con llama.cpp. El paquete incluye siete niveles de cuantizacion (desde Q2_K hasta Q6_K) generados con tecnicas de imatrix, ademas del propio fichero imatrix empleado en el proceso. Los pesos corresponden unicamente a la parte de texto: las torres de vision y audio del modelo original se han omitido deliberadamente, de modo que esta distribucion es util para generacion de texto conversacional, no para tareas multimodales.

El modelo base es un Gemma 4 de la variante E2B, con 4.647.450.147 parametros totales segun los safetensors del repositorio original, orientado a instrucciones (sufijo IT). La distribucion de Xylolabs pesa 21,6 GB en total e incluye todos los ficheros de cuantizacion; el fichero individual mas pequeno (Q2_K) ocupa 2,33 GB y el mayor (Q6_K) 4,38 GB. La model card declara una ventana de contexto de 128K tokens segun la tabla de recomendaciones de hardware, y el ejemplo de ejecucion usa `-c 8192`, por lo que el contexto efectivo dependera de la configuracion del runtime.

La relevancia de esta ficha es practica: permite ejecutar un modelo Gemma 4 de ~4,6B parametros en hardware de consumo (una RTX 4090, una RTX 3090, un Mac con memoria unificada o incluso un iPad con chip M4) con perdidas de calidad medibles y documentadas frente a BF16. La licencia Apache 2.0 facilita el uso comercial, aunque conviene revisar las condiciones del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K (con imatrix) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base google/gemma-4-E2B-it mas alla de su naturaleza transformer y de la existencia de torres de vision y audio que esta distribucion GGUF omite. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la model card consultada.

Lo que si esta documentado es el proceso de cuantizacion: Xylolabs ha generado los ficheros GGUF con llama.cpp (release b12531 o posterior) y ha publicado un fichero imatrix de 5,66 MB que se empleo para las cuantizaciones de tipo IQ. La model card incluye una tabla de precision comparando cada cuantizacion contra BF16 como referencia, medida con divergencia KL y acuerdo top-1 sobre WikiText-2, conversaciones retenidas en la plantilla de chat del modelo y un conjunto held-out adicional.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, con plantilla de chat propia del modelo base.
- Modo de razonamiento (thinking): la model card menciona que se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'` para responder directamente.
- Conversacion multi-turno con contexto largo (hasta 128K tokens segun la tabla de hardware).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No incluye vision ni audio: las torres correspondientes se han eliminado en esta conversion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponibles en la informacion proporcionada.
- Capacidades multilingues limitadas a en y ko segun los metadatos.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede gestionar dialogos multi-turno en un portatil o estacion de trabajo con una sola GPU de 24 GB, usando Q6_K (4,4 GB) y contexto de hasta 128K tokens.
- Despliegue en dispositivo movil o tableta: con Q4_K_M (3,1 GB) se ha medido 40,59 tok/s de generacion en un iPad Air 13" con chip M4 y 12 GB de RAM via PocketPal, lo que permite asistentes offline sin conexion.
- Prototipado rapido de aplicaciones de chat: al ser un GGUF de ~3 GB, se puede cargar en llama.cpp u Ollama en minutos y validar flujos conversacionales antes de escalar a un modelo mayor.
- Generacion de texto en pipelines por lotes con requisitos de memoria bajos: la cuantizacion Q4_K_M mantiene un 96,2% de acuerdo top-1 con BF16 en conversaciones retenidas, suficiente para tareas de resumen o clasificacion donde no se requiera maxima fidelidad.
- Servicio de inferencia en CPU o GPU modestas: Q2_K (2,33 GB) permite ejecutar el modelo en equipos sin GPU dedicada, aceptando una perdida de calidad mayor (87,9% de acuerdo top-1 en WikiText-2).
- Evaluacion comparativa de cuantizaciones: la publicacion incluye tabla de KL y top-1 por fichero, util para decidir el punto de equilibrio entre tamano y calidad en un despliegue concreto.
- Base para ajuste fino o experimentacion: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para pruebas de prompting y evaluacion de la variante E2B de Gemma 4 sin necesidad de descargar los pesos completos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es una tabla de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL (retenido) | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 2,325 GB | 0,110754 | 87,946% | 0,086295 | 91,814% | 0,112531 | 89,471% |
| IQ3_M | 2,373 GB | 0,099355 | 88,196% | 0,076995 | 92,255% | 0,099136 | 90,275% |
| IQ4_XS | 2,983 GB | 0,033687 | 93,103% | 0,024051 | 95,608% | 0,029111 | 94,657% |
| Q4_K_S | 3,044 GB | 0,029542 | 93,706% | 0,019518 | 96,284% | 0,024407 | 95,118% |
| Q4_K_M | 3,107 GB | 0,025646 | 94,147% | 0,016835 | 96,225% | 0,020722 | 95,569% |
| Q5_K_M | 3,356 GB | 0,014401 | 95,515% | 0,011227 | 97,118% | 0,013787 | 96,382% |
| Q6_K | 4,384 GB | 0,008152 | 96,76% | 0,005417 | 98,049% | 0,00721 | 97,422% |

Medicion de velocidad publicada:

| Hardware | Runtime | Fichero | Prompt processing | Generacion | Contexto |
|---|---|---|---:|---:|---:|
| iPad Air 13" M4, 12 GB | PocketPal 1.24.0 (llama.cpp b12292), Metal | Q4_K_M | 1851,90 tok/s (pp512) | 40,59 tok/s (tg128) | 0 tokens; batch 1 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 2,3 GB (Q2_K) y 4,4 GB (Q6_K) solo para los pesos; hay que anadir la memoria para el contexto KV, que crece con la ventana configurada.
- GPU recomendadas segun la model card: RTX 4090 o RTX 3090 (24 GB) con Q6_K y contexto 128K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6-8 GB de VRAM para Q6_K con contexto moderado, y en equipos con 4 GB para Q4_K_M.
- Memoria unificada: Mac Studio M5 Max y M5 Ultra, DGX Spark (128 GB unificados) segun la tabla del autor.
- Movil/tableta: medido en iPad Air 13" M4 con 12 GB usando PocketPal y Metal.
- Opciones de despliegue: llama.cpp (release b12531 o posterior, con `llama-cli` y `llama-server`), y por extension cualquier frontend compatible con GGUF (Ollama, entre otros). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 40,59 tok/s de generacion y 1851,90 tok/s de prompt processing en iPad Air M4 con Q4_K_M. No hay mediciones publicadas para GPU de escritorio en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona la existencia de "rivals" en el fichero BENCHMARKS.md, pero no se incluye su contenido ni sus nombres, por lo que no es posible construir una comparativa fiable sin inventar datos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 E2B IT GGUF (Xylolabs) | 4,65B | 128K | Apache 2.0 | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Esta distribucion omite las torres de vision y audio del modelo base: no sirve para tareas multimodales.
- Idiomas soportados limitados a ingles y coreano segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La cuantizacion introduce perdida de calidad: Q2_K baja al 87,9% de acuerdo top-1 con BF16 en WikiText-2 y Q4_K_M al 94,1%; para produccion con requisitos de fidelidad alta conviene Q6_K o el modelo original en BF16.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de ~4,6B parametros, es esperable una tasa mayor que en modelos de mayor tamano.
- Sesgos conocidos: no documentados en la model card; deben evaluarse antes de uso en produccion.
- La licencia del repositorio es Apache 2.0, pero el modelo base es de Google y puede tener condiciones adicionales de uso; conviene revisar la licencia de google/gemma-4-E2B-it antes de un despliegue comercial.
- Requiere llama.cpp b12531 o posterior; versiones anteriores pueden no cargar correctamente los ficheros.
- El contexto de 128K indicado en la tabla de hardware debe validarse en el runtime concreto, ya que el ejemplo de la model card usa `-c 8192`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (release b12531): https://github.com/ggml-org/llama.cpp/tree/b12531
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
