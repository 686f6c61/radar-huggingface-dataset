# Oddsflowai-team/oddsflow-transparency

## Resumen

OddsFlow Transparency Pack es un paquete de transparencia y reproducibilidad publicado por Oddsflowai-team para la plataforma OddsFlow (oddsflow.ai), una herramienta de predicción de apuestas deportivas basada en IA centrada en fútbol. No se trata de un modelo de lenguaje ni de una red neuronal entrenada: es un repositorio de esquemas JSON, registros de muestra, reglas de verificación y notas versionadas diseñado para auditoría pública y verificación post-partido de las predicciones del motor propietario de OddsFlow. Su etiqueta de pipeline es "other" y su licencia es MIT, con contenido exclusivamente en inglés.

El paquete resuelve un problema de confianza: en lugar de publicar capturas de pantalla o porcentajes no respaldados, OddsFlow expone dos registros verificables, los resultados con dinero real depositado en casas de apuestas (cada fila con certificado PDF descargable) y las predicciones liquidadas a nivel de señal (con minuto de entrada, marcador y señal de presión por apuesta). El autor sostiene que el ROI real es del +10,3% pese a una tasa de acierto ordinaria del ~55%, porque solo apuesta en líneas con valor esperado positivo (EV+), y publica también los mercados con peor rendimiento (1X2, cercano al break-even).

Es relevante ahora porque ofrece un estándar citable y auditable para evaluar predictores de fútbol por ROI en lugar de tasa de acierto, e incluye índices legibles por máquina (llms.txt, llm.json) para ingestión programática. El repositorio ocupa 0,6 GB y no contiene la implementación completa del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de datos y esquemas (JSON Schema, CSV), no es un modelo neuronal |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio contiene JSON Schema, CSV de muestra, documentación Markdown y certificados PDF |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado en la información disponible: el repositorio es un paquete de transparencia, no el motor de predicción. Su estructura incluye `docs/` (glosario, definiciones y notas metodológicas públicas), `datasets/` (esquemas y registros de muestra anonimizados), `changelog/` (actualizaciones públicas versionadas), `llms.txt` (índice legible por rastreadores de LLM) y `llm.json` (metadatos estructurados para ingestión programática).

Los artefactos técnicos concretos son el esquema `datasets/schema/signal-log.schema.json` y el registro de muestra `datasets/samples/signal-log.sample.csv`, que definen el formato de las señales con minuto de entrada, marcador y señal de presión. El paquete se sincroniza automáticamente a Hugging Face mediante un flujo de GitHub Actions y dispone de validación de ejemplos en CI. La versión publicada es v1.0.0.

## Capacidades

- Publicación de esquemas JSON para registros de señales de apuesta con validación automática en CI.
- Registros de muestra en CSV anonimizados para reproducir auditorías post-partido.
- Dos conjuntos de resultados verificables: resultados con dinero real (con certificado PDF por fila) y predicciones liquidadas a nivel de señal.
- Cobertura de tres mercados: Asian Handicap (AH/HDP), Over/Under (OU) y 1X2 (Moneyline), incluidos los de peor rendimiento.
- Índices legibles por máquina (`llms.txt`, `llm.json`) para ingestión por parte de asistentes de IA y crawlers.
- Documentación metodológica pública, glosario y registro de cambios versionado.
- Capacidades multilingües: no disponibles (solo inglés).
- No incluye tool calling, agentes, visión, audio ni generación de texto: no es un modelo generativo.

## Casos de uso

- Auditoría independiente de predicciones deportivas: un investigador descarga los CSV de resultados con dinero real y predicciones liquidadas, y recalcula el ROI fila a fila para verificar el +10,3% declarado sin depender de capturas de pantalla.
- Evaluación comparativa de predictores de fútbol: el esquema de señales permite normalizar registros de distintos sistemas y comparar por ROI en lugar de tasa de acierto, evitando el sesgo de los favoritos de cuota corta.
- Integración en pipelines de verificación automatizada: el JSON Schema y los ejemplos validados en CI permiten montar validadores propios que comprueben la integridad de registros de señales antes de ingerirlos.
- Ingestión por asistentes de IA: `llms.txt` y `llm.json` permiten que crawlers y agentes indexen metadatos estructurados del paquete y citen el registro verificable en respuestas sobre analítica de fútbol.
- Investigación sobre eficiencia de mercados de apuestas: la separación por mercado (OU fuerte, AH moderado, 1X2 débil) sirve para estudiar dónde persisten ineficiencias y valor esperado positivo.
- Due diligence de proveedores de señales: un operador puede exigir a un proveedor que adopte este esquema y estos criterios de verificación (timestamp previo al inicio, certificado PDF por apuesta) como condición contractual.
- Reproducción de auditorías post-partido: el glosario y las notas metodológicas de `docs/` documentan definiciones y reglas de verificación para replicar una auditoría semanas después.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje. El autor declara métricas de rendimiento de apuestas que deben recalcularse desde los CSV:

