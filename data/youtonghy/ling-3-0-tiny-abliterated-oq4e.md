# youtonghy/Ling-3.0-tiny-abliterated-oQ4e

## Resumen

Ling-3.0-tiny-abliterated-oQ4e es una cuantizacion MLX de 4 bits en precision mixta del modelo Ling-3.0-tiny-abliterated, una variante "abliterated" (con las direcciones de rechazo suprimidas mediante refusal-direction ablation) del modelo Ling-3.0-tiny de inclusionAI. Lo publica el usuario youtonghy en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante MLX u oMLX, no en GPUs NVIDIA ni en stacks habituales de CUDA.

El problema que resuelve es el despliegue local de un modelo MoE hibrido de tipo bailing_hybrid en equipos con memoria unificada limitada: el repositorio ocupa 4,7 GB, con un unico shard safetensors de aproximadamente 4,42 GB cuantizado a 4 bits con group_size 64. La cuantizacion se ha generado con oMLX 0.8.9 aplicando una calibracion especifica sobre codigo y contenido multilingue (128 muestras de 512 tokens) que, segun la model card, cubre el 100 % de los expertos MoE activos (8928 de 8928).

Su relevancia es acotada pero concreta: permite probar un modelo MoE hibrido con la censura parcialmente eliminada en un Mac, sin necesidad de infraestructura de servidor. No obstante, al ser una cuantizacion derivada de una variante abliterated, el rendimiento puede degradarse respecto al modelo original y la licencia del modelo base no esta declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida, tag bailing_hybrid, con codigo personalizado (custom_code) |
| Parametros totales | no disponible (el recuento no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine de precision mixta, group_size=64, bits=4 (formato oQ4e) |
| Idiomas soportados | no disponibles (la calibracion uso un conjunto multilingue, pero no se listan idiomas soportados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), un unico shard de ~4,42 GB; tamano total del repo 4,7 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Ling-3.0-tiny de inclusionAI, etiquetada como bailing_hybrid y MoE (mezcla de expertos). Los tags indican que se trata de una arquitectura hibrida, pero no se detalla en la informacion disponible la combinacion concreta de mecanismos (atencion lineal, SSM u otros) ni el numero de capas, cabezas o expertos. El uso de custom_code implica que la carga requiere codigo de modelado personalizado y no solo la implementacion estandar de transformers.

Sobre el entrenamiento no hay datos: no se indica numero de tokens, composicion del dataset, ni si se aplico RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion posterior: generado con oMLX 0.8.9 (oQ4e en modo streaming y refinamiento oQe), calibrado con el dataset oqe_code_multilingual de 128 muestras por 512 tokens, con cobertura completa de los 8928 expertos (0 expertos con recuento cero) y refinamiento de 321 tensores en las 24 capas, lo que segun el autor reduce el error de Hessian un 8,92 %. Antes de esta cuantizacion, el modelo paso por un proceso de abliteration que elimina total o parcialmente las direcciones de activacion asociadas al rechazo.

## Capacidades

- Generacion de texto autoregresiva en el ecosistema MLX (oMLX, mlx-lm, LM Studio).
- Razonamiento y generacion de codigo, inferidos del dataset de calibracion orientado a codigo y multilingue; no hay evaluacion publicada que lo cuantifique.
- Capacidad multilingue probable por la naturaleza del dataset de calibracion, sin lista de idiomas confirmada.
- Enrutamiento MoE con 8928 expertos verificados como activos durante la calibracion.
- Respuestas con menor tasa de rechazo gracias a la variante abliterated del modelo base.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Prototipado local en Mac: el modelo se sirve con `omlx serve` o `mlx_lm.chat` sobre Apple Silicon, ocupando 4,42 GB de memoria unificada, lo que permite iterar sobre prompts y completados sin servidor externo.
- Asistencia de codigo offline: el repositorio esta calibrado principalmente con datos de codigo multilingue, por lo que es adecuado para autocompletado y generacion de funciones en un editor integrado con LM Studio, sin enviar codigo a servicios externos.
- Evaluacion de modelos abliterated: sirve como muestra practica para medir cuanto cambia la utilidad y la tasa de negativas frente al modelo original Ling-3.0-tiny.
- Investigacion sobre cuantizacion de MoE: el repo documenta la cobertura de expertos y la reduccion de error de Hessian, por lo que es un objeto de estudio util para comparar esquemas de cuantizacion en arquitecturas de mezcla de expertos.
- Pruebas de inferencia hibrida en memoria unificada: al ser una arquitectura bailing_hybrid, permite medir consumo de memoria y velocidad en chips Apple antes de comprometer hardware de servidor.
- Base para ajuste ligero en local: su formato MLX y un unico shard de pesos facilitan experimentos de fine-tuning con mlx-lm sobre hardware de consumo, siempre que la licencia lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan unos 4,42 GB en un unico shard safetensors; la VRAM o memoria unificada necesaria para inferencia sera algo superior por la cache KV y el estado de runtime, pero no hay cifras publicadas.
- Hardware: orientado a Apple Silicon (MLX), compatible con oMLX, mlx-lm y LM Studio; no se documenta compatibilidad con CUDA ni con GPUs NVIDIA.
- GPUs consumer: cabe previsiblemente en Mac con 8 GB o 16 GB de memoria unificada; no aplica a RTX 4090 ni similares sin portar los pesos a formato GGUF.
- Despliegue: `omlx serve youtonghy/Ling-3.0-tiny-abliterated-oQ4e --port 8000`, `mlx_lm.chat --model youtonghy/Ling-3.0-tiny-abliterated-oQ4e`, o LM Studio. No se indica soporte para vLLM, TGI ni llama.cpp (este ultimo requeriria conversor de MLX a GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.0-tiny-abliterated (youtonghy) | Modelo base no cuantizado | no disponible | no disponible | no disponible | safetensors |
| Ling-3.0-tiny (inclusionAI) | Original sin abliterated | no disponible | no disponible | no disponible | safetensors |
| Ling-3.0-tiny-abliterated-oQ4e | Este modelo | no disponible | no disponible | no disponible | safetensors MLX 4 bits |

No hay datos disponibles de rendimiento, parametros ni licencia que permitan comparar numericamente con alternativas; solo se conoce la relacion de derivacion en la cadena inclusionAI/Ling-3.0-tiny -> youtonghy/Ling-3.0-tiny-abliterated -> youtonghy/Ling-3.0-tiny-abliterated-oQ4e.

## Limitaciones y advertencias

- La cuantizacion a 4 bits en precision mixta puede degradar la calidad frente al modelo base no cuantizado, especialmente en tareas de razonamiento y matematicas.
- La variante abliterated suprime el comportamiento de rechazo, lo que aumenta el riesgo de respuestas inapropiadas y exige filtros o politicas externas en entornos expuestos.
- Riesgo de alucinacion no medido; no hay evaluaciones publicadas.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. Debe consultarse la licencia de inclusionAI/Ling-3.0-tiny y la de la variante abliterated antes de cualquier despliegue productivo.
- Al usar custom_code, la carga requiere confiar en el codigo de modelado del repositorio o del modelo base; auditar antes de ejecutar.
- Compatibilidad limitada al ecosistema MLX: no funciona directamente en movimiento con vLLM, TGI ni llama.cpp sin conversion previa.
- Sin cobertura documentada de tool calling, agentes, vision ni audio, y sin lista de idiomas verificada.
- Repo con 0 descargas y 0 likes: no ha sido validado por la comunidad y la model card no reporta pruebas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/youtonghy/Ling-3.0-tiny-abliterated-oQ4e
- Modelo base intermedio: https://huggingface.co/youtonghy/Ling-3.0-tiny-abliterated
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- oMLX (cuantizador): https://github.com/jundot/omlx
