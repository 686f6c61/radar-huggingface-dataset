# YuvrajSingh9886/mathy-smollm2-sft-lora-k1

## Resumen

`YuvrajSingh9886/mathy-smollm2-sft-lora-k1` es un adaptador LoRA de ajuste supervisado (SFT) para el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`, publicado por el usuario YuvrajSingh9886. El adaptador está orientado a razonamiento matemático elemental y se ha entrenado y evaluado sobre el conjunto de datos GSM8K, según indican las etiquetas del repositorio (`mathy`, `gsm8k`, `sft`, `smollm2`, `lora`, `k1`).

El artefacto publicado corresponde únicamente al estado final del entrenamiento (`final/`), sin checkpoints intermedios, y la evaluación reportada se realizó sobre el conjunto de test de GSM8K con tres semillas y `eval-k=1`. El tamaño del repositorio es de 0,0 GB, lo que es coherente con un adaptador LoRA de pequeño tamaño sobre un modelo base de 360 millones de parámetros.

Su relevancia es limitada pero útil como ejemplo reproducible de fine-tuning eficiente en parámetros (PEFT) sobre un modelo pequeño, y como referencia para quienes quieran reproducir o extender el ajuste matemático de SmolLM2 en entornos con recursos muy reducidos. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre SmolLM2-360M-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 360M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la del modelo base SmolLM2-360M-Instruct es de 2048 tokens según la documentación de HuggingFaceTB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT sobre `HuggingFaceTB/SmolLM2-360M-Instruct`, un transformer decoder-only de 360 millones de parámetros. No se publican detalles sobre el rango del adaptador, los módulos objetivo, la tasa de aprendizaje ni la duración del entrenamiento.

El entrenamiento se realizó sobre artefactos de dataset publicados en `YuvrajSingh9886/Mathy/sft/lora-k1/`, presumiblemente derivados de GSM8K. La evaluación se llevó a cabo sobre el split de test de GSM8K con tres semillas y `eval-k=1`, lo que sugiere una configuración de evaluación de una sola muestra por problema (greedy o temperatura baja). No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generación de texto y resolución de problemas matemáticos elementales (aritmética de varios pasos, problemas verbales tipo GSM8K).
- Razonamiento paso a paso en el dominio matemático, heredado del ajuste sobre GSM8K.
- Capacidad de instrucción general limitada, procedente del modelo base SmolLM2-360M-Instruct.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso fuera del dominio matemático: no disponible.
- Capacidades multilingües: no disponibles (el modelo base está orientado principalmente a inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación académica de PEFT: el adaptador sirve como referencia reproducible para comparar técnicas de fine-tuning eficiente en parámetros sobre modelos pequeños en tareas de razonamiento matemático.
- Investigación sobre destilación de razonamiento matemático: permite estudiar hasta qué punto un modelo de 360M puede aprender cadenas de razonamiento de GSM8K mediante LoRA.
- Prototipado educativo: útil para demostrar en un aula o tutorial cómo se ajusta un modelo pequeño con LoRA y se evalúa con GSM8K en tres semillas.
- Benchmarking de infraestructura ligera: al ser un adaptador sobre un modelo de 360M, se puede ejecutar en CPU o en GPUs de gama baja para medir latencia y throughput en pipelines de evaluación.
- Base para experimentos de fusión de adaptadores: el LoRA puede combinarse con otros adaptadores sobre SmolLM2-360M-Instruct para estudiar interferencia entre tareas.
- Generación de problemas matemáticos sintéticos en pipelines de aumento de datos: el modelo puede producir soluciones paso a paso que luego se filtran y validan automáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación sobre GSM8K test con tres semillas y `eval-k=1`, pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 360M en fp16 ocupa aproximadamente 0,7 GB de pesos; con el adaptador LoRA añadido, el consumo es marginal (unos pocos MB adicionales). En cuantización de 4 bits, el modelo base puede ocupar menos de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM tras la fusión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuvrajSingh9886/mathy-smollm2-sft-lora-k1 | Adaptador LoRA sobre 360M | No disponible (base: 2048) | SFT matemático (GSM8K) | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | 2048 | Instrucción general | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | 32K | Instrucción general multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | 2048 | Instrucción general | Apache 2.0 | Hugging Face |

El adaptador no aporta parámetros nuevos significativos frente al modelo base, por lo que su comparación directa con modelos completos de tamaño similar debe hacerse teniendo en cuenta que se trata de un ajuste especializado en matemáticas y no de un modelo de propósito general.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, es probable que presente los sesgos típicos de corpus web en inglés.
- Riesgo de alucinación: alto en dominios fuera de las matemáticas elementales, dado el tamaño reducido del modelo base (360M) y la especialización del adaptador.
- Limitaciones de contexto o idioma: el contexto está limitado por el modelo base (2048 tokens según la documentación de SmolLM2); el soporte multilingüe no está documentado y probablemente sea limitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el dataset de entrenamiento (GSM8K y derivados) no imponga restricciones adicionales.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, no incluye métricas de evaluación publicadas y solo contiene el estado final del entrenamiento. No se recomienda su uso en producción sin una evaluación propia y sin fusionar el adaptador con el modelo base.
- El tamaño del repositorio (0,0 GB) sugiere que los pesos del adaptador pueden no estar presentes o son extremadamente pequeños; debe verificarse antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de entrenamiento (referenciado): https://huggingface.co/datasets/YuvrajSingh9886/Mathy/sft/lora-k1/
