# qaz1029/FX-Trading

## Resumen

FX-Trading es un repositorio de artefactos de investigación publicado por el usuario qaz1029 (con código asociado en el repositorio GitHub Sharar12/FX-Trading) que contiene checkpoints entrenados en PyTorch, métricas de evaluación, curvas de equidad y registros de experimentos para tres flujos de trabajo de aprendizaje profundo aplicados a series temporales de divisas (forex). No es un modelo generativo: es un conjunto de pesos y resultados experimentales orientados a clasificación direccional del siguiente tick, predicción multi-horizonte de velas y un Transformer multi-marco temporal con cabezas de cuantiles y de dirección binaria BUY/SELL.

El componente central es `MultiTimeframeTransformer`, un encoder Transformer con tokenizador de parches por marco temporal, 7 MLP expertos con gating softmax aprendido y cabezas específicas por marco temporal (P10/P50/P90) más una cabeza de dirección binaria y una cabeza opcional de triple barrera TP/SL. El checkpoint más destacado, `mtf_1m_multi`, tiene 173.066 parámetros activos y se entrenó sobre datos de múltiples pares a 1 minuto.

Su relevancia actual es metodológica, no de rendimiento: el propio autor documenta que los resultados son líneas base de investigación sin ventaja predictiva demostrable (precisión direccional del 51,84% frente al 50,08% de la clase mayoritaria, AUC ROC de 0,5355 y una política TP/SL simulada con pérdida de 1,096 bps por operación tras costes de 1,2 bps). El repositorio ocupa 0,3 GB y el código requiere CUDA sin alternativa en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multi-marco temporal (`MultiTimeframeTransformer`) con tokenizador de parches, encoder pre-LN, 7 expertos MLP con gating softmax, cabezas de cuantiles P10/P50/P90, cabeza direccional binaria BUY/SELL y cabeza opcional de triple barrera TP/SL. También incluye experimentos con `logit`, `mlp`, `lstm` y `tcn` |
| Parametros totales | 173066 parámetros en el checkpoint principal `mtf_1m_multi`; no disponible para el resto de checkpoints |
| Parametros activos | No disponible (no es un modelo MoE en el sentido habitual; el gating sobre 7 expertos MLP es interno al encoder) |
| Longitud de contexto | No disponible como ventana de tokens de texto; opera sobre ventanas de velas (por ejemplo, 60 o 64 velas en los experimentos `l60`/`l64`) y horizontes de predicción de hasta 100 velas |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en PyTorch `.pt` sin cuantización publicada) |
| Idiomas soportados | No aplica (modelo numérico de series temporales); la model card declara `en` como idioma de documentación |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, checkpoints `best.pt` y `last.pt` con `model_kwargs` embebidos) |

## Arquitectura y entrenamiento

El pipeline de código (no incluido en el repo de Hugging Face, sino en GitHub en el commit `798693b` del 20 de diciembre de 2026) implementa tres flujos: clasificación direccional del siguiente tick con cinco familias de modelos (`logit`, `mlp`, `lstm`, `tcn`, `transformer`), predicción multi-horizonte de las siguientes 100 velas como trayectoria de retornos logarítmicos por vela en once intervalos (5s, 10s, 30s, 1m, 5m, 10m, 15m, 30m, 1h, 4h y 1d), y la plataforma multi-marco temporal `MultiTimeframeTransformer`. Esta última recibe como características principales un bloque OHLCV normalizado de forma causal con 11 características por marco temporal, tokeniza parches por marco y los procesa con un encoder Transformer pre-LN.

Sobre el encoder se conectan 7 expertos MLP con gating softmax aprendido, cabezas de cuantiles por marco temporal (P10, P50, P90), una cabeza de dirección binaria anclada sin clase HOLD (asigna BUY cuando `EV_long >= EV_short` y SELL en caso contrario) y una cabeza opcional de triple barrera para TP/SL. Los datos de entrenamiento proceden de series de forex a múltiples intervalos; no se detallan en la información proporcionada el número de tokens ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). El entrenamiento es exclusivamente en GPU con PyTorch 2.16, CUDA 13.2 y Python 3.12, sin fallback a CPU.

