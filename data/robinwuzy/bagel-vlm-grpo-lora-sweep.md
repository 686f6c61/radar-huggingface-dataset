# robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep

## Resumen

BAGEL-VLM GRPO LoRA Rank Sweep es una colección de adaptadores LoRA entrenados sobre el modelo multimodal ByteDance-Seed/BAGEL-7B-MoT. El autor, robinwuzy, publica en este repositorio una barrida sistemática de hiperparámetros de ajuste fino con GRPO (Group Relative Policy Optimization), orientada a mejorar la generación de imágenes condicionada por texto dentro del pipeline multimodal de BAGEL. No se trata de un modelo base nuevo, sino de un conjunto de snapshots de adaptadores que documentan experimentos reproducibles con distintas configuraciones de `beta_kl`, rangos de timestep (`t_range`) y objetivos de LoRA.

El modelo base, BAGEL-7B-MoT, es una arquitectura multimodal de tipo Mixture-of-Transformers con aproximadamente 7.000 millones de parámetros, capaz de comprender y generar imágenes además de texto. Este repositorio concreto se centra en el ajuste fino del comportamiento generativo mediante aprendizaje por refuerzo, evaluado con GenEval, un benchmark de fidelidad texto-imagen. La relevancia actual reside en que documenta de forma abierta una receta de RLHF/GRPO sobre un modelo multimodal de pesos abiertos, con resultados estadísticos pareados y manifiestos de hashes para reproducibilidad.

