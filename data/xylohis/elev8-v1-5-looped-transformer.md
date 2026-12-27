# Xylohis/elev8-v1.5-looped-transformer

## Resumen

Elev8 v1.5 es un modelo de transformer con pesos compartidos y ejecución en bucle ("looped") orientado a la predicción probabilística de series temporales financieras multi-activo. Lo publica el usuario Xylohis en Hugging Face bajo licencia Apache-2.0, con código de apoyo en un repositorio de GitHub. El modelo toma 56 series de mercado, flujos y macroeconomía con marca temporal point-in-time y produce 20 distribuciones calibradas de retorno (5 activos × 4 horizontes: 15m, 1h, 4h y 24h) en una sola pasada.

Su relevancia radica en el tamaño: con 4,18M de parámetros activos en inferencia logra un CRPS de 0,7632 en el test ciego de 2026, por delante de baselines sin parámetros, de iTransformer, de Chronos-2 (120M) y de Kronos-Small (25M) en la misma evaluación. El checkpoint empaqueta un ensamble de 5 semillas y tres niveles de calibración ACI causal en línea, con una latencia medida de 50,18 ms en un Apple M2 Pro para el ensamble completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos y bucle (looped): 2 capas Pre-LN, d_model=320, 8 cabezas, d_ff=1600, repetidas 6 veces |
| Parametros totales | 4.180.831 activos en inferencia (7,71M instanciados en PyTorch; 9,78M en state_dict por el encoder JEPA desactivado) |
| Parametros activos | 4,18M (2,88M en el tronco compartido de 2 capas) |
| Longitud de contexto | 58 tokens de entrada, ampliados hasta 76 con 3 tokens de scratchpad por pasada durante 6 pasadas |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (`elev8_v15_mac_production_weights.pt`, 186,7 MB) |
| Entradas | 56 canales: 40 de mercado (5 activos × 8 features) + 16 de flujo/macro (posicionamiento CFTC, microestructura, VIX, tipos de EE. UU., DXY, flujos ETF, perpetuo cripto) |
| Salidas | 20 distribuciones de retorno calibradas (cuantiles + probabilidades down/flat/up) |
| Empaquetado | Ensamble de 5 semillas (42, 102, 202, 302, 402) con `fast_config`, mapa de estacionalidad congelado y calibrador de 3 niveles |

## Arquitectura y entrenamiento

El nucleo es un transformer Pre-LN de dos capas con pesos compartidos (`d_model=320`, `n_heads=8`, `d_ff=1600`) que se ejecuta seis veces en bucle sobre la misma secuencia. En cada pasada se añaden tres tokens de scratchpad latente, pasando de 58 a 76 tokens. Las ramas JEPA (encoder EMA) y slow-shock estan desactivadas en esta version; los parámetros asociados permanecen en la clase del módulo pero no participan en inferencia. La salida son 20 distribuciones de retorno calibradas mediante una calibración conformal adaptativa (ACI) causal en línea con tres niveles.

El entrenamiento usa 12.071.499 filas con doble marca temporal (`event_time` y `known_at`) que abarcan de 2020-01 a 2026-12. Los datos macroeconomicos usan primeras publicaciones ALFRED y el posicionamiento CFTC solo se libera tras las 15:30 ET del viernes, evitando fugas de información. Los splits son: 2020-2024 entrenamiento, embargo de 48h, 2025 validación, embargo de 48h, 2026 test ciego. El bundle contiene los pesos de 5 semillas entrenadas hasta 2025. No se distribuyen los datos crudos por restricciones de terceros; solo se publican pesos y resultados agregados.

## Capacidades

- Predicción probabilística multi-horizonte en un solo pase sobre 20 distribuciones (5 activos × 15m/1h/4h/24h).
- Salida en cuantiles y probabilidades direccionales (down/flat/up), calibradas mediante ACI causal en línea de tres niveles.
- Procesamiento point-in-time con doble timestamp, diseñado para evitar sesgo de anticipación en datos macro y CFTC.
- Activos cubiertos: EURUSD, USDJPY, XAUUSD, NAS100 y WTI.
- Canales exógenos: VIX, tipos de EE. UU., DXY, flujos ETF, posicionamiento CFTC, microestructura y flujos de perpetuo cripto.
- Ensamblado de 5 semillas dentro del mismo checkpoint.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un modelo de series temporales.

## Casos de uso

- Investigación académica en predicción probabilística de series financieras: el modelo puede servir como baseline reproducible con puntuaciones CRPS y cobertura documentadas en el test ciego de 2026.
- Generación de intervalos de confianza para mesas de riesgo cuantitativo: la salida en cuantiles calibrados a 80% permite construir bandas de volatilidad esperada a 15m, 1h y 24h sin dependencias adicionales.
- Detección de regímenes macro: usando las 16 canales macro y de flujo en el marco point-in-time, se pueden monitorizar cambios en cobertura direccional como señal de estrés.
- Comparación de metodos de calibración: el bundle expone el calibrador de tres niveles y parámetros ACI reutilizables para evaluar calibración conformal en series financieras no estacionarias.
- Prototipado de estrategias de asignación con horizontes definidos: las salidas a 24h con mayor cobertura pueden alimentar reglas de rebalanceo en backtests experimentales.
- Benchmarking contra modelos grandes (Chronos-2, Kronos-Small, LLMs): con 4,18M de parámetros, el modelo permite comparar coste-compute frente a alternativas de 25M–120M en la misma tarea.
- Reutilización en mercados emergentes: la arquitectura de 56 canales con pesos compartidos es adaptable a otras canastas de 5 activos re-entrenando el tronco con los splits point-in-time.

