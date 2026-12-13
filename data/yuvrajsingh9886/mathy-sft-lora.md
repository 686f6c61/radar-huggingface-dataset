# YuvrajSingh9886/mathy-sft-lora

## Resumen

Mathy SFT (LoRA) es un adaptador LoRA de ajuste supervisado (SFT) publicado por YuvrajSingh9886 sobre el modelo base HuggingFaceTB/SmolLM2-360M-Instruct. El adaptador se ha entrenado específicamente sobre el conjunto de entrenamiento completo de GSM8K, un corpus de problemas matemáticos de primaria con soluciones paso a paso, con el objetivo de mejorar la capacidad de razonamiento aritmético del modelo base en tareas de tipo word problem.

El modelo se distribuye como un adaptador PEFT (librería `peft`) en formato safetensors, con licencia Apache 2.0. La model card indica que el entrenamiento se realizó en un Mac Mini M4 usando el backend MPS en precisión bf16, con hiperparámetros seleccionados mediante Optuna (mejor configuración: learning rate aproximado de 2,61e-4, rango LoRA r=16 y alpha=128).

Se trata de un artefacto de investigación de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a experimentación con modelos pequeños en tareas matemáticas. No es un modelo de producción ni un modelo fundacional: es un adaptador que requiere cargar el modelo base SmolLM2-360M-Instruct para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (SmolLM2-360M-Instruct) |
| Parametros totales | 360M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parámetros. El ajuste es de tipo SFT (supervised fine-tuning) sobre el split de entrenamiento completo de GSM8K. La búsqueda de hiperparámetros se realizó con Optuna, seleccionando learning rate aproximado de 2,61e-4, r=16 y alpha=128. El entrenamiento se ejecutó en un Mac Mini M4 con backend MPS y precisión bf16.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GSM8K, ni si hubo etapas de RLHF o DPO. Tampoco se detalla si se aplicaron técnicas de decodificación especulativa u otras innovaciones de inferencia. Los artefactos de entrenamiento se enlazan en el repositorio de datasets `YuvrajSingh9886/Mathy`, bajo la ruta `sft/lora`.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de tipo GSM8K.
- Resolución de word problems matemáticos de primaria con pasos intermedios.
- Herencia de las capacidades conversacionales e instruct del modelo base SmolLM2-360M-Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá de la resolución de problemas matemáticos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación de técnicas de SFT con LoRA en modelos pequeños: sirve como referencia reproducible para comparar hiperparámetros (r=16, alpha=128, lr≈2,61e-4) en tareas matemáticas con recursos limitados.
- Prototipado de tutores matemáticos en local: el adaptador puede integrarse en un pipeline de generación de soluciones paso a paso para problemas de primaria sobre hardware de consumo.
- Investigación sobre overfitting en GSM8K: al entrenarse sobre el split completo de entrenamiento, es útil para estudiar la brecha entre memorización y generalización en modelos de 360M.
- Generación de datos sintéticos matemáticos: puede emplearse para producir borradores de soluciones que luego se filtren o verifiquen con un modelo mayor.
- Pruebas de despliegue PEFT: útil para validar flujos de carga de adaptadores con `peft` y `transformers` en entornos de experimentación.
- Benchmarking de eficiencia en Apple Silicon: el registro de entrenamiento en MPS/bf16 permite reproducir curvas de coste y latencia en Mac Mini M4 para tareas de SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 360M en bf16 requiere aproximadamente 0,7 GB de pesos; en fp32, alrededor de 1,4 GB. El adaptador LoRA añade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; `llama.cpp` u `Ollama` si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Mathy SFT (LoRA) | 360M (base) | no disponible | SFT LoRA sobre GSM8K | Apache 2.0 |
| SmolLM2-360M-Instruct | 360M | no disponible | Modelo instruct generalista | Apache 2.0 |
| Qwen2.5-Math-1.5B | 1.5B | no disponible | Modelo matemático especializado | Apache 2.0 |
| MetaMath-7B | 7B | no disponible | Fine-tuning matemático | Apache 2.0 |

La comparación directa con modelos matemáticos especializados de mayor tamaño no es equitativa: Mathy SFT es un adaptador de 360M pensado para experimentación, no para competir en rendimiento absoluto con modelos de 1,5B o 7B.

## Limitaciones y advertencias

- Entrenado sobre el split completo de GSM8K: alto riesgo de sobreajuste y de que el rendimiento en GSM8K no se traduzca en generalización a otros conjuntos matemáticos.
- Modelo base de 360M: capacidad limitada para razonamiento complejo, problemas de varios pasos y matemáticas de nivel superior.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los sesgos del modelo base y del corpus GSM8K.
- Riesgo de alucinación: elevado en cálculos largos y en problemas fuera de la distribución de GSM8K.
- Limitaciones de contexto e idioma: no documentadas; el corpus GSM8K es mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base SmolLM2-360M-Instruct.
- Caveat para producción: cero descargas y ausencia de benchmarks publicados; no se recomienda su uso en producción sin una evaluación propia.
- El repositorio tiene un tamaño de 0,0 GB, lo que puede indicar que los pesos del adaptador no están subidos o son de tamaño despreciable; conviene verificar la integridad de los artefactos antes de usarlo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/YuvrajSingh9886/mathy-sft-lora
- Dataset/artefactos de entrenamiento: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
