# ylee-sling/PINT-JEPA-checkpoints

## Resumen

PINT-JEPA-checkpoints es el repositorio de puntos de control (checkpoints) entrenados, registros de entrenamiento y artefactos de evaluación del modelo PINT-JEPA (Spatiotemporal Physics-Informed Joint-Embedding Predictive Architectures for Scientific Forecasting), desarrollado por Keonvin Park y Yeonseok Lee. No es un modelo de lenguaje generalista, sino un sistema de predicción meteorológica y climática entrenado sobre ERA5 T2m (temperatura a 2 metros) en resolución de 5.625° con medias diarias del periodo 1979-2022.

El modelo aplica la arquitectura Joint-Embedding Predictive Architecture (JEPA) en un dominio espaciotemporal, incorporando términos físicos en el estado terminal para guiar la integración mediante un muestreador ODE determinista (Heun 16). El repositorio contiene la ejecución de producción de 3 semillas con 8 decodificadores (d0, d1, d2, conly, d2_corr, d2_cdrop, d3_anchor, d3_anchor_nophys), donde d2 es el modelo primario.

Su relevancia actual radica en que demuestra que un enfoque predictivo en el espacio latente con restricciones físicas puede superar a un ensemble climatológico de referencia (climens) en CRPS a corto plazo (-34% en días 1-5) con un coste computacional de entrenamiento modesto (GPUs NVIDIA L4), lo que lo sitúa como una alternativa investigación en predicción meteorológica subestacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA espaciotemporal con informacion fisica (physics-informed) y muestreador ODE (Heun) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de prediccion hasta 30 dias; no es contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

PINT-JEPA combina la arquitectura Joint-Embedding Predictive Architecture (JEPA) con restricciones fisicas (physics-informed) en un modelo espaciotemporal. El repositorio incluye 8 decodificadores: el primario d2 (flujo directo con ruido independiente), junto con ablaciones que aíslan el prior esferico, el ancla residual, el dropout de contexto y los terminos fisicos del estado terminal. La prediccion se genera mediante un muestreador ODE determinista; los experimentos de convergencia muestran que Heun 16 converge satisfactoriamente en las 3 semillas frente a Heun 32 para todos los decodificadores de flujo, y que los terminos fisicos del estado terminal son responsables de exigir Heun 16 (la variante d3_anchor_nophys converge ya con Heun 8).

El entrenamiento se realizo sobre ERA5 T2m (temperatura a 2 metros, medias diarias, 1979-2022) a resolucion de 5.625°, con parada basada en validacion (validacion usando años 2016-2018). Se entrenaron 3 semillas (seed0-seed2) con STEPS_UP=4000 y seleccion best. El directorio step_b_tune contiene un barrido de presupuesto de pasos solo en validacion (2000, 3000, 4000 y 6000). Los datos preprocesados y las cachés latentes congeladas se excluyen del repositorio y deben regenerarse con los checkpoints y el codigo upstream. El entrenamiento se llevo a cabo en GPUs NVIDIA L4.

## Capacidades

- Prediccion meteorologica determinista/no determinista de T2m diaria con horizonte de hasta 30 dias, en resolucion 5.625° sobre ERA5.
- Generacion de ensembles probabilistas (evaluacion a M=50 miembros), con metricas de CRPS, RMSE, spread/skill y ACC.
- Modelado de incertidumbre mediante flujos (d2 con ruido independiente) y distribucion a traves del muestreador ODE.
- Ablaciones configurables por decodificador para estudiar el efecto del prior esferico, el ancla residual, el dropout de contexto y los terminos fisicos.
- Re-escaneo de años de test (results_v3/m50) y evaluacion con cambi de latente (latent swap, M=10) para descomponer la habilidad en offset de calentamiento compartido y señal especifica del año.
- Reentrenamiento reproducible con logs y configuracion (seeds, presupuestos de pasos, seleccion por validacion).
- No soporta tool calling, agentes ni generacion de texto; es un modelo especifico de dominio numerico.

## Casos de uso

