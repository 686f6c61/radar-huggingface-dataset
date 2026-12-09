# parkjo/Qwen2.5-Coder-1.5B-Instruct_grpo_ppl_adv_rollout_8_ent_0.0_kl_True_0.001_20260620_063808

## Resumen

Este repositorio contiene los checkpoints intermedios de un ajuste fino mediante aprendizaje por refuerzo (RL) sobre el modelo Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario parkjo. El entrenamiento se ha realizado con la librería verl (Volcengine) usando el algoritmo GRPO (Group Relative Policy Optimization) sobre datos del dominio de código (prime_code). No se trata de un modelo nuevo con arquitectura propia, sino de un artefacto de investigación que conserva la arquitectura del modelo base de Alibaba Qwen.

El interés del repositorio es metodológico: documenta una configuración concreta de RL (8 rollouts por prompt, coeficiente de entropía 0.0, KL activado con coeficiente 0.001, ventaja basada en perplejidad) y guarda instantáneas en los pasos 50, 100, 150, 200 y 250. Los checkpoints están en formato FSDP crudo (world size 1) y no incluyen el estado del optimizador, por lo que requieren un paso de fusión con la herramienta de verl antes de poder usarse como modelo de Hugging Face.

Por su naturaleza (0 descargas, 0 likes, licencia no especificada, sin benchmarks publicados), debe considerarse un experimento reproducible más que un modelo listo para producción. Es relevante para quienes investigan RLHF/RLVR aplicado a modelos de código pequeños y quieran comparar configuraciones de GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (aproximado, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (los checkpoints son fp32; el modelo base admite cuantizaciones estandar tras la fusion) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | FSDP `.pt` (fp32) por paso; requiere fusion a safetensors con `verl.model_merger` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-Coder-1.5B-Instruct: un transformer decoder-only con atención por grupos de consultas (GQA) y normalización RMSNorm, preentrenado por Alibaba sobre datos de código y ajustado por instrucciones. Sobre esa base, este repositorio aplica un ciclo de RL con GRPO implementado en verl, usando FSDP con world size 1 (una sola GPU o proceso). Los hiperparámetros visibles en el nombre del run son: 8 rollouts por prompt (`rollout_8`), coeficiente de entropía 0.0 (`ent_0.0`), término KL activado con coeficiente 0.001 (`kl_True_0.001`) y una variante de ventaja basada en perplejidad (`ppl_adv`).

El dataset de entrenamiento es prime_code, orientado al dominio de código. Se guardan checkpoints en los pasos 50, 100, 150, 200 y 250, cada uno con el state dict completo del actor en fp32, el estado del scheduler de learning rate y RNG, la configuración y tokenizer de Hugging Face, y el estado del dataloader. El estado del optimizador no se conserva, lo que impide reanudar el entrenamiento desde estos artefactos. No se documentan el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y código, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Razonamiento sobre problemas de programación y finalización de código en múltiples lenguajes (la cobertura exacta depende del modelo base).
- Ajuste por instrucciones: el checkpoint parte de una variante Instruct, por lo que mantiene el formato de chat del modelo original.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para este checkpoint concreto; el modelo base lo soporta de forma parcial.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este checkpoint.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.
- El entrenamiento RL se orienta específicamente a mejorar la calidad del código generado, aunque no se aportan métricas que lo cuantifiquen.

## Casos de uso

- Investigación en RL para código: usar los checkpoints intermedios para estudiar la evolución de la política a lo largo de los pasos 50-250 y comparar configuraciones de GRPO (entropía, KL, ventaja por perplejidad).
- Reproducción de experimentos: el repositorio documenta la configuración exacta de verl y los hiperparámetros, lo que permite replicar el run en un entorno con FSDP.
- Evaluación de la fusión de checkpoints: practicar el flujo `verl.model_merger` para convertir pesos FSDP a safetensors y validar que el modelo fusionado genera código coherente.
- Generación de código asistida en local: tras la fusión y cuantización, el modelo de 1.5B puede ejecutarse en GPU de consumo para autocompletado y explicación de fragmentos de código.
- Ajuste fino posterior: servir como punto de partida para experimentos de RL adicionales o de destilación sobre el dominio de código.
- Docencia y divulgación: ilustrar el ciclo completo de un entrenamiento GRPO con verl, desde los rollouts hasta el guardado de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base de 1.5B, en fp16 requiere aproximadamente 3 GB de pesos, y en cuantización de 4 bits alrededor de 1 GB, pero estos valores no están confirmados para este checkpoint.
- GPU recomendadas: no disponibles. Para el entrenamiento con FSDP world size 1 se usó presumiblemente una sola GPU, sin especificar modelo.
- Cabe en GPU de consumo: probablemente sí tras la fusión y cuantización, dado el tamaño de 1.5B, pero no confirmado.
- Opciones de despliegue: no disponibles para los checkpoints crudos; tras la fusión con verl se podría usar cualquier runtime compatible con el modelo base (vLLM, llama.cpp, Ollama, TGI), sin confirmación en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (parkjo GRPO) | 1.5B | no disponible | RL GRPO sobre Qwen2.5-Coder-1.5B-Instruct | no disponible | Checkpoints FSDP, requiere fusión |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | hasta 32.768 tokens (modelo base) | SFT/instrucciones | Apache 2.0 (modelo base) | Pesos safetensors en HF |
| Qwen2.5-Coder-7B-Instruct | 7B | hasta 32.768 tokens (modelo base) | SFT/instrucciones | Apache 2.0 (modelo base) | Pesos safetensors en HF |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | 16.384 tokens | SFT/instrucciones | Licencia propia de DeepSeek | Pesos safetensors en HF |

La comparación con el modelo base es la más directa: este repositorio no aporta un modelo nuevo, sino una variante entrenada con RL cuyos pesos deben fusionarse antes de poder evaluarse frente al original. No hay datos de rendimiento que permitan afirmar mejoras sobre el modelo base.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base (Apache 2.0 en Qwen2.5-Coder-1.5B-Instruct).
- Los checkpoints están en formato FSDP crudo y no incluyen el optimizador; no sirven para reanudar el entrenamiento ni para inferencia directa sin fusión.
- No hay benchmarks ni métricas de calidad publicadas: se desconoce si el RL mejora, degrada o mantiene el rendimiento del modelo base.
- Riesgo de alucinación inherente a los modelos de 1.5B, especialmente en tareas de razonamiento complejo o código de gran escala.
- Sesgos: no documentados; se heredan los del corpus de preentrenamiento del modelo base.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado para este checkpoint.
- Configuración de RL muy específica (entropía 0.0, KL 0.001, 8 rollouts): los resultados pueden no generalizar a otras configuraciones.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El nombre del run incluye una fecha (20260620) posterior a la fecha de creación del repositorio (2026-12-09), lo que conviene verificar antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/parkjo/Qwen2.5-Coder-1.5B-Instruct_grpo_ppl_adv_rollout_8_ent_0.0_kl_True_0.001_20260620_063808
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Librería verl: https://github.com/volcengine/verl