## Capacidades

- Clasificación direccional del siguiente tick/vela en cinco arquitecturas comparadas (`logit`, `mlp`, `lstm`, `tcn`, `transformer`).
- Predicción multi-horizonte de las siguientes 100 velas como trayectoria de retornos logarítmicos por vela.
- Cobertura de once marcos temporales: 5s, 10s, 30s, 1m, 5m, 10m, 15m, 30m, 1h, 4h y 1d.
- Estimación de cuantiles por marco temporal (P10, P50, P90) para incertidumbre en la predicción.
- Señal direccional binaria BUY/SELL con criterio de valor esperado (`EV_long` frente a `EV_short`), sin clase HOLD.
- Cabeza opcional de triple barrera TP/SL para simulación de operaciones.
- Gating aprendido sobre 7 expertos MLP que especializan patrones de mercado.
- Configuración multi-par (checkpoint `mtf_1m_multi` entrenado con datos agrupados de varios pares) y mono-par (`mtf_1m_l60`, ventana de 60 velas).
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Investigación académica de predicción de series financieras: uso del checkpoint `mtf_1m_multi` y los scripts `step2_train_validate.py` y `step3_test.py` como línea base reproducible para comparar nuevas arquitecturas sobre el mismo conjunto de evaluación de 999.821 anclas.
- Backtesting de políticas de trading: la cabeza de triple barrera TP/SL permite simular políticas como ±12 bps de take-profit y stop-loss y medir el rendimiento neto tras costes de 1,2 bps por operación.
- Comparación de arquitecturas para clasificación direccional: los artefactos en `artifacts/{logit,lstm,mlp,tcn,transformer}_1h/` permiten contrastar AUC ROC y Sharpe neto entre familias de modelos sobre el mismo intervalo de 1 hora.
- Análisis de calibración probabilística: las cabezas de cuantiles P10/P50/P90 sirven para estudiar la calidad de la incertidumbre predictiva en horizontes multi-vela.
- Evaluación de la sensibilidad a costes de transacción: los resúmenes `summary.csv` y `summary.md` permiten comprobar cómo varía el Sharpe neto del Transformer a 1 hora (documentado como +0,39 tras 0,6 bps por pierna).
- Docencia y formación en pipelines de deep learning financiero: el repositorio sirve como ejemplo completo de código, checkpoints, curvas de entrenamiento, registros y métricas para reproducir un flujo de investigación extremo a extremo.
- Auditoría de honestidad metodológica: la estructura de artefactos y las advertencias explícitas del autor sobre ausencia de ventaja predictiva lo convierten en un caso práctico para enseñar a diferenciar líneas base de resultados con señal real.

## Benchmarks y rendimiento

| Modelo / configuración | Métrica | Valor |
|---|---|---|
| `mtf_1m_multi` (binario SELL/BUY, 173.066 parámetros, epoch 20, 999.821 anclas) | Precisión direccional en test | 51,84% |
| `mtf_1m_multi` | Clase mayoritaria en train | 50,08% |
| `mtf_1m_multi` | Precisión balanceada | 51,87% |
| `mtf_1m_multi` | ROC-AUC | 0,5355 |
| `mtf_1m_multi` | Política TP/SL ±12 bps, resultado medio por operación tras 1,2 bps de coste | −1,096 bps |
| Clasificación 1h (`summary.md`) | AUC de test en todos los modelos | 0,52–0,53 |
| Clasificación 1h (`summary.md`) | Único modelo con resultado neto positivo tras 0,6 bps por pierna | Transformer, Sharpe neto +0,39 |
| Barrido de forecasting (`forecast_summary.md`) | Skill y precisión direccional en todos los intervalos | ≈ 0 y ≈ 50% |

