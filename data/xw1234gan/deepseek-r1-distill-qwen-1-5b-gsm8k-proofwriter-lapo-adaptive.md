# xw1234gan/deepseek-r1-distill-qwen-1.5b-gsm8k-proofwriter-lapo-adaptive

## Resumen

`deepseek-r1-distill-qwen-1.5b-gsm8k-proofwriter-lapo-adaptive` es un adaptador LoRA entrenado por el usuario xw1234gan sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` (revisión `ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562`). El adaptador se ha obtenido mediante LAPO (un método de optimización de política con mezcla adaptativa de tareas) sobre dos conjuntos de datos: GSM8K (problemas matemáticos de primaria) y ProofWriter OWA con profundidad 5 (razonamiento lógico con mundo abierto).

El modelo base es un transformer decoder-only de 1.500 millones de parámetros, destilado de DeepSeek-R1 sobre Qwen2.5-1.5B, especializado en razonamiento paso a paso con etiquetas think. El adaptador resultante está pensado para evaluar cómo LAPO equilibra dos dominios de razonamiento (matemáticas y lógica) sin degradar el rendimiento en ninguno de ellos.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026. El repositorio ocupa 0,4 GB e incluye los subdirectorios `actor/` (adaptador entrenado pi_theta) y `reference/` (referencia SFT congelada), además de `experiment_manifest.json` y `policy.json`. No es un modelo listo para producción: es un experimento reproducible de entrenamiento con RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B destilado de DeepSeek-R1); adaptador LoRA sobre el modelo base |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA añade un número no disponible de parámetros (rango 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-1.5B, no confirmada aquí) |
| Tipos de cuantizacion | No disponible (el entrenamiento usó bfloat16, sin cuantización) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA; el modelo base no está incluido) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1,5B parámetros destilado de DeepSeek-R1 sobre Qwen2.5-1.5B. El adaptador se entrena con LAPO (método de optimización de política con mezcla adaptativa de tareas), configurado con LoRA de rango 16, alpha 32, dropout 0 y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El backbone está congelado (`backbone_frozen=true`) y la referencia SFT también (`reference_frozen=true`).

La configuración de entrenamiento usa AdamW con learning rate 1e-5, betas 0.9-0.95, epsilon 1e-8, weight decay 0, gradient clipping desactivado, gradient checkpointing activado y precisión bfloat16. El batch efectivo es de 256, con group size 4, 20 pasos externos, 80 actualizaciones de optimizador, 256 prompts por paso externo y 128 pasos de acumulación de gradiente. El controlador de mezcla usa alpha_min 0.05, alpha_max 0.95, temperatura 0.25, update rate 0.5 y 50 preguntas por tarea. El orden de prompts alterna GSM8K y ProofWriter en orden nativo filtrado, con pesos 0.5/0.5 tanto en RL como en evaluación. La generación de rollouts usa temperatura 1.0, y la evaluación greedy usa temperatura 0.0 con hasta 512 tokens nuevos y EOS 151643. La evaluación muestreada usa k=4, temperatura 1.0 y semilla base 1000042. Se guardan checkpoints al 25, 50, 75 y 100 por ciento. El entrenamiento se ejecutó con 1 GPU asignada, semilla 42, sin chat template, sin truncación y sin tf32.

## Capacidades

- Generación de texto y razonamiento paso a paso con etiquetas think (heredado del modelo base DeepSeek-R1-Distill-Qwen-1.5B).
- Resolución de problemas matemáticos de primaria (GSM8K) mediante cadenas de razonamiento.
- Razonamiento lógico de mundo abierto con profundidad 5 (ProofWriter OWA), incluyendo deducción multi-paso.
- Capacidad de alternar entre dos dominios de razonamiento gracias al controlador de mezcla adaptativo de LAPO.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas.

## Casos de uso

- Evaluación de algoritmos de RL multi-dominio: el adaptador sirve como artefacto reproducible para comparar LAPO frente a otras estrategias de mezcla de tareas en un modelo de 1,5B, gracias a la configuración completa registrada en `experiment_manifest.json` y `policy.json`.
- Investigación en destilación de razonamiento: permite estudiar cómo un modelo destilado de R1 de 1,5B mantiene capacidades de razonamiento matemático y lógico tras un ajuste LoRA con RL, cargando `actor/` sobre el base fijado.
- Benchmarking de razonamiento matemático en entornos con recursos limitados: el tamaño de 1,5B permite ejecutar evaluaciones GSM8K en una única GPU consumer, útil para validar pipelines de evaluación antes de escalar a modelos mayores.
- Análisis de equilibrio entre tareas (task interference): al entrenar simultáneamente sobre GSM8K y ProofWriter con pesos 0.5/0.5, el adaptador permite medir si el ajuste en un dominio degrada el otro, comparando las métricas de evaluación greedy y muestreada (k=4).
- Reproducción de experimentos de RL: la configuración detallada (semilla 42, 20 pasos externos, 80 actualizaciones, group size 4) permite reproducir el entrenamiento en un entorno con una sola GPU.
- Estudio de adaptadores LoRA en modelos de razonamiento: el par `actor/` y `reference/` facilita analizar la diferencia entre la política entrenada y la referencia SFT congelada, sin necesidad de fusionar los adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que se realizaron evaluaciones greedy y muestreadas (k=4) sobre GSM8K y ProofWriter con pesos 0.5/0.5, pero no se incluyen los valores numéricos obtenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 1,5B en bfloat16, la inferencia requiere aproximadamente 3-4 GB de VRAM para los pesos, más la memoria de la caché KV; el adaptador LoRA añade una cantidad mínima.
- GPU recomendadas: no especificadas en la información. El entrenamiento se realizó con 1 GPU asignada (modelo no especificado) y batch efectivo de 256 con gradient checkpointing, lo que sugiere una GPU de gama alta o profesional.
- Compatibilidad con GPU consumer: no confirmada en la información; por el tamaño del modelo base (1,5B) es plausible en GPUs consumer con suficiente VRAM, pero no hay datos en la ficha.
- Opciones de despliegue: no disponibles en la información. El adaptador debe cargarse sobre el modelo base fijado (revisión `ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562`) usando el subdirectorio `actor/`; no se debe fusionar el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-r1-distill-qwen-1.5b-gsm8k-proofwriter-lapo-adaptive | 1,5B (base) + LoRA | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| Qwen2.5-1.5B | 1,5B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto de investigación: 0 descargas y 0 likes; no hay evidencia de validación externa ni de uso en producción.
- El adaptador no contiene el modelo base: es obligatorio cargarlo sobre `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` en la revisión exacta `ad9f0ae0864d7fbcd1cd905e3c6c5b069cc8b562`.
- No se deben fusionar los adaptadores `actor/` y `reference/`; la política debe reconstruirse con `policy.json` y sus ajustes de mezcla de logits.
- El subdirectorio `reference/` es la referencia SFT congelada, no la política entrenada pi_theta; usar `actor/` para inferencia solo del actor.
- Licencia no disponible: el uso comercial queda sujeto a las licencias y restricciones originales del modelo base y de los datasets (GSM8K y ProofWriter), que no se detallan en la información.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación no evaluado en la información proporcionada; el modelo base es de 1,5B, con capacidad limitada en comparación con modelos mayores.
- Sesgos conocidos no documentados en la información disponible.
- La evaluación se realizó con pesos 0.5/0.5 sobre dos tareas; el rendimiento fuera de GSM8K y ProofWriter OWA depth-5 no está caracterizado.
- El entrenamiento usó 1 época y 80 actualizaciones de optimizador; el ajuste puede ser limitado.

## Enlaces

- Hugging Face: https://huggingface.co/xw1234gan/deepseek-r1-distill-qwen-1.5b-gsm8k-proofwriter-lapo-adaptive
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Run de W&B: https://wandb.ai/xigan-uc-san-diego/lapo-lora/runs/e2022103ecefa2abd6fa2576c65ee89fdcc74ed31f786f092dfb207462656676-a01
