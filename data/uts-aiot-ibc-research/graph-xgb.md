# uts-aiot-ibc-research/graph-xgb

## Resumen

graph-xgb es un modelo hibrido en dos etapas desarrollado por uts-aiot-ibc-research que predice cinco parametros de radiofrecuencia 4G/LTE en interior (RSSI, RSRP, RSRQ, SNR y CQI) a partir de mediciones dispersas de walk-test en un unico edificio de varias plantas. Combina un backbone de red neuronal de grafos (Spider-GNN, presentado en BESC 2025) con un ensemble de regresores XGBoost, uno por objetivo.

El modelo resuelve el problema de reconstruir la cobertura interior de LTE a partir de mediciones exteriores e interiores calibradas, usando un grafo KNN espacial de 613 nodos y 9 668 aristas. La etapa GNN genera un embedding de 128 dimensiones que se reduce a 10 mediante PCA y se concatena con 14 caracteristicas espaciales crudas, alimentando 45 regresores XGBoost (5 objetivos x 9 semillas).

Es relevante por su enfoque hibrido GNN + boosting tabular para regresion geoespacial de senal RF, publicado en el paper arXiv:2611.26828 sobre reconstruccion de senal 5G outdoor-to-indoor mediante sensing RF aereo con UAV. El modelo tiene 141 K parametros en la etapa GNN y un rendimiento medio de R² = 0.421 en test, con buenos resultados en RSSI (0.759) y RSRP (0.770).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida en dos etapas: GNN (GATv2Conv x2 con hidden=32, 4 heads, edge_dim=4, LayerNorm + GELU + Dropout 0.3) + ensemble de XGBoost por objetivo (9 semillas por objetivo) |
| Parametros totales | 141 K parametros en el backbone GNN; tamano de los 45 regresores XGBoost no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de regresion sobre grafos, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `gnn.pt` (state_dict de PyTorch), `pca.pkl` (pickle de sklearn PCA + StandardScaler), `xgb.pkl` (pickle de dict[target, list[XGBRegressor]]) |

## Arquitectura y entrenamiento

El backbone Spider-GNN aplica dos capas GATv2Conv sobre un grafo KNN espacial de puntos de medicion. La primera capa proyecta las 14 caracteristicas de entrada a 32x4 = 128 dimensiones con edge_dim=4; la segunda mantiene 128 dimensiones. Tras LayerNorm, GELU y Dropout(0.3), un MLP compartido produce un embedding de 128 dimensiones. Aunque el modelo entrena cabezas por objetivo (RSSI, RSRP, RSRQ, SNR, CQI), estas no se usan en inferencia: solo el embedding compartido alimenta la etapa XGBoost.

La segunda etapa aplica PCA (128 -> 10) sobre el embedding normalizado con StandardScaler y concatena el resultado con las 14 caracteristicas espaciales crudas, formando una entrada de 24 dimensiones para el ensemble de 9 XGBoostRegressor por objetivo. Las predicciones se promedian en inferencia y, para CQI, se recortan y redondean al rango [0, 15]. El backbone GNN se congela tras el entrenamiento.

Los datos de entrenamiento son 613 nodos (384 internos + 229 de contexto externo) de un unico edificio multi-planta, con 9 668 aristas; split 268 / 58 / 58 (train / val / test). Las mediciones son de 4G LTE en Bandas 3 y 28, con 5G desactivado en el terminal durante la recogida. No se reporta RLHF, DPO ni tecnicas de alineacion (no son aplicables a este tipo de modelo).

## Capacidades

