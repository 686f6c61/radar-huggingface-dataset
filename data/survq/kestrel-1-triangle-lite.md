# survq/Kestrel-1-Triangle-Lite

## Resumen

Kestrel-1-Triangle-Lite es un modelo compacto de predicción probabilística zero-shot especializado en la completación de matrices triangulares de desarrollo de siniestros (loss development triangles) y cohortes 2D. Lo desarrolla survq, un proyecto centrado en herramientas actuariales y de forecasting tabular, y se distribuye como un único fichero ONNX de 5,1 MB con 1,2 millones de parámetros bajo licencia Apache-2.0.

El modelo resuelve un problema clásico de la industria aseguradora y de los modelos de cohortes: predecir la parte inferior (lower triangle) de una matriz triangular de desarrollo a partir únicamente de la parte superior observada, produciendo predicciones calibradas en múltiples cuantiles (q025, q10, q50, q90, q975). Soporta triángulos de tamaño 2x2 hasta 20x20, con datos de paid-only o paid+incurred, y opcionalmente con earned premium para seguros de P&C.

Su relevancia actual radica en que ofrece una alternativa open source, ejecutable 100 % en local y con inferencia en CPU por debajo de 30 ms, frente a métodos actuariales tradicionales como Chain-Ladder o Mack, con los que se compara directamente en benchmarks reproducibles sobre CAS Schedule P.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo tabular de forecasting, formato ONNX) |
| Parámetros totales | 1,2 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada tabular: matrices triangulares de 2x2 a 20x20) |
| Tipos de cuantización | no disponible (se distribuye como ONNX de 5,1 MB) |
| Idiomas soportados | no disponible (modelo numérico/tabular, sin interfaz de lenguaje natural) |
| Licencia | Apache-2.0 con atribución NOTICE |
| Formato de pesos | ONNX (fichero único `kestrel_1_triangle_lite.onnx` + `config.json`) |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo en la documentación disponible. Se trata de un modelo de regresión tabular orientado a forecasting probabilístico, empaquetado en ONNX y ejecutable con `onnxruntime` sin necesidad de PyTorch ni GPU. El modelo produce predicciones multi-cuantil calibradas (q025, q10, q50, q90, q975) con `q_cross = 0.0`, lo que indica que las curvas de cuantiles no se cruzan.

En cuanto al entrenamiento, la model card indica que no se ha utilizado ningún dato real de clientes y que no se retiene información personal identificable (PII). El modelo fue entrenado sobre triángulos de tamaño 5x5 a 20x20, aunque en inferencia acepta desde 2x2. No se especifican el número de tokens, la composición del dataset ni si hubo técnicas de ajuste como RLHF o DPO, lo cual es esperable en un modelo tabular de estas características.

## Capacidades

- Predicción probabilística zero-shot de la parte inferior de triángulos de desarrollo de siniestros (loss development triangles) y matrices de cohortes 2D.
- Soporte de triángulos de tamaño 2x2 hasta 20x20.
- Entrada de datos paid-only o paid+incurred.
- Soporte opcional de earned premium para seguros de P&C (escala de loss ratio).
- Predicciones calibradas en múltiples cuantiles: q025, q10, q50, q90 y q975, sin cruce entre cuantiles.
- Backtesting integrado mediante la función `backtest_triangle` frente a Chain-Ladder ponderado por volumen.
- Integración con la librería Python `chainladder` mediante el adaptador `predict_chainladder`.
- Inferencia en CPU en menos de 30 ms con `onnxruntime`.
- Ejecución 100 % local, sin necesidad de login en Hugging Face ni envío de datos a servidores externos.
- Casos de uso en reservas de siniestros (IBNR), análisis de vintage, garantías (warranty) y retención SaaS.

## Casos de uso

- Reservas de siniestros (IBNR) en seguros P&C: el modelo completa la parte inferior del triángulo de desarrollo a partir de los datos observados hasta la fecha de valoración, proporcionando reservas totales y por origen con intervalos de credibilidad (q025-q975). Es adecuado porque ofrece predicciones calibradas sin entrenamiento específico sobre la cartera del usuario.
- Comparación con Chain-Ladder en auditoría actuarial: mediante `backtest_triangle` se puede evaluar el modelo frente a Chain-Ladder ponderado por volumen en un holdout de 2 periodos, obteniendo métricas de MAE y cobertura de intervalos del 95 %. Útil para validar metodologías bajo ASOP 43 / ASOP 56.
- Análisis de vintage en carteras de crédito o suscripción: el modelo puede proyectar la evolución futura de cohortes de originación a partir de matrices triangulares de desempeño, sin necesidad de pasar earned_premium (que debe dejarse como `None` en cohortes no aseguradoras).
- Forecasting de garantías (warranty) con Nevada Chart: la model card incluye un benchmark reproducible sobre Warranty Nevada Chart, lo que permite usar el modelo para estimar reclamaciones futuras de garantía por cohorte de venta.
- Retención y churn en SaaS: para matrices de cohortes de suscriptores, el modelo proyecta la retención futura por cohorte. En este caso no debe pasarse earned_premium, ya que el modelo está calibrado para primas de seguros P&C.
- Integración en pipelines actuariales en Python o R: la disponibilidad de paquete PyPI (`pip install survq`) y documentación para Python, R y agentes de IA facilita su incorporación en flujos de trabajo existentes con `chainladder` o en calculadoras web.
- Cálculo de reservas en entornos con restricciones de privacidad: al ejecutarse 100 % en local y no requerir GPU ni conexión a servicios externos, es adecuado para aseguradoras con requisitos estrictos de confidencialidad de datos.

