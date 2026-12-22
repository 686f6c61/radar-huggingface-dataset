# Xylolabs/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini-Uncensored-MLX-8bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo KRAFTON/Raon-1-mini, una arquitectura MoE (mixture of experts) afinada para eliminar los mecanismos de rechazo del modelo original (tecnica conocida como abliteration). El modelo lo publica el usuario Xylolabs en Hugging Face, aunque la model card referencia enlaces del usuario `hletrd`, lo que sugiere una republicacion o fork de un trabajo previo. La ficha cubre exclusivamente la version MLX 8-bit, orientada a inferencia en hardware Apple Silicon mediante `mlx-lm`.

El modelo resuelve un caso de uso muy concreto: disponer de una version sin filtros de seguridad del modelo base, cuantizada a 8 bits y optimizada para Macs con chip M-series. Su relevancia radica en que mantiene casi intactas las capacidades del original (las evaluaciones reportadas muestran diferencias inferiores a 2 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval) mientras reduce el espacio en disco a 30,6 GB y elimina por completo los rechazos en HarmBench-200 y Alpaca-100. Los idiomas soportados son coreano e ingles, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer, cuantizada en 8 bits para MLX |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones del autor usan max length 8.192) |
| Tipos de cuantizacion | 8-bit MLX (pesos cuantizados para `mlx-lm`) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON/Raon-1-mini, un modelo de lenguaje con arquitectura MoE segun las etiquetas de la model card. Sobre esa base se aplica un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y posteriormente una cuantizacion a 8 bits en formato MLX. La model card indica que la cuantizacion se evalua contra el modelo BF16 de referencia (dequantizado desde MXFP8), reportando una divergencia KL media de 0,015375 en Wiki, 0,011652 en Chat y 0,007405 en Held, con una tasa de coincidencia top-1 del 94,23 %, 94,53 % y 95,73 % respectivamente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La unica innovacion tecnica documentada es el propio proceso de abliteration combinado con la cuantizacion MLX 8-bit, que segun el autor conserva 32 de 33 respuestas correctas en la evaluacion de "Answers" respecto al BF16. El modelo soporta un modo de razonamiento (thinking) que puede desactivarse mediante el parametro `enable_thinking: false` en la configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y resolucion de problemas matematicos (GSM8K 90,90 % en modo estricto).
- Conocimiento general y respuesta a preguntas (MMLU 78,79 %).
- Seguimiento de instrucciones (IFEval 83,18 % prompt strict / 88,25 % inst strict).
- Razonamiento de sentido comun (HellaSwag 82,73 %).
- Modo de razonamiento interno (thinking) activable o desactivable por configuracion.
- Modelo "uncensored": elimina los rechazos ante peticiones sensibles (0,0 % de rechazo en HarmBench-200 y Alpaca-100).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- **Investigacion sobre seguridad y alineamiento**: el modelo permite estudiar el comportamiento de un sistema sin mecanismos de rechazo, comparando directamente contra el modelo base KRAFTON/Raon-1-mini para analizar el efecto de la abliteration sobre las capacidades.
- **Generacion de texto en local en macOS**: al estar cuantizado para MLX, puede ejecutarse en Apple Silicon mediante `mlx-lm` sin depender de servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- **Evaluacion de cuantizacion**: el modelo incluye metricas detalladas de KL y top-1 frente al BF16, por lo que sirve como referencia para validar pipelines de cuantizacion 8-bit en MLX.
- **Aplicaciones conversacionales en coreano**: el soporte nativo de coreano e ingles lo hace util para asistentes o chatbots orientados al mercado coreano.
- **Generacion de contenido sin restricciones creativas**: para tareas de escritura o generacion de escenarios donde los filtros de seguridad del modelo base resultan demasiado restrictivos.
- **Prototipado rapido en entornos de desarrollo Apple**: la integracion con `mlx-lm` permite lanzar inferencias con un solo comando (`mlx_lm.generate`) para pruebas de concepto.
- **Benchmarking de modelos abliterated**: sirve como punto de comparacion para medir la degradacion de capacidades tras el proceso de abliteration y cuantizacion.

## Benchmarks y rendimiento

Comparativa de capacidades frente al modelo base KRAFTON/Raon-1-mini (evaluacion emparejada en BF16, thinking desactivado, lm-eval, decodificacion greedy, longitud maxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

Metricas de fidelidad de la cuantizacion MLX 8-bit frente al BF16:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 8-bit | 30,60 GB | 0,015375 / 94,23 % | 0,011652 / 94,53 % | 0,007405 / 95,73 % | 32/33 (BF16: 32/33) | 0,0 % / 0,0 % |

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: el repositorio ocupa 30,6 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible para cargar los pesos en 8 bits.
- **GPU recomendadas**: hardware Apple Silicon con memoria unificada suficiente (Mac Studio o MacBook Pro con 32 GB o mas); no es compatible con GPUs NVIDIA/AMD al estar en formato MLX.
- **Cabe en consumer GPU**: si, en Apple Silicon de gama alta con 32 GB o mas de memoria unificada; no en GPUs consumer NVIDIA por incompatibilidad de formato.
- **Opciones de despliegue**: `mlx-lm` (libreria oficial de MLX). Requiere `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1` segun la model card.
- **Latencia y throughput**: no disponible en la informacion proporcionada.
- **Comando de ejecucion**: `mlx_lm.generate --model hletrd/Raon-1-mini-Uncensored-MLX-8bit --trust-remote-code --prompt '...'`, con la opcion `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-8bit | no disponible | no disponible | Apache 2.0 | Hugging Face (MLX) | Version abliterated y cuantizada 8-bit |
| KRAFTON/Raon-1-mini | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin abliteration, en BF16/MXFP8 |

No se dispone de datos sobre otros modelos comparables de la misma categoria (MoE abliterated en coreano/ingles) en la informacion proporcionada.

## Limitaciones y advertencias

- **Contenido sin filtros**: al ser un modelo abliterated, no aplica mecanismos de rechazo ante peticiones sensibles (0,0 % en HarmBench-200 y Alpaca-100), lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico sin advertencia.
- **Sesgos conocidos**: no disponible en la informacion proporcionada; al derivar de un modelo base coreano/ingles, es previsible que herede sesgos de sus datos de entrenamiento.
- **Riesgo de alucinacion**: no se han publicado metricas especificas de alucinacion; como cualquier modelo de lenguaje, puede generar informacion falsa con apariencia plausible.
- **Limitaciones de idioma**: solo soporta coreano e ingles; el rendimiento en castellano no esta documentado.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base KRAFTON/Raon-1-mini tiene una licencia no especificada en esta informacion, por lo que conviene verificar los terminos del modelo original antes de uso comercial.
- **Compatibilidad de hardware**: exclusivo para MLX (Apple Silicon); no puede ejecutarse en GPUs NVIDIA/AMD sin reconversion.
- **Degradacion por abliteration y cuantizacion**: se observan perdidas de hasta 2,03 pp en IFEval y 1,44 pp en GSM8K respecto al base.
- **Recuento de parametros no verificado**: la model card advierte que el recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- **Repositorio duplicado**: la model card enlaza recursos del usuario `hletrd` mientras el repositorio pertenece a `Xylolabs`, lo que puede indicar una republicacion no oficial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio referenciado en la model card: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica de KL media: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
