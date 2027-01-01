# Xylolabs/Qwen3.5-2B-Base-EXL3-3.0bpw

## Resumen

Qwen3.5-2B-Base-EXL3-3.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo base Qwen/Qwen3.5-2B-Base (revisión `b1485b2fa6`), publicada por Xylolabs. Emplea precisión mixta de 3,0 bits por peso (bpw) como media, con capas de visión elegibles cuantizadas a 6 bpw, y se distribuye como un único `model.safetensors` de 2,355 GB dentro de un repositorio de 2,4 GB. El objetivo es reducir la huella de memoria del modelo para inferencia en GPU con el motor ExLlamaV3 (por ejemplo, TabbyAPI), manteniendo una divergencia KL baja frente a BF16.

Los metadatos del Hub indican 1.177.621.312 parámetros en el checkpoint, una cifra que difiere del «2B» del nombre y que corresponde al artefacto cuantizado publicado, no necesariamente al modelo base en BF16. El modelo está etiquetado como `text-generation` y `conversational`, con licencia Apache-2.0 heredada del modelo base y sin datos de idiomas declarados en la ficha.

Su relevancia es práctica: permite ejecutar un modelo de la familia Qwen3.5 en GPUs con 3-4 GB de VRAM libre dentro del ecosistema ExLlamaV3, algo imposible con los pesos BF16 originales, a cambio de una pérdida medible pero moderada de fidelidad (KL media de 0,0733 y top-1 del 86,44 % frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (según el modelo base; detalles de arquitectura no disponibles) |
| Parametros totales | 1.177.621.312 (pesos del checkpoint cuantizado según metadatos del Hub); el modelo base se distribuye como 2B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw de media; capas de visión elegibles a 6 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único `model.safetensors`, 2,355 GB), librería `exllamav3` |

## Arquitectura y entrenamiento

El artefacto es una cuantización del checkpoint Qwen/Qwen3.5-2B-Base en la revisión `b1485b2fa6`. La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la ficha del modelo original. Tampoco hay información sobre la existencia de compresión KV ni capas recurrentes o híbridas.

En cuanto a la cuantización, Xylolabs aplica el esquema EXL3 de ExLlamaV3 con una tasa nominal de 3,0 bits por peso, reservando 6 bpw para las capas de visión que lo admitan. El resultado es un checkpoint de 2,355 GB (frente a los ~4 GB que ocuparía el modelo base en BF16 para 2B parámetros). La evaluación de precisión se realizó con ExLlamaV3 1.7.5 sobre una NVIDIA H200, midiendo divergencia KL y coincidencia top-1 frente a BF16 en 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out.

## Capacidades

- Generación de texto autoregresiva y conversación (`pipeline_tag: text-generation`, tag `conversational`).
- Capacidad multimodal: la ficha menciona explícitamente «capas de visión» cuantizadas a 6 bpw, lo que implica que el modelo base Qwen3.5-2B-Base incluye un componente de visión; el alcance exacto (OCR, descripción de imágenes, VQA) no está detallado.
- Razonamiento, código y matemáticas: no hay datos específicos en la ficha; esas capacidades dependen del modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está relleno).
- Modo «thinking» u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en GPUs de gama media con poca VRAM: al ocupar 2,355 GB de pesos, el modelo permite servir generación de texto en tarjetas de 6-8 GB junto con la caché KV, donde el BF16 no cabría. Adecuado para entornos de desarrollo locales.
- Servidor local con TabbyAPI: la model card incluye instrucciones directas (`hf download` + `start.sh --model-name`), lo que lo hace adecuado para montar una API compatible con OpenAI en un equipo propio dentro del ecosistema ExLlamaV3.
- Evaluación y prototipado para investigación: el modelo puede usarse para explorar la familia Qwen3.5 con una huella de memoria reducida antes de invertir en el modelo completo en BF16, con una pérdida de fidelidad conocida y cuantificada.
- Integración en pipelines de generación asistida para documentos: la variante conversacional y la ventana de contexto no especificada deberían validarse empíricamente; útil para resúmenes y redacción en texto largo si el contexto real del modelo base acompaña.
- Aplicaciones con componente de visión en memoria limitada: al mantener las capas de visión a 6 bpw, el checkpoint permite experimentar con tareas que combinan texto e imagen sin necesidad de un hardware de gran capacidad.
- Investigación en cuantización: sirve como referencia para comparar la pérdida de precisión de EXL3 a 3,0 bpw frente a cuantizaciones alternativas (GPTQ, AWQ, GGUF Q4) sobre el mismo modelo base, gracias a la metodología KL/top-1 documentada en `BENCHMARKS.md`.
- Fine-tuning posterior (LoRA) sobre base cuantizada: aplicable en entornos con limitaciones de memoria si se valida que el motor de entrenamiento soporta capas EXL3; la compatibilidad no está confirmada en la ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La ficha sí incluye una evaluación de fidelidad de cuantización frente a BF16:

