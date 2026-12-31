# SathyaKumarX/aegisledger-fraud-mlp

## Resumen

AegisLedger FraudMLP es un clasificador tabular ligero implementado como un perceptrón multicapa (MLP) en PyTorch y distribuido en formato safetensors. Lo desarrolla el usuario SathyaKumarX como componente de puntuación de riesgo del proyecto AegisLedger, una plataforma orientada a riesgo financiero, detección de anillos de fraude y concesión de crédito.

El modelo resuelve un problema de clasificación binaria: estimar la probabilidad de fraude o de impago a partir de 21 características estandarizadas que combinan variables de velocidad transaccional extraídas de SQL, ratios crediticios y características de un grafo de identidades a dos saltos (construido con NetworkX). Su interés práctico radica en que integra señales de grafo de fraude en un modelo tabular compacto, entrenable e inferible en CPU y consumible directamente como pesos safetensors.

Con una arquitectura de apenas 1.232 parámetros activos por inferencia (21→32→16→1), no es un modelo de lenguaje ni un modelo fundacional: es un estimador tabular específico de dominio que debe evaluarse con cautela, dado que las métricas reportadas (ROC-AUC 1,0, PR-AUC 1,0, Brier 0,0) apuntan a una posible fuga de datos o a un conjunto de evaluación trivial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP tabular (PyTorch): Linear(21, 32) → ReLU → Dropout(0.2) → Linear(32, 16) → ReLU → Linear(16, 1) |
| Parametros totales | 1.232 (aproximado, derivado de las dimensiones de capa: 21×32+32 + 32×16+16 + 16×1+1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular fija de 21 características) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en (etiqueta de la model card; sin utilidad lingüística real al ser tabular) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es un MLP denso de tres capas con activaciones ReLU y dropout de 0,2, con una capa de salida escalar (probabilidad de fraude o de riesgo). La entrada son 21 características estandarizadas: `account_age_days`, `kyc_verified`, `annual_income`, `credit_limit`, `credit_utilization`, `debt_to_income`, `late_payments_12m`, `txn_count_total`, `txn_volume_total`, `avg_txn_amount`, `max_txn_amount`, `txn_count_72h`, `txn_volume_72h`, `velocity_spike_ratio`, `chargeback_ratio`, `instant_transfer_ratio`, `identity_component_size`, `linked_confirmed_fraud_2hop`, `shared_device_accounts`, `shared_ip_accounts` y `shared_bank_accounts`.

La innovación principal no reside en la arquitectura, sino en la ingeniería de características: la inclusión de variables de grafo de identidades a dos saltos (componentes conexos, fraude confirmado en dos saltos, cuentas que comparten dispositivo, IP o cuenta bancaria) junto a variables de velocidad transaccional en ventanas de 72 horas. No se documentan en la información disponible el número de tokens de entrenamiento (no aplica en un modelo tabular), la composición del dataset, el número de muestras, ni si se emplearon técnicas como pesos de clase, SMOTE o calibración de probabilidades. Tampoco se menciona RLHF ni DPO, por tratarse de un clasificador supervisado tabular.

## Capacidades

- Clasificación binaria tabular de fraude y riesgo crediticio a partir de 21 características numéricas.
- Puntuación de riesgo que combina señales de velocidad transaccional, ratios de crédito y características de grafo de identidad (hasta dos saltos).
- Detección indirecta de anillos de fraude mediante variables de componente conexo y fraude confirmado en segundo salto.
- Inferencia sobre datos tabulares estandarizados; requiere que las mismas transformaciones de estandarización se apliquen en producción.
- Exportación en safetensors con paridad verificada frente al modelo en PyTorch (error < 1e-6).
- No soporta generación de texto, código, razonamiento natural, tool calling, agentes, visión, audio ni multimodalidad: no es un modelo de lenguaje.
- No soporta cuantización documentada ni despliegue en runtimes de LLM (vLLM, llama.cpp, Ollama, TGI).

## Casos de uso