## Benchmarks y rendimiento

La model card reporta resultados sobre el holdout principal de CAS Schedule P (171 triángulos de 88 aseguradoras de EE. UU., según Glenn Meyers y Peng Shi, 2011):

| Modelo | Ultimate Pinball Loss | Cobertura intervalo 95 % |
|---|---|---|
| Kestrel-1-Triangle-Lite | 0,01476 | 96,2 % |
| Mack | 0,02270 | no disponible |
| Kestrel-1-Triangle-Max (preview, adaptación privada) | 0,01347 | no disponible |

El modelo Lite obtiene una pérdida de pinball un 35 % inferior a Mack. En el backtest de ejemplo sobre el triángulo RAA (13 celdas, holdout de 2 periodos), Kestrel obtiene MAE de 1890,5 frente a 2515,0 de Chain-Ladder (+24,8 % de reducción) con cobertura del 95 % de 13/13 celdas. El notebook de benchmark reproducible (`kestrel_benchmark.ipynb`) ejecuta RAA, GenIns y Warranty Nevada Chart sin login.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con `onnxruntime`.
- GPU recomendadas: no requiere GPU. Funciona en cualquier CPU moderna.
- Cabe en consumer GPU: sí, aunque no es necesario; el fichero ONNX ocupa 5,1 MB.
- Opciones de despliegue: `onnxruntime` (vía paquete `survq` de PyPI), integración con `chainladder` mediante el extra `survq[chainladder]`, y ejecución local sin dependencias de red.
- Latencia y throughput estimados: inferencia en CPU por debajo de 30 ms según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel-1-Triangle-Lite | Modelo tabular ONNX | 1,2 M | Zero-shot probabilístico multi-cuantil | Apache-2.0 | Hugging Face, PyPI |
| Kestrel-1-Triangle-Max (preview) | Modelo tabular | no disponible | Adaptación privada a cartera | no disponible | Lista de espera en survq.com |
| Chain-Ladder (método actuarial) | Método estadístico clásico | no aplica | Determinista, ponderado por volumen | no aplica | Librería `chainladder` (Python) |
| Mack (método actuarial) | Método estadístico clásico | no aplica | Determinista con error estándar | no aplica | Librería `chainladder` (Python) |

No se dispone de información sobre otros modelos de machine learning comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Tamaño de matriz limitado: soporta triángulos de 2x2 hasta 20x20 (entrenado en 5x5 a 20x20). Triángulos mayores deben agregarse a rejillas anuales o trimestrales de 20x20 o menos.
- Escala de `earned_premium`: solo debe pasarse para primas devengadas de seguros P&C (escala de loss ratio), especialmente cuando la exposición crece entre 2x y 5x entre periodos de origen. Nunca debe pasarse como earned_premium recuentos de unidades, saldos de préstamos ni número de suscriptores; en cohortes no aseguradoras debe dejarse como `None`.
- Rupturas estructurales abruptas y shocks catastróficos: bajo cambios bruscos de régimen de desarrollo, diagnósticos emparejados como Munich o benchmarks de Chain-Ladder pueden superar las proyecciones zero-shot. Debe usarse junto con diagnósticos actuariales tradicionales (Mack / Munich) y juicio humano bajo ASOP 43 / ASOP 56.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de proyecciones poco fiables fuera del dominio de entrenamiento (tamaños de matriz no vistos, regímenes estructurales distintos).
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial y de investigación con atribución NOTICE; no se requiere login en Hugging Face.
- Caveat para producción: el modelo no sustituye la validación actuarial humana; la model card recomienda explícitamente acompañarlo de diagnósticos tradicionales y juicio experto.

## Enlaces

- Hugging Face: https://huggingface.co/survq/Kestrel-1-Triangle-Lite
- Space de demostración interactiva: https://huggingface.co/spaces/survq/Kestrel-1-Triangle-Forecaster
- Paquete PyPI: https://pypi.org/project/survq/
- Calculadoras web gratuitas: https://survq.com/tools/
- Documentación para Python, R y agentes de IA: https://survq.com/docs/
- Lista de espera de Kestrel-1-Triangle-Max: https://survq.com/#waitlist
- Notebook de benchmark reproducible: https://huggingface.co/survq/Kestrel-1-Triangle-Lite/blob/main/kestrel_benchmark.ipynb
- CAS Schedule P (fuente de datos de benchmark): https://www.casact.org/publications-research/research/research-resources/loss-reserving-data-pulled-naic-schedule-p