- Prediccion diaria de temperatura a 2 metros a corto plazo (dias 1-5): el decodificador d2 reduce el CRPS un 34% respecto al ensemble climatologico de referencia (0.62 frente a 0.94 K), lo que lo hace adecuado para inicializacion de servicios meteorologicos regionales a resolucion 5.625°.
- Evaluacion de modelos meteorologicos probabilistas: con M=50 miembros permite medir calibracion (spread/skill 0.89 en dias 16-30) y comparar CRPS, RMSE y ACC frente a referencias climatologicas.
- Investigacion en prediccion subestacional (dias 6-30): el modelo mantiene paridad con la climatologia en dias 16-30 (-0.009 de diferencia en CRPS) y supera a d0 en ACC (0.42 frente a 0.40), lo que sirve para estudiar predicciones de calentamiento a medio plazo.
- Estudios de atribucion y cambio climatico: mediante latent swap (M=10) el modelo permite descomponer la habilidad en un offset de calentamiento compartido (~0.30 ACC) y una señal especifica anual (0.08-0.11 ACC), util para analizar componentes de señal temporal.
- Validacion de nuevas regularizaciones fisicas: los 8 decodificadores y las ablaciones (d2_corr, d2_cdrop, d3_anchor, d3_anchor_nophys) permiten configurar experimentos controlados sobre el impacto de la fisica en el estado terminal y el coste de convergencia del muestreador.
- Reproduccion y benchmark en entornos academicos: el repositorio incluye logs, configuracion (3 seeds, STEPS_UP=4000) y bundles de resultados (results_v3) para replicar los experimentos en GPUs NVIDIA L4 o equivalentes.
- Reentrenamiento y extensión a nuevas variables ERA5: los checkpoints y el codigo upstream permiten regenerar datos preprocesados (prep/) y cachés congeladas (frozen/) para adaptar el modelo a otras resoluciones o variables.

## Benchmarks y rendimiento

Resultados en los años de test 2019-2022 (M=50, media ± desviacion estandar sobre 3 semillas, 195 pronosticos de test; unidades en K):

| Modelo | CRPS d01-05 | CRPS d06-15 | CRPS d16-30 | RMSE d16-30 | Spread/skill d16-30 | ACC (d15-30) | Seam excess |
|---|---:|---:|---:|---:|---:|---:|---:|
| climens | 0.94 ± 0.00 | 0.94 ± 0.00 | 0.94 ± 0.00 | 2.32 ± 0.00 | 1.01 ± 0.00 | 0.32 ± 0.00 | 1.00 ± 0.00 |
| d0 | 1.06 ± 0.00 | 1.31 ± 0.00 | 1.34 ± 0.00 | 2.25 ± 0.02 | – | 0.40 ± 0.02 | 0.66 ± 0.00 |
| d1 | 0.67 ± 0.00 | 0.91 ± 0.00 | 0.94 ± 0.00 | 2.25 ± 0.02 | 0.85 ± 0.01 | 0.42 ± 0.03 | 2.00 ± 0.01 |
| d2 | 0.62 ± 0.00 | 0.89 ± 0.00 | 0.94 ± 0.01 | 2.25 ± 0.02 | 0.89 ± 0.01 | 0.42 ± 0.02 | 1.11 ± 0.03 |
| conly | 0.63 ± 0.00 | 0.89 ± 0.00 | 0.94 ± 0.01 | 2.23 ± 0.02 | 0.92 ± 0.01 | 0.41 ± 0.04 | 1.11 ± 0.01 |
| d2_corr | 0.66 ± 0.00 | 0.92 ± 0.00 | 0.97 ± 0.00 | 2.31 ± 0.01 | 0.77 ± 0.01 | 0.30 ± 0.01 | 1.15 ± 0.00 |
| d2_cdrop | 0.67 ± 0.00 | 0.92 ± 0.00 | 0.96 ± 0.00 | 2.28 ± 0.01 | 0.76 ± 0.00 | 0.34 ± 0.02 | 1.20 ± 0.02 |
| d3_anchor | 0.67 ± 0.00 | 0.92 ± 0.00 | 0.96 ± 0.01 | 2.29 ± 0.02 | 0.76 ± 0.01 | 0.32 ± 0.03 | 1.17 ± 0.01 |
| d3_anchor_nophys | 0.69 ± 0.00 | 0.92 ± 0.00 | 0.96 ± 0.00 | 2.25 ± 0.01 | 0.79 ± 0.01 | 0.39 ± 0.02 | 1.53 ± 0.01 |

