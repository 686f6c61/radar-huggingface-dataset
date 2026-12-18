# Neurips-2026-MLIntern-Repro/levda-tsunami-repro

## Resumen

`levda-tsunami-repro` es un repositorio de reproducibilidad y falsificación científica publicado en Hugging Face por el colectivo Neurips-2026-MLIntern-Repro. No se trata de un modelo de lenguaje, sino de un paquete de código, datos y resultados que reproduce el benchmark de asimilación de datos sísmicos/tSUNAMI presentado en el artículo "LEVDA: Latent Ensemble Variational Data Assimilation via Differentiable Dynamics" (arXiv 2602.19406, Si & Chen, NeurIPS 2026), concretamente el panel central de su Figura 1.

El trabajo pone a prueba la afirmación de que LEVDA, con aproximadamente un 0,4 % de observaciones espaciales (rejilla de 10×10 sobre un estado de 150×150) y un 10 % de relación ruido-señal, alcanza un RMSE relativo del 3 % en unas 5 iteraciones de asimilación, mientras que LD-EnSF converge más tarde y un 4DEnVar de estado completo asciende hacia el 500 %. El veredicto del autor es matizado: la estructura comparativa entre métodos se verifica, pero la magnitud concreta de convergencia no se reproduce (el mejor resultado es 6,6–7,5 % en los pasos 3–5).

