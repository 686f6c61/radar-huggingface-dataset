# Xylolabs/Hy4-flash-MLX-4bit

## Resumen
Hy4-flash-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Hy4-flash de Tencent, preparada por Xylolabs para ejecucion en hardware Apple Silicon. El modelo base emplea una arquitectura MoE (mixture of experts) con capacidades de razonamiento, vision y procesamiento de texto e imagen, y esta licenciado bajo Tencent Hy License 1.0. La version cuantizada ocupa 160,18 GB para texto y Engram (163,55 GB incluyendo drafter y vision), un tamano que restringe su despliegue a estaciones de trabajo de alta capacidad con memoria unificada amplia.

La propuesta de Xylolabs es ofrecer una alternativa cuantizada que mantiene un 86,9% de coincidencia en la eleccion del siguiente token respecto a la referencia BF16 en texto retenido, con una divergencia KL de 0,1848. Esto resulta relevante para desarrolladores que necesitan ejecutar un modelo MoE multimodal grande en entornos locales Apple sin depender de infraestructura GPU en la nube. El repo incluye un drafter DFly2 (para decodificacion especulativa) y componentes de vision.

La relevancia actual radica en la combinacion de cuantizacion 4-bit, soporte multimodal, modo de razonamiento configurable (no_think, high, max) y una integracion directa con mlx-lm, lo que facilita la experimentacion local en macOS.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto e imagen), con componente Engram y drafter DFly2 para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero la cifra no se detalla en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento
Hy4-flash-MLX-4bit es una cuantizacion a 4 bits del modelo base tencent/Hy4-flash, un transformer con mezcla de expertos (MoE) de caracter multimodal que procesa texto e imagen (pipeline image-text-to-text). Segun la model card, la cuantizacion mantiene un 86,9% de coincidencia top-1 en la eleccion de token sobre texto retenido respecto a la referencia BF16 con Engram en E4M3, con una divergencia KL de 0,1848. Incluye un drafter DFly2 para decodificacion especulativa, cuyos componentes derivan de codigo bajo Apache License 2.0.

El modelo expone un parametro de esfuerzo de razonamiento con tres modos: no_think, high y max. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto multimodal: procesamiento conjunto de texto e imagen (pipeline image-text-to-text).
- Razonamiento configurable mediante esfuerzo variable (no_think, high, max).
- Conversacion multi-turno (tag conversational).
- Decodificacion especulativa via drafter DFly2 incluido para acelerar la inferencia.
- Soporte multilingue limitado a ingles y chino.
- Inferencia local en Apple Silicon mediante la libreria MLX y mlx-lm.
- Componente Engram integrado en los pesos de texto.
- No se menciona soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso
- Asistente conversacional local en macOS: gracias a la integracion con mlx-lm y al modo interactivo (python -m hy4_mlx.chat), se puede desplegar un asistente de chat en una estacion de trabajo Apple con memoria unificada amplia, sin conexion a la nube.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite extraer descripciones, responder preguntas sobre imagenes o resumir contenido visual en flujos de trabajo locales.
- Razonamiento por niveles de esfuerzo: los modos no_think, high y max permiten ajustar el coste computacional segun la tarea, usando no_think para respuestas rapidas y max para problemas complejos de razonamiento.
- Aceleracion mediante decodificacion especulativa: el drafter DFly2 incluido en el repo acelera la generacion de tokens, util en aplicaciones interactivas donde la latencia percibida es critica.
- Prototipado de investigacion en modelos MoE multimodales: investigadores pueden comparar el comportamiento cuantizado frente a BF16 usando las metricas de KL y top-1 publicadas en la model card, con el metodo documentado en BENCHMARKS.md.
- Aplicaciones bilingues ingles-chino: el soporte de ambos idiomas permite tareas de traduccion o generacion en contextos que requieran alternancia entre ingles y chino.
- Integracion en agentes de codigo: la model card proporciona un prompt para que agentes de programacion ejecuten el modelo en MLX siguiendo la guia "Slowstart for humans", util para automatizar la puesta en marcha.

## Benchmarks y rendimiento
La model card reporta metricas de fidelidad de la cuantizacion frente a BF16 con E4M3 Engram (menor KL es mejor; Top-1 es la proporcion de coincidencia en la eleccion del siguiente token):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 160,18 | 0,2564 | 83,6% | 0,3972 | 83,8% | 0,1848 | 86,9% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos anteriores miden fidelidad de cuantizacion, no capacidad del modelo base.

## Requisitos de hardware
- VRAM / memoria unificada estimada: el repo ocupa 163,5 GB (160,18 GB para texto y Engram; 163,55 GB incluyendo drafter y vision), por lo que se requiere memoria unificada o VRAM en ese orden de magnitud.
- GPU recomendadas: hardware Apple Silicon con memoria unificada muy amplia (la model card recomienda mantener la carpeta del modelo en un SSD local). No se especifican modelos concretos de GPU en la informacion disponible.
- No cabe en GPU de consumo tipicas con 8-24 GB de VRAM; el tamano de pesos lo impide.
- Opciones de despliegue: MLX con mlx-lm==0.32.2 (comando python -m hy4_mlx.chat); descarga con hf download. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-MLX-4bit | no disponible (cuantizado 4 bits, 160,18 GB) | no disponible | 86,9% top-1 vs BF16 en texto retenido | Tencent Hy License 1.0 | Hugging Face (Xylolabs) |
| tencent/Hy4-flash (base) | no disponible | no disponible | referencia BF16 | Tencent Hy License 1.0 | Hugging Face (Tencent) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria o tamano en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 4 bits introduce divergencia respecto a BF16: KL de 0,2564 en WikiText-2 y 0,3972 en chat, con top-1 de 83,6% y 83,8% respectivamente, lo que implica degradacion en la calidad de generacion.
- El tamano (mas de 160 GB) exige hardware con memoria unificada muy amplia y almacenamiento en SSD local; no es viable en equipos de consumo convencionales.
- Soporte de idiomas limitado a ingles y chino; no se garantiza rendimiento en castellano.
- La licencia Tencent Hy License 1.0 es "other" y puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de cualquier despliegue en produccion.
- El componente drafter DFly2 deriva de codigo Apache 2.0, con obligaciones de atribucion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- No se especifica la longitud de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy4-flash-mlx-4bit/
- Repositorio de assets y codigo relacionado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