- Regresion tabular/geoespacial de cinco parametros RF (RSSI, RSRP, RSRQ, SNR, CQI) a partir de features espaciales y de grafo.
- Aprendizaje de representaciones sobre grafos KNN espaciales mediante GATv2Conv.
- Ensemble de XGBoost con promediado de 9 semillas por objetivo para reducir varianza.
- Prediccion en unidades fisicas (dBm, dB, step de CQI) con post-procesado de CQI a rango [0, 15].
- Inferencia sobre grafos congelados; el modelo no es generativo ni conversacional.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Planificacion de cobertura interior LTE: reconstruir un mapa continuo de RSSI y RSRP a partir de un conjunto disperso de walk-tests, permitiendo identificar zonas de baja cobertura sin realizar campanas exhaustivas.
- Validacion de despliegues de small cells o repetidores: predecir la mejora de SNR y RSRP en puntos criticos antes de instalar hardware, usando el grafo existente del edificio.
- Monitorizacion de calidad de servicio en interiores: estimar CQI y RSRQ en zonas no muestreadas para priorizar intervenciones de red.
- Integracion con plataformas de orquestacion de red: el modelo se sirve mediante un servidor FastAPI incluido en el repositorio fuente y se consulta desde un frontend Next.js para visualizacion de mapas.
- Investigacion en reconstruccion de senal RF: punto de partida reproducible (dataset publico y pesos MIT) para comparar enfoques GNN, boosting tabular o hibridos en el mismo benchmark.
- Prediccion asistida por mediciones UAV: el paper asociado plantea la reconstruccion outdoor-to-indoor con sensing aereo; el modelo sirve como componente de inferencia en ese pipeline.
- Analisis de interferencia acotado: estimar SNR/CQI de forma aproximada cuando no hay equipos de medida de interferencia disponibles, con las limitaciones de R² bajo documentadas.

## Benchmarks y rendimiento

Resultados en el subconjunto de test de 58 nodos (configuracion v8):

| Objetivo | R² | RMSE | Unidad |
|---|---|---|---|
| RSSI | 0.759 | 6.43 | dBm |
| RSRP | 0.770 | 6.36 | dBm |
| RSRQ | 0.268 | 1.70 | dB |
| SNR | 0.146 | 6.06 | dB |
| CQI | 0.195 | 2.86 | step |
| Media R² | 0.421 | — | — |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; el repo ocupa 0.0 GB y el backbone GNN pesa ~579 KB, por lo que la inferencia cabe en CPU o en cualquier GPU con pocos cientos de MB.
- GPU recomendadas: no se especifican; el modelo es lo suficientemente pequeno para ejecutarse en CPU y en GPUs consumer (RTX 3060, RTX 4090) sin restricciones practicas.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 1 GB de VRAM; tambien en CPU.
- Opciones de despliegue: PyTorch para la etapa GNN, pickle/sklearn/xgboost para la etapa tabular, y un servidor FastAPI incluido en el repositorio fuente. No se reporta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graph-xgb (este) | 141 K (GNN) + 45 XGBoost | No aplica | R² medio 0.421 en test | MIT | Hugging Face + GitHub |
| Spider-GNN solo | 141 K (GNN) | No aplica | No disponible | MIT (repo fuente) | Mencionado en BESC 2025 |
| XGBoost tabular puro | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables publicados en la informacion disponible.

## Limitaciones y advertencias

- Generalizacion a un unico edificio: el modelo esta ajustado a la geometria y al grafo KNN de un edificio concreto; transferirlo a otro edificio exige reentrenar sobre un grafo nuevo.
- Objetivos limitados por interferencia: SNR (R² = 0.146) y CQI (R² = 0.195) alcanzan un techo porque las features de entrada no incluyen mediciones de interferencia; es una limitacion de datos, no de arquitectura.
- Inferencia solo sobre grafo congelado: anadir nuevos puntos de survey requiere reconstruir el grafo KNN (edge_index, edge_attr) con las estadisticas del scaler original.
- Entrenado solo con 4G LTE (Bandas 3 y 28) con 5G desactivado en el terminal; no hay garantia de comportamiento sobre 5G NR.
- Conjunto de test muy pequeno (58 nodos), lo que implica alta varianza en las metricas reportadas.
- Riesgo de alucinacion: no aplica en sentido estricto al ser un modelo de regresion, pero las predicciones fuera del dominio de entrenamiento pueden ser poco fiables.
- Licencia MIT: permite uso comercial sin restricciones, manteniendo el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/uts-aiot-ibc-research/graph-xgb
- Paper: https://arxiv.org/abs/2611.26828
- Repositorio fuente (incluye dataset y servidor FastAPI): https://github.com/uts-aiot-ibc-research/graph-xgb
- Datos de entrenamiento: https://github.com/uts-aiot-ibc-research/graph-xgb/tree/main/apps/backend/data