Los datos anteriores proceden de los ficheros `artifacts/mtf_1m_multi/test/results.json`, `summary.md` y `forecast_summary.md` del repositorio. El autor califica explícitamente el barrido de forecasting como una comprobación de infraestructura y no como evidencia de ventaja predictiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 173.066 parámetros en el checkpoint principal, la huella de pesos es mínima (del orden de megabytes en fp32), aunque no se documenta el pico de memoria de entrenamiento ni de inferencia.
- GPU recomendadas: no disponible. La model card indica únicamente que se requiere CUDA y que no existe fallback a CPU ("CUDA GPU required, no CPU fallback"), sin especificar modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el requisito de CUDA y el tamaño reducido del modelo sugieren compatibilidad con cualquier GPU NVIDIA con soporte CUDA 13.2; no obstante, no se aporta confirmación en la documentación disponible.
- Opciones de despliegue: el flujo documentado es descargar los checkpoints con `huggingface_hub.snapshot_download` (patrón `checkpoints/**`) y ejecutar la evaluación con `python step3_test.py --checkpoint checkpoints/mtf_1m_multi/best.pt` sobre PyTorch 2.16 con CUDA 13.2 y Python 3.12. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FX-Trading (`qaz1029/FX-Trading`) | 173.066 en `mtf_1m_multi`; no disponible en el resto | Ventanas de 60–64 velas; predicción de hasta 100 velas; 11 marcos temporales | Precisión direccional 51,84%, ROC-AUC 0,5355; Sharpe neto +0,39 en Transformer 1h | MIT | Hugging Face + GitHub (commit `798693b`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (predicción de series temporales de forex con Transformer multi-marco temporal) con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Ausencia de ventaja predictiva demostrada: el propio autor califica los resultados como líneas base de investigación y no como evidencia de rentabilidad o de capacidad de previsión.
- Precisión direccional muy débil: 51,84% frente al 50,08% de la clase mayoritaria, con ROC-AUC de 0,5355, lo que indica una capacidad discriminativa marginal.
- Política TP/SL simulada con pérdida: −1,096 bps por operación tras 1,2 bps de coste en el experimento agrupado `mtf_1m_multi`, por lo que no debe interpretarse como estrategia operativa.
- Barrido de forecasting sin señal: skill ≈ 0 y precisión direccional ≈ 50% en todos los intervalos, documentado explícitamente como comprobación de infraestructura.
- Sesgos conocidos: no se documentan análisis de sesgo demográfico (no aplica) ni de sesgo de mercado; el entrenamiento sobre datos históricos de forex introduce riesgo de sobreajuste a regímenes pasados, aunque no se cuantifica en la documentación disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de sobreinterpretar predicciones cuantitativas sin base estadística; el propio repositorio incluye una sección de advertencia sobre citar cualquier número fuera de contexto.
- Limitaciones de contexto e idioma: la ventana de entrada es de decenas de velas (60 o 64 en los experimentos publicados) y la predicción multi-horizonte se limita a 100 velas; el modelo no procesa texto ni datos fuera de las características OHLCV normalizadas de forma causal (11 características por marco temporal).
- Requisito estricto de hardware: el pipeline exige CUDA y no ofrece fallback a CPU, lo que limita su ejecución a entornos con GPU NVIDIA.
- Restricciones de licencia: MIT permite uso comercial con atribución, pero el autor declara que el repositorio se proporciona solo con fines de investigación académica y que nada de lo contenido constituye asesoramiento financiero o de inversión.
- Caveats de producción: no debe desplegarse en un sistema de trading real sin validación independiente; los artefactos están vinculados al commit `798693b` de GitHub y el código no está duplicado en el repositorio de Hugging Face, por lo que es imprescindible clonar el repositorio companion para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/qaz1029/FX-Trading
- GitHub (código): https://github.com/Sharar12/FX-Trading
- Commit sincronizado: https://github.com/Sharar12/FX-Trading/commit/798693b09fe0998158e083b9fabd3ad1251418e9
- README de GitHub: https://github.com/Sharar12/FX-Trading#readme
