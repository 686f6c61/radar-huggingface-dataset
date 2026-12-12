# nkmyeti-lab/yetipure-qwen4-35b-a3b-ja-v1-s050-gguf

## Resumen

yetipure-qwen4-35b-a3b-ja-v1-s050-gguf es un ajuste fino (SFT) en japonés del modelo Qwen4-35B-A3B, publicado por el usuario nkmyeti-lab como proyecto personal experimental. Se distribuye en formato GGUF, concretamente en la cuantización UD-IQ4_XS del repositorio de Unsloth, y se ha entrenado un LoRA directamente sobre el fichero GGUF (r=16, alpha=32, lr 5e-5, 1 epoch) que después se ha fusionado a mano con escala 0.5 sobre el shard principal del modelo base.

El objetivo declarado no es añadir conocimiento nuevo, sino ajustar el comportamiento lingüístico: mejorar la naturalidad del japonés y suprimir la mezcla de chino simplificado y otros idiomas que aparecía en el modelo base. El conjunto de entrenamiento consta de 2.640 ejemplos (2.230 de la familia llm-jp, 170 de FineTome y 240 de estilo con emojis).

Es relevante ahora porque demuestra una técnica poco habitual: entrenamiento LoRA y fusión manual directamente sobre pesos GGUF cuantizados, sin pasar por safetensors ni por el modelo en precisión completa. El repositorio ocupa 20,8 GB y solo incluye el shard 1 fusionado más el adaptador LoRA en Q8_0; el shard 2 (tabla engram) debe tomarse del modelo base. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B según la nomenclatura del modelo base; el campo safetensors del repo indica 20.152.320 (dato no consistente con el nombre, probablemente recuento parcial) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuración de evaluación y uso indicada por el autor |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF) para el modelo fusionado; LoRA en Q8_0 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), en 2 shards; adaptador LoRA en GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y aproximadamente 3B activos por token, en la cuantización UD-IQ4_XS publicada por Unsloth. Sobre esos pesos cuantizados se entrenó un LoRA con r=16 y alpha=32, tasa de aprendizaje 5e-5 y una sola época, usando 2.640 ejemplos: 2.230 de la familia llm-jp, 170 de FineTome y 240 de estilo con emojis. El entrenamiento se realizó directamente sobre el GGUF, no sobre el modelo en precisión completa.

La fusión se hizo de forma manual con gguf-py, aplicando el delta únicamente al shard principal (shard 1) con escala 0.5; el shard correspondiente a la tabla engram (shard 2) queda sin modificar y se reutiliza del modelo base. No se documenta uso de RLHF ni DPO; el procedimiento es SFT supervisado. La innovación técnica destacable es precisamente ese flujo de entrenamiento y fusión sobre GGUF cuantizado, que evita la reconsolidación completa de pesos y permite publicar solo el shard afectado más el adaptador.

## Capacidades

- Generación de texto en japonés e inglés, con ajuste específico para mejorar la naturalidad del japonés.
- Supresión de mezcla de chino simplificado y cambios de idioma no deseados respecto al modelo base, especialmente con el LoRA aplicado en tiempo de ejecución.
- Razonamiento y respuesta a preguntas generales heredados del modelo base Qwen4-35B-A3B.
- Modo de razonamiento configurable: las mediciones del autor se realizaron con un ajuste equivalente a reasoning_effort low.
- Uso mediante llama.cpp (llama-server y llama-cli), con soporte de contexto de 32.768 tokens.
- Aplicación opcional del adaptador LoRA en tiempo de ejecución con escala 0.5 sobre el modelo base, sin necesidad de usar el shard fusionado.
- Capacidades de tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- Generación de texto en japonés con registro natural: el ajuste SFT sobre llm-jp y datos de conversación busca reducir construcciones artificiales y mezcla de idiomas en respuestas largas, apropiado para contenido editorial y documentación en japonés.
- Asistencia conversacional multi-turno en japonés: con 32.768 tokens de contexto y despliegue en llama.cpp, puede mantener conversaciones extensas manteniendo coherencia de idioma.
- Traducción y adaptación inglés-japonés: el modelo cubre ambos idiomas y el ajuste mitiga la fuga de chino simplificado que el autor observó en el base, útil en pipelines de localización.
- Evaluación de técnicas de ajuste sobre GGUF cuantizado: sirve como referencia reproducible para equipos que quieran entrenar LoRA sin desplegar el modelo en precisión completa, dado que el autor documenta el flujo con gguf-py y publica el adaptador Q8_0.
- Despliegue en hardware de gama alta para inferencia local: al ser un MoE de unos 3B activos con cuantización IQ4_XS, permite servir el modelo en una sola máquina con llama.cpp y contexto largo.
- Prototipado de asistentes especializados en dominio japonés: al ser un ajuste de comportamiento y no de conocimiento, encaja como base para experimentos de estilo y tono antes de invertir en un ajuste mayor.
- Comparación de estrategias de fusión: el autor mide el modelo fusionado frente al LoRA aplicado en tiempo de ejecución, lo que resulta útil para decidir entre distribuir un shard fusionado o un adaptador separado.

