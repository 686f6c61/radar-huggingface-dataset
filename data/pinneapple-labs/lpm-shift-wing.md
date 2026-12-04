# PINNeAPPle-Labs/lpm-shift-wing

## Resumen

`lpm_shift_wing` es un modelo surrogate de física (Large Physics Model) desarrollado por PINNeAPPle-Labs que predice el coeficiente de presión de superficie (Cp) sobre la geometría del ala CRM de la NASA en su variante SHIFT-Wing, a partir de seis parámetros de diseño y operación. No es un modelo de lenguaje: es un regresor tabular que mapea geometría y punto de operación a un campo de 2048 puntos sobre el cuerpo, sustituyendo una simulación RANS completa por una inferencia de red neuronal de 349.795 parámetros totales (344.676 entrenables).

El modelo se enmarca en el zoo PINNeAPPle, una colección de surrogate models entrenados sobre datasets de CFD de alta fidelidad. En este caso, el corpus de referencia es la muestra publicada de SHIFT-Wing de Luminary Cloud (82 casos de CRM high-speed con RANS a Mach 0,5), de la que se derivan particiones de entrenamiento, validación y held-out por geometría. La relevancia práctica está en la sustitución de costosas evaluaciones CFD en bucles de diseño aerodinámico, si bien el propio autor clasifica la release como experimental y con veredicto interno de rechazo.

La arquitectura es una `LargePhysicsModel` con backbone de atención, codificación de Fourier de radios múltiples y seis parámetros de entrada, pensada para imponer estructura física (ecuaciones de Navier-Stokes incompresibles y definición de Cp) sobre un ajuste puramente estadístico. El modelo se distribuye con licencia Apache 2.0 sobre los pesos, aunque los datos de origen tienen licencia CC-BY-NC-4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LargePhysicsModel con backbone de atención (2 capas, 4 cabezas) |
| Parametros totales | 349.795 (344.676 entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo numérico, sin interfaz lingüística) |
| Licencia | Apache 2.0 en pesos; datos de entrenamiento CC-BY-NC-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La `LargePhysicsModel` configura una red con dimensión latente 3, seis parámetros de entrada, un campo de salida, codificación de Fourier con radios [0.1, 0.4, 1.2] y 6 frecuencias, anchura 128, código latente de 32 dimensiones, 4 cabezas y un backbone de atención de 2 capas con 4 cabezas. La formulación física incorpora las ecuaciones de continuidad y cantidad de movimiento de Navier-Stokes con viscosidad turbulenta, junto con la definición de Cp como diferencia de presión adimensionalizada por la presión dinámica de la corriente libre. El modelo predice el campo Cp sobre 2048 puntos de superficie muestreados uniformemente en área.

El entrenamiento se realizó sobre la muestra publicada de SHIFT-Wing (82 casos de CRM high-speed), con partición sistemática de un caso de cada seis como held-out, lo que resulta en 14 diseños de validación. El coste de entrenamiento declarado es de 4.240,9 segundos en CPU. No se documenta el número de tokens ni composición del dataset en el sentido habitual de modelos generativos, sino el número de simulaciones CFD y su procedencia. No se menciona RLHF, DPO ni técnicas de alineación, por no ser aplicables a este tipo de modelo.

## Capacidades

- Predicción de campos de presión superficial (Cp) sobre la geometría del ala CRM en la familia SHIFT-Wing.
- Regresión tabular sobre seis parámetros de diseño y operación: ángulo de ataque, Mach, Reynolds por millón, alargamiento, flecha en cuerda al cuarto y relación envergadura/cuerda media.
- Evaluación de puntos de operación dentro del rango declarado de validez (Mach fijo a 0,5, ángulo de ataque entre 0,02 y 3,99 grados).
- Estimación de incertidumbre mediante dispersión entre cabezas bootstrap, aunque no se garantiza su calibración.
- Comprobaciones físicas internas (residuales y gates) que emiten avisos o fallos, si bien en esta release los gates de frontera y residual no se ejecutaron.
- Inferencia en navegador a través de la demo del zoo PINNeAPPle, sin instalación local.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un regresor numérico.

## Casos de uso

