# SameerAbid/mdh-assistant

## Resumen

MDH Assistant es un ajuste fino por LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por Sameer Mohammed (usuario SameerAbid) en el marco de un curso de proyectos de TI de la Mediadesign Hochschule (MDH). El modelo parte de una base compacta de 494 millones de parámetros y se entrena con la librería Unsloth para adaptarla a un asistente conversacional orientado a tareas del ámbito académico de dicha institución. Se distribuye tanto como adaptador LoRA (carpeta `lora-adapter/`) como en formato GGUF cuantizado Q8_0 para su uso en LM Studio o llama.cpp.

Por su tamaño y su naturaleza, no compite con modelos de propósito general: es un ejercicio docente que demuestra el flujo completo de ajuste fino supervisado (SFT) sobre una base instruct ya entrenada. El autor lo describe explícitamente como "un ejercicio de enseñanza, no un servicio oficial de la MDH", con una puntuación de desarrollo de 10 sobre 13. Su relevancia es, por tanto, formativa y reproducible, más que de producción.

La información pública disponible es escasa: no se detallan los datos de entrenamiento, la licencia ni los resultados de benchmarks. La ficha se completa con los datos verificables del repositorio y de la model card, indicando "no disponible" en todo aquello que el autor no especifica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la base Qwen2.5 soporta hasta 32.768 tokens, pero el ajuste no lo documenta) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; el resto de cuantizaciones no disponible |
| Idiomas soportados | inglés (en), alemán (de) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado Q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (r=16, alpha=16) sobre `unsloth/Qwen2.5-0.5B-Instruct`, una base transformer decoder-only de 0,5 mil millones de parámetros. El entrenamiento se realizó con Unsloth, una librería que optimiza el entrenamiento de modelos grandes mediante kernels personalizados y gestión eficiente de memoria, y se etiqueta como SFT (supervised fine-tuning). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

El repositorio incluye el adaptador LoRA por separado y una versión fusionada en GGUF Q8_0, lo que permite dos flujos de uso: cargar el adaptador sobre la base con PEFT o Unsloth, o ejecutar directamente el GGUF en LM Studio o llama.cpp. El `trainer_state.json` recoge el registro de entrenamiento, aunque no se han publicado sus métricas en la model card. No se documentan innovaciones técnicas adicionales más allá del uso de LoRA y Unsloth.

## Capacidades

- Generación de texto conversacional en inglés y alemán, heredada de la base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja, limitado por el tamaño de 0,5B.
- Soporte de tool calling y function calling: no disponible en la documentación del ajuste (la base Qwen2.5 lo soporta, pero no se confirma que el ajuste lo preserve).
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas a inglés y alemán según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente académico de demostración: el modelo puede gestionar consultas sencillas sobre el curso o la institución, sirviendo como ejemplo reproducible de ajuste fino para estudiantes de la MDH.
- Prototipado rápido de chatbots: al caber en cualquier GPU de consumo y distribuirse en GGUF Q8_0, permite montar un chatbot local en LM Studio en minutos para validar flujos conversacionales.
- Práctica docente de SFT y LoRA: el repositorio separa adaptador y modelo fusionado, lo que lo convierte en material didáctico para explicar el ciclo completo de entrenamiento y despliegue.
- Evaluación de pipelines PEFT/Unsloth: útil para comparar el rendimiento de un adaptador LoRA frente a la base sin ajustar en tareas acotadas.
- Generación de texto bilingüe de baja latencia: para tareas de respuesta corta en inglés o alemán en entornos con recursos limitados (CPU o GPU integrada).
- Base para experimentos de cuantización: el GGUF Q8_0 publicado permite medir degradación de calidad frente a la versión en safetensors en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una puntuación de desarrollo de 10/13 en una evaluación interna no detallada.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para el GGUF Q8_0 (0,5B parámetros a 8 bits); aproximadamente 1 GB en fp16 para la base con el adaptador.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: LM Studio y llama.cpp (GGUF Q8_0), PEFT o Unsloth para cargar el adaptador sobre la base, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MDH Assistant | 494 M | no disponible | no disponible | Hugging Face (adaptador + GGUF) |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 tokens | Apache 2.0 (según la base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 (según la base) | Hugging Face |
| SmolLM2-360M-Instruct | 360 M | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen2.5 y a modelos pequeños de propósito general; no se dispone de datos de rendimiento del ajuste que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un ejercicio docente, no un servicio oficial de la MDH; el autor lo advierte explícitamente.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial.
- El tamaño de 0,5B limita la profundidad de razonamiento, la calidad en tareas complejas y la fiabilidad en contextos largos.
- Riesgo de alucinación elevado, inherente a modelos pequeños y a un ajuste con datos no documentados.
- Cobertura lingüística restringida a inglés y alemán; el rendimiento en castellano no está garantizado.
- No se documentan los datos de entrenamiento, por lo que no pueden evaluarse sesgos ni calidad del dataset.
- No hay benchmarks publicados que permitan validar el rendimiento en producción.
- El soporte de tool calling y de agentes no está confirmado para el modelo ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/SameerAbid/mdh-assistant
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