- Puntuación de fraude en autorización de pagos: el modelo recibe las 21 características del cliente y de la transacción en tiempo real y devuelve una probabilidad de fraude; su tamaño (1.232 parámetros) permite inferencia sub-milisegundo en CPU.
- Detección de anillos de fraude: las variables `identity_component_size`, `linked_confirmed_fraud_2hop`, `shared_device_accounts`, `shared_ip_accounts` y `shared_bank_accounts` permiten al modelo señalar cuentas conectadas a fraude confirmado dentro de un grafo de identidades a dos saltos.
- Priorización de alertas en operaciones (AML/anti-fraude): se usa como filtro de primera fase para ordenar la cola de revisión manual de analistas según la probabilidad de fraude.
- Underwriting crediticio: combina ratios de utilización, deuda/ingresos e impagos recientes para apoyar la decisión de concesión o límite de crédito.
- Monitorización de velocidad transaccional: las variables de 72 horas y `velocity_spike_ratio` permiten marcar picos anómalos en cuentas concretas y activar reglas de bloqueo automatizado.
- Baseline tabular embebible en microservicios: al exportarse en safetensors y con licencia MIT, puede integrarse en un servicio Python/FastAPI sin dependencias de LLM ni GPU.
- Evaluación comparativa frente a baselines de Gradient Boosting (la model card referencia un LightGBM) en pipelines de experimentación.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (split de holdout):

| Modelo | ROC-AUC | PR-AUC | Brier Score |
|---|---:|---:|---:|
| PyTorch FraudMLP (safetensors) | 1,0 | 1,0 | 0,0 |
| LightGBM Baseline | 1,0 | 1,0 | 0,0 |

Los valores son perfectos para ambos modelos, lo que sugiere una posible fuga de etiquetas, un conjunto de evaluación trivial o un problema separable de forma determinista. No se aporta información sobre el tamaño del holdout, la distribución de clases ni la tasa base. No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos públicos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: prácticamente nula (modelo de 1.232 parámetros en float32, del orden de unos pocos kilobytes de pesos); puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna basta. Si se integra en un pipeline con GPU, puede ejecutarse en cualquier tarjeta (RTX 4090, A100, H100) sin aprovechar la GPU.
- Cabe en cualquier GPU de consumo, incluso integradas; también en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo con `safetensors`, exportación a ONNX (no documentada), servicio Python/FastAPI; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son runtimes para modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo, se esperan latencias del orden de microsegundos a milisegundos por inferencia en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AegisLedger FraudMLP | MLP tabular | ~1.232 | 21 características numéricas | No aplica | MIT | Hugging Face |
| LightGBM Baseline (referenciado por el autor) | Árboles con boosting | No disponible | Mismas 21 características (presumiblemente) | No aplica | No disponible | Referenciado en model card |
| XGBoost / CatBoost (alternativas genéricas de tabular fraud) | Árboles con boosting | No disponible en esta ficha | Tabular | No aplica | No disponible | No disponible en esta ficha |
| TabPFN (clasificador tabular fundacional) | Transformer tabular preentrenado | No disponible en esta ficha | Tabular | No aplica | No disponible | No disponible en esta ficha |

No se dispone de comparaciones cuantitativas frente a terceros: las únicas métricas publicadas son las del propio modelo y su baseline LightGBM, ambas perfectas y por tanto poco informativas.

## Limitaciones y advertencias

- Métricas perfectas (ROC-AUC 1,0, PR-AUC 1,0, Brier 0,0) en ambos modelos: extremadamente sospechosas de fuga de datos o de un conjunto de evaluación trivial; no deben considerarse representativas de producción.
- No se documenta el tamaño del dataset, la composición de clases ni el proceso de entrenamiento, lo que impide auditar sesgos o calibrar umbrales.
- Riesgo de sobreajuste y de sesgo hacia la distribución del dataset original de AegisLedger; la transferencia a otros entornos financieros no está garantizada.
- El modelo depende estrictamente de las 21 características del esquema: falta de alguna de ellas, cambios de escala o de definición invalidan la inferencia. Requiere replicar exactamente el pipeline de estandarización.
- Al ser tabular y con etiqueta de idioma `en`, no tiene capacidad multilingüe ni de generación de texto; la etiqueta de idioma es informativa y no implica utilidad lingüística.
- Las variables de grafo (`identity_component_size`, `linked_confirmed_fraud_2hop`, `shared_device_accounts`, etc.) implican dependencias de grafo en tiempo de inferencia; su ausencia o desactualización degrada el rendimiento.
- Licencia MIT: permite uso comercial y modificación, siempre conservando el aviso de copyright y la licencia. No obstante, no hay garantías ni auditoría de cumplimiento normativo (GDPR, PSD2, regulación de crédito) por parte del autor.
- Ausencia de calibración documentada (aunque se reporta Brier Score, el valor 0,0 no es creíble como estimación real de calibración).
- Despliegue: no es un modelo de lenguaje; no debe intentarse cargar en vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Hugging Face: https://huggingface.co/SathyaKumarX/aegisledger-fraud-mlp
- Repositorio de AegisLedger: no disponible
- Paper o informe técnico: no disponible
- Blog o demo: no disponible
