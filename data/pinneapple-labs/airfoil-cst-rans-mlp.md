# PINNeAPPle-Labs/airfoil-cst-rans-mlp

## Resumen

`airfoil_cst_rans_mlp` es un modelo surrogate de aerodinámica desarrollado por PINNeAPPle-Labs, un proyecto de código abierto centrado en modelos físicos (physics-informed) y surrogates de simulación. El modelo mapea una geometría de perfil alar parametrizada mediante pesos CST (segundo orden de Bernstein) junto con el ángulo de ataque, a los coeficientes aerodinámicos de sustentación (Cl), resistencia (Cd) y momento de cabeceo en el cuarto de cuerda (Cm) de una solución RANS 2-D estacionaria, incompresible y completamente turbulenta a Reynolds 4·10⁶.

Técnicamente no es un modelo de lenguaje ni un transformer: es un ensemble de 5 perceptrones multicapa (MLP) de 98.895 parámetros totales, con arquitectura 8 → 96 → 96 → 96 → 3, activación SiLU y entrenamiento tipo bootstrap. La dispersión entre los 5 miembros del ensemble se emplea como estimación de incertidumbre. Su relevancia radica en que sustituye una simulación CFD de OpenFOAM (k-omega SST, simpleFoam v1912) por una inferencia de milisegundos, lo que permite exploración de diseño y optimización de perfiles alares en bucles que requerirían miles de horas de CFD.

El modelo se distribuye en formato safetensors y ONNX, con licencia Apache 2.0, y está integrado en el zoo de PINNeAPPle con validación física documentada. Su ámbito de validez está estrictamente acotado: perfiles CST de segundo orden, Reynolds fijo de 4·10⁶, flujo incompresible y régimen desde adherido hasta ligeramente desprendido, excluyendo pérdida profunda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de 5 MLP (8 → 96 → 96 → 96 → 3), activación SiLU, bootstrap |
| Parámetros totales | 98.895 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, entrada de 8 dimensiones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Entradas | T0, T1, T2 (pesos CST de espesor), M0, M1, M2 (pesos CST de curvatura), alpha_deg |
| Salidas | Cl, Cd (modelado como log Cd), Cm |
| Reynolds de entrenamiento | 4·10⁶ |
| Régimen | RANS 2-D estacionario, incompresible, k-omega SST, totalmente turbulento |
| Librería | pinneapple |
| Pipeline | tabular-regression |

## Arquitectura y entrenamiento

El modelo es un ensemble de 5 MLP independientes, cada uno con una capa de entrada de 8 dimensiones (6 pesos CST más el ángulo de ataque), tres capas ocultas de 96 neuronas con activación SiLU y una capa de salida de 3 dimensiones (Cl, log Cd, Cm). El entrenamiento emplea bootstrap: cada miembro se entrena sobre una remuestra del conjunto de datos, y la dispersión de las predicciones entre los 5 miembros se expone como banda de incertidumbre. La predicción de Cd se realiza en escala logarítmica, lo que estabiliza el ajuste dado el rango dinámico de este coeficiente.

Los datos de entrenamiento provienen de una campaña CFD de 436 ejecuciones con OpenFOAM v1912 (simpleFoam, k-omega SST) sobre geometrías generadas por muestreo Latin Hypercube, con un split por forma (15 % de las formas LHS reservadas para test, semilla 3). La familia geométrica es CST de segundo orden de Bernstein con upper = M + T, lower = M − T y espesor de borde de salida del 0,25 % de la cuerda. Se excluyeron del entrenamiento los casos de pérdida profunda (oscilación de Cl superior a 0,1 en las últimas 500 iteraciones). El solver fue verificado con un estudio de tres mallas sobre NACA 2412 a 4° (GCI de Cd del 1,9 %, orden observado 2,4; Cl dentro del 0,02 %), comparación con XFOIL 6.99 tripped (Cl −2,3 %, Cd +4,5 %), pendiente de sustentación de 0,110/° frente a 0,110/° de teoría de ala delgada y comparación con NASA TMR NACA 0012 SST (Cd 0,00812 frente a 0,0081).

## Capacidades