El repositorio tiene un tamaño de 6,0 GB y contiene múltiples generaciones de experimentos (step4, step4c, step4d, step4e, step4f), cada una con snapshots intermedios y finales. La licencia es Apache 2.0 y la librería declarada es `bagel`. No dispone de descargas ni likes en el momento de la consulta, y la model card está redactada principalmente en inglés con terminología técnica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre BAGEL-7B-MoT (Mixture-of-Transformers multimodal) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base tiene ~7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 mencionado en la evaluación (GenEval a 50 pasos, NF4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA de rango 16 aplicados sobre el modelo base BAGEL-7B-MoT. Según la model card, los objetivos de LoRA configurados son `attn_mlp_und_gen`, lo que implica que se adaptan las capas de atención, las capas MLP y los módulos del decodificador generativo (und = understanding, gen = generation). Cada experimento entrena 784 tensores LoRA más 9 tensores de reconstrucción, sumando 793 tensores entrenados. El entrenamiento se realiza con GRPO, con un coeficiente de divergencia KL (`beta_kl`) que se barre entre 2e-4 y 2e-6, y con `alpha_sim_loss=1.0` y `pass2_stop_grad_caption=True`.

Los experimentos se ejecutaron en configuraciones de 2 nodos (16 GPU) con `grad_accum_steps=48` y `total_steps=312`. Se comparan dos rangos de timestep: `t_range=[0.98, 1.0]` (Step-4e) y `t_range=[0.0, 1.0]` (Step-4f), lo que sugiere que el ajuste se aplica sobre el proceso de difusión del decodificador de imágenes. La model card documenta snapshots intermedios en los pasos 200 y 250, además del snapshot final en el paso 312, y proporciona manifiestos JSON con hashes para verificar la identidad de cada snapshot. No se detalla la composición del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Generación de imágenes condicionada por texto, evaluada mediante GenEval con 553 prompts y 4 imágenes por prompt.
- Comprensión multimodal heredada del modelo base BAGEL-7B-MoT (visión y lenguaje).
- Ajuste fino mediante GRPO con control explícito de la divergencia KL respecto al modelo de referencia.
- Adaptadores LoRA de rango 16 sobre atención, MLP y módulos generativos, lo que permite cargar y descargar el ajuste sin modificar los pesos base.
- Snapshots intermedios y finales para estudiar la evolución del entrenamiento (pasos 200, 250 y 312).
- Evaluación reproducible con resultados por imagen en formato JSONL.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en RLHF para modelos multimodales: el repositorio ofrece una receta completa de GRPO con barrido de `beta_kl` y `t_range`, útil para reproducir y comparar curvas de entrenamiento en generación de imágenes.
- Mejora de fidelidad texto-imagen en producción: los adaptadores `step4e_kl2e4_step312` logran un +1,71 puntos en GenEval respecto al base, lo que puede aplicarse a sistemas de generación de ilustraciones o material gráfico donde el cumplimiento del prompt es crítico.
- Estudio de estabilidad del entrenamiento: la comparación entre `beta_kl=2e-4` y `2e-6` permite analizar el equilibrio entre exploración y deriva respecto al modelo de referencia en políticas de generación.
- Evaluación comparativa de checkpoints: los snapshots en los pasos 200, 250 y 312 permiten medir la maduración del ajuste y decidir en qué punto detener el entrenamiento en función del coste computacional.
- Integración en pipelines de investigación con Hugging Face: al ser adaptadores safetensors sobre un modelo base público, se pueden cargar con la librería `bagel` y combinarse con el modelo base para experimentos de ablación.
- Auditoría de reproducibilidad: los manifiestos con hashes y los JSONL de resultados por imagen facilitan la verificación independiente de los números reportados en la model card.

## Benchmarks y rendimiento

Resultados de GenEval a 50 pasos de difusión, con 2.212 imágenes por modelo (553 prompts × 4 imágenes), cuantización NF4 y evaluadores Mask2Former + OpenCLIP ViT-L-14:

| Modelo | GenEval overall (50 pasos) | Delta vs base (IC 95% pareado) |
|---|---:|---:|
| `base` | 73,46 (1601/2212) | — |
| `step4d_kl002_step312` | 73,67 (1608/2212) | +0,21 [-0,83, +1,26] |
| `step4d_kl2e4_step312` | 74,60 (1627/2212) | +1,14 [-0,15, +2,37] |
| `step4e_kl2e4_step312` | 75,17 (1639/2212) | +1,71 [+0,26, +3,16] |
| `step4e_kl2e6_step312` | 74,93 (1634/2212) | +1,47 [-0,12, +3,04] |

Solo la configuración `step4e_kl2e4_step312` presenta un intervalo de confianza del 95% que excluye el cero, lo que indica una mejora estadísticamente significativa frente al modelo base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base BAGEL-7B-MoT requiere típicamente entre 14 y 16 GB en FP16 y alrededor de 6-8 GB en cuantización NF4, a lo que se suman los adaptadores LoRA (rango 16, tamaño reducido).
- GPU recomendadas: el entrenamiento se realizó en configuraciones de 2 nodos con 16 GPU en total, lo que sugiere GPUs de clase A100 o H100 para el ajuste. Para inferencia, una RTX 4090 (24 GB) o A100 (40/80 GB) es adecuada según la cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y GPUs con 16 GB o más en cuantización NF4, aunque no se confirma en la información disponible.
- Opciones de despliegue: la librería declarada es `bagel`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponibles. La evaluación se realizó con 50 pasos de difusión y cuantización NF4, pero no se reportan tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GenEval (50 pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-VLM GRPO LoRA (step4e_kl2e4) | LoRA sobre ~7B | no disponible | 75,17 | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT (base) | ~7B | no disponible | 73,46 | Apache 2.0 | Hugging Face |
| Alternativas multimodales de generación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a las variantes del propio repositorio.

## Limitaciones y advertencias

- El repositorio contiene adaptadores LoRA, no un modelo autónomo: requiere cargar el modelo base ByteDance-Seed/BAGEL-7B-MoT para funcionar.
- La mejora en GenEval es modesta (+1,71 puntos) y solo una configuración alcanza significación estadística; no debe interpretarse como una mejora generalizada en todas las capacidades multimodales.
- La evaluación se limita a GenEval con 50 pasos de difusión y cuantización NF4; no se reportan métricas de comprensión, OCR, razonamiento visual ni otros benchmarks estándar.
- No se documentan sesgos conocidos, pero al heredar el modelo base, es previsible que arrastre los sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinación visual y de generación de imágenes que no cumplan el prompt en casos complejos, especialmente fuera de la distribución de GenEval.
- No se especifican los idiomas soportados; la model card está en inglés y no hay evidencia de capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, y la model card está en evolución (actualizaciones de diciembre de 2026), por lo que la estabilidad de los snapshots publicados debe verificarse con los manifiestos de hashes.
- No se documentan límites de contexto ni requisitos de memoria para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Receta Step-4f: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/step4f_0453003/README.md
- Manifiesto Step-4f: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/step4f_0453003/manifest.json
- Receta Step-4e: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/step4e_0a1d8e6/README.md
- Manifiesto Step-4e: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/step4e_0a1d8e6/manifest.json
- Resultados GenEval: https://huggingface.co/robinwuzy/BAGEL-VLM-GRPO-LoRA-Sweep/tree/main/eval_results/geneval_steps50_5ff74fb/README.md
