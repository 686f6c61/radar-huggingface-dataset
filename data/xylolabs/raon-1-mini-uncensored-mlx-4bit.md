# Xylolabs/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX de KRAFTON/Raon-1-mini, un modelo de lenguaje de arquitectura MoE (mixture of experts) publicado por KRAFTON. La version que nos ocupa la distribuye Xylolabs y aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir las negativas del modelo a responder peticiones, manteniendo el rendimiento general del modelo base. Esta pensada para ejecutarse en `mlx-lm` sobre hardware de Apple (chips de la serie M).

El modelo esta orientado a generacion de texto y conversacion, con soporte declarado para coreano e ingles. Su relevancia radica en que ofrece una version cuantizada a 4 bits (19,9 GB en disco) que permite ejecutar un MoE de gran tamano en equipos con memoria unificada de gama alta, sin necesidad de GPUs dedicadas. La model card reporta una degradacion minima frente al BF16 del modelo base en tareas estandar (MMLU, GSM8K, ARC-Challenge, HellaSwag, IFEval) y una tasa de rechazo del 0 % en HarmBench-200 y Alpaca-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun etiquetas del repo |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion del autor usa max length 8.192) |
| Tipos de cuantizacion | 4-bit MLX (MXFP8 dequantizado como referencia BF16 en la evaluacion) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base, KRAFTON/Raon-1-mini, es un transformer con arquitectura MoE segun las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card proporcionada no lo detalla.

La variante Uncensored se obtiene mediante abliteration: se identifican y eliminan las direcciones de activacion asociadas al rechazo, de modo que el modelo deja de negarse a responder peticiones que el modelo base filtraria. La cuantizacion a 4 bits se realiza con las herramientas de MLX. El autor reporta que la cuantizacion mantiene una divergencia KL baja frente al BF16 del modelo base (0,058 en Wiki, 0,022 en Chat y 0,022 en Held) y una coincidencia top-1 superior al 90 % en los tres conjuntos. Ademas, la evaluacion comparativa con el modelo base con el modo de razonamiento desactivado muestra deltas pequenos: +0,09 pp en MMLU, -1,44 pp en GSM8K (strict), -0,26 pp en ARC-Challenge, -0,08 pp en HellaSwag y -2,03 pp en IFEval (prompt strict).

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento y resolucion de problemas matematicos (GSM8K 90,90 % strict en la evaluacion del autor).
- Conocimiento general y comprension lectora (MMLU 78,79 %, HellaSwag 82,73 %).
- Seguimiento de instrucciones (IFEval 83,18 % prompt strict, 88,25 % inst strict).
- Modo de razonamiento opcional ("thinking"), que puede desactivarse mediante la configuracion de la plantilla de chat (`enable_thinking: false`).
- Comportamiento "uncensored": tasa de rechazo del 0 % en HarmBench-200 y Alpaca-100 segun el autor.
- No se declara soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de texto en local sobre Mac: el modelo esta cuantizado a 4 bits para `mlx-lm` y ocupa 19,9 GB, por lo que puede ejecutarse en equipos Apple Silicon con memoria unificada suficiente sin GPU dedicada.
- Asistente conversacional en coreano e ingles: el modelo soporta ambos idiomas y puede gestionar dialogos multi-turno con una plantilla de chat, desactivando el modo thinking para respuestas directas.
- Investigacion sobre alineacion y seguridad: la version abliterated permite estudiar el comportamiento de un modelo sin filtros de rechazo y comparar su rendimiento frente al modelo base en tareas estandar.
- Evaluacion de cuantizacion: el autor publica metricas de divergencia KL y coincidencia top-1 frente al BF16, lo que sirve como referencia para validar tecnicas de cuantizacion en arquitecturas MoE.
- Prototipado de aplicaciones de razonamiento matematico: con GSM8K en torno al 91 % strict, es adecuado para tareas de resolucion de problemas numericos en entornos de desarrollo.
- Generacion de contenido sin restricciones editoriales: para casos donde se requiere evitar negativas del modelo (por ejemplo, redaccion creativa o escenarios de simulacion), aunque con las advertencias legales y eticas correspondientes.
- Benchmarking de rendimiento en Apple Silicon: permite medir latencia y throughput de un MoE cuantizado en MLX frente a alternativas GGUF o vLLM.

## Benchmarks y rendimiento

Evaluacion comparativa con el modelo base KRAFTON/Raon-1-mini en BF16, con thinking desactivado, lm-eval, decodificacion greedy y longitud maxima de 8.192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

Metricas de fidelidad de la cuantizacion frente al BF16 del modelo base (MXFP8 dequantizado):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 4-bit | 19,90 GB | 0,058109 / 90,24 % | 0,022455 / 92,94 % | 0,022447 / 92,08 % | 32/33 (BF16: 32/33) | 0,0 % / 0,0 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 19,9 GB en disco; se necesita al menos esa cantidad de memoria unificada mas margen para el contexto y el runtime de MLX.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro con M-series Pro/Max/Ultra). No es compatible con GPUs NVIDIA o AMD, ya que usa el framework MLX.
- No cabe en GPUs de consumo x86 (RTX 4090, etc.) porque MLX solo se ejecuta en Apple Silicon.
- Despliegue: `mlx-lm` (version recomendada 0.32.2) con `mlx==0.32.4` y `transformers==5.20.1`. Comando: `mlx_lm.generate --model hletrd/Raon-1-mini-Uncensored-MLX-4bit --trust-remote-code`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-4bit | no disponible (MoE, 19,9 GB en 4-bit) | no disponible | MMLU 78,79 %, GSM8K 90,90 % strict | Apache 2.0 | Hugging Face (MLX) |
| KRAFTON/Raon-1-mini (base) | no disponible (MoE) | no disponible | MMLU 78,69 %, GSM8K 92,34 % strict | Apache 2.0 (segun el repo derivado) | Hugging Face |
| Alternativas MLX 4-bit de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos concretos de la misma categoria; la unica comparativa documentada es frente al modelo base.

## Limitaciones y advertencias

- La abliteration elimina las negativas del modelo, lo que incrementa el riesgo de generar contenido inapropiado, danino o ilegal; no debe desplegarse en produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- La cuantizacion a 4 bits introduce una divergencia pequena pero no nula frente al BF16 (KL de 0,058 en Wiki), lo que puede afectar tareas sensibles a la precision.
- El recuento de parametros del repo no esta verificado; no se debe inferir el tamano del modelo a partir de las etiquetas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad del contenido generado, especialmente dado el caracter uncensored.
- Compatibilidad restringida a MLX (Apple Silicon); no hay versiones GGUF ni para vLLM en la informacion disponible.
- El autor de la model card cita una ruta de repo distinta (`hletrd/Raon-1-mini-Uncensored-MLX-4bit`) en los comandos y las imagenes; conviene verificar la ruta correcta antes de descargar.
- El modo thinking puede degradar el rendimiento si no se configura correctamente; la evaluacion reportada se hizo con thinking desactivado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repo citado en la model card (comandos e imagenes): https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/LICENSE
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
