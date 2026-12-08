# Neurips-2026-MLIntern-Repro/levda-tsunami-repro

## Resumen

LEVDA tsunami benchmark — reproduction es un artefacto de investigación publicado en Hugging Face por el colectivo Neurips-2026-MLIntern-Repro. No se trata de un modelo de lenguaje generativo, sino de un paquete de reproducibilidad (scripts, datos y resultados) para verificar un experimento concreto del artículo "LEVDA: Latent Ensemble Variational Data Assimilation via Differentiable Dynamics" (arXiv 2602.19406, Si y Chen, NeurIPS 2026). El objeto de estudio es la asimilación de datos variacional en espacio latente aplicada a un benchmark de propagación de tsunamis.

El repositorio contiene la reimplementación del solver de aguas someras del equipo original, un surrogate neuronal (LDNet, ResLDNN con dimensión latente 12) entrenado durante 620 épocas, y las implementaciones de dos métodos de asimilación comparados: LD-EnSF (EnSF en espacio latente) y LEVDA (según la ecuación 19 del artículo). El experimento evalúa la afirmación de que LEVDA alcanza un RMSE relativo del ~3 % en unas 5 etapas de asimilación con solo un 0,4 % de observaciones espaciales y un 10 % de ruido.

La relevancia es metodológica: el trabajo documenta de forma transparente un intento de falsación parcial, concluyendo que la estructura comparativa del artículo se reproduce pero la magnitud exacta no. Es un ejemplo de buenas prácticas de reproducibilidad en machine learning científico, no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo generativo; surrogate LDNet (ResLDNN) con dimension latente 12, integrado con asimilacion variacional en espacio latente |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El surrogate LDNet es una red residual (ResLDNN) que opera en un espacio latente de dimensión 12 y se entrena con la receta del repositorio ld-ensf (Adam con tasa 1e-3, StepLR 0.6/200, batch 8→12, pipeline residente en GPU). El entrenamiento se detuvo a las 620 épocas frente a las 2000 del artículo original, aunque el error de validación en trayectorias de test retenidas (2,1–2,7 % de RMSE relativo) se sitúa en el nivel del propio artículo (~2 %). Los intentos de reanudar el entrenamiento con un reinicio en frío de Adam degradaron el mínimo convergido y se abandonaron, documentándose en `scripts/patch_warm_adam.py`.

El benchmark subyacente es un solver de aguas someras sobre una rejilla de 150×150 con 2000 pasos, fuente gaussiana en el cuarto inferior izquierdo y semilla 42, reimplementado de forma paralelizada y verificado byte a byte contra la ejecución original. Se generan 200 trayectorias. Las observaciones compartidas consisten en una rejilla de 10×10 (índice `observ_idx(150,150,15)`) cada 40 pasos de simulación, con 50 instantes de observación y ruido `y + 0.1·|y|·ε` con semilla 43. LEVDA se implementa según la ecuación 19 del artículo con suavizado en el subespacio de ensemble (K=100), arranques en caliente y L-BFGS por miembro por lotes, barriendo la ventana τ ∈ {1, 2, 3, 5} y la regularización de incremento α con pesos 0 y 0,1.

## Capacidades

- Reproducción de un experimento de asimilación de datos variacional en espacio latente sobre un benchmark de tsunami.
- Generación de datos de benchmark mediante solver de aguas someras paralelizado.
- Entrenamiento de surrogate neuronal (ResLDNN) para dinámica de estados de 150×150.
- Implementación de LD-EnSF con encoder LSTM de observaciones y SDE inversa.
- Implementación de LEVDA con suavizado en subespacio de ensemble y L-BFGS por miembro.
- Barrido de hiperparámetros (τ, peso de regularización α, σ de verosimilitud).
- Evaluación con métrica de RMSE relativo del promedio de ensemble frente a verdad de referencia.
- Documentación de desviaciones respecto al artículo original.
- No soporta tool calling, agentes, capacidades multilingües ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Verificación de resultados publicados en conferencias: el paquete permite a un revisor independiente reejecutar el benchmark de la Figura 1 (panel central) y comprobar la estructura comparativa entre LEVDA y LD-EnSF, que se reproduce de forma robusta.
- Estudio de reproducibilidad en ML científico: sirve como plantilla de cómo documentar desviaciones (épocas de entrenamiento, hiperparámetros no especificados, variantes inestables) de forma honesta y trazable.
- Punto de partida para implementar asimilación de datos en espacio latente: los scripts de LEVDA (ecuación 19) y LD-EnSF son reutilizables en otros problemas de dinámica con surrogate neuronal.
- Generación de datos sintéticos de aguas someras: `scripts/gen_data_local.py` produce trayectorias paralelizadas verificado idénticas al solver original, útil para entrenar surrogates propios.
- Análisis de sensibilidad a hiperparámetros no declarados: el barrido de τ y del peso α permite cuantificar cuánto depende el resultado de decisiones no documentadas en el artículo.
- Docencia en asimilación de datos: el par de implementaciones (EnSF en latente frente a variacional con L-BFGS) ilustra dos familias de métodos sobre el mismo surrogate y las mismas observaciones.
- Auditoría de la calidad del surrogate: `scripts/debug_test_traj_error.py` permite verificar que el error del surrogate (2,1–2,7 %) está al nivel del artículo, aislando el surrogate como fuente de discrepancia.

