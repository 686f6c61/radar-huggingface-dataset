# Zituo/latent-generative-solver

## Resumen

Latent Generative Solver (LGS) es un modelo de simulación física basada en aprendizaje profundo desarrollado por Zituo Chen y Sili Deng (MIT), presentado en el artículo arXiv:2602.11229. Resuelve el problema de la predicción a largo plazo de ecuaciones en derivadas parciales (PDE) 2D mediante un enfoque generativo en espacio latente, en lugar de la integración numérica directa o los surrogate models clásicos. Es relevante porque unifica doce familias de PDE en un único manifold latente compartido, lo que permite generalizar entre sistemas físicos distintos con un solo par de modelos preentrenados.

La arquitectura acopla dos componentes: un VAE físico (PhyVAE-Large, 249,16 M de parámetros) que comprime estados de 3×128×128 a un latente de 16×16×16, y un transformer piramidal con flow forcing (PFlowFT-Small, 138,09 M de parámetros, 768 dimensiones, 12 capas y 12 cabezas) que predice el siguiente estado latente mediante flow matching con ruido de entrada sobre un historial de cuatro frames.

El modelo se distribuye como checkpoints de pesos en float32 (safetensors) con licencia MIT, orientado a investigación en scientific machine learning y como punto de partida para fine-tuning en nuevos sistemas de PDE 2D. Requiere GPU CUDA con flash-attn para la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VAE físico (PhyVAE) + transformer piramidal con flow forcing (PFlowFT) |
| Parámetros totales | 249,16 M (PhyVAE-Large) + 138,09 M (PFlowFT-Small) + 4,19 M de buffers posicionales fijos |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | historial de 4 frames, agrupados a resoluciones 2/4/8/16 |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) + config.json |

## Arquitectura y entrenamiento

PhyVAE es un KL-VAE entrenado sobre el corpus unificado c3p128 con peso KL de 1e-3, optimizador AdamW, schedule coseno y precisión bf16. Mapea estados de doce familias de PDE (3 canales, 128×128) a un manifold latente físico compartido de 16×16×16, lo que permite que un único modelo generativo opere sobre sistemas físicos heterogéneos. PFlowFT opera sobre los latentes congelados de PhyVAE: recibe un historial de cuatro frames agrupados a cuatro resoluciones (2/4/8/16) y predice el siguiente latente mediante flow matching con ruido de entrada, usando una transición release-manifold en la que cada predicción se decodifica y re-codifica antes de reincorporarse al historial.

El checkpoint `pflowft` (recomendado) se entrenó desde cero (semilla 3, 200k actualizaciones) y se refinó con fases de continuación agrupadas (180k actualizaciones adicionales) que incluyen reponderación de familias difíciles, una pérdida de rollout auto-condicionada de dos pasos, entrenamiento con endpoint limpio (p = 0,75) y una pérdida de flujo relativa. El checkpoint `pflowft_submission` corresponde a la versión original del artículo, con 20 NFE de Euler por paso. Ambos se entrenaron contra el mismo PhyVAE congelado (SHA-256 `ad2674f4…8e08`). Los datos provienen de FNO Navier-Stokes (FNO-v3/v4/v5), PDEArena (PA-NS, PA-NSC, PA-SWE), PDEBench (PB-CNSL, PB-CNSH, PB-SWE) y The Well (W-GS, W-AM, W-SWE, W-RB, W-SF, W-TR, W-VE), con partición 8:1:1.

## Capacidades

- Predicción del siguiente estado y rollout autorregresivo para 16 sistemas de PDE 2D a resolución 128².
- Simulación a largo plazo con degradación controlada del error (L2RE de 7,97 % a 1 paso y 41,07 % a 20 pasos con el checkpoint recomendado).
- Generalización entre familias de PDE mediante el manifold latente compartido (Navier-Stokes, shallow water, convección, reacción-difusión, entre otras).
- Inferencia con un único paso de Euler (1 NFE) en el checkpoint recomendado, frente a 20 NFE en la versión del artículo.
- Punto de partida preentrenado para adaptación (fine-tuning) a nuevos sistemas de PDE 2D.
- No soporta tool calling, agentes, razonamiento multi-paso lingüístico ni capacidades multilingües: es un modelo numérico, no un LLM.

## Casos de uso

