# Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit

## Resumen

Ornith-1.5-35B-A3B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs. El modelo base es un transformer de tipo Mixture-of-Experts (arquitectura qwen3_5_moe segun los tags) con 34.660.608.768 parametros totales y una designacion A3B que sugiere aproximadamente 3.000 millones de parametros activos por token, aunque el dato exacto de parametros activos no se detalla en la informacion disponible. Esta version cuantizada ocupa 21,39 GB en disco, frente a los 36,83 GB de la variante de 8 bits del mismo autor.

La relevancia de esta ficha reside en que permite ejecutar un modelo de ~35B parametros totales en equipos Mac con memoria unificada desde 36 GB, algo inviable en precision BF16. La cuantizacion emplea calibracion Hessian OBS con precision mixta (4 bits, 6 bits y 8 bits en capas seleccionadas, affine con grupo de 64, y normas, escalas y sesgos en BF16), lo que segun el autor mantiene una divergencia KL media de 0,045 frente a la referencia BF16 y una coincidencia top-1 del 91,28% en WikiText-2.

El modelo esta liberado bajo licencia MIT y se distribuye en safetensors con la libreria mlx. Es una opcion orientada a desarrolladores que trabajan en macOS y necesitan inferencia local de un modelo conversacional de gran tamano sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tag qwen3_5_moe) |
| Parametros totales | 34.660.608.768 |
| Parametros activos | no disponible (la designacion A3B sugiere ~3B, sin confirmacion oficial) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con precision mixta (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16); existe variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 21,39 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como qwen3_5_moe, con 34.660 millones de parametros totales y activacion dispersa por token. La informacion disponible no detalla el numero exacto de expertos, la dimension oculta, el numero de capas ni la composicion del dataset de entrenamiento (tokens, mezcla de idiomas, fases de RLHF o DPO). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

La aportacion tecnica de esta publicacion es la cuantizacion: Xylolabs aplica calibracion Hessian OBS (Optimal Brain Surgeon) con asignacion de precision mixta por capa, manteniendo normas, escalas y sesgos en BF16. El autor reporta la evaluacion de divergencia KL y coincidencia top-1 contra la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite estimar la degradacion introducida por la cuantizacion de forma cuantitativa.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas aparece vacio en los metadatos).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en un MacBook Pro de 36 GB de memoria unificada, sin conexion a servicios externos.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que necesitan validar prompts y flujos conversacionales con un modelo de ~35B parametros antes de desplegar en infraestructura GPU, usando mlx_lm.generate como punto de entrada.
- Generacion de texto y redaccion asistida en local: util para equipos que manejan contenido sensible y no pueden enviar datos a APIs externas, gracias a la ejecucion completamente local.
- Investigacion sobre cuantizacion: la publicacion incluye metricas de divergencia KL y coincidencia top-1 frente a BF16, lo que la convierte en referencia para estudiar el impacto de la cuantizacion 4 bits con calibracion OBS en modelos MoE.
- Despliegue en Mac Studio para cargas por lotes: con 128 GB o 256 GB de memoria unificada se puede servir el modelo con contexto completo de 32K para tareas de procesamiento de documentos largos.
- Evaluacion comparativa de precision: el par 4 bits / 8 bits del mismo autor permite medir el compromiso entre tamano (21,39 GB frente a 36,83 GB) y fidelidad (KL 0,045 frente a 0,022 en WikiText-2) en un mismo hardware.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---|---|
| Tamano | 21,39 GB | 36,83 GB |
| WikiText-2 KL | 0,045142 | 0,021960 |
| WikiText-2 top-1 | 91,28% | 93,79% |
| Held-out KL | 0,046868 | 0,015390 |
| Held-out top-1 | 91,98% | 95,05% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,39 GB de pesos; el autor indica encaje con 32K de contexto desde 36 GB de memoria unificada.
- Equipos recomendados por el autor: MacBook Pro de 36 GB (32K contexto), MacBook Pro / Mac mini de 48 GB, MacBook Pro / Mac Studio de 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato MLX esta pensado para Apple Silicon; no se documenta soporte en CUDA.
- Cabe en hardware de consumo Apple: si, desde un MacBook Pro de 36 GB de memoria unificada.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate --model Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit --prompt "Hello"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-4bit (esta ficha) | 34,66B totales, MoE | 32K | MLX safetensors 4 bits | MIT | Hugging Face, 66 descargas |
| Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit | 34,66B totales, MoE | 32K | MLX safetensors 8 bits | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 34,66B totales, MoE | no disponible | safetensors (BF16) | MIT | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce degradacion medible: divergencia KL de 0,045 y coincidencia top-1 del 91,28% frente a BF16 en WikiText-2, lo que implica que aproximadamente 1 de cada 11 tokens predichos difiere de la referencia.
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en GPUs NVIDIA ni en entornos CUDA estandar sin conversion adicional.
- El contexto maximo documentado es de 32K tokens, inferior al que podria soportar el modelo base en BF16.
- No se documentan los idiomas soportados; el campo de idiomas esta vacio en los metadatos, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad ni de sesgos.
- La licencia MIT permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo en produccion.
- El modelo base y esta cuantizacion tienen pocas descargas (66) y ningun like, lo que indica escasa validacion por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse en produccion sin verificacion previa.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