- Habilidad frente a climens (d2 - climens): -34% en CRPS en dias 1-5 (0.62 frente a 0.94 K), -6% en dias 6-15 (diferencia -0.053 [-0.059, -0.046]) y paridad en dias 16-30 (-0.009 [-0.016, -0.002]).
- Media del ensemble a M=50 (d2 - d0): d2 iguala a d0 en RMSE (2.25 frente a 2.25 K, delta -0.002 [-0.009, +0.008]) y lo supera en ACC de ventana larga (0.42 frente a 0.40, delta +0.026 [+0.012, +0.041]).
- Convergencia del muestreador: Heun 16 concuerda con Heun 32 en 3/3 semillas para todos los decodificadores de flujo en validacion y test.
- Latent swap (M=10): la ACC de ventana larga (~0.40) se descompone en ~0.30 de offset de calentamiento compartido y 0.08-0.11 de señal especifica anual capturada por el latente.

## Requisitos de hardware

- Entrenamiento realizado en GPUs NVIDIA L4 (memoria 24 GB); no se han publicado requisitos exactos de VRAM para inferencia.
- El repositorio completo ocupa 1.4 GB, lo que sugiere checkpoints ligeros de inferencia en GPU de 16-24 GB; cuantificacion no documentada.
- No se especifica si cabe en GPU de consumo (RTX 4090, serie RTX 30/40); a título orientativo, el tamaño del repositorio (1.4 GB) es compatible con una inferencia en GPU de 24 GB, pero el dato no está disponible en la información proporcionada.
- Opciones de despliegue: inferencia en PyTorch (formatos .pt), con muestreador ODE heun; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo numerico de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Dentro de la información disponible no se ofrecen comparativas con modelos de predicción meteorológica de terceros (p. ej., GraphCast, Pangu-Weather, FourCastNet o GenCast). La única referencia incorporada es el ensemble climatológico propio climens, cuyos resultados figuran en la tabla de benchmarks. Comparativa externa: no disponible.

## Limitaciones y advertencias

- El modelo es específico de una única variable (T2m) y una única resolución (5.625°, medias diarias); no predice precipitación, viento, presión u otras variables.
- El rango de prediccion útil más allá de 15 días es limitado: en días 16-30 el CRPS es prácticamente igual al del ensemble climatológico.
- Los datos preprocesados (prep/) y cachés congeladas (frozen/) no están en el repositorio y deben regenerarse con código upstream; sin ellos no se puede reproducir el pipeline completo.
- El repositorio no tiene descargas ni likes en el momento de la consulta; no dispone de demo ni pipeline configurado en Hugging Face.
- Licencia GPL-3.0: es copyleft, por lo que el uso comercial de los checkpoints y derivados exige cumplir las obligaciones de redistribución de código fuente de la GPLv3; esto puede ser un obstáculo para integración en productos propietarios.
- La metodologia de evaluacion se limita a 195 pronosticos de test con M=50 y 3 semillas; la varianza reportada es baja pero el número de años de test (4) limita la generalización estadística fuera de 2019-2022.
- No hay informacion sobre sesgos espaciales o regionales del modelo ni sobre su comportamiento fuera de la distribución ERA5 1979-2022 (por ejemplo, escenarios de cambio climatico extremos).
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el riesgo es de errores de prediccion sesgados regionalmente, no cuantificados en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ylee-sling/PINT-JEPA-checkpoints
- Paper (arXiv): https://doi.org/10.48550/arXiv.2612.37399
- Código en GitHub: https://github.com/ylee-sling/PINT-JEPA