- Predicción meteorológica y oceanográfica a corto plazo: el modelo puede hacer rollout autorregresivo sobre sistemas tipo shallow water (PA-SWE, PB-SWE, W-SWE) para pronosticar campos de altura de superficie con error L2RE inferior al 25 % a 10 pasos.
- Dinámica de fluidos computacional como surrogate: sustituir integradores numéricos costosos en simulaciones de Navier-Stokes (FNO-v3/v4/v5, PA-NS, PA-NSC) durante fases de diseño exploratorio, donde se requiere evaluar muchos escenarios con latencia baja.
- Estudio de convección y reacción-difusión: usar los checkpoints sobre PB-CNSL y PB-CNSH para explorar regímenes de convección natural con antelación a simulaciones de alta fidelidad.
- Investigación en scientific machine learning: servir como baseline reproducible para comparar nuevos surrogate models de PDE, dado que el harness de evaluación (`eval_rebuttal/dense_rollout.py`) y la partición de test están documentados.
- Fine-tuning en nuevos sistemas físicos: adaptar el par PhyVAE + PFlowFT a PDE 2D no incluidas en el corpus (por ejemplo, elasticidad o electromagnetismo) partiendo de pesos preentrenados y un manifold latente ya estructurado.
- Generación de datos sintéticos para entrenamiento: producir trayectorias plausibles de los 16 sistemas para aumentar datasets de modelos supervisados o para data augmentation en pipelines de asimilación.
- Prototipado rápido en notebooks de investigación: el paquete `lgs_hub` permite cargar y hacer rollout con pocas líneas de código en una GPU CUDA.

## Benchmarks y rendimiento

Error L2 relativo (L2RE, %, menor es mejor) sobre el split de test de los 16 sistemas, subconjunto sembrado del 10 % (semilla 0, primeros 32 lotes de 8 por sistema; 3.294 ventanas, 2.816 a 20 pasos), transición release-manifold y bf16. Medias ponderadas por muestra dentro de cada sistema y promediadas uniformemente entre sistemas.

| Checkpoint | Euler NFE por paso | 1 paso | 5 pasos | 10 pasos | 20 pasos |
|---|---|---|---|---|---|
| `pflowft` (recomendado) | 1 | 7,97 | 16,90 | 24,63 | 41,07 |
| `pflowft_submission` | 20 | 11,30 | 25,69 | 36,83 | 57,75 |

En validación (7.510 ventanas), el checkpoint `pflowft` obtuvo L2RE de 6,67 / 13,96 / 21,29 % a 1/5/10 pasos. El split de test se evaluó una sola vez, tras la selección en validación.

## Requisitos de hardware

- GPU CUDA con flash-attn obligatoria para la inferencia (requisito explícito de la model card).
- VRAM estimada: no disponible de forma oficial; por el tamaño de los pesos (≈ 387 M de parámetros en float32 más buffers) se estima un consumo en el rango de 2-4 GB para los pesos, más memoria de activaciones y del rollout autorregresivo.
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo, cabe en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3090/4090 de 24 GB) y en A100/H100.
- Despliegue: el paquete oficial `lgs_hub` (funciones `load_lgs` y `rollout`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el checkpoint recomendado reduce la inferencia a 1 NFE por paso frente a 20 NFE del checkpoint original, lo que supone una reducción de coste computacional de aproximadamente 20× por paso.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa de la categoría, los surrogate models neuronales clásicos (FNO, DeepONet) operan típicamente sobre una sola familia de PDE y no incorporan un manifold latente compartido ni flow matching generativo; sin embargo, no se dispone de cifras comparables en la información proporcionada para establecer una tabla rigurosa.

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| LGS (este modelo) | 387,25 M (dos componentes) | 4 frames | VAE latente + flow matching | MIT |
| FNO / DeepONet | no disponible | no disponible | Operador neuronal directo | no disponible |
| Otros surrogate models de PDE | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un solver de PDE de propósito general: las entradas deben seguir el layout de canales y la normalización del corpus c3p128.
- La precisión se degrada con la longitud del rollout (L2RE del 7,97 % a 1 paso hasta el 41,07 % a 20 pasos con el checkpoint recomendado).
- El rendimiento cae en sistemas fuera de las familias de entrenamiento y en resoluciones distintas de 128² sin fine-tuning.
- Las predicciones no garantizan la conservación de invariantes físicos (masa, energía, momento).
- Uso previsto exclusivamente de investigación; no se documenta validación para producción crítica.
- Sesgos conocidos: no disponibles; al ser un modelo numérico, los sesgos se manifestarían como desviaciones sistemáticas hacia las familias de PDE sobrerrepresentadas en el corpus.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de generar trayectorias físicamente plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías del autor.
- Requiere flash-attn y GPU CUDA; no se documenta soporte para CPU.

## Enlaces

- Hugging Face: https://huggingface.co/Zituo/latent-generative-solver
- Artículo arXiv: https://arxiv.org/abs/2602.11229
- Repositorio de código: https://github.com/chenzituo/latent-generative-solver
