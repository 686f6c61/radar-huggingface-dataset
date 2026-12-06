# ZenoDivergent/zeno-divergent-v101

## Resumen

Zeno v1.01 es un modelo de "modelo de modelos" (model-of-models) desarrollado por ZenoDivergent para meta-forecasting: recibe un panel de predicciones heterogéneas sobre una misma pregunta (procedentes de modelos estadísticos, mercados de predicción, encuestas de expertos o ensembles meteorológicos) y emite una predicción agregada junto con una decisión explícita sobre si conviene confiar en ella. No es un modelo de lenguaje: es una red neuronal de regresión tabular de 2.742.330 parámetros entrenada de forma conjunta sobre 12 dominios distintos, desde hospitalizaciones por gripe hasta precios de criptomonedas.

La relevancia del modelo reside en su enfoque de calibración y selección dinámica de expertos: en lugar de promediar el panel ciegamente, aprende cuándo la multitud acierta y cuándo está a punto de equivocarse de forma confiada, devolviendo además una puntuación de alerta temprana (AUC de hasta 0,80 en hospitalizaciones por gripe y mercados de predicción). El modelo respeta estrictamente la información disponible en el momento de la decisión, descartando predicciones publicadas con posterioridad y agrupando forecasters relacionados en familias para evitar doble conteo.

Se distribuye en PyTorch, safetensors y ONNX, con una API alojada gratuita y un endpoint MCP para agentes. La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 0,1 GB. Es un research preview, no una señal de trading, y varios dominios aún no tienen veredicto medido por falta de semanas de examen suficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de regresion tabular (no transformer); entrada de panel con mascara, one-hot de familia, tipo de forecast, fuente y probabilidad de referencia |
| Parametros totales | 2.742.330 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; el modelo procesa un panel de forecasters por consulta, sin ventana de tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, safetensors y ONNX (un fichero por dominio en `onnx/`) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal feed-forward para regresion tabular que consume un tensor de entrada compuesto por `x`, `mask`, `family_onehot`, `kind`, `src` y `ref_p`, y produce como salidas `p`, `quantiles_z`, `panel_warning` y `abstain`. El diseño trata cada panel de forecasters como un conjunto con máscara: las predicciones publicadas después del instante de decisión se enmascaran y los forecasters relacionados se agrupan en familias mediante el one-hot de familia, de modo que el modelo aprende a ponderar fuentes correlacionadas como una sola señal. La salida `abstain` actúa como mecanismo de abstención calibrada que alimenta la decisión `sit_out`.

El entrenamiento es conjunto sobre 12 dominios (crypto, economy-ecb, economy-philfed, energy, forecastbench, health-covid, health-flu, health-rsv, markets, markets-cross-venue, sea y weather-ensemble), con evaluación en semanas de examen no vistas. La métrica de skill se define como reducción de error frente al mejor rival simple seleccionado en días de selección separados: log loss para preguntas binarias y pinball loss para rangos. No se especifican en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplica en un modelo de regresión). La innovación destacable es el enfoque model-of-models con enmascaramiento temporal estricto y agrupación de familias de forecasters.

## Capacidades

- Meta-forecasting numérico: agrega paneles de predicciones puntuales, probabilísticas o por cuantiles (q05/q50/q95) en una única predicción calibrada.
- Decisión de confianza: devuelve `trust_zeno`, `sit_out` o `use_reference` según su ventaja medida en cada dominio.
- Alerta temprana de panel: `panel_warning` estima la probabilidad de que la multitud esté confiadamente equivocada (AUC 0,80 en gripe y mercados de predicción; 0,73 en ensembles meteorológicos).
- Abstención calibrada: salida `abstain` que cuantifica la incertidumbre del propio modelo.
- Respeto temporal estricto: descarta forecasters con `available_at` posterior a `decision_at`.
- Agrupación de familias de forecasters para evitar doble conteo de señales correlacionadas.
- Evidencia por dominio: devuelve skill, intervalo de confianza al 95% y número de casos de examen del campo consultado.
- Integración con agentes vía MCP (herramienta `zeno_check_v101`).
- Capacidades multilingües, de código, visión o tool calling genérico: no disponibles (no es un modelo generativo).

## Casos de uso

- Gestión de riesgo en mercados de predicción: dado un panel de cotizaciones sobre un evento binario, el modelo indica si conviene confiar en su agregación o mantenerse fuera (`sit_out`) cuando detecta que la multitud puede estar confiadamente equivocada.
- Previsión de demanda energética: agregación de múltiples modelos de demanda con enmascaramiento temporal para producir una predicción puntual o por cuantiles antes de la hora de decisión.
- Vigilancia epidemiológica: combinación de forecasts de hospitalizaciones por gripe, COVID o RSV de distintos equipos, con alerta temprana cuando el panel se desvía de forma sistemática.
- Trading algorítmico de cripto a corto plazo: agregación de predicciones horarias de BTC/ETH con skill medido del +7,4% frente a una multitud calibrada, útil como capa de filtrado sobre señales propias.
- Ensemble meteorológico: consolidación de predicciones de ensembles de weather en una distribución agregada con alerta de panel (AUC 0,73 en member warning).
- Evaluación de encuestas de expertos: para dominios como Philadelphia Fed o ECB, el modelo devuelve por defecto la respuesta de referencia (`use_reference`) porque no tiene ventaja medida, lo que evita sobreconfiar en la agregación.
- Automatización de pipelines de forecasting con agentes: exposición vía MCP permite que un agente LLM consulte a Zeno como herramienta especializada en agregación numérica.

