# PINNeAPPle-Labs/lpm-nozzle

## Resumen

`lpm_nozzle` es un modelo surrogate físico ("Large Physics Model") desarrollado por PINNeAPPle-Labs que predice el campo de Mach y la relación de presión en la pared de una tobera convergente-divergente (CD) a partir de seis parámetros de diseño y punto de operación. No es un modelo de lenguaje: es un regresor que mapea geometría y condiciones de operación a un campo distribuido sobre 202 puntos de la superficie del cuerpo, lo que lo sitúa en la categoría de modelos subrogados para ingeniería de propulsión (toberas de cohetes y turbinas de gas).

El modelo emplea una arquitectura `LargePhysicsModel` con backbone de atención (2 capas, 4 cabezas, dimensión 128, codificación de 32 dimensiones y 6 frecuencias de codificación posicional), con 425.692 parámetros totales según safetensors y 341.608 parámetros entrenables. Se distribuye bajo licencia Apache 2.0 en formato safetensors y se integra en el zoo PINNeAPPle.

Es relevante por su transparencia metodológica: la propia model card declara un veredicto de **REJECT** (score 0,33 sobre un mínimo de 0,80) porque el error relativo L2 en validación (0,043) supera la tolerancia de la familia (0,02), con un peor caso de 0,1485. Se publica como base experimental reproducible, no como modelo verificado, lo que lo convierte en un caso de estudio útil sobre evaluación rigurosa de surrogates físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LargePhysicsModel con backbone de atención (2 capas, 4 cabezas, dim 128, code 32, n_freq 6) |
| Parametros totales | 425.692 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular de 6 parámetros) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no aplica; modelo numérico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | tabular-regression (surrogate físico) |
| Entradas | area_ratio_exit, chamber_ratio, throat_radius_m, half_angle_deg, gamma, r_gas_j_kg_k |
| Salidas | mach, pressure_over_chamber (202 puntos por diseño) |
| Libreria | pinneapple |
| Inferencia | false (según model card) |

## Arquitectura y entrenamiento

La arquitectura `LargePhysicsModel` combina un backbone de atención con codificación de frecuencias (n_freq 6) y un código latente de 32 dimensiones. El modelo recibe seis parámetros de diseño escalares, los proyecta junto con la información geométrica de los 202 puntos de la pared y predice dos campos (Mach y presión normalizada) mediante atención sobre esos puntos. La configuración declarada incluye `dim: 2`, `n_fields: 2`, `n_params: 2`, `radii: [0.1, 0.4, 1.2]`, `width: 128` y `attn_layers: 2`.

El entrenamiento se realizó sobre un dataset de 1.600 diseños (400 geometrías, 4 condiciones por geometría), con un split aleatorio por geometría fijado por semilla (seed 0): 1.200 diseños de entrenamiento (300 geometrías) y 400 de validación (100 geometrías), sin split bloqueado. El coste declarado es de 341.608 parámetros entrenables, 1.661 segundos de entrenamiento en dispositivo MPS. La referencia de validación es analítica: flujo isoentrópico cuasi-1D de gas perfectamente calórico (Sutton & Biblarz, *Rocket Propulsion Elements*, 9ª ed., 2017, cap. 3; NACA Report 1135, 1953, ecs. 43-45 y 80), con las suposiciones de ausencia de ondas de choque, fricción, pérdida de calor y separación.

## Capacidades

- Predicción de campo de Mach en la pared de una tobera CD para 202 puntos por diseño.
- Predicción de la relación de presión `pressure_over_chamber` en la misma superficie.
- Evaluación de diseños dentro de un rango de validez declarado (area_ratio_exit 2,0-25,0; chamber_ratio 2,5-12,0; throat_radius_m 0,02-0,08; half_angle_deg 8,0-30,0; gamma 1,15-1,3; r_gas_j_kg_k 250,0-400,0).
- Estimación de banda de incertidumbre mediante spread entre cabezas bootstrap (no calibrada, según la propia card).
- Integración con el zoo PINNeAPPle y demo en navegador (Hugging Face Spaces).
- No soporta tool calling, agentes, generación de texto, visión, audio ni capacidades multilingües: es un regresor numérico especializado.

## Casos de uso