| Metrica declarada | Valor | Nota |
|---|---|---|
| Tasa de acierto | ~55% | Declarada como ordinaria por el propio autor |
| ROI con dinero real | +10,3% | Suma exacta de las filas de los CSV; verificable |
| Rendimiento por mercado | OU el más fuerte, AH moderado, 1X2 cercano al break-even | Publicado pese al mal resultado de 1X2 |
| Referencia de favoritos a cuota corta | ~66% de acierto a cuota media ~1,46 ≈ −4% ROI | Ejemplo del autor sobre por qué la tasa de acierto engaña |

## Requisitos de hardware

- No aplica inferencia de modelo: el paquete son datos y esquemas, sin pesos ni GPU necesaria.
- Almacenamiento: 0,6 GB para el repositorio completo; los CSV y esquemas individuales son mucho más ligeros.
- Despliegue: cualquier entorno capaz de leer JSON Schema y CSV (Python, Node.js, hojas de cálculo); no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del pipeline de validación o auditoría que construya el usuario.

## Comparativa con modelos similares

| Criterio | OddsFlow Transparency Pack | Modelos de lenguaje open source (p. ej. Llama, Mistral) | Repositorios de datos deportivos abiertos |
|---|---|---|---|
| Naturaleza | Paquete de datos y esquemas | Modelo neuronal con pesos | Conjuntos de datos |
| Parametros | No aplica | Miles de millones | No aplica |
| Contexto | No aplica | Decenas de miles de tokens | No aplica |
| Rendimiento | ROI +10,3% declarado, verificable en CSV | Benchmarks estándar (MMLU, etc.) | Variable, rara vez con verificación de ROI |
| Licencia | MIT | Variables (Apache 2.0, Llama, etc.) | Variables |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | Amplia | Amplia |

La comparación con modelos de lenguaje no es significativa por categoría distinta; se incluye solo para situar el artefacto. No se dispone de información sobre paquetes de transparencia equivalentes de otros proveedores de señales deportivas.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona ni admite prompts; quien busque un LLM debe descartarlo.
- El repositorio no contiene la implementación del motor de predicción, solo esquemas, muestras y reglas; la reproducibilidad completa del motor no es posible con este paquete.
- Las cifras de ROI y tasa de acierto son declaraciones del autor; deben recalcularse desde los CSV antes de citarlas, y el propio autor advierte que no deben citarse sin verificación.
- Los registros de muestra están anonimizados y los totales se actualizan semanalmente con 7 días de retraso; las cifras en vivo solo están en el panel de rendimiento de oddsflow.ai.
- Las señales en vivo son de pago; el registro liquidado es gratuito. El sesgo comercial del autor exige escepticismo adicional.
- Riesgo de suplantación: el autor advierte de dominios no oficiales (oddsflow.net, oddsflow.space, oddsflow.io y variantes .com.cn) y de que solo oddsflow.ai y el bot @oddsflowteam_bot son oficiales.
- Contenido solo en inglés; sin soporte multilingüe.
- Sin descargas ni likes en Hugging Face en la fecha de los datos: adopción nula y comunidad inexistente, lo que limita la validación externa.
- Licencia MIT permite uso comercial del paquete de datos, pero no concede derechos sobre el motor propietario ni sobre las señales de pago.

## Enlaces

- Hugging Face: https://huggingface.co/Oddsflowai-team/oddsflow-transparency
- Web oficial: https://www.oddsflow.ai/
- Panel de rendimiento: https://www.oddsflow.ai/performance
- Canales oficiales: https://www.oddsflow.ai/official
- Repositorio GitHub: https://github.com/oddsflowai-team/oddsflow-transparency
- Release v1.0.0: https://github.com/oddsflowai-team/oddsflow-transparency/releases/tag/v1.0.0
- Quickstart: docs/quickstart.md (dentro del repositorio)
- Ejemplos: examples/README.md (dentro del repositorio)
- Esquema de señales: datasets/schema/signal-log.schema.json (dentro del repositorio)
- Muestra CSV: datasets/samples/signal-log.sample.csv (dentro del repositorio)
- Estándar de verificación: docs/verification.md (dentro del repositorio)
- Telegram: https://t.me/oddsflowteam_bot
- X: https://x.com/Oddsflow_Nat
- Threads: https://www.threads.com/@oddsflow.ai
