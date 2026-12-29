# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20-LoRA

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-20-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20, que a su vez deriva de Dream-v0-Instruct-7B, un modelo de difusion para generacion de texto de 7.000 millones de parametros. El adaptador se entrena de forma secuencial sobre WikiText-2, C4 y Alpaca, y sus factores LoRA se enmascaran para que las filas y columnas eliminadas durante la poda permanezcan exactamente en cero, manteniendo la coherencia con el proceso de LLM Surgeon.

El interes de esta ficha radica en que ejemplifica una linea de trabajo poco comun: aplicar poda estructurada (LLM Surgeon) y ajuste LoRA a un modelo de difusion de texto en lugar de a un transformer autorregresivo. El adaptador final se fusiona en el checkpoint podado y se distribuye con verificacion de recarga y forward pass superada, junto con manifiestos de configuracion y resultados de evaluacion en JSON.

Se trata de un artefacto de investigacion: el repo pesa 15,5 GB, acumula 156 descargas y no declara licencia, idiomas ni pipeline. La model card publica resultados de benchmarks del checkpoint podado, no del adaptador, y no incluye comparativas con modelos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de texto (familia Dream), con adaptador LoRA fusionado sobre checkpoint podado mediante LLM Surgeon |
| Parametros totales | No disponible (el identificador indica 7B, dato no verificado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la evaluacion se realizo en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors, con codigo personalizado (requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Dream, un modelo de difusion para texto que genera secuencias mediante denoising iterativo en lugar de decodificacion autorregresiva token a token. Sobre ese checkpoint se aplico una poda estructurada con LLM Surgeon, que elimina filas y columnas de las matrices de pesos, y despues se entreno un adaptador LoRA de forma secuencial sobre tres conjuntos en orden: WikiText-2, C4 y Alpaca. Los factores LoRA se enmascaran para que las posiciones podadas queden exactamente a cero, de modo que el adaptador no reintroduce capacidad en las filas y columnas eliminadas.

El adaptador final se fusiona en el checkpoint de LLM Surgeon; los adaptadores intermedios y finales se conservan en el directorio `adapters/`, y los ajustes y revisiones de origen se registran en `finetune_manifest.json`. La model card indica que la verificacion de recarga y de forward pass se supero. La evaluacion publicada se ejecuto en BF16, semilla 42, MC=128 y tamano de lote 32, en modo zero-shot salvo GSM8K/tinyGSM8k (5-shot integrado). HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising.

## Capacidades

- Generacion de texto mediante difusion iterativa (denoising), no autorregresiva.
- Evaluacion en tareas de comprension y sentido comun: ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA y Winogrande.
- Razonamiento aritmetico basico en tinyGSM8k (5-shot integrado).
- Ajuste de instrucciones mediante LoRA sobre Alpaca, como parte del entrenamiento secuencial.
- Codigo personalizado en transformers: carga mediante `AutoModel.from_pretrained` con `trust_remote_code=True`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre poda y adaptacion de modelos de difusion de texto: el repositorio permite reproducir el flujo LLM Surgeon + LoRA secuencial sobre Dream-v0-Instruct-7B y comparar el efecto de la poda con el checkpoint original.
- Estudio de enmascarado de LoRA en modelos podados: los factores se enmascaran para mantener ceros en filas y columnas eliminadas, lo que sirve como referencia para disenar adaptadores compatibles con poda estructurada.
- Evaluacion de modelos de difusion en tareas de sentido comun: los JSON publicados (ARC, BoolQ, PIQA, OpenBookQA, Winogrande) permiten analizar el rendimiento de un modelo de difusion podado en estos benchmarks.
- Experimentos de generacion con denoising controlado: la configuracion de 512 pasos de denoising para 512 tokens permite estudiar el compromiso entre calidad y coste computacional.
- Punto de partida para fine-tuning adicional: al estar el adaptador fusionado y verificada la recarga, el checkpoint puede servir como base para nuevos ajustes sobre dominios especificos.
- Analisis de perplejidad en corpus de referencia: los valores de perplejidad en C4 (24,80) y WikiText-2 (15,32) permiten cuantificar el impacto de la poda sobre la modelizacion del lenguaje.

## Benchmarks y rendimiento

Resultados publicados del checkpoint podado evaluado (revision de pesos 14538a405c9a), en BF16, semilla 42, MC=128 y lote 32:

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 24,799190 |
| ppl:wikitext2 | perplexity | 15,316249 |
| arc_challenge | acc | 0,527304 |
| arc_challenge | acc_norm | 0,562287 |
| arc_easy | acc | 0,771465 |
| arc_easy | acc_norm | 0,787458 |
| boolq | acc | 0,858716 |
| openbookqa | acc | 0,292000 |
| openbookqa | acc_norm | 0,406000 |
| piqa | acc | 0,708379 |
| piqa | acc_norm | 0,731774 |
| tinyGSM8k | exact_match (strict) | 0,253841 |
| tinyGSM8k | exact_match (flexible) | 0,253841 |
| winogrande | acc | 0,660616 |

La model card indica que los benchmarks ausentes estan pendientes, no que valgan cero, y que los JSON individuales registran la configuracion completa de evaluacion y la procedencia del checkpoint. No se publican resultados de HumanEval en esta ficha, pese a aparecer citado en la configuracion de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo ocupa 15,5 GB y la evaluacion se hizo en BF16; el identificador sugiere 7B, pero el tamano de pesos no esta verificado.
- GPU recomendadas: no disponible. La evaluacion se ejecuto con lote 32 en BF16; no se especifica la GPU usada.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: carga mediante transformers con `trust_remote_code=True` y `AutoModel.from_pretrained`; el modelo usa codigo personalizado. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La generacion en benchmarks usa 512 pasos de denoising para 512 tokens, lo que implica un coste alto por token frente a decodificacion autorregresiva.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la informacion disponible. El checkpoint podado y el adaptador pertenecen a la familia Dream; no hay datos de versiones sin podar ni de otros modelos de difusion de texto en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-LLMSurgeon-20-LoRA | no disponible | no disponible | ver tabla de benchmarks | no disponible | Hugging Face (156 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y a la licencia del modelo base Dream-v0-Instruct-7B.
- Artefacto de investigacion con 0 likes y 156 descargas; no hay evidencia de uso en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- Los benchmarks publicados corresponden al checkpoint podado, no al adaptador LoRA final; conviene verificar que las cifras se aplican al modelo que se va a desplegar.
- Los resultados de tinyGSM8k (0,253841) y OpenBookQA (0,292 acc) son bajos en terminos absolutos.
- La generacion por difusion con 512 pasos de denoising es costosa en latencia frente a modelos autorregresivos.
- Idiomas y sesgos no documentados; la evaluacion se limita a benchmarks en ingles.
- El recuento de parametros del identificador (7B) no esta verificado y no debe usarse para inferir VRAM.
- La poda estructurada puede degradar capacidades que no se reflejan en los benchmarks publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20-LoRA
- Modelo base (checkpoint podado): https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-20
- Resultados de evaluacion (JSON en el repo): directorio `eval/` del repositorio
- Manifiesto de ajuste: `finetune_manifest.json` en el repositorio
- Adaptadores intermedios y finales: directorio `adapters/` del repositorio
