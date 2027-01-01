# SLM-Records/LiquidAI__LFM2.5-350M-Base

## Resumen

LFM2.5-350M-Base es el checkpoint preentrenado (sin ajuste de instrucciones) de la familia LFM2.5 de Liquid AI, disenada especificamente para despliegue en dispositivo (on-device). Es un modelo de 350 millones de parametros de arquitectura hibrida que combina bloques de convolucion LIV con doble puerta y bloques de atencion GQA, disenado para ofrecer latencia baja en CPU, GPU de consumo y Apple Silicon.

El modelo se ha preentrenado con un presupuesto de 28 billones (28T) de tokens y soporta una longitud de contexto de 32.768 tokens con un vocabulario de 65.536 tokens. Cubre nueve idiomas (ingles, arabe, chino, frances, aleman, japones, coreano, portugues y espanol) y tiene un corte de conocimiento a mediados de 2024.

Es relevante ahora porque esta version Base esta pensada explicitamente para fine-tuning intensivo: asistentes especificos de idioma o dominio, entrenamiento sobre datos propietarios o experimentacion con tecnicas novedosas de post-entrenamiento. La version instruct (LFM2.5-350M) es la recomendada para uso general directo. El modelo se publica bajo licencia LFM1.0 y esta integrado en Transformers, vLLM, llama.cpp, MLX y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 16 capas (10 bloques de convolucion LIV con doble puerta + 6 bloques de atencion GQA) |
| Parametros totales | 354.483.968 (~350M) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (compatible con llama.cpp y MLX, por lo que se infieren soportes de GGUF y cuantizacion, pero no se detallan en la model card) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano, portugues, espanol |
| Licencia | LFM1.0 (licencia "other" segun metadatos) |
| Formato de pesos | safetensors |
| Vocabulario | 65.536 tokens |
| Corte de conocimiento | Mediados de 2024 |
| Presupuesto de entrenamiento | 28T tokens |

## Arquitectura y entrenamiento

LFM2.5-350M-Base emplea una arquitectura hibrida de 16 capas en la que 10 bloques corresponden a convoluciones LIV con doble puerta y 6 bloques a atencion GQA (Grouped Query Attention). Este diseno busca reducir el coste computacional de la atencion cuadratica manteniendo calidad expresiva, algo especialmente importante en un modelo de 350M orientado a dispositivos con recursos limitados como telefonos, portatiles o sistemas embebidos.

El presupuesto de entrenamiento asciende a 28 billones de tokens, un volumen notable para un modelo de este tamano. La familia LFM2.5 amplia el preentrenamiento y anade reforzamiento (reinforcement learning) respecto a la generacion LFM2. La model card indica que esta variante Base se recomienda para tareas que exijan fine-tuning intensivo, como asistentes de idioma especifico (por ejemplo, japones) o de dominio (por ejemplo, medico), entrenamiento sobre datos propietarios o experimentacion con tecnicas de post-entrenamiento novedosas. No se detallan en la informacion disponible la composicion exacta del dataset ni si se aplico RLHF o DPO en la fase de preentrenamiento de este checkpoint Base.

## Capacidades

- Generacion de texto de proposito general en el formato de modelo causal preentrenado (no ajustado a instrucciones).
- Capacidad base para razonamiento y tareas de conocimiento mediante completado de texto tras fine-tuning.
- Soporte de nine idiomas: ingles, arabe, chino, frances, aleman, japones, coreano, portugues y espanol.
- Modelo solo texto (text-only), sin vision ni audio.
- Punto de partida para fine-tuning: continuacion de preentrenamiento (CPT) con Unsloth para completado de texto y traduccion.
- Integracion en multiples frameworks de inferencia (Transformers, vLLM, llama.cpp, MLX, LM Studio).
- Capacidades de agente y tool calling: no disponibles explicitamente en esta version Base; se asocian a la version instruct-tuned (LFM2.5-350M).
- Etiquetas think: no aplicables en esta version Base segun la informacion disponible.

## Casos de uso

