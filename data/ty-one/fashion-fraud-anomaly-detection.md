# Ty-one/fashion-fraud-anomaly-detection

## Resumen

`Ty-one/fashion-fraud-anomaly-detection` es un sistema de detección de fraude y anomalías para una plataforma de comercio electrónico de moda omnichannel (canales `WEB`, `POS`, `SHOPEE`, `TIKTOK` y transferencias de stock entre almacenes) operada en Vietnam. No es un modelo de lenguaje: es un pipeline de clasificación tabular compuesto por un ensemble de especialistas CatBoost exportados a ONNX, un detector estadístico de control de procesos (SPC) implementado en NumPy puro y un explicador XAI basado en Saabas para árboles oblivious. El autor es `Ty-one` y el modelo se publica bajo licencia MIT.

El sistema aborda tres clases de fraude (POS, Voucher y COD) mediante especialistas binarios independientes, cada uno replicado con tres semillas (`42`, `1024`, `2026`) y agregado con calibración de Platt anidada. Incorpora además un detector jerárquico de merma de inventario entre almacenes basado en CUSUM Page LLR de una cola y un estimador empírico bayesiano Beta-Binomial. La relevancia del proyecto radica en su perfil operativo: un bundle de producción de 1,79 MB que corre en CPU con `onnxruntime` y NumPy, sin frameworks de ML pesados, con latencias p99 de 3,19 ms y un pico de RSS de 68,72 MB, lo que lo hace desplegable en capas gratuitas de 512 MB de RAM.

