# zakriya50/qwen2.5-0.5b-urdu-english-cpt-sft

## Resumen

Qwen2.5-0.5B Urdu-English CPT+SFT es un modelo de lenguaje compacto de 494 millones de parametros derivado de Qwen/Qwen2.5-0.5B, desarrollado por Zakriya Mansoor y su equipo como proyecto de asignatura en diciembre de 2026. El modelo se ha especializado en conversacion bilingue urdu-ingles mediante un proceso en dos etapas: preentrenamiento continuado con LoRA sobre una mezcla 80/20 de urdu e ingles y ajuste supervisado con plantilla ChatML.

El problema que aborda es la escasez de modelos pequenos con buen rendimiento en urdu, un idioma con relativamente pocos recursos en comparacion con el ingles. Al partir de un modelo base ya competente en ingles y aplicar preentrenamiento continuado, busca mejorar la perplexidad en urdu sin degradar demasiado el ingles, manteniendo un tamano que cabe en GPUs de consumo.

Es relevante como ejemplo academico de adaptacion bilingue de sub-1000M de parametros y porque publica metricas honestas de evaluacion, incluyendo el hecho de que la mejora frente a un baseline de SFT directo no es estadisticamente significativa. No obstante, sus propios autores lo describen como un modelo de investigacion, no como un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 494.032.768 (aproximadamente 0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos guardados en float32) |
| Idiomas soportados | Urdu (ur), Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, aproximadamente 1.98 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen2.5-0.5B, un transformer decoder-only con unos 494 millones de parametros. El entrenamiento se realizo en dos etapas con LoRA: primero, preentrenamiento continuado con LoRA (r=16, alpha=32) sobre una mezcla 80/20 de urdu e ingles durante 500 pasos; despues, ajuste supervisado con LoRA (r=32, alpha=64) usando una plantilla ChatML y un prompt de sistema bilingue que instruye al modelo a responder en el mismo idioma que el usuario. Los adaptadores se fusionaron en los pesos base y se guardaron en float32, junto con el tokenizer, la plantilla de chat y la configuracion de generacion.

La evaluacion muestra que el preentrenamiento continuado reduce la perplexidad en urdu en el conjunto de validacion de 12.48 (modelo base) a 7.46, a costa de un aumento de la perplexidad en ingles de 14.94 a 16.56, lo que sugiere un ligero olvido de ingles. En una evaluacion con juez LLM sobre 60 prompts bilingues, la puntuacion global fue 2.31 frente a 2.27 de un baseline de SFT directo, con una diferencia pareada cuyo intervalo de confianza al 95% incluye el cero (no es claramente distinta de cero).

## Capacidades

- Generacion de texto conversacional bilingue en urdu e ingles con plantilla ChatML.
- Instrucciones mediante prompt de sistema que fija el idioma de respuesta segun el idioma del usuario.
- Ajuste supervisado sobre conversaciones multi-turno con formato de chat.
- Capacidad de razonamiento y respuesta a preguntas generales heredada del Qwen2.5-0.5B base.
- No consta soporte especifico de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think no estan documentadas en la model card).

## Casos de uso

- Chat bilingue basico de bajo coste: como punto de partida para prototipos en los que el usuario alterna entre urdu e ingles, usando la plantilla ChatML y el prompt de sistema incluidos. Adecuado por su tamano de 0.5B y soporte nativo de ChatML, aunque en fase de investigacion.
- Investigacion academica sobre adaptacion bilingue compacta: reutilizar la receta CPT+SFT con LoRA y las perplexidades publicadas como referencia para experimentos reproducibles.
- Generacion de texto en dispositivos con GPU de consumo: al ocupar unos 2 GB en float32 (menos con cuantizacion), permite experimentar en hardware limitado como RTX 3060 o superiores.
- Educacion y demostraciones en aula: caso de estudio de un pipeline completo (CPT, SFT, fusion de adaptadores y evaluacion con juez LLM) con metricas y limitaciones documentadas.
- Base para futuros ajustes especificos: partir de este checkpoint para hacer SFT adicional sobre dominios concretos (atencion al cliente, QA cerrado) donde el urdu sea relevante.
- Bateria de pruebas de fallos de parada: util para investigar el problema documentado de que todas las respuestas SFT alcanzaron el limite de 192 tokens, facilitando el estudio de control de tokens de parada.

## Benchmarks y rendimiento

| Metrica | Modelo | Base Qwen2.5-0.5B | Direct-SFT baseline |
|---|---|---|---|
| Perplexidad held-out urdu | 7.46 | 12.48 | No disponible |
| Perplexidad held-out ingles | 16.56 | 14.94 | No disponible |
| Puntuacion global juez LLM (60 prompts) | 2.31 | No disponible | 2.27 (diferencia no significativa, IC95% incluye cero) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 2 GB en float32 para los pesos; con cuantizacion a 8 bits o 4 bits el requisito baja a menos de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en float32 con batch pequeno.
- Cabe en GPU de consumo: si, incluso en GPUs modestas o en CPU mediante llama.cpp tras convertir el modelo a GGUF.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta tgi), endpoints compatible; tambien puede convertirse a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen2.5-0.5B Urdu-English CPT+SFT | 494M | No disponible | Apache 2.0 | Checkpoint de investigacion, 0 descargas |
| Qwen/Qwen2.5-0.5B | 0.5B | No disponible | Apache 2.0 | Modelo base oficial |
| Qwen2.5-1.5B | 1.5B | No disponible | Apache 2.0 | Version mayor de la misma familia |
| SmolLM2-360M | 360M | No disponible | Apache 2.0 | Alternativa compacta multilingue (ingles) |

En rendimiento bilingue urdu-ingles solo hay datos internos del propio proyecto; no existen comparative publicas directas con alternativas especializadas en urdu dentro de la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion de 0.5B: puede cometer errores factuales, repetir texto, mezclar idiomas o fallar en traducciones.
- Problema conocido de tokens de parada: todas las respuestas SFT evaluadas alcanzaron el limite de 192 tokens, lo que indica un debil control de finalizacion de respuestas.
- Olvido parcial de ingles: la perplexidad en ingles empeora respecto al modelo base (14.94 a 16.56).
- La mejora frente a SFT directo no es estadisticamente significativa segun el propio autor (IC95% incluye cero).
- No es un asistente para produccion: requiere verificacion de hechos y no se recomienda en aplicaciones criticas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de garantias y de documentacion de contexto maximo.
- Sin soporte documentado de tool calling, agentes ni contexto extendido.

## Enlaces

- Hugging Face: https://huggingface.co/zakriya50/qwen2.5-0.5b-urdu-english-cpt-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
