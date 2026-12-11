# PaulinDS/VAE4QDynamics

## Resumen

VAE4QDynamics es un conjunto de pesos entrenados (en JAX/Flax) de autoencoders variacionales (VAE) diseñados para el análisis interpretable de dinámicas cuánticas de muchos cuerpos. Lo desarrolla PaulinDS en el contexto del artículo *Interpretable machine learning of quantum dynamics reveals slow scars in driven Rydberg arrays* (de Schoulepnikoff et al., referencia arXiv pendiente en la model card). El modelo no es un LLM ni un modelo generativo de texto: es una herramienta científica de aprendizaje automático interpretable para física cuántica.

El problema que resuelve es la compresión y caracterización de series temporales de snapshots de medición proyectiva de cadenas de espín. Cada modelo recibe un array de forma `(T, N)` (T tiempos, N sitios) y lo comprime en 5 variables latentes; condicionado a esas latentes y a un tiempo t, el decoder genera snapshots de la distribución de medición dependiente del tiempo aprendida. Tras el entrenamiento, las latentes activas identifican los distintos regímenes dinámicos y señalan los observables que los distinguen.

Es relevante para investigadores en física cuántica de muchos cuerpos, simulación de sistemas de Rydberg e Ising, y para quienes exploran machine learning interpretable en dominios científicos. El repositorio ocupa 1,2 GB e incluye dos modelos entrenados: uno para una cadena PXP forzada (N = 14) y otro para un quench de la cadena de Ising con campo transversal (N = 12, K = 8 frecuencias).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (β-VAE) con encoder space-time transformer y decoder autorregresivo con cabeza Galerkin amortiguada |
| Parametros totales | no disponible (pesos en formato Flax pickle; el tamaño del repo es 1,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; procesa series de T = 76 (TFIM) y T = 101 (PXP) tiempos |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa, entrenados en modo 64-bit) |
| Idiomas soportados | no aplica (modelo de física, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | pickle de Python con arrays JAX (`params`), requiere `jax` instalado para deserializar |

## Arquitectura y entrenamiento

El encoder es un transformer espacio-temporal: bloques de atención sobre los sitios de cada snapshot y sobre los tiempos de la serie, seguidos de attention pooling. Mapea una serie temporal a la media y log-varianza de una posterior gaussiana de 5 dimensiones. El decoder es un modelo autorregresivo de p(x_i | x_<i, z, t) sobre los sitios: capas de transformer que alternan self-attention causal sobre los resultados previos y cross-attention a las latentes (8 cabezas), seguidas de una capa densa que emite P + 1 = 8 vectores de base φ_i^(p) resueltos por sitio.

El tiempo entra solo por el último módulo, una cabeza Galerkin amortiguada: los logits son ℓ_i(t) = φ_i^(0) + Σ_p c_p(t) φ_i^(p), donde cada c_p(t) es una suma de K oscilaciones amortiguadas cuyas frecuencias, tasas de decaimiento y amplitudes fijan las latentes. El objetivo es β-VAE: log-verosimilitud negativa + β · KL.

Detalles por modelo: para TFIM, encoder de 2 capas/anchura 8, decoder de 3 capas/anchura 32/8 cabezas, K = 8 frecuencias, `tau_init` = 1e-3, β = 0,15, entrenado con 5 valores de g y 1000 series cada uno (T = 76 tiempos en [0, 15]), optimizador AdaBelief (lr 1e-3), 500 épocas, batch 750. Para PXP forzado, encoder de 2 capas/anchura 8, decoder de 6 capas/anchura 32/8 cabezas, K = 16 frecuencias, `tau_init` = 0,1 por periodo de forzamiento, β = 0,07, entrenado con 6 parches rectangulares de la rejilla 41 × 41, 500 series por parámetro de forzamiento (T = 101 tiempos sobre 20 periodos), optimizador AdaBelief (lr 1e-3), 200 épocas, batch 500. La dimensión latente es 5 en ambos modelos.

## Capacidades

- Compresión de series temporales de snapshots de medición proyectiva de cadenas de espín en 5 variables latentes.
- Generación de snapshots muestreados de la distribución de medición dependiente del tiempo aprendida, condicionada a latentes y tiempo t.
- Identificación de regímenes dinámicos mediante las latentes activas (las de menor log-varianza media).
- Señalización de observables que distinguen regímenes dinámicos (interpretabilidad).
- Extrapolación temporal en la generación: el ejemplo de la model card genera snapshots en t = 30 periodos de forzamiento, más allá de la ventana de entrenamiento.
- Análisis de scars de muchos cuerpos (quantum many-body scars) en cadenas PXP forzadas.
- Análisis de quench en la cadena de Ising con campo transversal.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Análisis de scars de muchos cuerpos en cadenas PXP forzadas: el modelo PXP comprime series de snapshots de una cadena de N = 14 con estado inicial de Néel y ω = 3, permitiendo identificar las latentes que separan los regímenes con scars lentos de los térmicos.
- Estudio de quench en la cadena de Ising con campo transversal: el modelo TFIM (N = 12, estado inicial |+⟩^⊗N) comprime series de 76 tiempos en [0, 15] para cinco valores de g, y sus latentes activas señalan los observables que distinguen las dinámicas.
- Extracción de observables relevantes: dado que las latentes activas apuntan a los observables que distinguen regímenes, se puede usar el modelo para guiar qué magnitudes medir en experimentos de arrays de Rydberg.
- Generación de snapshots sintéticos de medición: el decoder muestrea snapshots de la distribución aprendida, útil para comparar con datos experimentales o para aumentar datasets de simulación.
- Detección de cambios de régimen en función de parámetros de forzamiento: entrenado sobre 6 parches de la rejilla 41 × 41, permite mapear cómo varían las latentes con (Δ_m, Δ_0).
- Validación de simulaciones numéricas: comparar las estadísticas latentes del test set (50 valores de g no vistos) con las del training set para evaluar la generalización del modelo a parámetros no vistos.
- Docencia e investigación reproducible: los notebooks de entrenamiento y las figuras del artículo están en el repositorio QDisc, lo que facilita reproducir el análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas estándar de LLM, ya que no es un modelo de lenguaje. Tampoco se reportan métricas cuantitativas de reconstrucción o de calidad de las latentes más allá de las curvas de pérdida guardadas en los pickles (`history_loss`, `history_loss_KL`, `history_loss_RC`, `history_logvar`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los modelos son pequeños (encoder de 2 capas/anchura 8, decoder de hasta 6 capas/anchura 32) y el repo pesa 1,2 GB, por lo que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte JAX (NVIDIA con CUDA, AMD con ROCm, o TPU). Una RTX 4090, A100 o H100 son más que suficientes; incluso CPU es viable para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos unos pocos GB de VRAM; el cuello de botella es el dataset de entrada (el `pxp_driven_dataset.npz` ocupa ~5,3 GB en memoria).
- Opciones de despliegue: JAX/Flax nativo (requiere `jax` y `jaxlib`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un LLM. La librería QDisc (`qdisc.dynamics.core.Traj_class_learned_cpVAE`) es el punto de entrada.
- Latencia y throughput: no disponibles. El entrenamiento usó modo 64-bit (`jax.config.update("jax_enable_x64", True)`), lo que reduce el throughput frente a 32-bit pero es necesario para reproducir los resultados.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de la misma categoría (VAE interpretables para dinámicas cuánticas de muchos cuerpos con esta arquitectura específica). Alternativas conceptuales serían otros VAEs para física cuántica o métodos de machine learning interpretable en sistemas cuánticos, pero no se dispone de datos de comparación en la información facilitada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- Los pesos están en pickles de Python que requieren `jax` instalado para deserializar; no son safetensors ni GGUF.
- Entrenados en modo 64-bit: cargarlos sin activar `jax_enable_x64` puede producir resultados numéricamente distintos.
- Cada modelo está especializado en un sistema concreto (PXP forzado N = 14 o TFIM N = 12); no generalizan a otros sistemas sin reentrenar.
- El decoder extrapola en t más allá de la ventana de entrenamiento (el ejemplo genera en t = 30 periodos), pero no se documenta la validez de esa extrapolación más allá de lo mostrado en el artículo.
- Riesgo de sobreajuste a los parámetros de entrenamiento: el TFIM se entrenó con solo 5 valores de g; la generalización a valores no vistos se evalúa con 50 valores de test, pero no se reportan métricas cuantitativas en la model card.
- La referencia arXiv del artículo aparece como "arXiv:TODO" en la model card, por lo que no se puede citar el paper formalmente.
- Licencia apache-2.0 permite uso comercial, pero el modelo es una herramienta de investigación; no hay garantías de idoneidad para producción.
- El dataset de entrada PXP ocupa ~5,3 GB en memoria, lo que puede ser limitante en entornos con poca RAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PaulinDS/VAE4QDynamics
- Dataset de entrenamiento: https://huggingface.co/datasets/PaulinDS/VAE4QDynamics
- Librería QDisc (código del modelo): https://github.com/qic-ibk/qdisc
- Notebooks y figuras del artículo: https://github.com/qic-ibk/qdisc/tree/main/projects/VAE4QDynamics
- Artículo: de Schoulepnikoff et al., *Interpretable machine learning of quantum dynamics reveals slow scars in driven Rydberg arrays* (referencia arXiv no disponible en la model card)