El modelo se entrenó con estricto control de fuga temporal (modo A, sin campos post-outcome) sobre 74 features PIT causales y se evaluó una única vez sobre un split de test bloqueado por SHA-256 con 6.054 pedidos. Los idiomas declarados son inglés y vietnamita, y el repositorio ocupa 0,0 GB según los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de especialistas binarios CatBoost depth-3 (oblivious trees) exportados a ONNX + detector SPC NumPy (CUSUM Page LLR + Empirical Bayes Beta-Binomial) + explicador Saabas NumPy |
| Parametros totales | no disponible (9 modelos ONNX: 3 clases × 3 semillas; no se publica el número de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación tabular; 74 features PIT por pedido) |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar; no se documentan cuantizaciones) |
| Idiomas soportados | en, vi (los códigos de razón XAI se devuelven en vietnamita) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/`, 9 modelos), `.npz` para explicadores XAI y detectores OOD, JSON para metadatos (`bundle_metadata.json`, `cohort_baselines.json`) |

## Arquitectura y entrenamiento

El núcleo es un ensemble channel-gated de tres especialistas binarios CatBoost con profundidad 3, restricciones de monotonicidad de dominio, ponderación de muestras en tres niveles (con protección explícita de pedidos legítimos de alto valor y picos de flash-sale etiquetados como `hard_negative_legit_spike`) y corrección analítica de prior-shift. Cada especialista se replica con tres semillas (`42`, `1024`, `2026`) y se calibra con Platt regularizado sobre predicciones out-of-fold anidadas. Las 74 features son estrictamente causales (`t_j < t_i`), construidas con canonicalización stateless de direcciones vietnamitas y hashing `blake2b` en tres granularidades, excluyendo explícitamente campos post-outcome como `orders.status`, `payment_status`, `is_cod`, `cancelled_at`, `refunded_at` o `inventory_ledger.net_delta`.

El componente de detección de merma es un SPC jerárquico de tres niveles (almacén, ruta, SKU) con CUSUM Page LLR de una cola amortiguado y un detector empírico bayesiano Beta-Binomial para deriva lenta. La explicabilidad se resuelve con un explicador Saabas puro en NumPy sobre árboles oblivious, con `additivity_residual = 0.0` y `max_abs_logit_diff <= 2.91e-8` frente a CatBoost, que genera códigos de razón legibles en vietnamita en tiempo sub-milisegundo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO, por tratarse de un modelo tabular supervisado.

## Capacidades

- Clasificación tabular de fraude en tres clases independientes: POS, Voucher y COD, con especialistas dedicados por clase.
- Detección de anomalías de merma de inventario entre almacenes mediante SPC jerárquico (CUSUM + Empirical Bayes).
- Explicabilidad local exacta por pedido: atribuciones Saabas aditivas con códigos de razón en vietnamita, sin dependencia de SHAP.
- Triage calibrado con conformal Mondrian y estimación de valor neto esperado en VND, con tiers `AUTO_HOLD_OR_BLOCK`, `MANUAL_REVIEW`, `SHADOW_OOD_WATCH` y `ALLOW`.
- Detección de out-of-distribution en modo shadow con dos detectores dual-path (`POS`, `WEB`), desacoplada del scoring y del bloqueo.
- Calibración probabilística (ECE cuantil 0.0035, Brier 0.0041) apta para umbrales operativos.
- Inferencia CPU-only con `onnxruntime` + NumPy, sin librerías de ML pesadas cargadas en serving.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingües: limitadas a en y vi en los códigos de razón y documentación.

## Casos de uso

- **Bloqueo automático de pedidos COD fraudulentos**: el especialista COD (PR-AUC propia 0.9015) puntúa cada pedido con features PIT y el tier `AUTO_HOLD_OR_BLOCK` retiene los casos de alta confianza; en test capturó 57 de 72 positivos con precisión del 60,64% y cero falsos positivos sobre picos legítimos.
- **Revisión manual priorizada en back-office**: el tier `MANUAL_REVIEW` deriva casos de confianza media a operadores con códigos de razón en vietnamita generados por el explicador Saabas, lo que reduce el tiempo de investigación por caso.
- **Detección de abuso de vouchers en campañas de descuento**: el especialista Voucher (PR-AUC propia 0.8055) identifica patrones de canje anómalos durante picos promocionales (10.10, 11.11, 12.12) sin marcar pedidos legítimos de alto valor gracias a la ponderación de hard negatives.
- **Auditoría de merma entre almacenes**: el detector SPC jerárquico vigila líneas de transferencia entre almacenes y rutas; en la ventana de test bloqueada alcanzó PR-AUC 0.9524 y recall del 100% (17/17) sobre líneas con merma real, con `FPR@h = 0.00%`.
- **Monitorización de deriva en producción**: los detectores Shadow OOD (`POS`, `WEB`) emiten telemetría no bloqueante sobre entidades con contadores acumulados crecientes, permitiendo reentrenar en ventanas móviles de 30 días sin afectar al scoring.
- **Despliegue en infraestructura de bajo coste**: el bundle de 1,79 MB y el pico de RSS de 68,72 MB permiten servir el sistema completo en una instancia gratuita de 512 MB con FastAPI, cumpliendo el SLA de latencia p99 < 15 ms.
- **Integración en pipelines de e-commerce existentes**: la exportación ONNX y la ausencia de dependencias pesadas facilitan el despliegue como microservicio junto a sistemas de pedidos y pagos, con estimación de ahorro neto en VND por alerta.

## Benchmarks y rendimiento

Resultados sobre el split `test` bloqueado (`2026-09-22 -> 2026-12-11`, n = 6.054 pedidos), evaluado una sola vez con el bundle congelado `v1.0.0-round4`:

| Metrica | Baseline HGB Gate-6 (`E0.1`) | Bundle de produccion (`v1.0.0-round4`) |
|---|---|---|
| PR-AUC global | 0.4374 | 0.8464 (+0.4089; IC 95% [+0.2284, +0.4323]; p < 0.0005) |
| ROC-AUC global | 0.9475 | 0.9954 |
| PR-AUC macro por clase | 0.3441 | 0.7890 (POS 0.7480 · Voucher 0.7381 · COD 0.8811) |
| PR-AUC propia del especialista | — | POS 0.8139 · Voucher 0.8055 · COD 0.9015 |
| Recall @ 1% FPR | 63.89% | 83.33% |
| Precision @ 50 | 50.00% | 92.00% |
| Falsos positivos en hard negatives @ 50 | 0 | 0 (0/40 picos legítimos marcados) |
| ECE (cuantil) | 0.0040 | 0.0035 (Brier 0.0041) |
| Composite Fraud Score (CFS) | 0.0000 (fallo) | 0.8295 (kill gates superadas) |
| XAI Deletion Drop / Alignment | — | 0.6228 / 100.0% (72 positivos de test) |

Triage conformal Mondrian y valor neto esperado en `test`:

| Tier de triage | Pedidos | Verdaderos positivos | Precision | Falsos positivos hard-neg | Ahorro neto (VND) |
|---|---|---|---|---|---|
| `AUTO_HOLD_OR_BLOCK` | 94 | 57/72 (79.17% recall) | 60.64% | 0 | +4.094.000 |
| `MANUAL_REVIEW` | 74 | 8/72 (11.11% recall) | 10.81% | 0 | +165.000 |
| Todas las alertas accionables | 168 (2.77%) | 65/72 (90.28% recall) | 38.69% | 0 | +4.259.000 |
| `SHADOW_OOD_WATCH` (no bloqueante) | 1.811 | 3 | 0.17% | 15 | 0 (telemetría) |
| `ALLOW` | 4.075 | 4 | 0.10% | 25 | 0 |

Merma entre almacenes (SPC NumPy puro):

| Escenario | PR-AUC | Notas |
|---|---|---|
| Discrepancias en train | 0.9649 | vs `qty_diff != 0` 0.4167; vs `qty_diff <= -2` 0.7550 |
| Ventana de solapamiento (`2025-09..10`) | 0.6984 | `FPR@h = 0.00%` |
| Estrés de ruido benigno (`ST4`, R=500, q=15%) | 0.9294 ± 0.0177 | Wilcoxon p = 6.32e-84 |
| Estrés de ruido benigno (q=20%) | 0.9157 ± 0.0181 | — |
| Estrés de ruido benigno (q=30%) | 0.8924 ± 0.0208 | — |
| Ventana de test bloqueada (≥ 2026-09-22) | 0.9524 | Recall@h 100% (17/17) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la inferencia es CPU-only con `onnxruntime` y NumPy.
- RAM: pico de RSS de 68,72 MB en proceso de serving limpio; SLA declarado < 220 MB y despliegue en capas gratuitas de 512 MB.
- GPU recomendadas: no se requieren; no se documenta soporte GPU en la información disponible.
- Cabe en cualquier consumer PC o instancia cloud mínima por su huella de memoria; no se especifican modelos de GPU concretos.
- Opciones de despliegue: FastAPI + `onnxruntime` + NumPy (runtime de referencia); el bundle ONNX es portable a otros runtimes ONNX, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a clasificación tabular).
- Latencia: p50 1,71 ms, p95 2,59 ms, p99 3,19 ms de extremo a extremo con XAI completo (n = 6.054 pedidos de test); SLA < 15 ms.
- Throughput: no disponible de forma explícita; puede derivarse de la latencia p50 en torno a varios cientos de peticiones por segundo por núcleo, pero no se publica una cifra oficial.
- Tamaño del bundle de producción: 1,7945 MB (SLA < 5 MB).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | PR-AUC / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Ty-one/fashion-fraud-anomaly-detection` | Ensemble CatBoost ONNX + SPC NumPy | no disponible | no aplica (74 features PIT) | PR-AUC 0.8464; ROC-AUC 0.9954; p99 3.19 ms | MIT | Hugging Face + GitHub |
| Baseline HGB Gate-6 (`E0.1`, interno del mismo proyecto) | HistGradientBoosting estático | no disponible | no aplica | PR-AUC 0.4374; ROC-AUC 0.9475 | MIT (mismo repo) | Incluido como referencia en la model card |
| Modelos genéricos de detección de fraude tabular (p. ej. XGBoost/LightGBM estándar) | GBDT supervisado | no disponible | no aplica | no disponible en la información proporcionada | variable | variable |