- **Exploración de diseño preliminar de toberas**: dado un conjunto de parámetros geométricos y de gas, el modelo devuelve el campo de Mach y presión en la pared en milisegundos, permitiendo barrer el espacio de diseño antes de lanzar CFD costoso. Adecuado por su bajo coste computacional (341.608 parámetros entrenables).
- **Generación de condiciones iniciales para solvers CFD**: las predicciones del campo en la pared pueden usarse como condición de contorno aproximada o como inicialización para simulaciones RANS de mayor fidelidad, reduciendo iteraciones.
- **Docencia y prototipado de surrogates físicos**: la transparencia del veredicto REJECT y de las métricas lo convierten en un ejemplo didáctico de cómo evaluar y rechazar un surrogate que no alcanza la tolerancia de su familia.
- **Integración en pipelines de optimización multiobjetivo**: al ser un modelo tabular-regression con formato safetensors y librería `pinneapple`, puede incrustarse en bucles de optimización bayesiana o algoritmos genéticos que necesiten evaluar miles de geometrías por segundo.
- **Verificación cruzada con teoría cuasi-1D**: comparar las predicciones del modelo contra la solución analítica de flujo isoentrópico para detectar desviaciones sistemáticas en regímenes concretos (por ejemplo, ratios de área extremos).
- **Análisis de sensibilidad de parámetros**: cuantificar cómo varía el campo de Mach ante cambios en `gamma`, `half_angle_deg` o `area_ratio_exit` dentro del rango de validez, útil para priorizar variables en campañas experimentales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| heldout/relative_l2 | 0,0431 |
| heldout/relative_l2_p90 | 0,0620 |
| heldout/absolute_error_p90 | 0,1578 |
| heldout/constant_field_baseline_relative_l2 | 0,6645 |
| heldout/n_designs | 150 |
| campaign/held_out_relative_l2 | 0,0415 |
| campaign/held_out_relative_l2_p90 | 0,0620 |
| campaign/constant_field_baseline_relative_l2 | 0,6655 |
| campaign/n_designs | 400 |
| Peor caso entre 150 diseños held-out | 0,1485 (tolerancia de la familia: 0,02) |

El modelo mejora sustancialmente la línea base de campo constante (0,66 → 0,043), pero no alcanza la tolerancia de la familia (0,02) ni en media ni en peor caso. El veredicto de confianza es REJECT con score 0,33 (mínimo exigido 0,80); las puertas de conservación, contorno y residuo no se ejecutaron.

## Requisitos de hardware

- **VRAM estimada**: inferior a 10 MB en FP32 (425.692 parámetros × 4 bytes ≈ 1,7 MB de pesos, más buffers de activación para 202 puntos y atención de 2 capas). Cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: cualquier GPU moderna; el entrenamiento declarado se hizo en Apple MPS. Para inferencia en producción, una T4 o RTX 3060 es más que suficiente.
- **Consumer GPU**: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- **Opciones de despliegue**: la librería `pinneapple` es el canal nativo; al ser safetensors con arquitectura PyTorch, puede cargarse con `safetensors` + PyTorch. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un regresor tabular).
- **Latencia y throughput**: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| lpm_nozzle (PINNeAPPle) | 425.692 | no aplica | Surrogate tobera CD | Apache 2.0 | Experimental, veredicto REJECT |
| PINNeAPPle zoo (otros LPM) | no disponible | no aplica | Surrogates físicos varios | Apache 2.0 (presumible) | no disponible |
| Surrogates CFD clásicos (kriging, RBF) | no disponible | no aplica | Regresión de campos | Variable | no disponible |

No se dispone de datos comparativos públicos de otros modelos de la misma familia en la información proporcionada; la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- **Veredicto REJECT**: el modelo no supera la puerta de aceptación del zoo (error relativo L2 0,043 frente a tolerancia 0,02; peor caso 0,1485). No debe usarse como modelo verificado en producción sin revisión independiente.
- **Puertas no ejecutadas**: conservación, contorno y residuo no se evaluaron, por lo que se desconoce si las predicciones respetan invariantes físicos.
- **Referencia analítica, no CFD ni datos medidos**: la validación se hace contra flujo isoentrópico cuasi-1D de gas perfectamente calórico, con suposiciones fuertes (sin ondas de choque, fricción, pérdida de calor ni separación). El acuerdo con un solver real o con medidas experimentales es desconocido.
- **Incertidumbre no calibrada**: la banda reportada es el spread entre cabezas bootstrap, no una incertidumbre calibrada estadísticamente.
- **Rango de validez estricto**: fuera de los límites declarados (por ejemplo, `area_ratio_exit` fuera de [2,0, 25,0] o `gamma` fuera de [1,15, 1,3]) el comportamiento no está garantizado.
- **Sin capacidades de lenguaje ni multimodales**: no es apto para tareas de NLP, visión, agentes ni tool calling.
- **Licencia Apache 2.0**: permite uso comercial, pero el estado experimental y el veredicto REJECT desaconsejan su uso en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/lpm-nozzle
- Dataset de validación: https://huggingface.co/datasets/PINNeAPPle-Labs/lpm-nozzle-heldout
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo: https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Referencia teórica: Sutton & Biblarz, *Rocket Propulsion Elements*, 9ª ed. (2017), cap. 3
- Referencia teórica: NACA Report 1135 (1953), ecs. 43-45 y 80