| Modelo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 3.0 bpw | 2,355449 GB | 0,060713 | 0,082200 | 0,076870 | 0,073261 | 86,4380 % |

Medición realizada con ExLlamaV3 1.7.5 en una NVIDIA H200 sobre 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out. No hay datos comparativos frente a otras cuantizaciones del mismo modelo en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 2,355 GB; con la caché KV, overhead de activaciones y el runtime de ExLlamaV3, se estima una necesidad de entre 3 y 4 GB de VRAM para contextos moderados (estimación orientativa, no medida).
- GPU recomendadas: la medición oficial se hizo en una NVIDIA H200 (soporta FP8 y alto rendimiento, pero el modelo es de precisión baja), lo cual es desproporcionado para un checkpoint de 2,4 GB. Para uso práctico, cualquier GPU Ampere (RTX 30xx), Ada (RTX 40xx) o posterior con al menos 6 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060 6 GB, RTX 3060 Ti/3070/4060/4070 y superiores; también en GPUs de 8 GB sin problemas.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (soportados de forma nativa por el formato EXL3). ExLlamaV2, llama.cpp, Ollama, vLLM y TGI no soportan EXL3 sin conversión previa a otro formato (no disponible en la ficha).
- Latencia y throughput: no se han publicado cifras de throughput ni latencia en la información disponible.

## Comparativa con modelos similares

No hay datos en la información proporcionada para comparar rendimiento con otras cuantizaciones. Se incluye una comparativa estructural mínima con alternativas plausibles del mismo modelo base:

| Modelo | Formato | BPW | Tamano en disco | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen3.5-2B-Base-EXL3-3.0bpw | EXL3 (safetensors) | 3,0 (visión 6,0) | 2,355 GB | Apache-2.0 | Hugging Face (exllamav3) |
| Qwen/Qwen3.5-2B-Base (original) | BF16 (safetensors) | 16 | no disponible | Apache-2.0 | Hugging Face |
| Otras cuantizaciones EXL3/GGUF del mismo base | EXL3 / GGUF | variable | no disponible | Apache-2.0 (heredada) | no disponible en la información proporcionada |

Las comparativas de rendimiento (MMLU, HumanEval, etc.) entre estas variantes no están publicadas en la información disponible.

## Limitaciones y advertencias

- Pérdida de fidelidad frente a BF16: la KL media de 0,0733 y el top-1 del 86,44 % indican que alrededor del 13,5 % de las predicciones top-1 del modelo BF16 cambian con la cuantización. En tareas sensibles (código, matemáticas, razonamiento encadenado) esto puede degradar resultados de forma notable.
- Capas de visión a 6 bpw: el diseño recomendado es cuantizar la visión con mayor precisión, pero la mezcla de bpw hay que tenerla en cuenta al calcular la VRAM real.
- Contradicción de tamaño: la ficha del autor denomina al modelo «2B», mientras que los metadatos del Hub registran 1.177.621.312 parámetros en el checkpoint cuantizado. Verificar contra el modelo base antes de dimensionar hardware.
- Sin datos de idiomas: no es posible confirmar el soporte multilingüe del modelo base ni la cobertura de español. Probarlo antes de un despliegue orientado a usuarios hispanohablantes.
- Licencia Apache-2.0: permite uso comercial y redistribución, siempre que se conserve el aviso de licencia y el NOTICE del autor. El copyright indica Jiyong Youn (hletrd) y Xylolabs Inc. (2026).
- Riesgo de alucinación: propio de los modelos de 2B parámetros y agravado por la cuantización; no apto para tareas que exijan exactitud factual alta sin verificación.
- Dependencia del ecosistema ExLlamaV3: sin este motor (o sin convertir el checkpoint), el modelo no es utilizable en otros stacks habituales.
- Ventana de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin validar la longitud efectiva.
- Publicación con 0 descargas y 0 likes en el momento de la ficha: modelo recién subido, sin validación comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Base-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base (revisión `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`)
- Detalles de benchmark incluidos en el repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (en la raíz del repositorio)
- TabbyAPI (motor de despliegue recomendado): https://github.com/theroyallab/tabbyAPI
- Repositorio del autor (según la ficha): https://github.com/XylolabsInc/tensix-bfp-gptq