- Exploración preliminar de diseño aerodinámico: dado un conjunto de parámetros geométricos y de operación dentro del rango válido, el modelo devuelve una distribución de Cp en segundos, permitiendo cribar configuraciones antes de lanzar un RANS completo. Adecuado por su bajo coste computacional, aunque la precisión held-out (L2 relativo de 0,347) limita su uso a filtrado grueso.
- Sustitución de simulaciones en bucles de optimización multiobjetivo: integrado como función de coste barata en algoritmos genéticos o Bayesian optimization sobre los seis parámetros de entrada, reduciendo el número de evaluaciones CFD necesarias.
- Docencia y divulgación de surrogate modeling en aerodinámica: la demo pública permite a estudiantes evaluar el efecto de parámetros geométricos sobre el Cp sin disponer de licencias de solver.
- Prueba de concepto de pipelines PINNeAPPle: sirve como base reproducible (pesos, card, muestra held-out y hook de fine-tune) para validar la infraestructura antes de entrenar modelos con mayor cobertura del espacio de diseño.
- Análisis de sensibilidad paramétrica: variando un parámetro y manteniendo el resto fijo, se puede estimar la sensibilidad del Cp a, por ejemplo, la flecha del ala, siempre dentro del rango declarado.
- Benchmarking interno de métodos de surrogate physics-informed: al publicarse con métricas held-out y línea base de campo constante (L2 relativo 0,910), permite comparar futuras arquitecturas sobre el mismo conjunto de validación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| heldout/relative_l2 | 0,3474 |
| heldout/relative_l2_p90 | 0,4585 |
| heldout/absolute_error_p90 | 0,1112 |
| heldout/constant_field_baseline_relative_l2 | 0,9103 |
| heldout/n_designs | 14 |
| campaign/held_out_relative_l2 | 0,3474 |
| campaign/held_out_relative_l2_p90 | 0,3446 |
| campaign/constant_field_baseline_relative_l2 | 0,9106 |
| campaign/n_designs | 14 |

El veredicto interno del zoo es REJECT con score 0,33 y cobertura del 100 %: el error L2 relativo held-out supera el límite de aceptación, el peor de los 14 diseños alcanza 0,5698 frente a la tolerancia familiar de 0,15, y el score queda por debajo del mínimo de 0,80. La release se publica pese al rechazo en la categoría experimental.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32, dado el tamaño de 349.795 parámetros; irrelevante en la práctica.
- GPU recomendadas: ninguna en particular; el modelo se entrenó y se ejecuta en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; también en Raspberry Pi.
- Opciones de despliegue: librería `pinneapple` (PyTorch), demo en Hugging Face Spaces; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, por no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el coste de entrenamiento declarado es de 4.240,9 segundos en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (surrogate CFD para SHIFT-Wing) es muy específica y el zoo PINNeAPPle no publica en la card referencias a alternativas equivalentes. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Veredicto interno REJECT: el error L2 relativo held-out (0,347) supera el umbral de aceptación y el peor diseño held-out (0,5698) excede la tolerancia de 0,15. No debe usarse como modelo verificado sin revisión independiente.
- Cobertura limitada del espacio de diseño: solo 82 casos publicados de SHIFT-Wing, todos a Mach 0,5; el modelo no ha visto el resto del espacio y extrapola mal fuera de los rangos declarados.
- Rango de validez estrecho: ángulo de ataque entre 0,02 y 3,99 grados, Reynolds entre 25,99 y 35,83 millones, alargamiento entre 7,51 y 10,99, flecha entre 25,05 y 37,47 grados, relación envergadura/cuerda entre 5,89 y 9,81.
- Gates incompletos: los gates de frontera y residual no se ejecutaron en esta release; la calibración de la dispersión bootstrap no está garantizada.
- Métricas calculadas sobre 14 diseños: la muestra held-out es pequeña y las cifras tienen alta varianza.
- Licencia de datos CC-BY-NC-4.0: aunque los pesos se publican como Apache 2.0, el uso comercial puede quedar restringido por la licencia del corpus de origen; conviene revisar la procedencia antes de integrar en producto.
- Riesgo de alucinación física: al ser un surrogate estadístico, puede producir campos de Cp plausibles pero incorrectos fuera del régimen entrenado, sin que las comprobaciones internas lo detecten.
- Sin soporte multilingüe ni de agentes: no aplicable a tareas de lenguaje natural, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/lpm-shift-wing
- Dataset de entrenamiento: https://huggingface.co/datasets/PINNeAPPle-Labs/lpm-shift-wing-heldout
- Demo del zoo PINNeAPPle: https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Dataset SHIFT-Wing de Luminary Cloud: https://huggingface.co/datasets/luminary-shift/Wing
- Geometría base NASA CRM: https://commonresearchmodel.larc.nasa.gov/
