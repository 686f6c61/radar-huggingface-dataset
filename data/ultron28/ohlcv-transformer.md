# Ultron28/ohlcv-transformer

## Resumen

Ultron28/ohlcv-transformer es un modelo fundacional de series temporales financieras desarrollado por Suryaansh Prithvijit Singh (Airborne AI / AirborneHRS). Se trata de un Conformer híbrido convolución-atención de 1.189B parámetros (1.189.135.740 exactos, repartidos en 283 tensores) preentrenado sobre 14 años naturales de barras OHLCV de 1 minuto (2010-2023) de 15 activos líquidos de renta variable estadounidense (AAPL, AMD, AMZN, BAC, GOOGL, INTC, IWM, JPM, META, MSFT, NFLX, NVDA, QQQ, SPY, TSLA).

El modelo aborda el problema de la previsión de microestructura de mercado multi-horizonte: dado un contexto de hasta 2.048 minutos (unas 34 horas) de barras OHLCV, produce logits direccionales para múltiples horizontes temporales (1m, 5m, 15m, 60m, 1d). Su relevancia radica en ser una arquitectura fundacional específica de dominio financiero con auditoría determinista publicada, incluida telemetría de preentrenamiento, análisis de deriva de pesos y evaluaciones walk-forward sobre 2024, 2025 y 2026, además de pruebas de olvido catastrófico sobre crisis previas (COVID 2020, shock de tipos de la Fed 2022).

El modelo se distribuye bajo licencia Apache 2.0, está implementado en PyTorch y se publica junto con una monografía unificada y tres estudios de investigación adicionales, además de un cuaderno de Colab para reproducibilidad. El repositorio ocupa 3.069,3 GB, lo que refleja la inclusión de pesos, checkpoints y artefactos de auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido convolución-atención (transformer con módulos convolucionales) |
| Parametros totales | 1.189.135.740 (1.189B) en 283 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 minutos (~34 horas) de barras de 1 minuto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés; el modelo opera sobre datos numéricos, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoints nativos; no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un Conformer: una arquitectura híbrida que combina bloques convolucionales (para capturar patrones locales en la serie temporal) con mecanismos de atención (para dependencias de largo alcance). La entrada son barras OHLCV de 1 minuto y la salida son logits direccionales para varios horizontes temporales. El preentrenamiento se realizó sobre 168 shards Parquet mensuales (2010-2023), con 15.030 pasos de optimización, sobre el dataset mito0o852/OHLCV-1m. El entrenamiento usa pérdida BCE para los logits direccionales y se documenta una auditoría de geometría coseno global en float64, con deriva de Frobenius del 0,5439% entre la época 3 y el walk-forward de 2024, y del 0,7860% acumulado hasta 2025.

La model card describe innovaciones de evaluación más que de arquitectura: descomposición de barras planas (retorno exactamente cero), calibración de umbral previo, AUC estricto sobre barras no nulas (NZAUC), análisis de sensibilidad por ablación de canales con controles aleatorios de 341 y 682 canales, y una prueba de que el pico aparente a 15m en la sensibilidad L2 es un efecto de denominador (la norma RMS de z a 15m es 0,0405 frente a 0,2041 a 1m). También se documenta una política de ejecución congelada seleccionada sobre 2024 con pasos no solapados S_h = ceil(tau_h / 32).

## Capacidades

- Previsión direccional multi-horizonte sobre barras OHLCV de 1 minuto: logits para 1m, 5m, 15m, 60m y 1d.
- Modelado de microestructura de mercado con contexto de hasta 2.048 minutos.
- Discriminación estadística documentada: ROC-AUC de 1m de 0,5375 / 0,5262 / 0,5274 sobre 2024 / 2025 / 2026; NZAUC de 0,5248 / 0,5138 / 0,5159.
- Precisión calibrada por prior de 52,04% / 51,23% / 51,25% (2024 / 2025 / 2026).
- Precisión estricta bidireccional a 5m de 51,74% (2024) y 51,18% (2026).
- Evaluación de olvido catastrófico sobre crisis previas (COVID 2020-03, shock Fed 2022-06) con AUC estable (0,5130 → 0,5135).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM; es un modelo numérico de series temporales.
- Capacidades multilingües: no aplica (entrada numérica, etiqueta de idioma "en" por convención del Hub).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Señal direccional a 1 minuto para sistemas de trading de alta frecuencia: el modelo produce logits por barra con contexto de 2.048 minutos, adecuado para alimentar un motor de ejecución que opere con pasos no solapados S_h = ceil(tau_h / 32).
- Filtro de régimen a 60m y 1d: usar los logits de horizontes largos como capa de confirmación antes de ejecutar señales de corto plazo, reduciendo falsos positivos en momentos de baja volatilidad.
- Investigación en microestructura: analizar la sensibilidad por canal (Meso K=15,31 frente a controles aleatorios de 682 canales) para identificar qué canales de entrada contribuyen a la predicción.
- Backtesting walk-forward: el modelo incluye cohorts estratificados de 2024 (8.044 ventanas), 2025 (8.060) y 2026 (8.100), lo que permite reproducir evaluaciones fuera de muestra con intervalos de confianza por block-bootstrap.
- Detección de barras planas y ajuste de umbrales: la descomposición de barras con retorno cero (7,86% en 2024, 6,85% en 2025, 6,46% en 2026) permite calibrar umbrales de decisión y evitar el sesgo de umbral estático z > 0, que dispara el 0,0% de las veces.
- Auditoría de deriva de pesos en producción: el análisis de geometría coseno en float64 permite monitorizar el drift del modelo entre reentrenamientos y detectar degradación antes de que afecte a las señales.
- Estudio de olvido catastrófico: evaluar sobre shards de crisis (2020-03, 2022-06) para verificar que el modelo mantiene capacidad discriminativa en regímenes extremos.

