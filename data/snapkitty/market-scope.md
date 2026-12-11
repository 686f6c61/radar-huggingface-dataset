# Snapkitty/market-scope

## Resumen

MARKETSCOPE (Sovereign Market Intelligence & Research Platform, MIRP) es un repositorio publicado en Hugging Face por el usuario Snapkitty que se presenta como una plataforma de inteligencia de mercados, no como un modelo de lenguaje. El artefacto no contiene pesos de red neuronal ni una model card convencional: el README describe una arquitectura de microservicios con cinco agentes (ingestor en Rust/Axum, motor Prolog en SWI-Prolog, motor cuantitativo en Python con Polars y LightGBM, auditor con cadena WORM y una interfaz en Next.js).

El sistema se plantea como un pipeline de ingestión de datos de índices bursátiles (S&P 500, Nikkei 225, DAX, KOSPI 200, NASDAQ 100 y perpetuos de cripto), procesamiento mediante reglas lógicas deterministas para detección de regímenes de mercado y alertas de ruptura de correlación, y salida de bandas de escenario probabilísticas sujetas a revisión humana obligatoria. La licencia declarada es "snapkitty-tri-license", un texto propio del autor enlazado en el repositorio.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación de modelos: no hay parámetros, contexto, tokenizador ni benchmarks publicados. Se documenta aquí como artefacto de infraestructura y para dejar constancia explícita de que no debe confundirse con un modelo generativo evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; pipeline de agentes (Rust/Axum, SWI-Prolog, Python con Polars y LightGBM, Next.js) |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | snapkitty-tri-license (texto propio en LICENSE.tri) |
| Formato de pesos | No disponible; el repositorio contiene código, reglas Prolog y configuraciones, no safetensors ni GGUF |

## Arquitectura y entrenamiento

El README describe cuatro capas: ingestión (conectores soberanos que verifican cada payload con firma Ed25519), procesamiento (almacén de características en DuckDB, motor Prolog para reglas deterministas y motor cuantitativo con regresión conforme y bosques de cuantiles), auditoría (cadena WORM Bifrost append-only con sellado SHA-256) y salida (interfaz Council UI que presenta bandas de escenario). La detección de régimen se define con reglas Prolog sobre SMA de 50 y 200 sesiones, VIX y amplitud de mercado; las alertas de ruptura de correlación comparan correlación rodante frente a media histórica.

No se documenta ningún proceso de entrenamiento de un modelo base: no hay número de tokens, composición de dataset, RLHF, DPO ni innovaciones de atención. El componente de aprendizaje automático aparente es LightGBM con predicción conforme, pero no se especifican hiperparámetros, datos de ajuste ni métricas de validación.

## Capacidades

- Ingestión de datos OHLCV y datos alternativos (basis de futuros, tasas de financiación) desde múltiples índices.
- Detección determinista de régimen de mercado mediante reglas Prolog.
- Alertas de ruptura de correlación entre pares de activos con ventana configurable.
- Generación de bandas de escenario probabilísticas mediante predicción conforme y bosques de cuantiles.
- Registro append-only de cada inferencia, snapshot de datos y hash de pesos en una cadena WORM.
- Verificación de linaje de datos de extremo a extremo (raw, feature, inferencia, salida).
- Interfaz de revisión humana que bloquea la ejecución autónoma.
- No se declaran capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes conversacionales.

## Casos de uso

- Monitorización de régimen de mercado: el motor Prolog evalúa reglas sobre SMA 50/200, VIX y amplitud para clasificar el estado como alcista, bajista o transición, útil en paneles de investigación interna.
- Alertas de descorrelación: comparar correlación rodante con media histórica para detectar cuándo un par de activos deja de comportarse como se esperaba.
- Auditoría de linaje para cumplimiento: la cadena WORM permite reconstruir qué dato, qué regla y qué versión de pesos produjeron una salida concreta, requisito habitual en entornos regulados.
- Investigación cuantitativa reproducible: reglas Prolog versionadas y hasheadas facilitan revisar cambios de lógica entre experimentos.
- Prototipado de pipelines de datos multiíndice: los conectores y esquemas compartidos sirven como base para integrar nuevas fuentes.
- Formación y revisión de escenarios: la interfaz de bandas de escenario con revisión humana obligatoria encaja en flujos donde no se permite ejecución automática.
- Verificación criptográfica de fuentes: la firma Ed25519 por payload es aplicable a cualquier ingesta que requiera procedencia demostrable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos de modelo que cargar).
- GPU recomendadas: no disponible; el stack descrito se ejecuta con docker compose y servicios de CPU (Rust, SWI-Prolog, Python, Next.js).
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: docker compose con los servicios ingestor, logic-engine, quant-engine, auditor y council-ui; puertos de salud en 8080, 3001 y 8090 según el README.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la misma categoría porque el artefacto no es un modelo de lenguaje sino un repositorio de plataforma; compararlo con LLM o con modelos de series temporales carecería de base técnica.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, generación de texto ni evaluación con benchmarks estándar.
- El README declara explícitamente que no es un sistema de trading ni asesoramiento financiero; las salidas son bandas de escenario sujetas a revisión humana.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso ni de validación externa.
- La licencia "snapkitty-tri-license" es un texto propio; debe revisarse LICENSE.tri antes de cualquier uso comercial, y no se garantiza compatibilidad con licencias estándar.
- No se especifican idiomas soportados ni cobertura geográfica más allá de los índices listados.
- El repositorio enlaza a GitHub (SNAPKITTYWEST/market-scope) pero no se confirma su disponibilidad pública.
- Los identificadores de auditoría y sellado (Audit_Spec, WORM genesis) no son verificables desde la información proporcionada.
- Riesgo de alucinación no aplica al motor Prolog, pero sí a cualquier componente generativo que se añada en el futuro; el README afirma "zero hallucination" solo para la capa lógica.
- Fechas del repositorio (creación 2026-09-03, sellado 2026-07-04) resultan inconsistentes entre sí y con el estado v0.1 declarado; conviene tratarlas con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/market-scope
- Licencia: https://huggingface.co/Snapkitty/market-scope/blob/main/LICENSE.tri
- Repositorio GitHub referenciado en el README: https://github.com/SNAPKITTYWEST/market-scope.git
