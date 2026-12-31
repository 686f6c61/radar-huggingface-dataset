# RockTheBoat/DataDecide-300M-OPRD-D51-H-random-50

## Resumen

DataDecide-300M-OPRD-D51-H-random-50 es un modelo experimental de lenguaje de tipo base, derivado de allenai/DataDecide-dolma1_7-300M mediante una técnica de destilación de conocimiento etiquetada como OPRD (on-policy reinforcement distillation, según la nomenclatura del autor). Lo publica el usuario RockTheBoat en Hugging Face como parte de una ablación (`d51_ablation_random`) del proyecto OPRD-Link, y sus pesos se han convertido a la arquitectura Llama.

El modelo parte del checkpoint `step42500-seed-default` del modelo base y se entrena durante 50 pasos adicionales (de ahí el sufijo `step 50`) usando como profesor el checkpoint `step45787-seed-default` del mismo linaje, con batch de 64 y un pico de learning rate de 2e-05. La mejora reportada es marginal: la NLL en el conjunto de validación de Dolma pasa de 2,3606719 a 2,3578460.

Su relevancia es puramente metodológica: forma parte de un estudio de ablación sobre datos y destilación en modelos pequeños de 300M de parámetros, no está pensado para uso en producción. No tiene pipeline declarado, ni licencia, ni idiomas especificados, y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos desde el modelo base) |
| Parámetros totales | 371.491.840 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors; no se publican cuantizaciones GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `allenai/DataDecide-dolma1_7-300M`, un transformer decoder-only de aproximadamente 300M de parámetros del proyecto DataDecide de AI2, entrenado sobre el corpus Dolma 1.7. Los pesos se han convertido al formato de arquitectura Llama, lo que facilita su carga con implementaciones estándar (transformers, vLLM, llama.cpp tras conversión).

El entrenamiento consiste en una fase corta de destilación con el esquema OPRD: se parte de `step42500-seed-default` y se destila desde el profesor `step45787-seed-default` durante 50 pasos, con batch de 64 y pico de learning rate 2e-05. La ablación se denomina `d51_ablation_random`. El código de entrenamiento está disponible en el repositorio OPRD-Link (rama `62fa848`, directorio `olmicro`). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset de destilación ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva como modelo base (no instruido ni ajustado con RLHF).
- Modelado de lenguaje y cálculo de perplejidad/NLL sobre corpus tipo Dolma.
- Capacidad de continuación de texto en el dominio de los datos de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en destilación de conocimiento: el modelo sirve como punto de comparación en experimentos de ablación sobre el impacto de 50 pasos de destilación OPRD frente al checkpoint de partida, midiendo la variación de NLL en Dolma.
- Reproducción de experimentos de DataDecide: permite replicar y auditar la métrica reportada (NLL 2,3578460 frente a 2,3606719) con el código público de OPRD-Link.
- Estudio de conversión de arquitectura: al estar convertido a Llama, se puede usar para validar pipelines de conversión de pesos entre arquitecturas y comprobar equivalencia numérica de la inferencia.
- Benchmarking de infraestructura de inferencia: con 371M de parámetros y 0,7 GB de repo, es adecuado para probar despliegues ligeros (llama.cpp, transformers) y medir latencia y consumo en GPU de gama baja.
- Docencia y formación: sirve como ejemplo práctico de un modelo base pequeño para explicar el ciclo completo de destilación, conversión de pesos y evaluación por perplejidad.
- Línea base en experimentos de scaling: puede actuar como referencia de un modelo de ~300M dentro de comparativas de eficiencia de datos y métodos de destilación.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es la NLL en held-out de Dolma:

| Métrica | Modelo inicial (step42500) | Este modelo (step 50) | Diferencia |
|---|---|---|---|
| Dolma held-out NLL | 2,3606719 | 2,3578460 | -0,0028259 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB para los 371M de parámetros más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB de pesos más overhead.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,4 GB; en 4 bits, aproximadamente 0,2 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090); también cabe en CPU.
- Cabe en GPU consumer: sí, con margen amplio, incluso en tarjetas de gama de entrada.
- Opciones de despliegue: transformers (carga directa en safetensors), llama.cpp/Ollama tras conversión a GGUF, y vLLM/TGI para servir el modelo en formato Llama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D51-H-random-50 (este) | 371M | no disponible | Dolma NLL 2,3578460 | no disponible | Hugging Face, 0 descargas |
| allenai/DataDecide-dolma1_7-300M | ~300M | no disponible | Dolma NLL 2,3606719 (checkpoint step42500) | no disponible | Hugging Face (modelo base) |
| Modelos base de ~300M de la familia Pythia/SmolLM | ~300M | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

La comparación directa más fiable es con su propio modelo base: la única diferencia documentada es una reducción de NLL de 0,0028 tras 50 pasos de destilación. No se dispone de datos de benchmarks que permitan comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental de ablación: no está pensado para uso en producción ni para tareas de usuario final.
- Es un modelo base sin ajuste de instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Riesgo de alucinación alto y esperable en un modelo base de 300M entrenado sobre Dolma.
- Sesgos conocidos: no documentados, pero heredados del corpus Dolma y del modelo base; no hay evaluación de sesgos publicada.
- Limitaciones de contexto e idioma: no se especifican ni la ventana de contexto ni los idiomas soportados; el entrenamiento se asocia a Dolma, mayoritariamente en inglés.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base `allenai/DataDecide-dolma1_7-300M` antes de cualquier uso.
- La mejora de rendimiento es marginal (0,0028 de NLL) y proviene de una única métrica; no hay evidencia de mejora en tareas downstream.
- No se publican cuantizaciones ni recetas de despliegue; cualquier uso en producción requiere conversión y validación propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D51-H-random-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link, rama 62fa848, directorio olmicro): https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