El interés del repositorio es metodológico: documenta de forma exhaustiva el protocolo de reproducción, el entrenamiento del sustituto neuronal (LDNet, dimensión latente 12, 620 épocas), el barrido de hiperparámetros (ventana τ ∈ {1, 2, 3, 5} y peso de regularización α ∈ {0, 0,1}) y las causas probables de la discrepancia. Es relevante para investigadores en asimilación variacional de datos, métodos de ensemble y dinámica diferenciable, así como para quienes trabajan en reproducibilidad y falsificación de resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal único: paquete de reproducibilidad con sustituto LDNet (ResLDNN, dimensión latente 12), encoder LSTM de observaciones y algoritmos de asimilación (LEVDA y LD-EnSF) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`, p. ej. `saved_model/ldnet/lstm.ckpt`); datos en `.npz` |

## Arquitectura y entrenamiento

El repositorio combina dos piezas. Por un lado, un sustituto neuronal del operador de dinámica de aguas someras: una red ResLDNN con dimensión latente 12, entrenada durante 620 épocas con la receta del repositorio original `pengpeng-xiao/ld-ensf` (Adam con tasa 1e-3, StepLR 0,6/200, batch de 8 a 12, pipeline residente en GPU). El sustituto se valida a nivel de artículo: en trayectorias de test held-out alcanza un RMSE relativo del 2,1–2,7 % en pasos tempranos y del 5,3 % en el paso 50, coherente con el ~2 % reportado en el artículo. Se intentó reanudar el entrenamiento hasta 2000 épocas y se abandonó porque un reinicio en frío de Adam degrada el mínimo convergido a través de la integración latente de 51 pasos (la pérdida pasa de 3e-05 a 3e-03 en un paso); el problema está documentado en `scripts/patch_warm_adam.py`.

Por otro lado, el repositorio implementa los dos métodos de asimilación comparados. LD-EnSF copia el núcleo del algoritmo de los autores (`forward_data_assimilation_ensf`, `reverse_SDE`): EnSF en espacio latente con 100 pasos de Euler, escalado 100, σ de observación 0,1 y K=100, con un encoder LSTM de observaciones entrenado 3000 épocas (el artículo usa 20000). LEVDA se implementa a partir de la ecuación (19) del artículo: suavizado sobre el subespacio de ensemble en z=(s,u), K=100, arranques en caliente α⁽ᵏ⁾=√(K−1)e_k, L-BFGS por miembro con 30 iteraciones y backtracking de Armijo, y la regularización de incremento de α de los autores (peso 0,1–1). Los datos del benchmark se generan con el solver exacto de los autores (aguas someras, 150×150, 2000 pasos, fuente de bump gaussiano en el cuadrante inferior izquierdo, semilla 42), reimplementado en `scripts/gen_data_local.py` y verificado byte a byte contra la ejecución original; se publican 200 trayectorias en el repositorio de datos asociado.

## Capacidades

- Reproducción fiel del solver de aguas someras del benchmark original, con verificación de identidad byte a byte de las entradas.
- Entrenamiento y evaluación del sustituto neuronal LDNet (ResLDNN) con validación en trayectorias held-out.
- Implementación de dos algoritmos de asimilación de datos: LD-EnSF (EnSF en espacio latente) y LEVDA (asimilación variacional sobre subespacio de ensemble).
- Barrido sistemático de hiperparámetros (ventana τ, peso de regularización α, σ heterocedástica) con resultados archivados.
- Análisis de sensibilidad (p. ej. ε_α = 0,5 frente a 0,05 en LD-EnSF).
- Documentación explícita de experimentos fallidos o abandonados (reinicio en frío de Adam, σ heterocedástica inestable).
- No ofrece generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados de asimilación de datos: el paquete permite a un grupo de investigación reejecutar el benchmark de la Figura 1 del artículo LEVDA con los mismos datos, semillas y métricas, y comparar sus resultados con los reportados.
- Falsificación y auditoría de publicaciones: el repositorio sirve como plantilla de cómo documentar un intento de falsificación (protocolo, barrido de hiperparámetros, veredicto matizado) para revisores o comités de reproducibilidad.
- Desarrollo de métodos de asimilación variacional: LEVDA y LD-EnSF están implementados y comentados, lo que permite usarlos como línea base en experimentos propios sobre aguas someras u otros sistemas dinámicos.
- Entrenamiento de sustitutos neuronales de operadores: la receta de LDNet (ResLDNN, latente 12, 620 épocas, Adam 1e-3, StepLR 0,6/200) y las notas sobre el reinicio de Adam son directamente reutilizables para entrenar sustitutos de dinámica.
- Estudio de sensibilidad a hiperparámetros en asimilación: los resultados del barrido de τ y α, y la sensibilidad a ε_α, permiten analizar qué parámetros dominan la convergencia del ensemble.
- Docencia e investigación en métodos de ensemble: el código de EnSF en espacio latente y el suavizado sobre subespacio de ensemble son material didáctico concreto para cursos de asimilación de datos.
- Evaluación de métricas de convergencia: la métrica de RMSE relativo del promedio del ensemble, con bandas de desviación por miembro, está implementada y puede reutilizarse en otros benchmarks.

## Benchmarks y rendimiento

Resultados principales del repositorio (media sobre 3 verdades de test; RMSE relativo por paso de asimilación):

| Paso | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 30 | 50 |
|---|---|---|---|---|---|---|---|---|---|
| LEVDA (τ=1) | 0,353 | 0,201 | 0,072 | 0,075 | 0,112 | 0,126 | 0,138 | 0,141 | 0,167 |
| LEVDA (τ=2) | 0,343 | 0,164 | 0,164* | 0,066 | 0,071 | 0,080 | 0,093 | 0,103 | 0,140 |
| LEVDA (τ=5) | 0,301* | 0,294* | 0,289* | 0,297* | 0,112 | 0,077 | 0,074 | 0,087 | 0,128 |
| LD-EnSF | 0,770 | 0,488 | 0,451 | 0,232 | 0,114 | 0,106 | 0,085 | 0,105 | 0,137 |

\* Pasos dentro de la ventana de suavizado actual, sin análisis todavía para τ mayores.

Barrido de hiperparámetros (τ y peso de regularización α):

| Configuración | Paso 3 | Paso 5 | Paso 15 | Paso 20 | Paso 50 |
|---|---|---|---|---|---|
| τ=1, w=0 (Eq. 19 pura) | 0,084 | 0,074 | 0,128 | 0,136 | 0,175 |
| τ=2, w=0,1 (3 verdades) | 0,164* | 0,066 | 0,080 | 0,093 | 0,140 |
| τ=2, w=0 (2 verdades) | 0,213 | 0,072 | 0,088 | 0,099 | 0,146 |
| τ=3, w=0,1 (2 verdades) | 0,314 | 0,097 | 0,080 | 0,091 | 0,141 |
| Ejecución principal (τ=1, w=0,1, 3 verdades) | 0,072 | 0,075 | 0,126 | 0,138 | 0,167 |

Veredicto del autor: la pata de magnitud queda inconclusa (sustituto exonerado, con 2,1–2,7 % de RMSE relativo en held-out frente al ~2 % del artículo), mientras que la estructura comparativa se verifica. Ninguna configuración probada alcanza ≤5 % en el paso 5; el suelo es 6,6–7,5 % para τ ∈ {1, 2, 3, 5} y α ∈ {0, 0,1}. La desventaja de velocidad de LD-EnSF no es un artefacto de ε_α: con ε_α=0,5 (valor por defecto del script de los autores) da [0,806, 0,642, 0,430, 0,430, 0,172, 0,086, ...], perfil similar a ε_α=0,05. No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio menciona un pipeline residente en GPU para el entrenamiento del sustituto y ejecuciones sobre GPU.
- GPU recomendadas: no disponible; no se especifica modelo de GPU en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ejecución de scripts Python (`scripts/gen_data_local.py`, `scripts/debug_test_traj_error.py`, `scripts/patch_warm_adam.py`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de paquete).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría; el repositorio es un paquete de reproducibilidad y no un modelo con alternativas directas en el ecosistema de Hugging Face. Como referencias internas del propio trabajo, se comparan los dos métodos de asimilación (LEVDA y LD-EnSF) y el 4DEnVar de estado completo mencionado en la afirmación original, pero sin datos publicados en este repositorio para este último.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento, código ni capacidades multilingües.
- El veredicto del autor es explícitamente inconcluso en la magnitud: la afirmación "LEVDA ~3 % en ~5 pasos" no se confirma con la mejor implementación fiel; el hueco restante (6,6–7,5 % frente a ~2,5 % del sustituto) se atribuye a detalles de implementación no especificados en el artículo (longitud de ventana τ, tratamiento exacto de R, inflación, bucles externos).
- La reproducibilidad completa de la falsificación requeriría más trabajo del documentado; el propio README indica que "una falsificación completa requeriría..." (texto truncado en la información disponible).
- El entrenamiento del sustituto se detuvo en 620 épocas frente a las 2000 previstas, por la degradación del mínimo al reiniciar Adam en frío.
- El encoder LSTM de observaciones se entrenó 3000 épocas frente a las 20000 del artículo.
- La variante heterocedástica σ=0,1·|y| resultó inestable y está documentada como tal.
- El peso de regularización α y la ventana τ no están fijados en el artículo para la Figura 1, lo que obligó a un barrido; los resultados dependen de esa elección.
- Licencia MIT: permisiva para uso comercial, pero el repositorio no ofrece garantías sobre la corrección de los resultados reproducidos.
- Descargas: 0 y 1 like en el momento de la consulta; el repositorio es muy reciente (creado el 2026-12-08) y no tiene validación comunitaria todavía.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/Neurips-2026-MLIntern-Repro/levda-tsunami-repro
- Dataset asociado: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/levda-tsunami-benchmark-data
- Artículo LEVDA (arXiv 2602.19406): https://arxiv.org/abs/2602.19406
- Repositorio original de LD-EnSF: https://github.com/pengpeng-xiao/ld-ensf
