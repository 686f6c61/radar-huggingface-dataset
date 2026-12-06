# PINNeAPPle-Labs/heatsink-natural-mlp

## Resumen

`heatsink_natural_mlp` es un modelo surrogate de regresión tabular desarrollado por PINNeAPPle-Labs que predice la resistencia térmica base-aire de un disipador de placas en convección natural. Sustituye las 5000 resoluciones numéricas del motor físico HeatSink Sizer por una MLP de 51.329 parámetros, permitiendo evaluar diseños de refrigeración de electrónica en milisegundos en lugar de segundos o minutos.

El modelo recibe 11 variables de entrada (geometría del disipador, conductividad del material, huella de la fuente de calor, temperatura ambiente y potencia disipada) y devuelve la resistencia térmica junto con una cota superior conformal al 95 %. Está entrenado con restricciones de monotonicidad físicas: una penalización hinge garantiza que un material más conductivo o una fuente más ancha nunca eleven la resistencia.

Es relevante porque demuestra un patrón práctico de ML científico con garantías: modelo pequeño (0,05 M parámetros), licencia Apache 2.0, validación contra el motor físico con error medio absoluto del 0,47 % y cobertura empírica del intervalo conformal del 97,07 %. No es un modelo de lenguaje, sino un regresor especializado con alcance acotado a su rango de validez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP `bench_mlp` (4 capas x 128, activación SiLU, entrada 12, salida 1) |
| Parametros totales | 51.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (regresión tabular, sin contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; export ONNX disponible) |
| Idiomas soportados | no aplica (entrada numérica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal densa de 4 capas ocultas de 128 unidades con activación SiLU, dimensión de entrada 12 y salida 1. El objetivo es `log R` (logaritmo de la resistencia térmica) sobre geometría, material y variables operativas también en escala logarítmica. Se entrenó sobre 5000 resoluciones del motor HeatSink Sizer, que combina la correlación compuesta de convección natural de Bar-Cohen & Rohsenow (1984) para placas paralelas verticales con conducción 3D por volúmenes finitos en la base (resistencia de spreading).

La innovación principal es la incorporación de restricciones de monotonicidad físicas: una penalización hinge mantiene negativas las derivadas `d log R / d log k` y `d log R / d log(source width)` tanto en los diseños de entrenamiento como en diseños aleatorios dentro del rango, implementada en `pinneapple_design.thermal.heatsink.monotone`. Además, el modelo produce una cota superior conformal al 95 % mediante split-conformal, lo que da incertidumbre calibrada por diseño. La validación se realizó sobre 750 diseños retenidos.

## Capacidades

- Predicción de resistencia térmica base-aire (`r_base_k_w`) para disipadores de placas verticales en convección natural.
- Estimación de cota superior al 95 % (`r_base_upper95_k_w`) mediante split-conformal.
- Respeto garantizado de monotonicidad física en conductividad y anchura de fuente.
- Inferencia rápida en CPU: 51.329 parámetros, export ONNX para despliegue ligero.
- Integración en bucles de optimización y barrido de diseños (screening).
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües.

## Casos de uso

- Dimensionado rápido de disipadores en fase de diseño electrónico: sustituye llamadas al motor físico en barridos de miles de combinaciones geométricas, reservando la simulación completa para los candidatos finales.
- Optimización multiobjetivo de coste y rendimiento: la monotonía garantizada permite usar gradientes o algoritmos bayesianos sin artefactos no físicos en la superficie de respuesta.
- Selección de material: comparar rápidamente aluminio (k ~ 200 W/mK) frente a cobre (k ~ 400 W/mK) evaluando el impacto en resistencia térmica sin resolver el FVM 3D.
- Análisis de sensibilidad y estudios de tolerancia: cuantificar cómo varía la resistencia ante tolerancias de fabricación en grosor de aleta, altura o número de aletas.
- Estimación de margen térmico con incertidumbre: usar la cota superior conformal al 95 % para decisiones de diseño conservadoras en prototipos de baja potencia.
- Docencia y prototipado de surrogates: ejemplo reproducible de ML físico con validación, monotonicidad y conformal prediction para cursos o investigación en ingeniería asistida.
- Filtrado previo en pipelines de simulación: descartar diseños dominados antes de lanzar el motor físico, reduciendo coste computacional.

## Benchmarks y rendimiento

Validación sobre 750 diseños retenidos del motor físico:

| Métrica | Valor |
|---|---|
| Error medio absoluto relativo (`test/R_mean_abs_pct`) | 0,4687 % |
| Error absoluto relativo p95 (`test/R_p95_abs_pct`) | 1,5446 % |
| Error absoluto relativo máximo (`test/R_max_abs_pct`) | 4,4334 % |
| Cobertura empírica del intervalo superior 95 % (`test/R_upper95_coverage_pct`) | 97,07 % |
| Tamaño de test (`test/n`) | 750 |

El motor de referencia se contrastó con métodos independientes: convección natural frente a Elenbaas (1942) con desviación del 2 %, spreading de Lee et al. con 1-5 % y convergencia de malla FVM inferior al 2 %. La validación física reporta 15/15 comprobaciones aplicables superadas (nivel `standard`). No se han publicado comparaciones con otros surrogates de disipadores en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB en FP32 (51.329 parámetros x 4 bytes ≈ 0,2 MB de pesos, más overhead de runtime).
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. GPU opcional (T4, RTX 3060 o superior) para lotes masivos.
- Cabe en cualquier GPU consumer, integrada o incluso en entornos serverless de memoria mínima.
- Despliegue: ONNX Runtime, PyTorch, o la librería `pinneapple`; también viable como microservicio HTTP o función serverless.
- Latencia y throughput: no disponibles de forma publicada; por tamaño, se espera inferencia por debajo del milisegundo en CPU para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Error reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| heatsink_natural_mlp | MLP surrogate térmico | 51.329 | no aplica | 0,47 % MAE relativo | Apache 2.0 | Hugging Face |
| Motor HeatSink Sizer (referencia) | FVM + correlaciones | no aplica | no aplica | ±15 % frente a experimentos | no disponible | PINNeAPPle repo |
| Surrogates térmicos genéricos | MLP/GP | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de comparaciones directas publicadas con otros surrogates de disipadores en la información proporcionada.

## Limitaciones y advertencias

- Modelo de convección natural sin radiación: a baja potencia, la radiación puede transportar una fracción comparable del calor en disipadores anodizados negros.
- La referencia es una correlación (típicamente ±15 % frente a experimentos); el error del surrogate se mide contra el motor, no contra mediciones reales.
- El motor presenta resistencia creciente con la potencia en el 0,5 % de los diseños (mezcla de correlaciones no monótona); la ley de potencia se comprueba en el modelo pero no se impone en entrenamiento.
- Uso previsto como herramienta de screening: el diseño elegido debe reverificarse con el motor físico.
- Rango de validez acotado (por ejemplo, `base_width_mm` 30-200, `k_w_mk` 150-400, `power_w` 1-80); fuera de él las predicciones no están garantizadas.
- No modela radiación, flujo forzado, aletas horizontales ni configuraciones distintas a placas verticales en aire libre.
- Sin sesgos lingüísticos ni de alucinación en el sentido de LLM, pero sí riesgo de extrapolación no física fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/heatsink-natural-mlp
- Dataset de entrenamiento: https://huggingface.co/datasets/PINNeAPPle-Labs/heatsink-natural-convection
- Demo interactiva: https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