## Benchmarks y rendimiento

Resultados de RMSE relativo por etapa de asimilación (media sobre 3 verdades de test), reproducidos en este paquete:

| Etapa | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 30 | 50 |
|---|---|---|---|---|---|---|---|---|---|
| LEVDA (τ=1) | 0,353 | 0,201 | 0,072 | 0,075 | 0,112 | 0,126 | 0,138 | 0,141 | 0,167 |
| LEVDA (τ=5) | 0,301 | 0,294 | 0,289 | 0,297 | 0,112 | 0,077 | 0,074 | 0,087 | 0,128 |
| LD-EnSF | 0,770 | 0,488 | 0,451 | 0,232 | 0,114 | 0,106 | 0,085 | 0,105 | 0,137 |

Barrido de hiperparámetros (2 verdades por configuración):

| Configuración | Etapa 3 | Etapa 5 | Etapa 15 | Etapa 20 | Etapa 50 |
|---|---|---|---|---|---|
| τ=1, w=0 (Eq. 19 pura) | 0,084 | 0,074 | 0,128 | 0,136 | 0,175 |
| τ=2, w=0,1 | 0,071 | 0,068 | 0,092 | 0,101 | 0,150 |
| τ=2, w=0 | 0,213 | 0,072 | 0,088 | 0,099 | 0,146 |
| τ=3, w=0,1 | 0,314 | 0,097 | 0,080 | 0,091 | 0,141 |
| Ejecución principal (τ=1, w=0,1) | 0,072 | 0,075 | 0,126 | 0,138 | 0,167 |

Conclusión del autor: ninguna configuración probada alcanza ≤5 % en la etapa 5; el suelo es 6,8–7,5 % para τ ∈ {1,2,3} y peso α ∈ {0, 0,1}. La afirmación de magnitud del artículo no se confirma; la estructura comparativa (LD-EnSF necesita ~20 etapas para alcanzar lo que LEVDA logra en 3–5) sí se reproduce. La rama de 4DEnVar con estado completo (500 %) no se ejecutó por coste computacional (24 639 s en 64 hilos de CPU según los autores).

## Requisitos de hardware

- No se especifican requisitos de VRAM para inferencia en la información disponible; el surrogate LDNet es pequeño (dimensión latente 12) y el entrenamiento se describe como "pipeline residente en GPU", sin modelo de GPU indicado.
- GPU recomendadas: no disponible. El entrenamiento del surrogate y del encoder LSTM de observaciones se ejecutó en GPU, pero no se detalla el modelo.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como modelo servible; el paquete se ejecuta mediante scripts de Python (`scripts/gen_data_local.py`, `scripts/debug_test_traj_error.py`, `scripts/patch_warm_adam.py`) y el repositorio ld-ensf.
- Latencia y throughput: no disponibles. El coste dominante documentado es la rama 4DEnVar (24 639 s en 64 hilos de CPU), fuera del alcance del presupuesto del experimento.

## Comparativa con modelos similares

No disponible. Este artefacto no es un modelo comparable a otros modelos de lenguaje o de visión; su comparación natural es con el artículo original (arXiv 2602.19406) y con el repositorio de referencia pengpeng-xiao/ld-ensf, frente a los cuales el paquete documenta sus desviaciones.

## Limitaciones y advertencias

- No es un modelo desplegable: es un paquete de reproducibilidad con scripts y resultados; no ofrece pipeline, pesos publicados ni API.
- Licencia no especificada: no se declara licencia, lo que impide determinar condiciones de uso comercial o redistribución.
- Idiomas no declarados y sin capacidades lingüísticas.
- La afirmación de magnitud del artículo (LEVDA ~3 % en ~5 etapas) no se reproduce: el mejor resultado es 6,8–7,5 %; el autor lo califica de "inconclusivo", no de falsación completa, porque el artículo omite hiperparámetros de la Figura 1 (τ, tratamiento exacto de R, inflación, bucles externos).
- El surrogate se entrenó 620 épocas frente a las 2000 del artículo; aunque su error de validación está al nivel del artículo, no es idéntico al original.
- El encoder LSTM de observaciones de LD-EnSF se entrenó 3000 épocas frente a las 20 000 del artículo.
- La variante de verosimilitud heterocedástica (σ=0,1·|y|) resultó inestable y se documenta como tal.
- La rama de 4DEnVar con estado completo no se ejecutó, por lo que esa parte del artículo queda sin verificar.
- Los resultados se basan en 2–3 verdades de test por configuración, lo que limita la precisión estadística de las medias.
- Sin descargas ni uso comunitario (0 descargas, 1 like en el momento de la ficha): no hay validación externa independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/levda-tsunami-repro
- Artículo original: https://arxiv.org/abs/2602.19406
- Repositorio de referencia ld-ensf: https://github.com/pengpeng-xiao/ld-ensf
- Dataset del benchmark: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/levda-tsunami-benchmark-data
