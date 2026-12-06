# PINNeAPPle-Labs/heatsink-forced-mlp

## Resumen

`heatsink_forced_mlp` es un modelo surrogate de tipo MLP desarrollado por PINNeAPPle-Labs para predecir el rendimiento térmico y aerodinámico de disipadores de calor de placas paralelas en régimen de convección forzada canalizada. El modelo sustituye la resolución numérica de un motor físico (HeatSink Sizer) por una red neuronal de 51.586 parámetros que devuelve la resistencia térmica base-aire, la caída de presión y un límite superior conformal al 95 % sobre la resistencia térmica. Es relevante porque permite iterar diseños térmicos en milisegundos en lugar de ejecutar simulaciones de volúmenes finitos, con un error medio inferior al 1 % respecto al motor de referencia.

La arquitectura es un perceptrón multicapa de 4 capas y 128 unidades con activación SiLU, entrenado sobre variables geométricas, de material y operativas escaladas logarítmicamente. El modelo se distribuye en formato safetensors y ONNX, con licencia Apache 2.0, y está integrado en el zoo de modelos de PINNeAPPle junto con su dataset de entrenamiento de 6.000 resoluciones del motor físico.

Se trata de un modelo de regresión tabular de dominio muy específico (refrigeración de electrónica), no de un modelo de lenguaje: no procesa texto ni genera contenido, sino que mapea 13 variables de entrada a 2-3 salidas numéricas. Su valor está en la validación física rigurosa y en la incertidumbre cuantificada mediante conformal prediction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa), 4 capas x 128 unidades, activación SiLU |
| Parametros totales | 51.586 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Dimension de entrada | 13 variables |
| Dimension de salida | 2 objetivos (log R, log dP) más límite conformal |
| Libreria | pinneapple |
| Pipeline | tabular-regression |

## Arquitectura y entrenamiento

El modelo es un MLP de 4 capas ocultas de 128 unidades con activación SiLU, configurado como `bench_mlp` con `in_dim=13`, `out_dim=2` y objetivos en escala logarítmica (`log R`, `log dP`). Las entradas cubren geometría del disipador (ancho y profundidad de base, espesor de base, número de aletas, espesor y altura de aleta), propiedades del material (conductividad térmica), huella de la fuente de calor, condiciones ambientales (temperatura de entrada, velocidad del aire) y potencia disipada. Las salidas son la resistencia térmica base-aire (`r_base_k_w`), la caída de presión (`pressure_drop_pa`) y un límite superior conformal al 95 % sobre la resistencia (`r_base_upper95_k_w`).

El entrenamiento se realizó sobre 6.000 resoluciones del motor físico HeatSink Sizer, que implementa el modelo compuesto de placas paralelas de Teertstra, Yovanovich y Culham (2000) para el número de Nusselt, conducción 3D por volúmenes finitos en la base (resistencia de spreading) y pérdida de carga por fricción en flujo en desarrollo más pérdidas de entrada y salida. La validación se hizo sobre 900 diseños retenidos, con verificación del propio motor contra métodos independientes (Lee et al. para spreading, 1-5 %; Stephan para Nu en desarrollo + e-NTU, 0-5 %; fricción totalmente desarrollada, 2-4 %; convergencia de malla FVM < 2 %). No se documenta uso de RLHF ni DPO (no aplica a un modelo de regresión).

## Capacidades

- Predicción de resistencia térmica base-aire en K/W para disipadores de placas paralelas en convección forzada canalizada.
- Predicción de caída de presión del lado del aire en Pa.
- Cuantificación de incertidumbre mediante split-conformal prediction: devuelve un límite superior al 95 % sobre la resistencia térmica.
- Evaluación rápida de diseños dentro de un rango de validez declarado (geometrías de 30-200 mm, aletas de 0,6-4 mm de espesor y 8-80 mm de altura, velocidades de 0,5-6 m/s, potencias de 10-400 W, etc.).
- Integración con el motor físico HeatSink Sizer para re-verificación de diseños seleccionados.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Dimensionado rápido de disipadores en fase de diseño conceptual: el modelo permite barrer miles de combinaciones de geometría y condiciones operativas en segundos, frente a las simulaciones de volúmenes finitos del motor físico, para preseleccionar candidatos antes de la verificación detallada.
- Optimización de número y geometría de aletas: con entradas como `n_fins`, `fin_thickness_mm` y `fin_height_mm`, se puede explorar el compromiso entre resistencia térmica y caída de presión para un caudal y potencia dados.
- Selección de material de base: la variable `k_w_mk` (150-400 W/mK) permite comparar aluminio y cobre en términos de resistencia de spreading sin re-ejecutar el motor físico.
- Análisis de sensibilidad y estudios de incertidumbre: el límite conformal al 95 % permite identificar diseños cuyo rendimiento térmico podría degradarse y que requieren margen de seguridad adicional.
- Integración en pipelines de diseño automatizado: al exportarse a ONNX y ser un MLP de 51.586 parámetros, puede embeberse en herramientas CAD/CAE o scripts de optimización multiobjetivo con latencia despreciable.
- Filtrado previo en bucles de optimización bayesiana: usar el surrogate como modelo sustituto barato dentro de un optimizador que solo consulte el motor físico para los diseños prometedores.
- Docencia y prototipado de modelos surrogate físicos: el par modelo-dataset del zoo PINNeAPPle sirve como ejemplo reproducible de sustitución de un solver térmico por una red neuronal con validación física.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 900 diseños retenidos (referencia: motor físico HeatSink Sizer):

