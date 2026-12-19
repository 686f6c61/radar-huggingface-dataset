# YuvrajSingh9886/mathy-smollm2-sft-lora-k3

## Resumen

`YuvrajSingh9886/mathy-smollm2-sft-lora-k3` es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct` de Hugging Face. Forma parte de la serie "Mathy" del autor y está orientado a mejorar el rendimiento en tareas de razonamiento matemático de nivel escolar, evaluadas específicamente sobre el conjunto de test de GSM8K con tres semillas y con `k=3` (muestreo de tres candidatos).

El adaptador está pensado para investigadores que quieran reproducir o extender experimentos de SFT sobre modelos pequeños en dominios matemáticos, no como un modelo listo para producción. Su relevancia radica en ser un artefacto reproducible y ligero (repo de 0,0 GB) que documenta el pipeline de entrenamiento (solo el estado final `final/`, sin checkpoints intermedios) y las condiciones de evaluación.

Al tratarse de un adaptador LoRA sobre SmolLM2-360M-Instruct, hereda la arquitectura y las limitaciones del modelo base: un transformer decoder-only de 360 millones de parámetros con ventana de contexto corta y capacidades generales modestas, especializado aquí únicamente en aritmética elemental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) + adaptador LoRA |
| Parametros totales | 360M en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantización posible tras fusionar con el base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante SFT sobre `SmolLM2-360M-Instruct`. La model card indica únicamente que se conserva el estado final del entrenamiento (`final/`, sin checkpoints intermedios) y que la evaluación se realizó sobre el split de test de GSM8K con tres semillas y `eval-k=3`. No se detallan hiperparámetros del LoRA (rango, alpha, módulos objetivo), composición del dataset de entrenamiento, número de tokens vistos ni si hubo fases adicionales de RLHF o DPO.

Los artefactos del dataset se publican en el repositorio `YuvrajSingh9886/Mathy/sft/lora-k3/`, lo que permite reconstruir el pipeline de datos. No se documenta ninguna innovación técnica más allá del ajuste LoRA estándar sobre el modelo base.

## Capacidades

- Generación de texto en el dominio matemático de nivel escolar (aritmética multi-paso tipo GSM8K).
- Razonamiento matemático elemental con cadenas de pasos cortas.
- Hereda del base la capacidad de seguir instrucciones básicas (SmolLM2-360M-Instruct).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del dominio matemático.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Evaluación reproducible de SFT matemático: el adaptador sirve como referencia para comparar técnicas de SFT sobre modelos de 360M usando GSM8K test × 3 semillas con `k=3`, permitiendo medir la ganancia real del ajuste frente al base.
- Investigación académica en modelos pequeños: útil para estudiar cómo el ajuste LoRA afecta a un modelo de 360M en un dominio acotado sin necesidad de GPUs de gran memoria.
- Prototipado de tutores aritméticos: puede integrarse en una demo de resolución de problemas de primaria para validar la viabilidad de modelos de menos de 1B parámetros en este dominio.
- Generación de datasets sintéticos matemáticos: el adaptador puede usarse para producir soluciones paso a paso sobre problemas de GSM8K que luego se filtren y revisen manualmente.
- Experimentos de destilación o currículo: al ser un adaptador pequeño y aislado, se puede fusionar o combinar con otros LoRA para estudiar interferencia entre dominios.
- Benchmark interno de pipelines de evaluación: sirve como caso de prueba para validar herramientas de evaluación con muestreo `k=3` y múltiples semillas sobre modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card solo indica que la evaluación se realizó sobre GSM8K test × 3 seeds con `eval-k=3`, sin reportar las métricas obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 360M parámetros ocupa aproximadamente 0,7 GB en fp16; con el adaptador LoRA añadido, el consumo es marginalmente superior. En cuantización de 4 bits, el modelo fusionado cabe en menos de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; tras fusionar el LoRA con el base, es compatible con llama.cpp, Ollama, vLLM y TGI (sujeto al soporte de la arquitectura SmolLM2 en cada herramienta).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuvrajSingh9886/mathy-smollm2-sft-lora-k3 | 360M (base) + LoRA | no disponible | SFT matemático (GSM8K) | apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | 2K tokens (según ficha del base) | Instrucciones generales | apache-2.0 | Hugging Face |
| Qwen2.5-Math-1.5B | 1.5B | 4K tokens | Matemáticas | apache-2.0 | Hugging Face |
| DeepSeek-Math-7B | 7B | 4K tokens | Matemáticas | licencia propia | Hugging Face |

La comparativa es orientativa: el adaptador aquí descrito es un artefacto de investigación sin métricas publicadas, por lo que la comparación con modelos matemáticos dedicados de mayor tamaño debe tomarse con cautela.

## Limitaciones y advertencias

- No se han publicado métricas de rendimiento; no es posible afirmar que el adaptador mejore al modelo base sin evaluarlo.
- Al estar entrenado únicamente con SFT sobre GSM8K, es probable que el modelo sobreajuste al formato de ese dataset y generalice mal a otros tipos de problemas matemáticos.
- Riesgo de alucinación elevado, inherente a un modelo de 360M parámetros con contexto corto.
- No se especifican idiomas soportados; el entrenamiento parece haberse realizado en inglés (GSM8K), por lo que el rendimiento en castellano será limitado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el adaptador no ofrecen garantías de calidad para producción.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es de 0,0 GB, lo que sugiere que los pesos del adaptador podrían no estar presentes o ser muy reducidos; conviene verificar los archivos antes de usarlo.
- No se documentan hiperparámetros del LoRA ni el proceso de entrenamiento completo, lo que dificulta la reproducibilidad exacta.
- Solo se conserva el checkpoint final (`final/`), sin checkpoints intermedios, lo que impide analizar la evolución del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/sft/lora-k3
- Repositorio del autor: https://huggingface.co/YuvrajSingh9886
