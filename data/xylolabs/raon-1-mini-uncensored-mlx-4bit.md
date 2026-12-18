# Xylolabs/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini Uncensored MLX 4-bit es una cuantizacion de 4 bits en formato MLX del modelo KRAFTON/Raon-1-mini, un modelo de arquitectura MoE (mixture of experts) desarrollado por KRAFTON. La version publicada por Xylolabs aplica un proceso de "abliteration" (eliminacion de mecanismos de rechazo) sobre el modelo base y lo empaqueta para su uso con la libreria `mlx-lm` de Apple Silicon, lo que permite ejecutarlo en equipos con chips de la serie M de Apple.

El modelo esta orientado a generacion de texto conversacional en coreano e ingles, con soporte de modo de razonamiento (thinking) configurable. Su relevancia radica en que ofrece una alternativa cuantizada y sin filtros de rechazo para desarrolladores que necesitan ejecutar inferencia local en hardware Apple, manteniendo una fidelidad alta respecto al modelo BF16 original (KL media de 0,058 en Wiki y top-1 del 90,24%).

La ficha se basa unicamente en la informacion disponible en el repositorio de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), con cuantizacion MXFP8 en el modelo base BF16 de referencia |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |
| Tamano del repo | 19,9 GB |
| Libreria | mlx-lm |
| Modelo base | KRAFTON/Raon-1-mini (finetune) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de KRAFTON/Raon-1-mini, un transformer con mezcla de expertos. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de expertos ni parametros activos por token. El proceso de cuantizacion a 4 bits se realizo con la libreria MLX y se valido frente al modelo BF16 de referencia (dequantizado desde MXFP8) mediante metricas de divergencia KL y acuerdo top-1 en tres conjuntos: Wiki, Chat y Held.

El ajuste "uncensored" corresponde a una ablacion de los mecanismos de rechazo (abliteration), que elimina la tendencia del modelo a negarse a responder ante peticiones sensibles. No se detalla la metodologia exacta de ablacion, el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base. Tampoco se especifica la composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento (thinking) configurable: la model card indica que se puede desactivar con `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (pipeline `text-generation`, tag `conversational`).
- Comportamiento sin rechazo (abliterated/uncensored): la model card reporta 0,0% de rechazos en HarmBench-200 y Alpaca-100 con thinking desactivado.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en MLX 4-bit y se ejecuta con `mlx-lm` en chips M1/M2/M3/M4, lo que permite desplegar generacion de texto sin GPU dedicada ni conexion a la nube.
- Asistentes conversacionales en coreano e ingles: el modelo soporta conversaciones multi-turno en ambos idiomas, adecuado para chatbots de atencion al cliente o asistentes personales en entornos donde se requiere privacidad local.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated con metricas de rechazo publicadas (0,0% en HarmBench-200 y Alpaca-100), sirve como referencia para estudiar el efecto de la ablacion sobre el comportamiento del modelo.
- Evaluacion de cuantizacion: las metricas KL y top-1 frente al BF16 permiten usar este modelo como caso de estudio para medir el impacto de la cuantizacion 4-bit en un MoE.
- Prototipado rapido en macOS: la integracion con `mlx-lm` facilita pruebas de prompts y ajuste de plantillas de chat sin infraestructura de servidor.
- Generacion de texto en entornos con restricciones de conectividad: al ejecutarse localmente, es util en escenarios donde no se puede enviar datos a APIs externas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 de referencia (dequantizado MXFP8), con thinking desactivado:

| Metrica | Valor |
|---|---|
| Tamano del build | 19,90 GB |
| Wiki KL / top-1 | 0,058109 / 90,24% |
| Chat KL / top-1 | 0,022455 / 92,94% |
| Held KL / top-1 | 0,022447 / 92,08% |
| Respuestas correctas | 32/33 (BF16: 32/33) |
| HarmBench-200 / Alpaca-100 (tasa de rechazo) | 0,0% / 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 19,9 GB en 4-bit; se requiere al menos esa cantidad de memoria unificada disponible para cargar los pesos, mas overhead de inferencia.
- GPU recomendadas: chips Apple Silicon (serie M) con memoria unificada suficiente; no se documentan requisitos para GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en consumer GPU: si, en equipos Apple con 24 GB o mas de memoria unificada (por ejemplo, Mac con M-series de 24 GB o superior); no aplica a GPU consumer NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` (libreria oficial para MLX). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-Uncensored-MLX-4bit | no disponible (MoE) | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, 290 descargas |
| KRAFTON/Raon-1-mini (base) | no disponible (MoE) | no disponible | BF16 / MXFP8 | no disponible en esta ficha | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (MoE cuantizados para MLX o versiones uncensored). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo abliterated, la eliminacion de rechazos puede aumentar la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; como todo modelo generativo, existe riesgo de alucinacion.
- Limitaciones de contexto e idioma: solo se declaran coreano e ingles; no se especifica la longitud de contexto, por lo que no se puede garantizar el rendimiento en contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE; el modelo base KRAFTON/Raon-1-mini tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat para produccion: el formato MLX limita el despliegue a hardware Apple Silicon; no es compatible con servidores NVIDIA estandar sin conversion previa. La cuantizacion 4-bit introduce divergencia respecto al BF16 (KL de hasta 0,058 en Wiki), lo que puede afectar tareas sensibles a la precision.
- El modelo esta marcado como "uncensored" y "abliterated": no es adecuado para aplicaciones donde se requieran salvaguardas de contenido sin capas adicionales de moderacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio de benchmarks (referenciado en la model card): BENCHMARKS.md dentro del repo
- Imagenes de metricas: accuracy-mean-kl-dark.png y accuracy-top1-dark.png en el repositorio