| Metrica | Valor |
|---|---|
| test/R_mean_abs_pct | 0,712 % |
| test/R_p95_abs_pct | 2,086 % |
| test/R_max_abs_pct | 5,880 % |
| test/dP_mean_abs_pct | 1,041 % |
| test/dP_p95_abs_pct | 2,696 % |
| test/dP_max_abs_pct | 10,004 % |
| test/R_upper95_coverage_pct | 95,78 % |
| test/n | 900 |

Validación física: 22/22 comprobaciones aplicables superadas (nivel `standard`, PINNeAPPle 0.7.0). Credibilidad por factor: solution_verification 3, validation 4, input_pedigree 4, uncertainty 2, code_verification 0, robustness 0, applicability 0. Decisión de confianza: APPROVED, score 1.00, cobertura 100 %.

No se han publicado comparaciones con otros surrogates de la misma tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada: despreciable. Con 51.586 parámetros, los pesos en fp32 ocupan aproximadamente 0,2 MB; la inferencia cabe en cualquier GPU, CPU o incluso microcontrolador.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1050, RTX 3050, etc.) o CPU moderna es suficiente; no tiene sentido reservar A100/H100 para este modelo.
- Cabe en cualquier GPU consumer: sí, con enorme holgura.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), PyTorch nativo vía la librería `pinneapple`, o exportación a otros runtimes. No aplican vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no documentados, pero por el tamaño del modelo se espera latencia de microsegundos a milisegundos por lote en CPU y throughput de millones de predicciones por segundo en GPU para lotes grandes.

## Comparativa con modelos similares

No se dispone de información sobre otros surrogates de convección forzada en disipadores de placas paralelas publicados en la información proporcionada. Como referencia de categoría (surrogates físicos tabulares), no se han identificado alternativas comparables con datos verificables en esta búsqueda.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heatsink_forced_mlp | 51.586 | no aplica | Apache 2.0 | Hugging Face, ONNX, safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Régimen restringido: el modelo asume flujo canalizado sin bypass. En disipadores reales con bypass se pierde entre el 20 % y el 50 % del caudal de aire; hay que corregir la velocidad antes de usar el modelo.
- Precisión de las correlaciones: las correlaciones de convección subyacentes tienen una precisión típica de ±15 %. El error inferior al 1 % del surrogate es respecto al motor físico, no respecto a mediciones experimentales.
- Herramienta de cribado: la model card indica explícitamente que un diseño seleccionado debe re-verificarse con el motor físico antes de darlo por válido.
- Rango de validez acotado: fuera de los rangos declarados (por ejemplo, velocidades fuera de 0,5-6 m/s o potencias fuera de 10-400 W) las predicciones no están garantizadas.
- Cobertura conformal: la cobertura del 95,78 % se midió sobre el conjunto de test; en distribuciones distintas puede degradarse.
- Robustez y aplicabilidad sin evidencia: los factores `robustness`, `applicability` y `code_verification` puntúan 0 en la validación física, lo que indica ausencia de evidencia en esos aspectos.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía alguna sobre las predicciones; la responsabilidad del diseño térmico recae en el usuario.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento simbólico ni capacidades conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/heatsink-forced-mlp
- Dataset de entrenamiento: https://huggingface.co/datasets/PINNeAPPle-Labs/heatsink-forced-convection
- Demo del zoo (Space): https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
