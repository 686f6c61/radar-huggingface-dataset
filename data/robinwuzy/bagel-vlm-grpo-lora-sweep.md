# robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep

## Resumen

BAGEL-VLM-GRPO-LoRA-Sweep es un repositorio de adaptadores LoRA sobre el modelo base ByteDance-Seed/BAGEL-7B-MoT, un modelo multimodal de tipo mixture-of-transformers (MoT) de 7.000 millones de parámetros. El autor, robinwuzy, publica aquí los resultados de una batería de experimentos de ajuste fino con GRPO (Group Relative Policy Optimization) aplicado a la generación de imagen y texto, comparando distintas configuraciones de rango LoRA, objetivos de ataque de los adaptadores y regularización KL.

El repositorio no es un modelo independiente, sino una colección versionada de snapshots de checkpoints (pasos 200, 250 y final 312) organizados por experimento (`finetune_tbeta_3af0bde`, `finetune_bebf870`, `step4f_0453003`, etc.). Cada experimento contrasta variantes como `und` (adaptadores sobre `attn_mlp_und`, sin pérdida de similitud) y `und_gen` (con `alpha_sim_loss=1.0`), lo que permite estudiar empíricamente cómo afecta el diseño del adaptador LoRA al rendimiento tras RL.

Es relevante ahora porque documenta recetas reproducibles de GRPO sobre un modelo multimodal de código abierto con licencia Apache 2.0, incluyendo detalles del forward bidireccional en dos etapas de BAGEL, el esquema de ruido Beta(6.456, 1) y las métricas de validación asociadas (GenEval, entre otras). Su utilidad principal es como referencia metodológica y como base para investigaciones de RLHF/GRPO multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal sobre BAGEL-7B-MoT; adaptadores LoRA (rango 16) |
| Parametros totales | 7B en el modelo base; adaptadores LoRA rango 16 (392 a 784 tensores LoRA segun configuracion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base ByteDance-Seed/BAGEL-7B-MoT emplea una arquitectura MoT (mixture-of-transformers) que unifica comprensión y generación multimodal en un mismo backbone. Sobre él se aplican adaptadores LoRA de rango 16 en distintos conjuntos de módulos: `attn_mlp_und` (392 tensores LoRA) o `attn_mlp_und_gen` (784 tensores LoRA más 9 tensores de la cabeza de imagen, 793 tensores entrenados en total).

El ajuste fino se realizó con GRPO en configuraciones de 2 nodos (16 GPU), con `grad_accum_steps=48`, 312 pasos totales y `reward_num_noise=4`, `apply_top_p=True`, `score_stop=True`. Se comparan variantes con `beta_kl=2e-4` y `2e-6`, rangos temporales `t_range=[0,1]` o esquema de ruido `t_beta=[6.456, 1.0]`, y `alpha_sim_loss=0.0` frente a `1.0`. El forward de Pass-2 se corrigió para ser bidireccional y en dos etapas (`pass2_bagel_forward=True`), con `pass2_stop_grad_caption=True` en la variante Step-4f.

## Capacidades

- Generación de imagen a partir de texto y edición de imagen condicionada (heredadas de BAGEL-7B-MoT).
- Comprensión visual y respuesta a consultas sobre imágenes (pipeline multimodal del base).
- Generación de texto y razonamiento intercalado con generación visual.
- Ajuste guiado por recompensa (GRPO) orientado a mejorar la alineación de las salidas generadas.
- Adaptadores LoRA acoplables y desacoplables sobre el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.

## Casos de uso

- Investigación en RL multimodal: emplear los snapshots como puntos de comparación para estudiar el efecto de `beta_kl`, rango LoRA y pérdida de similitud en el rendimiento tras GRPO, usando los manifiestos y README de cada experimento como referencia reproducible.
- Evaluación de generación de imagen alineada: cargar los checkpoints `finetune_tbeta_3af0bde/und_gen/step_000312_final` y medir métricas como GenEval frente al modelo base para cuantificar la mejora introducida por el ajuste GRPO.
- Desarrollo de adaptadores LoRA para tareas visuales específicas: partir de la receta `attn_mlp_und_gen` con rango 16 como plantilla para entrenar adaptadores propios sobre BAGEL-7B-MoT.
- Estudio de estabilidad del entrenamiento con KL: comparar `kl2e4` frente a `kl2e6` en `step4f_0453003` para analizar el compromiso entre deriva de política y calidad de generación.
- Integración en pipelines de generación de imagen condicionada: usar los snapshots finales en entornos de investigación que ya sirven BAGEL-7B-MoT, sustituyendo los pesos del adaptador sin modificar la infraestructura.
- Reproducibilidad experimental: validar los hashes y manifiestos (`manifest.json`) de cada experimento para replicar exactamente las condiciones de entrenamiento en nuevos clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona directorios de evaluación (`eval_results/geneval_steps50_5ff74fb/`) y enlaces a W&B en los manifiestos, pero no se incluyen cifras concretas en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base de 7B en precisión completa (BF16): aproximadamente 14-16 GB solo para pesos, más memoria para activaciones y el módulo de generación de imagen.
- Entrenamiento LoRA documentado en configuraciones de 2 nodos con 16 GPU en total, con `grad_accum_steps=48`.
- GPU recomendadas para entrenamiento: nodos con GPU de alta memoria tipo A100/H100 (no se especifica el modelo exacto en la información).
- Cabida en GPU consumer: no confirmada en la información; un modelo de 7B en BF16 no cabe en RTX 4090 (24 GB) con el módulo de imagen completo, aunque cuantizaciones del base podrían permitirlo (no documentadas aquí).
- Opciones de despliegue: el modelo usa la librería `bagel`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BAGEL-VLM-GRPO-LoRA-Sweep (este) | 7B base + LoRA r16 | no disponible | Apache 2.0 | Adaptadores GRPO sobre BAGEL-7B-MoT; snapshots versionados |
| ByteDance-Seed/BAGEL-7B-MoT | 7B | no disponible | Apache 2.0 | Modelo base multimodal MoT sin adaptadores |
| Otros modelos multimodales 7B (p. ej. Qwen2.5-VL-7B, LLaVA) | ~7B | variable | variable | no disponible en la información proporcionada |

## Limitaciones y advertencias

- El repositorio contiene múltiples experimentos y snapshots con configuraciones distintas; no hay un único checkpoint "canónico" y elegir mal la variante puede degradar el rendimiento.
- Los resultados de entrenamiento se realizaron en 2 nodos con 16 GPU; reproducir el ajuste GRPO completo exige infraestructura equivalente.
- La model card no documenta idiomas soportados ni evaluación multilingüe.
- No se publican cifras de benchmarks ni de latencia; las afirmaciones sobre mejora tras GRPO deben validarse con el directorio `eval_results` y los manifiestos referenciados.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; aplican los del modelo base BAGEL-7B-MoT.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales según su propia model card (no detalladas aquí).
- El repositorio ocupa 8,2 GB por la acumulación de snapshots; descargar solo los directorios relevantes.
- La fecha de creación (2026-10-22) y los detalles de Pass-2 corregido indican que algunas variantes son revisiones posteriores; comprobar `manifest.json` antes de usar un snapshot.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- README del experimento `finetune_tbeta_3af0bde`: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/blob/main/finetune_tbeta_3af0bde/README.md
- Manifiesto de `finetune_bebf870`: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/blob/main/finetune_bebf870/manifest.json
- README de `step4f_0453003`: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/blob/main/step4f_0453003/README.md