- Asistentes de dominio en espanol: fine-tuning del modelo sobre datos de un sector concreto (legal, medico, soporte interno) para generar respuestas especializadas; su tamano de 350M permite ejecutarlo en servidor modesto o incluso en local tras cuantizacion.
- Traduccion automatica especializada: la card incluye notebooks de CPT con Unsloth orientados a traduccion; el modelo puede entrenarse para pares especificos como espanol-japones o arabe-ingles, aprovechando el multilingüismo base.
- Generacion de texto en lenguas menos cubiertas: al contar con arabe, coreano o japones en el vocabulario y el preentrenamiento, sirve para construir modelos locales para mercados no angloparlantes con un coste de entrenamiento bajo.
- Despliegue en dispositivos con recursos limitados: con 32.768 tokens de contexto y arquitectura hibrida, cabe en moviles, portatiles o embebidos via llama.cpp o MLX, permitiendo completado de texto offline en aplicaciones de escritorio.
- Clasificacion y etiquetado de documentos: al ser un modelo base, puede fine-tunearse con una capa de clasificacion para tareas de categorizacion de emails, tickets o documentos extensos (hasta 32K tokens de contexto).
- Experimentacion con tecnicas de post-entrenamiento: el checkpoint sirve como banco de pruebas academico para probar metodos de RL, DPO, destilacion o curriculum learning sobre un modelo pequeno y barato de entrenar.
- Autocompletado y generacion de codigo como base de fine-tuning: puede entrenarse sobre un corpus de codigo de un lenguaje concreto para construir un autocompletado especializado sin necesidad de infraestructura masiva.
- Generacion de resumenes largos en castellano: el contexto de 32K tokens permite procesar articulos, informes o actas extensas en una sola pasada tras ajuste especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,7 GB (coincide con el tamano del repositorio de 0,7 GB); en cuantizacion de 8 bits, alrededor de 0,35 GB; en 4 bits, en torno a 0,18 GB (estimaciones derivadas del numero de parametros, no publicadas por el autor).
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU de consumo moderna (RTX 3060 o superior) ejecuta el modelo cómodamente. En entornos de servidor, A100, H100 o L4 son sobredimensionadas para un modelo de 350M, salvo uso de alto throughput con vLLM.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1060, RTX 2060 o integradas modernas, dado que en BF16 ocupa menos de 1 GB.
- Opciones de despliegue: Transformers (con acceso directo a los internos), vLLM (alto throughput en GPU), llama.cpp (offloading a CPU multiplataforma), MLX (Apple Silicon), LM Studio (escritorio local).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-350M-Base | ~350M | 32.768 | 9 (incluye espanol) | LFM1.0 | Hibrido LIV + GQA, base para fine-tuning |
| LFM2.5-350M (instruct) | ~350M | 32.768 | 9 | LFM1.0 | Version ajustada a instrucciones del mismo autor |
| Qwen2.5-0.5B | ~500M | 32.768 | ~29 | Apache 2.0 | Alternativa de tamano cercano, licencia permisiva |
| SmolLM2-360M | ~360M | 8.192 | ingles principalmente | Apache 2.0 | Modelo de Hugging Face para edge, contexto menor |

Nota: la comparativa con Qwen2.5-0.5B y SmolLM2-360M es orientativa; no se dispone de datos de benchmark cruzados en la informacion proporcionada para comparar rendimiento real.

## Limitaciones y advertencias

- Es un checkpoint Base: no responde bien a instrucciones ni sigue plantillas de chat sin fine-tuning previo; para uso conversacional directo debe recurrirse a la version LFM2.5-350M instruct.
- Riesgo de alucinacion inherente a un modelo de 350M con conocimiento limitado al corte de mediados de 2024; no debe usarse para tareas factuales criticas sin verificacion externa.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; el vocabulario y los datos de preentrenamiento de 28T tokens pueden inducir sesgos culturales o idiomaticos no evaluados aqui.
- Limitaciones de contexto: pese a los 32.768 tokens disponibles, la calidad en ventanas muy largas en un modelo de 350M puede degradarse frente a modelos mayores.
- Limitaciones de idioma: aunque cubre nueve idiomas, la cobertura de calidad para cada uno no esta cuantificada en la informacion disponible; idiomas como arabe o coreano pueden tener menor calidad que ingles.
- Restricciones de licencia: la licencia es LFM1.0 (marcada como "other" en metadatos); el uso comercial puede estar sujeto a condiciones especificas que deben consultarse en el archivo LICENSE del repositorio antes de desplegar en produccion.
- Advertencia de produccion: no se han publicado benchmarks en la informacion disponible; las decisiones de despliegue deberian basarse en evaluaciones propias del caso de uso.
- Capacidades de tool calling y agentes no estan garantizadas en esta version Base.

## Enlaces

- Hugging Face (repositorio del modelo tal como se ofrece en la ficha): https://huggingface.co/SLM-Records/LiquidAI__LFM2.5-350M-Base
- Modelo oficial en Hugging Face: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Version instruct: https://huggingface.co/LiquidAI/LFM2.5-350M
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-350m-no-size-left-behind
- Documentacion de inferencia (Transformers): https://docs.liquid.ai/lfm/inference/transformers
- Documentacion de inferencia (vLLM): https://docs.liquid.ai/lfm/inference/vllm
- Documentacion de inferencia (llama.cpp): https://docs.liquid.ai/lfm/inference/llama-cpp
- Documentacion de inferencia (MLX): https://docs.liquid.ai/lfm/inference/mlx
- Documentacion de inferencia (LM Studio): https://docs.liquid.ai/lfm/inference/lm-studio
- Documentacion de fine-tuning con Unsloth: https://docs.liquid.ai/lfm/fine-tuning/unsloth
- Playground: https://playground.liquid.ai/
- Documentacion general: https://docs.liquid.ai/lfm/getting-started/welcome
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Repositorio Transformers: https://github.com/huggingface/transformers
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Referencia arXiv (2511.23404): https://arxiv.org/abs/2511.23404
