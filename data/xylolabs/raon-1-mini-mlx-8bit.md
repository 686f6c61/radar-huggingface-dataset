# Xylolabs/Raon-1-mini-MLX-8bit

## Resumen

Raon-1-mini MLX 8-bit es una cuantizacion en 8 bits para el framework MLX del modelo Raon-1-mini, desarrollado originalmente por KRAFTON y convertido por Xylolabs. Se trata de un modelo de generacion de texto con arquitectura Mixture of Experts (MoE) de 28.779 millones de parametros totales, disenado para ejecutarse de forma nativa en hardware Apple Silicon a traves de la libreria MLX.

El modelo base Raon-1-mini esta orientado a generacion de texto conversacional y razonamiento, con soporte para coreano e ingles, y una ventana de contexto de 256K tokens segun las tablas de requisitos de hardware de la model card. La version MLX 8-bit preserva la precision del modelo original con una divergencia KL muy baja (0.009532 en WikiText-2) respecto a los pesos MXFP8 de referencia deconvertidos a BF16, lo que la hace adecuada para entornos de produccion en Mac.

Su relevancia actual radica en que permite ejecutar un modelo MoE de casi 29.000 millones de parametros en estaciones de trabajo Apple con memoria unificada de 48 GB o superior, manteniendo un 95-96% de acuerdo top-1 con los pesos originales. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 28.779.029.222 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 8-bit (esta version); MLX 4-bit disponible como variante separada |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx 0.32.4 / mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts, segun la etiqueta `moe` de la model card. La model card de esta cuantizacion no detalla el numero de expertos, los parametros activos por token, el volumen de tokens de entrenamiento ni la composicion del dataset. Tampoco se documenta si hubo fases de RLHF o DPO.

La contribucion tecnica de esta publicacion es la conversion de los pesos MXFP8 de KRAFTON a MLX 8-bit, con una evaluacion de fidelidad frente a los pesos originales deconvertidos a BF16. Se reporta una divergencia KL de 0.009532 en WikiText-2, 0.004958 en el conjunto de chat y 0.003637 en un conjunto held-out, con acuerdos top-1 del 95,42%, 96,55% y 96,47% respectivamente. La model card menciona un drafter DFlash2 para decodificacion especulativa, que no se incluye en este repositorio; el runner MLX de KRAFTON lo soporta pero no se ha probado con estas cuantizaciones. El modelo "piensa por defecto" (modo thinking) y permite desactivarlo mediante configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `enable_thinking: false` en la configuracion de la plantilla de chat.
- Razonamiento de multiples pasos gracias al modo thinking.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Contexto largo de hasta 256K tokens segun la tabla de hardware de la model card.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en coreano e ingles ejecutandose integramente en un Mac Studio con 48 GB de memoria unificada, sin dependencia de la nube.
- Procesamiento de documentos largos: con una ventana de 256K tokens, es adecuado para resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Razonamiento asistido en estaciones de trabajo Apple: el modo thinking por defecto permite tareas de analisis y deduccion paso a paso en entornos donde no se permite enviar datos a APIs externas.
- Desarrollo de prototipos en MLX: sirve como base para experimentar con tecnicas de cuantizacion y decodificacion especulativa (drafter DFlash2) en el ecosistema MLX.
- Traduccion y generacion bilingue coreano-ingles: util para equipos que trabajan con contenido en ambos idiomas y necesitan un modelo que opere offline.
- Evaluacion de fidelidad de cuantizaciones: los datos de divergencia KL publicados permiten usar este modelo como referencia para comparar otras conversiones a 8 bits en MLX.
- Inferencia privada en produccion: al ejecutarse localmente con licencia Apache 2.0, encaja en flujos donde los datos no pueden salir de la maquina.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a los pesos MXFP8 de referencia deconvertidos a BF16, no benchmarks de tareas estandar.

| Metrica | MLX 8-bit (30,60 GB) | MLX 4-bit (19,90 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,009532 | 0,044341 |
| WikiText-2 top-1 | 95,42% | 91,510% |
| Chat KL | 0,004958 | 0,014744 |
| Chat top-1 | 96,55% | 94,235% |
| Held-out KL | 0,003637 | 0,013776 |
| Held-out top-1 | 96,47% | 93,902% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 30,6 GB para los pesos en 8 bits; se recomienda memoria unificada de 48 GB o superior para dejar margen al contexto y al runtime.
- Hardware recomendado segun la model card: Mac Studio M5 Max (40 nucleos GPU) con 48, 64 o 128 GB; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- Alternativa de menor huella: la variante MLX 4-bit (19,9 GB) cabe en Mac Studio M5 Max de 32 nucleos GPU con 36 GB de memoria unificada.
- No esta pensado para GPU NVIDIA ni CUDA; el formato es exclusivo de MLX.
- Despliegue: `mlx-lm` 0.32.2 sobre `mlx` 0.32.4 y `transformers` 5.20.1, con `--trust-remote-code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El drafter DFlash2 para decodificacion especulativa no esta incluido y no se ha probado con estas cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-8bit | 28,78B (MoE) | 256K | MLX 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Raon-1-mini-MLX-4bit | 28,78B (MoE) | 256K | MLX 4-bit | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini | 28,78B (MoE) | no disponible | MXFP8 | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini-mlx | 28,78B (MoE) | no disponible | MLX (runner propio) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye modelos alternativos de otros autores.

## Limitaciones y advertencias

- Solo soporta coreano e ingles de forma declarada; el rendimiento en castellano no esta documentado.
- Exclusivo para MLX y Apple Silicon; no es utilizable en CUDA, ROCm ni CPU convencional sin conversion adicional.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; conviene auditar `raon_mlx_model.py` antes de usarlo en produccion.
- El modo thinking esta activado por defecto y aumenta la latencia y el consumo de tokens si no se desactiva explicitamente.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones especificas de factibilidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo de KRAFTON incluyen avisos en `NOTICE` que deben conservarse.
- No se han publicado benchmarks de tareas estandar, por lo que la calidad en razonamiento, codigo o matematicas no puede verificarse con los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Runner MLX de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-mini-mlx
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Repositorio de codigo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit/blob/main/LICENSE