## Benchmarks y rendimiento

Test ciego de año completo 2026 (42.652 pronósticos):

| Modelo | CRPS 2026 (↓) | Cobertura 80% |
|---|---:|---:|
| Elev8 v1.5 (5 semillas) | 0,7632 ± 0,0018 | 80,3% |
| Ablación interna (R=1, una pasada) | 0,7618 ± 0,0004 | 80,4% |
| iTransformer (~5M, raw) | 0,7710 ± 0,0079 | 77,8% |
| Baseline de volatilidad sin parámetros (raw) | 0,7817 | 75,3% |
| Amazon Chronos-2 (120M, raw) | 0,8050 | 75,4% |
| Tsinghua Kronos-Small (25M, calibrado) | 0,8280 | 74,3% |

Subconjunto de 4.240 pronósticos en 2026, con la misma calibración:

| Modelo | CRPS |
|---|---:|
| Elev8 v1.5 | 0,7974 |
| Gemini 4 Carbon (presupuesto de 128 tokens de thinking) | 0,8254 |
| DeepSeek V4.1 Flash (hasta 6.000 tokens de thinking) | 0,8300 |
| Baseline sin parámetros | 0,8245 |

Nota del autor sobre Qwen3.5-9B: el ajuste LoRA con 5 folds empató con una permutación aleatoria de fechas en validación 2025 y se retiró antes del lanzamiento. Comparación entre pesos congelados a final de 2024 frente a los entrenados hasta 2025: 0,7632 vs 0,7633 (p=0,68) en 2026.

## Requisitos de hardware

- El modelo activo en inferencia tiene 4,18M de parámetros, por lo que la huella de VRAM es minima (unos pocos cientos de MB considerando el estado del ensamble y los buffers de los 5 seeds; el checkpoint completo pesa 186,7 MB).
- Cabe con holgura en cualquier GPU consumer: RTX 3060/4060 en adelante, así como en CPU y en aceleración MPS de Apple Silicon.
- Despliegue recomendado: PyTorch nativo cargando el `.pt` con `torch.load` y las clases del repositorio `elev8.world_model.fast_looped_transformer`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica, al no ser un LLM).
- Latencia medida: 5,28 ms por semilla y 50,18 ms para el ensamble completo de 5 semillas con calibración de 3 niveles, en un Apple M2 Pro (16 GB, MPS).
- No se dispone de cifras de throughput para GPUs CUDA en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | CRPS 2026 (↓) | Cobertura 80% | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Elev8 v1.5 | 4,18M activos | Forecasting probabilístico multi-activo | 0,7632 | 80,3% | Apache-2.0 | Hugging Face + GitHub |
| iTransformer | ~5M | Forecasting de series temporales (raw) | 0,7710 | 77,8% | No disponible | No disponible |
| Amazon Chronos-2 | 120M | Forecasting probabilístico (raw) | 0,8050 | 75,4% | No disponible | Amazon |
| Tsinghua Kronos-Small | 25M | Forecasting financiero calibrado | 0,8280 | 74,3% | No disponible | Tsinghua |
| Baseline de volatilidad | 0 | Referencia sin parámetros | 0,7817 | 75,3% | No aplica | No aplica |

## Limitaciones y advertencias

- Zona muerta en el horizonte 4h: las tasas de acierto direccional de alta confianza en 2026 se situaron entre 52,0% y 52,7%, cercanas a una predicción aleatoria. El autor desaconseja usar ese horizonte para decisiones direccionales.
- Cobertura insuficiente en eventos extremos: aunque la cobertura anual al 80% fue 80,3%, se redujo al 49% en 12 shocks macroesconomicos extremos de 2025.
- Ganancia pequeña y dependiente del setup: en la rejilla de early stopping post-hoc 2020-2024, R=4 fue el mejor (-0,15% frente a R=1, p=0,0009). En validación walk-forward de 2025, R=1 superó ligeramente a R=6; el bucle ayudó a 24h pero perjudicó a 15m. Se propone early exit dependiente del horizonte como trabajo futuro.
- Los pesos no se han ejecutado con capital real; las tasas de acierto direccional excluyen spread, slippage y comisiones.
- Uso únicamente de investigación en ML empírico y series temporales; no constituye asesoramiento de inversión.
- Los datos crudos de mercado y noticias no se distribuyen debido a términos de terceros; solo se publican pesos y resultados agregados. Reproducir el entrenamiento completo no es posible con el repositorio.
- No se documentan capacidades multilingües porque el modelo no procesa texto ni lenguaje natural.
- Disponibilidad muy reducida: 0 descargas y 0 me gusta en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylohis/elev8-v1.5-looped-transformer
- Repositorio de código y tablas de evaluación: https://github.com/lohis-aimbot/elev8
- README en chino: README_CN.md (referenciado en la model card del repositorio)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