## Benchmarks y rendimiento

El autor publica una prueba propia de 26 preguntas y 130 puntos, con temperatura 0, contexto de 32.768 y llama.cpp:

| Modelo | Puntuación total |
|---|---|
| Qwen4-35B-A3B UD-IQ4_XS (base) | 122 / 130 |
| LoRA aplicado en tiempo de ejecución (escala 0.5) | 125 / 130 |
| yetipure-qwen4-35b-a3b-ja-v1 fusionado (este modelo) | 124 / 130 |

Desglose por categorías del modelo fusionado (máximos: M20, L20, K20, C20, R10, I15, P15, S10):

| M | L | K | C | R | I | P | S |
|---|---|---|---|---|---|---|---|
| 20 | 20 | 17 | 19 | 9 | 15 | 15 | 9 |

Observaciones del autor: con el LoRA en tiempo de ejecución la mezcla de chino simplificado se redujo a cero; en el modelo fusionado la puntuación baja de 125 a 124 por ruido de recuantización y la supresión del chino simplificado es algo más débil. El estilo con emojis incluido en el entrenamiento no se consolidó (0 emojis en pruebas de conversación cotidiana). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el shard fusionado ocupa 20.799.398.016 bytes (unos 19,4 GiB) y hay que sumar el shard 2 del modelo base, por lo que el conjunto completo en IQ4_XS ronda los 20-21 GB de pesos; con contexto de 32.768 tokens y caché KV hay que prever margen adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para servicio con contexto completo; en consumer, una RTX 4090 de 24 GB queda muy justa para pesos más caché KV a 32k.
- Configuraciones multi-GPU o con offload a CPU son razonables en llama.cpp dado el tamaño del modelo.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), con soporte de GGUF y de aplicación de LoRA en tiempo de ejecución. Otros motores (vLLM, TGI, Ollama) no están documentados para este modelo en la información disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con unos 3B parámetros activos, el coste por token es inferior al de un modelo denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yetipure-qwen4-35b-a3b-ja-v1-s050 | 35B totales, ~3B activos | 32.768 | Apache-2.0 | GGUF (IQ4_XS) + LoRA Q8_0 | Ajuste japonés experimental, 124/130 en prueba propia |
| Qwen4-35B-A3B (base, Unsloth UD-IQ4_XS) | 35B totales, ~3B activos | 32.768 en la configuración medida | Apache-2.0 | GGUF | 122/130 en la misma prueba; mezcla de chino simplificado |
| LoRA runtime sobre el base (escala 0.5) | 35B totales, ~3B activos | 32.768 | Apache-2.0 | GGUF + adaptador | 125/130; mejor supresión de chino simplificado que el fusionado |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de 35B ajustados al japonés) en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de proyecto personal: el autor no garantiza calidad ni seguridad.
- El ajuste busca comportamiento lingüístico, no conocimiento; no cabe esperar mejoras de conocimiento factual respecto al base.
- Riesgo de alucinación inherente al modelo base, no evaluado de forma específica en esta ficha.
- El conjunto de entrenamiento es pequeño (2.640 ejemplos) y de una sola época; el efecto sobre el estilo puede ser limitado, como muestra la ausencia de emojis pese a incluirlos en los datos.
- El modelo fusionado rinde ligeramente peor que el LoRA en tiempo de ejecución (124 frente a 125 sobre 130) por ruido de recuantización, y suprime algo menos la mezcla de chino simplificado.
- El repositorio solo contiene el shard 1 y el adaptador; es imprescindible descargar el shard 2 del modelo base y renombrarlo correctamente para que llama.cpp cargue el modelo.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado.
- Licencia Apache-2.0 heredada del modelo base; cualquier uso debe respetar también los términos del modelo original Qwen4-35B-A3B.
- Las mediciones se realizaron con un ajuste equivalente a reasoning_effort low; otros ajustes de razonamiento pueden dar resultados distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-qwen4-35b-a3b-ja-v1-s050-gguf
- Modelo base (Unsloth, GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Página de detalle de benchmarks del autor: https://muse.ai/s/du-zi-bentimakuxiang-xi-xlxm6xmtxwo03vj/6dfgP08MpsTN8SLa_Sy7-4HEl6NkiElQozkoMGyfC1Q