No se han publicado en la información disponible comparativas con modelos de terceros de la misma categoría; la única comparación documentada es contra el baseline interno HGB del propio proyecto.

## Limitaciones y advertencias

- Deriva OOD en Q4: la tasa de Shadow OOD en test fue del 31,60% frente al 10,00% en validación, debido al crecimiento monótono de contadores acumulados de entidad (`ip_prior_orders_all`, `addr_prior_orders_all`, `user_prior_orders_all`) que alcanzan su pico en campañas de 10.10, 11.11 y 12.12. Aunque está desacoplada del scoring y no produjo bloqueos falsos, en producción debe reajustarse sobre ventanas móviles de 30 días.
- Estado crónico de merma: una vez que los tres almacenes de destino entran en régimen de merma crónica sostenida, el CUSUM a nivel de almacén permanece por encima del umbral de alarma `h = 3.2` hasta que una auditoría operativa reinicia el estado mediante `reset_warehouse()`.
- Especificidad de dominio: el sistema está entrenado para una plataforma de moda omnichannel vietnamita con canales y esquemas concretos; la transferencia a otros mercados o verticales requiere reentrenamiento y revalidación.
- Idiomas: solo se declaran en y vi; los códigos de razón XAI se generan en vietnamita, lo que limita su uso directo por operadores no vietnamitas sin traducción.
- Sesgos conocidos: no se documentan análisis de sesgo por segmento demográfico, canal o región en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero existe riesgo de falsos positivos y negativos en la clasificación; el sistema mitiga parcialmente con tiers de triage y con la regla de cero falsos positivos sobre hard negatives, aunque la precisión global de todas las alertas accionables es del 38,69%.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el rendimiento se midió una sola vez sobre un test bloqueado; la calibración y los umbrales están congelados y cualquier cambio de distribución requiere recalibración. El repositorio de Hugging Face figura con 0,0 GB y 0 descargas, por lo que la disponibilidad y el mantenimiento de los artefactos no están garantizados a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Ty-one/fashion-fraud-anomaly-detection
- Repositorio GitHub: https://github.com/hoangtrieusp/fashion-fraud-anomaly-detection
- Paper: no disponible
- Blog del autor: no disponible
- Demo: no disponible
