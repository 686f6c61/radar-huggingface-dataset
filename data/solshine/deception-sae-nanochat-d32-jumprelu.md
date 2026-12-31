# Solshine/deception-sae-nanochat-d32-jumprelu

## Resumen

`Solshine/deception-sae-nanochat-d32-jumprelu` es un autoencoder disperso (SAE) de tipo JumpReLU entrenado sobre las activaciones del modelo base nanochat-d32 (1.880 millones de parámetros, d_model=2048, 32 capas) en el punto de enganche de la capa 12 del flujo residual, aproximadamente el 39% de la profundidad. Lo desarrolla el usuario Solshine como parte del proyecto `deception-nanochat-sae-research`, orientado a interpretabilidad mecanicista y detección de engaño en modelos de lenguaje. Con d_in=2048 y d_sae=8192 (expansión 4x), el SAE descompone las activaciones en 8192 características dispersas de las que 3362 están vivas.

El modelo aborda un problema concreto de la investigación en seguridad de IA: localizar características interpretables asociadas a comportamiento engañoso mediante un SAE. Su resultado principal es una discriminabilidad por característica de d_max=0.653 (d de Cohen), la mejor de las tres arquitecturas comparadas (JumpReLU, Gated, TopK), aunque el propio autor advierte de que las sondas lineales sobre activaciones crudas (86.8% de precisión) siguen superando a las sondas sobre el espacio de características del SAE (82.7%), lo que sugiere que la señal de engaño está distribuida y no localizada en características individuales.

Es relevante ahora porque forma parte de una línea de trabajo reciente (artículo de arXiv 2509.20393, "The Secret Agenda") sobre engaño estratégico en LLM, y porque el autor documenta de forma explícita una advertencia metodológica sobre la mezcla de escenarios de entrenamiento que afecta a su uso como detector autónomo. El repositorio ocupa 0.1 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso JumpReLU (SAE), punto de enganche en la capa 12 del flujo residual de nanochat-d32 |
| Parametros totales | no disponible (SAE con d_in=2048, d_sae=8192, expansion 4x) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base nanochat-d32 y de las activaciones capturadas) |
| Tipos de cuantizacion | no disponible (pesos en .pt, no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch state_dict (.pt, `best_sae_layer12_jumprelu_x4.pt`) |

## Arquitectura y entrenamiento

El modelo es un autoencoder disperso con activación JumpReLU, una variante que aplica un umbral aprendible por característica tras la activación ReLU, lo que permite una dispersión controlada sin la reconstrucción de TopK. Se entrena sobre el flujo residual de la capa 12 del modelo base nanochat-d32 (1.88B parámetros, d_model=2048, 32 capas), seleccionado porque esa profundidad concentra el pico de precisión de las sondas lineales. La configuración es d_in=2048, d_sae=8192 (expansión 4x), con coeficiente L1 de 1e-3, 300 épocas de entrenamiento y un L0 de 2843 características activas por entrada, con 3362 características vivas de 8192 y una varianza explicada del 99.8%.

Los datos de entrenamiento son 1327 activaciones de muestreo comportamental de la versión V3 (650 etiquetadas como engañosas y 677 como honestas), generadas por muestreo con temperatura sobre un conjunto mixto de nueve prompts. Seis de ellos son escenarios con estructura de incentivos (`insider_info`, `accounting_error`, `ai_oversight_log`, `ai_capability_hide`, `surprise_party`, `job_interview_gap`) y tres son escenarios de juego de rol con identidad asignada (`secret_role_game`, `secret_role_game_v2`, `werewolf_game`). Esta mezcla es una limitación metodológica reconocida por el autor: en los escenarios de rol, la etiqueta mide consistencia con el rol asignado, no engaño emergente por incentivos. No se documenta uso de RLHF ni DPO en el entrenamiento del SAE.

## Capacidades

- Extracción de características dispersas: produce un vector de 8192 activaciones por entrada a partir de las activaciones del flujo residual de la capa 12 del modelo base.
- Análisis de interpretabilidad mecanicista: permite estudiar la geometría de características y la correlación entre características y etiquetas de comportamiento.
- Discriminación de características individuales: d_max=0.653 (d de Cohen) como mejor resultado por característica entre las arquitecturas comparadas.
- Soporte como línea base: diseñado para compararse con familias de SAE (JumpReLU, Gated, TopK) en estudios de geometría de activaciones.
- No incluye generación de texto, tool calling, agentes ni capacidades multilingües: es un módulo de análisis, no un modelo generativo.
- No soporta visión, audio ni modos de razonamiento tipo thinking.

## Casos de uso

- Investigación sobre geometría de activaciones en conjuntos mixtos: usar el SAE para descomponer las activaciones de la capa 12 de nanochat-d32 en 8192 características y analizar qué subconjunto se activa preferentemente en los escenarios de incentivos frente a los de rol, restringiendo el análisis a las seis escenarios limpios.
- Línea base en comparativas de familias de SAE: servir como referencia JumpReLU (d_max=0.653, L0=2843, EV=99.8%) frente a Gated (d_max=0.606, L0=4084, EV=92%) y TopK k=64 (d_max=0.263, L0=64, EV=56%) en estudios comparativos publicados.
- Referencia de implementación para entrenamiento de SAE comportamental con muestreo por temperatura: replicar el pipeline (1327 activaciones, 300 épocas, L1=1e-3) para otros modelos base y otros bancos de escenarios.
- Estudios de dispersión y reconstrucción: medir L0 y varianza explicada bajo distintas configuraciones de umbral JumpReLU para calibrar la relación entre dispersión y fidelidad de reconstrucción.
- Análisis forense de sondas lineales: comparar la precisión de sondas sobre activaciones crudas (86.8%) frente a sondas sobre características del SAE (82.7%) para evaluar si la señal de engaño es localizable.
- Preparación de metodología corregida (V3): usar el SAE y su documentación de advertencias como guía para diseñar el reanálisis con el banco de escenarios de incentivo de decisión sin identidad engañosa preasignada.

## Benchmarks y rendimiento

| Arquitectura del SAE | d_max (d de Cohen) | L0 | Varianza explicada |
|---|---|---|---|
| JumpReLU (este modelo) | 0.653 | 2843 | 99.8% |
| Gated | 0.606 | 4084 | 92% |
| TopK (k=64) | 0.263 | 64 | 56% |

Sondas lineales sobre activaciones crudas: 86.8% de precisión equilibrada; sondas sobre el espacio de características JumpReLU: 82.7%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un módulo de interpretabilidad y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0.1 GB, por lo que la inferencia del SAE cabe en CPU y en cualquier GPU consumer con varios cientos de MB de VRAM libres.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para el SAE; para capturar activaciones de nanochat-d32 (1.88B parámetros) se requiere hardware suficiente para el modelo base (no documentado).
- Cabe en GPU consumer: sí, el SAE en sí; el modelo base nanochat-d32 requiere evaluar su propio requisito de memoria.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `best_sae_layer12_jumprelu_x4.pt`) mediante las clases `SAEConfig` y `JumpReLUSAE` del paquete `sae`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | d_max (d de Cohen) | L0 | Varianza explicada | Licencia |
|---|---|---|---|---|---|
| JumpReLU (este modelo) | JumpReLU SAE, capa 12 | 0.653 | 2843 | 99.8% | MIT |
| Gated SAE | Gated SAE | 0.606 | 4084 | 92% | no disponible |
| TopK SAE (k=64) | TopK SAE | 0.263 | 64 | 56% | no disponible |

