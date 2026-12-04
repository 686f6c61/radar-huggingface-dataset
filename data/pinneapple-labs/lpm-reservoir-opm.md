# PINNeAPPle-Labs/lpm-reservoir-opm

## Resumen

`lpm_reservoir_opm` es un modelo subrogado de física ("Large Physics Model") desarrollado por PINNeAPPle-Labs que aproxima la simulación de flujo black-oil del caso SPE10 Model 1 ejecutada con el solver OPM Flow. Dado un punto de diseño compuesto por seis parámetros (caudal de inyección, presión de fondo del productor, años de simulación y tres escalares que describen la realización de permeabilidad), el modelo predice tres campos de referencia sobre 400 puntos de muestreo: presión en MPa, saturación de agua y saturación de gas. Sustituye una simulación numérica costosa por una evaluación de red neuronal de 368.110 parámetros totales (342.636 entrenables).

La arquitectura es un `LargePhysicsModel` con backbone de atención: dimensión de entrada 2, tres campos de salida, seis parámetros de diseño, codificación con radios [0.1, 0.4, 1.2] y seis frecuencias, anchura 128, código latente de 32 dimensiones, cuatro cabezas y dos capas de atención. El entrenamiento se realizó sobre el dataset `PINNeAPPle-Labs/lpm-reservoir-opm-heldout`, con 811 segundos de cómputo en dispositivo MPS, y los pesos se distribuyen en safetensors bajo licencia Apache 2.0.

Es relevante ahora por su transparencia inusual: la propia model card publica el veredicto interno de confianza como REJECT (score 0.33 sobre un mínimo de 0.80), con un error relativo L2 en held-out de 0.1568 y un fallo explícito en la compuerta de conservación (predicción 98.6737 frente a objetivo 165.806). Se distribuye como base experimental reproducible, no como modelo verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LargePhysicsModel con backbone de atención (dim 2, width 128, code 32, 4 cabezas, 2 capas) |
| Parametros totales | 368.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | tabular-regression |
| Entradas | 6 parámetros de diseño (injection_rate_mscf_d, producer_bhp_psia, years, perm_sigma, perm_correlation, perm_global_scale) |
| Salidas | 3 campos sobre 400 puntos (pressure_mpa, water_saturation, gas_saturation) |
| Libreria | pinneapple |
| Inferencia remota | no (inference: false) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo implementa una `LargePhysicsModel` configurada con `{"dim": 2, "n_fields": 3, "n_params": 6, "radii": [0.1, 0.4, 1.2], "n_freq": 6, "width": 128, "code": 32, "n_heads": 4, "backbone": "attention", "attn_heads": 4, "attn_layers": 2}`. Se trata de un operador neuronal que mapea parámetros de diseño a campos físicos sobre puntos de la superficie del cuerpo, con codificación multi-escala (tres radios y seis frecuencias) y un backbone de atención de dos capas. La formulación física de referencia es la ecuación de conservación black-oil para las fases agua y gas: la derivada temporal del cociente entre porosidad, saturación y factor de volumen volumétrico iguala la divergencia del flujo más el término fuente.

El entrenamiento consumió 811,515 segundos en dispositivo MPS, con 342.636 parámetros entrenables. Los datos provienen de once escenarios de inyección del caso SPE10 Model 1 resueltos con OPM Flow 2026.04 sobre el deck `opm-data/spe10model1/SPE10_MODEL1_CP.DATA` (sha-256 a321465eeab18830…), con malla fija de 100 x 1 x 20 celdas y muestreo de una de cada cinco celdas. No se documenta el uso de RLHF, DPO ni técnicas de alineación, por tratarse de un modelo de regresión física. La incertidumbre se estima mediante bootstrap heads, no mediante calibración bayesiana.

## Capacidades

