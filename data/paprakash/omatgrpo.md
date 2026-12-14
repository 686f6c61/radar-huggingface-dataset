# paprakash/OMatGRPO

## Resumen

OMatGRPO es un conjunto de pesos y estructuras cristalinas generadas que acompaña al artículo "Reinforcement Learning on the Discrete Composition Channel of a Crystal Generator: Validated Gains and Reward Hacking" (arXiv:2610.03880). Lo desarrolla paprakash y se publica bajo licencia MIT. No es un modelo de lenguaje, sino un modelo generativo de materiales cristalinos (OMatG) afinado mediante aprendizaje por refuerzo (GRPO) sobre el canal discreto de composición, con el objetivo de mejorar la generación de estructuras cristalinas metastables, únicas y novedosas (mSUN).

El repositorio contiene los pesos en float32 de la red OMatG (73 tensores, 12.403.912 valores), un modelo previo ("prior") preentrenado en MP-20, siete ejecuciones de entrenamiento con 750 rollouts cada una y los conjuntos exactos de estructuras CIF evaluadas con LeMat-GenBench. La relevancia actual reside en que documenta tanto ganancias validadas como "reward hacking", un fenómeno poco estudiado en generación de materiales, y ofrece artefactos reproducibles para su análisis.

El modelo base OMatG emplea generación de novo con canales estocásticos de posición y red, y flow matching discreto enmascarado para las especies atómicas. El tamaño del repositorio es de 0,4 GB y no se dispone de información sobre longitud de contexto ni idiomas, al no tratarse de un modelo lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red OMatG (generador cristalino con canales estocásticos de posición y red, y flow matching discreto enmascarado para especies) |
| Parametros totales | 12.403.912 valores en 73 tensores (float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT para los pesos |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es OMatG, un generador de estructuras cristalinas de novo que combina canales estocásticos para la posición y la red cristalina con un flow matching discreto enmascarado para las especies atómicas. El modelo "prior" del repositorio es un OMatG propio de los autores, preentrenado en MP-20, y sirve como referencia KL para todas las ejecuciones de refuerzo. No se trata de ninguno de los modelos publicados por los autores originales de OMatG.

El ajuste se realiza con GRPO sobre el canal discreto de composición, con semilla 0, 4 grupos de 16 estructuras por rollout y 750 rollouts por ejecución. Se documentan siete variantes: OMatGRPO (arityguard_creatrelax), discovery (canonical_creatrelax), penalty routing (sparseworst_creatrelax), sus versiones previas a creatividad (arityguard, canonical, sparseworst) y un control de composición congelada (frozen_control). No se registraron el hardware, el tiempo de pared ni la semilla del preentrenamiento. Las estructuras se generaron con 2.500 estructuras por conjunto, muestreador consistente (64 puntos temporales, ruido de especies 0), semilla 42, trozos de 100, relajación con FIRE y UMA `uma-s-1p2` incluyendo la celda (tolerancia de fuerza 0,05 eV/Å, máximo 500 pasos) y guardas de celda y especies enmascaradas antes y después de la relajación.

## Capacidades

- Generación de estructuras cristalinas de novo con composición y red variables.
- Modelado del canal discreto de composición mediante flow matching enmascarado.
- Optimización por refuerzo (GRPO) orientada a métricas de estabilidad y novedad (mSUN).
- Producción de conjuntos de estructuras relajadas en formato CIF listas para evaluación con LeMat-GenBench.
- Control experimental mediante variantes congeladas y enrutado de penalizaciones para estudiar reward hacking.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Descubrimiento de materiales metastables: el modelo genera estructuras candidatas que LeMat-GenBench puntúa con mSUN, permitiendo filtrar composiciones prometedoras antes de cálculos DFT costosos.
- Estudio de reward hacking en RL para materiales: las variantes congelada y de enrutado de penalizaciones permiten comparar cómo el refuerzo degrada o mejora la diversidad estructural.
- Reproducción de experimentos: los pesos y configuraciones por ejecución (`resolved_config.json`) permiten replicar exactamente los resultados del artículo.
- Evaluación de generadores cristalinos: los conjuntos CIF sirven como referencia para comparar nuevos modelos con la línea base prior y best-of-N.
- Análisis de estabilidad con ensemble de MLIP: las estructuras se puntúan con ORB, MACE y UMA, útil para calibrar potenciales interatómicos.
- Docencia e investigación en generación generativa discreta: el código y los artefactos ilustran el flujo completo de preentrenamiento, RL y validación con hull convexo.

## Benchmarks y rendimiento

Los resultados publicados corresponden a mSUN (estructuras metastables, únicas y novedosas) medido con LeMat-GenBench en el preset `comprehensive_multi_mlip_hull`, commit `58e6eae3e4a6c87c22171cf069123ecc4e2fa7e6`.

| Conjunto | CIFs | mSUN |
|---|---|---|
| R0 (prior) | 2497 | 336 |
| bestofn48k_top2500 | 2500 | 192 |
| frozen_control | 2495 | 245 |
| canonical | 2490 | 1063 |
| canonical_creatrelax | 2463 | 939 |
| sparseworst | 2494 | 789 |
| sparseworst_creatrelax | 2495 | 841 |
| arityguard | 2486 | 982 |
| arityguard_creatrelax (OMatGRPO) | 2485 | 1138 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; los pesos ocupan aproximadamente 50 MB en float32 (12,4 M de parámetros), por lo que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información; la generación y relajación con UMA requieren recursos adicionales no cuantificados.
- Cabe en GPU consumer: sí, los pesos del modelo son de tamaño reducido; la relajación con potenciales MLIP puede requerir más memoria.
- Opciones de despliegue: el código del repositorio GitHub (https://github.com/paprakash/OMatGRPO) con `scripts/download_assets.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | mSUN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMatGRPO (arityguard_creatrelax) | 12,4 M | no aplica | 1138 | MIT | Hugging Face |
| OMatG prior (R0) | 12,4 M | no aplica | 336 | MIT (pesos del repo) | Hugging Face |
| best-of-N sobre prior | 12,4 M | no aplica | 192 | MIT | Hugging Face |
| Modelos OMatG originales | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es lingüístico: no genera texto, código ni mantiene conversaciones.
- El prior es un OMatG propio de los autores, no uno de los modelos oficiales de OMatG, lo que limita la comparabilidad directa.
- No se registraron hardware, tiempo de pared ni semilla del preentrenamiento, lo que dificulta la reproducibilidad completa.
- Las estructuras derivan de UMA (`facebook/UMA`), con su propia licencia, y de un modelo entrenado en MP-20 (Materials Project, CC BY 4.0).
- Los valores de E_hull usan el hull convexo LeMat-Bulk-MLIP-Hull, que no se incluye en el repositorio.
- LeMat-GenBench descarta CIFs no parseables por pymatgen, por lo que el recuento puede ser inferior al número de ficheros.
- El fenómeno de reward hacking documentado implica que las métricas de recompensa pueden no correlacionar con utilidad real; conviene validar con DFT antes de uso en producción.
- No se dispone de información sobre sesgos, alucinación o restricciones comerciales más allá de la licencia MIT de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/paprakash/OMatGRPO
- Repositorio de código: https://github.com/paprakash/OMatGRPO
- Artículo: https://arxiv.org/abs/2610.03880
- MP-20 (Xie et al., 2021): https://arxiv.org/abs/2110.06197
- Materials Project (Jain et al., 2013): https://doi.org/10.1063/1.4812323
- LeMat-Bulk-MLIP-Hull: https://huggingface.co/datasets/LeMaterial/LeMat-Bulk-MLIP-Hull
- UMA: https://huggingface.co/facebook/UMA
- Referencia adicional citada en tags: https://arxiv.org/abs/2502.02582