## Benchmarks y rendimiento

Resultados por dominio en semanas de examen no vistas (skill = reducción de error frente al mejor rival simple; log loss para binario, pinball loss para rangos):

| Dominio | Skill | Intervalo 95% | Casos de examen | Respuesta por defecto | ONNX |
|---|---|---|---|---|---|
| Sea state | no medido (<5 semanas) | — | 4.532 | Zeno | sí |
| Energy demand (GB) | no medido (<5 semanas) | — | 2.731 | Zeno | solo PyTorch |
| Flu hospitalisations | +16,4% | +10,9% a +21,4% | 3.553 | Zeno | sí |
| Cross-venue markets | +12,1% | +7,5% a +18,0% | 16 | Zeno | sí |
| Crypto (BTC/ETH horario) | +7,4% | +5,3% a +9,4% | 17.138 | Zeno | sí |
| Weather ensembles | no medido (<5 semanas) | — | 6.543 | Zeno | sí |
| Prediction markets | +0,4% | -0,3% a +0,9% | 10.220 | Zeno | sí |
| RSV hospitalisations | -1,0% | -3,9% a +1,0% | 521 | Zeno | sí |
| ForecastBench | -1,9% | -4,7% a +0,9% | 4.819 | Zeno | sí |
| COVID-19 hospitalisations | -2,4% | -11,8% a +5,2% | 1.331 | Zeno | sí |
| Philadelphia Fed survey | -2,4% | -3,7% a -1,1% | 380 | reference | sí |
| ECB professional forecasters | -17,3% | -24,9% a -7,8% | 58 | reference | sí |

Alertas tempranas (AUC):

| Dominio | Tipo de alerta | AUC |
|---|---|---|
| Flu hospitalisations | member warning | 0,80 |
| Prediction markets | member warning | 0,80 |
| Prediction markets | panel warning | 0,80 |
| Weather ensembles | member warning | 0,73 |

## Requisitos de hardware

- VRAM estimada: muy reducida; con 2,74 M de parámetros, los pesos en fp32 ocupan aproximadamente 11 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; el modelo está pensado para ejecutarse en CPU (`load(path, "cpu")` en el ejemplo de la model card). Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en todas; también en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo, safetensors (`zeno_v101.st_load.load_safetensors`), ONNX Runtime (un fichero por dominio), API alojada en `zenodivergent.dev` y endpoint MCP para agentes.
- Latencia y throughput: no disponibles en la información proporcionada; la paridad ONNX frente a PyTorch está verificada dentro de 1e-5 según `onnx-parity.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zeno v1.01 | Red tabular de meta-forecasting | 2,74 M | no aplica | Agregación de paneles con alerta y abstención | Apache 2.0 | HF + API + MCP |
| Media/mediana del panel (baseline) | Estadístico | 0 | no aplica | Agregación simple | — | trivial |
| Ensemble stacking clásico | Regresión | variable | no aplica | Combinación lineal aprendida | — | implementación propia |
| Modelos de forecasting por dominio (p. ej. ARIMA, Prophet) | Series temporales | variable | no aplica | Predicción univariante | variable | amplia |

No se dispone en la información proporcionada de comparativas publicadas frente a otros modelos de meta-forecasting concretos con nombre propio; la model card solo compara contra "el mejor rival simple" seleccionado en días de selección separados.

## Limitaciones y advertencias

- Research preview explícito: no debe usarse como señal de trading ni como única base para decisiones de alto riesgo.
- Varios dominios (sea, energy, weather) no tienen veredicto medido por falta de semanas de examen; su respuesta por defecto es Zeno pero sin skill cuantificado.
- En Philadelphia Fed y ECB el modelo devuelve `use_reference` por defecto porque su skill es negativo (-2,4% y -17,3% respectivamente); en esos campos no aporta ventaja.
- El intervalo de confianza de cross-venue markets es amplio (+7,5% a +18,0%) con solo 16 casos de examen, lo que limita la fiabilidad de esa cifra.
- Depende críticamente de la calidad y del marcado temporal (`available_at`) del panel de entrada; predicciones mal fechadas pueden filtrarse y contaminar la decisión.
- No es un modelo generativo: no procesa texto, no responde preguntas en lenguaje natural y no soporta tool calling genérico más allá del endpoint MCP.
- No hay información sobre sesgos demográficos o de dominio, ni sobre comportamiento fuera de los 12 campos entrenados.
- Licencia Apache 2.0 permite uso comercial, pero la model card restringe explícitamente el uso como señal de trading.
- No se especifican requisitos de cuantización ni versiones GGUF; el despliegue en llama.cpp u Ollama no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/ZenoDivergent/zeno-divergent-v101
- API alojada (check): https://zenodivergent.dev/api/public/v1/v101/check
- Endpoint MCP: https://zenodivergent.dev/api/public/v1/mcp
- Paridad ONNX: fichero `onnx-parity.json` dentro del repositorio de Hugging Face
- Paper, blog o repositorio adicional: no disponibles en la información proporcionada