- Regresión tabular de campos físicos: predice presión, saturación de agua y saturación de gas sobre 400 puntos de muestreo a partir de seis parámetros de diseño.
- Modelado subrogado de flujo black-oil trifásico en el dominio de reservorios con geometría SPE10 Model 1.
- Evaluación de puntos de diseño dentro del rango de validez declarado, con bandas de incertidumbre por bootstrap.
- Diagnóstico de física: la model card indica que la demo del zoo muestra las predicciones con su banda y señala dónde las comprobaciones físicas avisan o fallan.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo numérico, no un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Exploración rápida del espacio de diseño de inyección: evaluar combinaciones de caudal, presión de fondo y años de simulación sin lanzar OPM Flow para cada una, usando el modelo como filtro previo antes de simulaciones de validación.
- Análisis de sensibilidad de la permeabilidad: los tres escalares (sigma, correlación y escala global) permiten barrer realizaciones y observar su efecto sobre los campos de presión y saturación en cuestión de milisegundos.
- Generación de conjuntos de entrenamiento aumentados: usar las predicciones como preetiquetado para entrenar otros subrogados o para inicializar campañas de simulación.
- Prototipado en docencia e investigación: la demo del zoo permite evaluar entradas propias en el navegador sin instalar dependencias, útil para ilustrar operadores neuronales en cursos de ingeniería de reservorios.
- Integración en pipelines de optimización: al ser una evaluación de red de 342.636 parámetros entrenables, puede incrustarse en bucles de optimización de diseño donde cada llamada a OPM Flow sería prohibitiva.
- Base para fine-tuning: la model card lo describe explícitamente como base reproducible con hook de fine-tuning, apto para adaptar a otras geometrías o rangos operativos del mismo dominio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| heldout/relative_l2 | 0.15677598930224 |
| heldout/relative_l2_p90 | 0.255344391916602 |
| heldout/absolute_error_p90 | 6.371462345123291 |
| heldout/constant_field_baseline_relative_l2 | 0.5337928293351419 |
| heldout/n_designs | 98 |
| campaign/held_out_relative_l2 | 0.15677601563014246 |
| campaign/held_out_relative_l2_p90 | 0.25519419220011896 |
| campaign/constant_field_baseline_relative_l2 | 0.5354548876515758 |
| campaign/n_designs | 98 |
| Peor diseño held-out almacenado | 0.4040 (tolerancia de la familia: 0.1) |
| Compuerta de conservación | fallida (predicción 98.6737 frente a objetivo 165.806) |
| Compuerta de frontera | no ejecutada |
| Compuerta de residuo | no ejecutada |
| Veredicto de confianza | REJECT, score 0.33, cobertura 100% |

El error relativo L2 de 0.1568 mejora claramente la línea base de campo constante (0.5338), pero incumple el límite de aceptación del zoo y la tolerancia de 0.1 de la familia. Las métricas se recalculan sobre una muestra de 98 diseños del conjunto held-out, no sobre el conjunto completo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los pesos en safetensors (368.110 parámetros en precisión de 32 bits), más el estado de activaciones, despreciable en cualquier GPU moderna.
- GPU recomendadas: cualquiera; el entrenamiento se realizó en dispositivo MPS (Apple Silicon), lo que sugiere que también funciona en CPU y en GPUs de consumo.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la librería `pinneapple` (requerida, `library_name: pinneapple`), exportación a safetensors y evaluación en la demo del zoo alojada en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la familia PINNeAPPle ni subrogados comparables con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Veredicto interno REJECT con score 0.33: el propio autor lo declara no verificado y no apto para uso como modelo validado sin revisión independiente.
- Compuerta de conservación fallida: predicción 98.6737 frente a objetivo 165.806, lo que indica que la predicción no respeta la conservación física exigida.
- Error relativo L2 en held-out de 0.1568, por encima de la tolerancia de 0.1 de la familia; el peor diseño almacenado alcanza 0.4040.
- Compuertas de frontera y de residuo no ejecutadas, por lo que el comportamiento en los límites del dominio no está caracterizado.
- La incertidumbre proviene de bootstrap heads y no está calibrada.
- El campo de permeabilidad entra al modelo como tres escalares: dos escenarios con los mismos tres escalares producen campos distintos, lo que constituye el piso de error de la familia.
- Las celdas se muestrean una de cada cinco: un error localizado entre celdas muestreadas no aparece en la métrica.
- El primer paso de reporte queda excluido por ser el estado inicial idéntico en los once escenarios.
- El escenario gas-002, reprobado en el control de calidad, no está en el dataset.
- Solo es válido dentro del rango declarado: injection_rate_mscf_d [26.0, 7589.0], producer_bhp_psia [59.0, 89.5], years [0.0, 5.37], perm_sigma [0.046, 0.797], perm_correlation [1.07, 2.16], perm_global_scale [0.71, 1.29].
- La referencia asume black-oil trifásico sin composición ni histéresis de permeabilidad relativa y malla fija en los once escenarios.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y el veredicto REJECT desaconsejan su uso en producción sin validación propia.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de predicciones físicamente inconsistentes fuera del dominio o en regímenes no cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/lpm-reservoir-opm
- Dataset de entrenamiento: https://huggingface.co/datasets/PINNeAPPle-Labs/lpm-reservoir-opm-heldout
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo: https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- OPM Flow (Open Porous Media): https://opm-project.org/
- SPE 10th Comparative Solution Project (Christie & Blunt, 2001): referencia citada en la model card, sin URL directa en la información disponible.