## Benchmarks y rendimiento

| Metrica | 2024 | 2025 | 2026 |
|---|---|---|---|
| ROC-AUC 1m (todas las barras) | 0,5375 | 0,5262 | 0,5274 |
| ROC-AUC 1m estricto no nulo (NZAUC) | 0,5248 | 0,5138 | 0,5159 |
| Precisión calibrada por prior | 52,04% | 51,23% | 51,25% |
| Precisión estricta bidireccional 5m | 51,74% | no disponible | 51,18% |
| Barras planas (retorno cero) | 7,86% | 6,85% | 6,46% |
| P(y > 0) 1m | 46,51% | 46,36% | 46,15% |

| Metrica de olvido | Valor |
|---|---|
| AUC pre-2024 (7.896 ventanas) | 0,5130 → 0,5135 |
| Delta AUC COVID 2020-03 (1m) | +0,0052 [+0,0015, +0,0084] |
| Delta AUC forward 2026 (1m) | +0,0022 [+0,0001, +0,0040] |
| Deriva Frobenius Ep3 → WF-2024 | 0,5439% (cos exacto 0,99998521) |
| Deriva Frobenius WF-2024 → WF-2025 | 0,5725% (cos exacto 0,99998361) |
| Deriva acumulada Ep3 → WF-2025 | 0,7860% (cos exacto 0,99996911) |

No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) en la información disponible; las métricas son específicas de series temporales financieras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1.189B parámetros, una estimación orientativa en fp16 sería de unos 2,4 GB de pesos, más activaciones y buffers de contexto de 2.048 minutos; en fp32, unos 4,8 GB solo de pesos.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo con suficiente VRAM (RTX 3090, RTX 4090, RTX 5090) en fp16, y en A100/H100 para lotes grandes o fp32.
- Cabe en GPU de consumo: probablemente sí en fp16 con las GPUs citadas, aunque el autor no lo confirma.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de series temporales).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultron28/ohlcv-transformer | 1,189B | 2.048 min | Previsión OHLCV multi-horizonte | Apache 2.0 | Hugging Face |
| Alternativas de series temporales financieras | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (fundacionales de microestructura financiera con este tamaño y contexto) en la documentación proporcionada.

## Limitaciones y advertencias

- El rendimiento discriminativo es modesto: ROC-AUC de 1m en torno a 0,52-0,54, apenas por encima del azar; la precisión calibrada ronda el 51-52%.
- El umbral no calibrado z > 0 no dispara ninguna señal (0,0%), lo que exige calibración por prior antes de cualquier uso en producción.
- El sesgo hacia barras planas y la asimetría de clases (P(y > 0) ≈ 46%) pueden inducir predicciones degeneradas si no se ajusta el umbral.
- Entrenado solo con 15 activos estadounidenses (2010-2023); la generalización a otros mercados, activos o regímenes no está validada.
- Riesgo de sobreajuste a regímenes históricos: aunque se documenta ausencia de olvido en crisis previas, el periodo de evaluación 2024-2026 es limitado.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; su uso está restringido a previsión numérica de series temporales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre resultados financieros; cualquier uso en trading conlleva riesgo de pérdida.
- El repositorio de 3.069,3 GB incluye artefactos de auditoría y checkpoints; la descarga completa es costosa y puede requerir almacenamiento dedicado.
- No se documentan tipos de cuantización ni formatos alternativos (GGUF, safetensors), lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Ultron28/ohlcv-transformer
- GitHub: https://github.com/AirBorneAI/ohlcv-transformer
- DOI (Zenodo): https://doi.org/10.5281/zenodo.23466965
- Cuaderno de Colab: https://colab.research.google.com/github/AirBorneAI/ohlcv-transformer/blob/main/OHLCV_Transformer_Colab.ipynb
- Dataset: https://huggingface.co/datasets/mito0o852/OHLCV-1m
- Perfil del autor en Hugging Face: https://huggingface.co/Ultron28
- GitHub del autor: https://github.com/Ultron09
