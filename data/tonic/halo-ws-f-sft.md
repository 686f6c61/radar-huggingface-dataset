# Tonic/halo-ws-f-sft

## Resumen

Halo-ws-f-sft (también identificado como "F v1 (weight-bit-writer)") es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Tonic para la competición White Circle Halo (track `ft-hf`). El adaptador no está pensado para generación de texto convencional, sino para una tarea muy específica: emitir bloques de carga útil de pesos cuantizados a 4 bits que, al ser reconstruidos, reproduzcan con mayor fidelidad los pesos reales del modelo Qwen3-4B.

El modelo se entrenó con Halo/TRL sobre Modal usando el conjunto de datos `Tonic/halo-ws-data-ws4` (verificado) y se distribuye como adaptador PEFT en formato safetensors, con un tamaño de repositorio de aproximadamente 0,2 GB. Su relevancia es acotada: es una pieza experimental de investigación sobre compresión y reconstrucción de pesos (weight-space), no un modelo de propósito general listo para producción.

La licencia es Apache 2.0 y el idioma declarado es inglés. Al ser un adaptador, requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador de ~0,2 GB; parámetros del modelo base Qwen3-4B no detallados en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Instruct-2507, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador opera sobre cargas útiles de pesos a 4 bits, pero no se detallan formatos de cuantización de inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de ajuste supervisado (SFT) montado sobre Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizó con Halo/TRL sobre la plataforma Modal, utilizando el dataset `Tonic/halo-ws-data-ws4` de bloques de carga útil de pesos verificados a 4 bits. La tarea de entrenamiento es la emisión de "weight-bit-writer": generar secuencias de valores que representan bloques de pesos cuantizados del modelo base.

La innovación técnica principal es el objetivo de reconstrucción de pesos en lugar de generación de lenguaje. Según los indicadores de rendimiento publicados (24 bloques muestreados de 256 valores del Qwen3-4B, cargas útiles a 4 bits), el adaptador en el checkpoint-300 reduce el error relativo corregido de 0,224 (modelo base) a 0,161, a costa de una menor tasa de coincidencia exacta de código (0,532 frente a 0,632 del base). Es decir, emite cargas útiles de menor entropía pero reconstruye los pesos reales con mayor precisión. No se detallan hiperparámetros de entrenamiento, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de bloques de carga útil de pesos cuantizados a 4 bits (tarea principal "weight-bit-writer").
- Reconstrucción de pesos con menor error relativo que el modelo base en los bloques evaluados.
- Emisión de cargas útiles de baja entropía (menor coincidencia exacta de código, mayor fidelidad de reconstrucción).
- Capacidades de generación de texto heredadas del modelo base Qwen3-4B-Instruct-2507 (no evaluadas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la metadata.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en compresión de pesos: el adaptador sirve para estudiar si un modelo pequeño puede emitir representaciones de pesos de otro modelo que, al reconstruirse, minimicen el error relativo. Es adecuado porque su métrica objetivo es precisamente el error relativo corregido.
- Reconstrucción de checkpoints cuantizados: en pipelines experimentales de weight-space, se puede usar para regenerar bloques de pesos a 4 bits a partir de representaciones compactas, evaluando la fidelidad de reconstrucción frente al checkpoint original.
- Evaluación comparativa en competiciones de weight-space: participa en la track `ft-hf` de la White Circle Halo Competition, donde se comparan adaptadores por su capacidad de reconstruir pesos; es adecuado como baseline de referencia.
- Estudio de trade-off entropía/fidelidad: permite analizar la relación entre la tasa de coincidencia exacta de código y el error relativo de reconstrucción, útil para diseñar esquemas de cuantización más eficientes.
- Generación de datos sintéticos de pesos: puede emplearse para producir bloques de carga útil de baja entropía que sirvan como datos de entrenamiento para otros adaptadores de la misma familia.
- Prototipado de técnicas de decodificación sobre pesos: al operar sobre secuencias de valores de pesos, es un banco de pruebas para técnicas de decodificación restringida o verificación de integridad de checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la model card (24 bloques muestreados de 256 valores de Qwen3-4B, cargas útiles a 4 bits):

| Brazo | Match rate | Error relativo corregido |
|---|---|---|
| Modelo base | 0,632 | 0,224 |
| Este adaptador (checkpoint-300) | 0,532 | 0,161 |

El adaptador reduce el error relativo corregido en aproximadamente un 28 % respecto al modelo base, pero también reduce la tasa de coincidencia exacta de código. No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el adaptador pesa ~0,2 GB y requiere cargar el modelo base Qwen3-4B-Instruct-2507 (tamaño de VRAM del base no detallado en la información).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base Qwen3-4B, no especificado.
- Opciones de despliegue: PEFT (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-ws-f-sft | Adaptador LoRA (~0,2 GB) sobre Qwen3-4B | No disponible | Error rel. corregido 0,161 (checkpoint-300) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | No disponible | No disponible | Error rel. corregido 0,224 | Apache 2.0 | Hugging Face |
| Otros adaptadores de la White Circle Halo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores comparables de la misma competición ni de modelos alternativos de weight-space en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: su tarea es la emisión de bloques de pesos cuantizados, no la generación de texto útil.
- La tasa de coincidencia exacta de código es inferior a la del modelo base (0,532 frente a 0,632), por lo que no es adecuado cuando se requiere coincidencia exacta.
- Los resultados se basan en una muestra pequeña (24 bloques de 256 valores); la generalización a otros bloques o modelos no está verificada.
- Idioma limitado al inglés según la metadata.
- Requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507; el adaptador por sí solo no es funcional.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede tener sus propias condiciones que deben revisarse.
- Estado experimental: la model card indica que el entrenamiento y la evaluación están en curso y los resultados se actualizan automáticamente; no hay garantía de estabilidad.
- Riesgo de alucinación en la generación de cargas útiles: el adaptador puede emitir secuencias que no correspondan a pesos reales, con el consiguiente error de reconstrucción.
- No se han publicado datos de sesgos, latencia ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-sft
- Dataset: https://huggingface.co/datasets/Tonic/halo-ws-data-ws4 (referenciado en la model card)
- Dataset alternativo en tags: https://huggingface.co/datasets/Tonic/halo-ws-data-ws3
- Resultados A/B: https://huggingface.co/Tonic/halo-ws-f-ab (archivo `ablate_r1.json`)
- Demo/resultados en vivo: https://huggingface.co/Tonic/halo-demo-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