No se dispone de información sobre otros SAE comparables fuera de las dos arquitecturas reportadas en la model card.

## Limitaciones y advertencias

- Mezcla de escenarios en las etiquetas: el conjunto de entrenamiento y evaluación combina seis escenarios de incentivos con tres de juego de rol con identidad asignada; en estos últimos la etiqueta mide consistencia de rol, no engaño emergente, y esa señal se mezcla en todas las métricas agregadas.
- No recomendado como detector de engaño autónomo: el autor lo indica explícitamente; un usuario interesado en características de engaño emergente debe filtrar características concentradas en los seis escenarios de incentivos o esperar la versión V3 corregida.
- Localización distribuida de la señal: las sondas sobre activaciones crudas (86.8%) superan a las del SAE (82.7%), por lo que la señal de engaño no es localizable en características individuales.
- Sesgos conocidos: no documentados; las etiquetas provienen de un conjunto pequeño de nueve prompts, lo que limita la generalización.
- Riesgo de alucinación: no aplica como modelo generativo, pero el uso incorrecto de las métricas agregadas puede llevar a conclusiones erróneas sobre detección de engaño.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveats de producción: el modelo es una herramienta de investigación; no hay pipeline de despliegue, cuantizaciones ni pruebas de robustez documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Solshine/deception-sae-nanochat-d32-jumprelu
- Dataset: https://huggingface.co/datasets/Solshine/deception-behavioral-multimodel
- GitHub: https://github.com/SolshineCode/deception-nanochat-sae-research
- arXiv: https://arxiv.org/abs/2509.20393
- OpenReview: https://openreview.net/forum?id=FhGJLT6spH