- Predicción de coeficientes aerodinámicos Cl, Cd y Cm para perfiles alares CST de segundo orden en un rango de ángulo de ataque de −2° a 14°.
- Estimación de incertidumbre mediante dispersión del ensemble de 5 miembros.
- Evaluación en tiempo de inferencia de milisegundos, sustituyendo simulaciones RANS de horas.
- Exportación a ONNX para despliegue en producción sin dependencia de PyTorch.
- Integración en el ecosistema PINNeAPPle con validación física automatizada (`pp.validate`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un regresor tabular numérico.
- Demo interactiva en el zoo de Hugging Face Spaces con evaluación de entradas propias en el navegador y avisos de validez física.

## Casos de uso

- Optimización de formas de perfil alar: el modelo evalúa Cl, Cd y Cm en milisegundos, lo que permite bucles de optimización evolutiva o basada en gradientes con miles de evaluaciones que serían inviables con CFD directo. Adecuado porque su coste de inferencia es de órdenes de magnitud inferior al de una simulación RANS.
- Exploración de espacio de diseño preliminar: barrido sistemático de los 6 pesos CST y del ángulo de ataque dentro de los límites de validez para identificar regiones prometedoras antes de lanzar CFD de alta fidelidad.
- Filtrado en pipelines de diseño aerodinámico: descarte rápido de geometrías con Cd elevado o Cl insuficiente antes de la validación con solver, reduciendo el número de simulaciones costosas.
- Generación de tablas aerodinámicas para herramientas de análisis de misión: producción de curvas Cl-alpha, curvas polares de arrastre y curvas de momento para perfiles CST dentro del rango validado, con bandas de incertidumbre del ensemble.
- Validación cruzada de resultados CFD: comparación de salidas de OpenFOAM con la predicción del surrogate para detectar configuraciones anómalas o mal convergidas, dado que el modelo se entrenó sobre la misma configuración de solver y malla.
- Docencia e investigación en aerodinámica computacional: experimentación con surrogates de bajo coste y estudio de propagación de incertidumbre mediante la dispersión del ensemble, sin necesidad de infraestructura HPC.
- Preentrenamiento o inicialización de modelos surrogate mayores: dado su reducido tamaño (98.895 parámetros), puede servir como baseline o componente en arquitecturas physics-informed más complejas.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card. El conjunto de test son 60 ejecuciones RANS de OpenFOAM sobre 15 formas no vistas en entrenamiento; el conjunto de referencia NACA son 36 ejecuciones de NACA 0012/2412/4412/4415 excluidas del entrenamiento; el conjunto XFOIL son 9 ejecuciones de NACA 2412 comparadas con XFOIL 6.99 tripped.

| Métrica | Test (n=60) | Referencia NACA (n=36) | XFOIL NACA 2412 (n=9) |
|---|---|---|---|
| Cl MAE | 0,002848 | 0,003231 | 0,010092 |
| Cl error absoluto máximo | 0,019327 | 0,028683 | 0,020171 |
| Cd MAE | 9,116·10⁻⁵ | 1,351·10⁻⁴ | 2,813·10⁻⁴ |
| Cd error absoluto máximo | 1,110·10⁻³ | 1,373·10⁻³ | 9,061·10⁻⁴ |
| Cd MAPE (%) | 0,545 | 0,616 | 2,813 |
| Cd percentil 90 (%) | 1,035 | 1,137 | 6,872 |
| Cm MAE | 4,539·10⁻⁴ | 2,224·10⁻⁴ | 9,800·10⁻⁴ |
| Cm error absoluto máximo | 2,545·10⁻³ | 1,970·10⁻³ | 1,237·10⁻³ |

No se han publicado comparaciones con otros surrogates de aerodinámica en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en safetensors (98.895 parámetros en float32 ≈ 0,4 MB, más overhead de runtime); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: innecesarias para inferencia individual; cualquier GPU integrada o CPU moderna es suficiente. Para evaluación por lotes de miles de geometrías, una RTX 3060 o superior acelera el throughput, pero la CPU es viable.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, incluida GTX 1050, RTX 3050 o inferiores.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), PyTorch nativo, librería `pinneapple`. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explícita en la información proporcionada; por el tamaño del modelo (5 MLP de 3 capas ocultas de 96 neuronas) se espera inferencia en el orden de microsegundos a milisegundos por muestra en CPU, pero este dato no está publicado.

## Comparativa con modelos similares

No se dispone de información sobre surrogates comparables de aerodinámica en la documentación proporcionada. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| airfoil_cst_rans_mlp | 98.895 | no aplica | Cl MAE 0,0028 (test) | Apache 2.0 | Hugging Face, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el Cd a alta sustentación se lee aproximadamente un 14 % alto en la malla de la campaña (20k celdas) en comparación con mallas más finas o XFOIL; el surrogate hereda el sesgo del solver y no lo corrige.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero el modelo puede producir predicciones fuera de rango con aparente confianza si se le alimentan entradas fuera de los límites de validez. La incertidumbre del ensemble no detecta necesariamente extrapolación geométrica.
- Limitaciones de contexto: válido solo para Reynolds 4·10⁶, flujo incompresible, perfiles CST de segundo orden de Bernstein con espesor de borde de salida del 0,25 % de cuerda, ángulo de ataque entre −2° y 14°, y pesos CST dentro de los rangos documentados (T0 [0,1, 0,24], T1 [0,08, 0,22], T2 [0,08, 0,22], M0 [−0,03, 0,08], M1 [−0,02, 0,14], M2 [−0,04, 0,12]).
- No válido en pérdida profunda, otros números de Reynolds, flujo compresible ni fuera de los límites CST.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveat para producción: la precisión reportada es frente al mismo solver y malla que generaron los datos (error de interpolación); el error del propio solver frente a experimento es el término dominante. La validación física reporta estado "warn: data finite" con 19 de 20 comprobaciones superadas y factores de credibilidad con evidencia nula en robustez, aplicabilidad y verificación de código.
- El modelo no incluye capacidades de lenguaje, visión ni audio; cualquier uso fuera de la predicción de coeficientes aerodinámicos es inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/airfoil-cst-rans-mlp
- Dataset de entrenamiento: https://huggingface.co/datasets/PINNeAPPle-Labs/airfoil-rans-cst-re4e6
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo (Hugging Face Spaces): https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
