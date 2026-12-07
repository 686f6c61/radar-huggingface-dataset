# sushan98/opportunity-hunter-ai-model

## Resumen

Opportunity Hunter AI v2.0.0 es una plataforma de descubrimiento autónomo de oportunidades de negocio empaquetada como repositorio en Hugging Face bajo la etiqueta `fastapi`. No se trata de un modelo de lenguaje con pesos publicados, sino de una aplicación completa que orquesta proveedores LLM externos (multi-provider) para recopilar señales de mercado en vivo, extraer oportunidades candidatas, validarlas contra evidencia y puntuarlas mediante un modelo determinista en Python. La desarrolla el usuario `sushan98` y se distribuye con licencia MIT.

Su principio de diseño central es que el modelo de lenguaje nunca decide la puntuación: el LLM devuelve únicamente entradas (siete métricas de categoría, elementos de evidencia con URL y marca temporal, y una lista de competidores) y Python calcula el score con pesos fijos y publicados. Si la recolección en vivo no devuelve señales reales, la ejecución se detiene y lo declara (`insufficient_signals`), en lugar de fabricar un mercado.

Es relevante para desarrolladores que quieran montar un pipeline de investigación de mercado con trazabilidad y auditoría, sin depender de un único proveedor de LLM y con la posibilidad de funcionar en local mediante Ollama. El repositorio incluye 121 tests offline, API REST versionada, dashboard multi-tenant y postura de seguridad documentada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Aplicación FastAPI que orquesta proveedores LLM externos; scorer determinista en Python |
| Parámetros totales | no disponible (no publica pesos propios) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (depende del proveedor LLM configurado) |
| Tipos de cuantización | no disponible (no aplica; no hay pesos propios) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de código, no de pesos) |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo propio. Su arquitectura es una aplicación FastAPI con un motor de descubrimiento que combina recolección de señales de mercado, extracción de candidatos mediante un LLM (soporte multi-proveedor, incluido Ollama local), validación contra evidencia y puntuación determinista. El score se compone de siete categorías con pesos fijos: demanda de mercado (0,20), potencial de beneficio (0,20), nivel de competencia (0,15), crecimiento de mercado (0,15), dolor del cliente (0,15), viabilidad de ejecución (0,10) y confianza en los datos (0,05), sumando 1,00.

La innovación técnica destacable es la separación estricta entre la salida del LLM y el cálculo del score: la opinión del modelo sobre su propia salida se guarda en un campo `model_reported` y nunca se mezcla con el número final. Un hecho sin URL y sin marca temporal se degrada a hipótesis antes de influir en la confianza, y la confianza se limita a 0,45 cuando no hay hechos verificables. El nivel de riesgo se deriva de disparadores concretos (saturación, monetización débil, datos sin fuente, complejidad de construcción). No se documentan datos de entrenamiento, tokens ni procesos de RLHF/DPO porque no aplica.

## Capacidades

- Descubrimiento de oportunidades de negocio a partir de señales de mercado en vivo.
- Extracción de candidatos mediante LLM con soporte multi-proveedor (incluido Ollama local sin clave de pago).
- Validación de evidencia con URL y marca temporal; degradación automática de hechos sin fuente a hipótesis.
- Puntuación determinista y auditable con desglose por categoría, contribuciones ponderadas, avisos y notas de riesgo.
- Detección de señales insuficientes: la ejecución se detiene y lo declara en lugar de inventar datos.
- API REST versionada (`/api/v1`) con bearer token, paginación y aislamiento por tenant.
- Dashboard web multi-tenant con filtros, gráficos, desglose por oportunidad y exportación.
- Modos de ejecución CLI: dashboard + API, solo API, agente interactivo en terminal, daemon con escaneos programados, escaneo puntual por categoría e informe de inteligencia.
- Endpoints de salud (`/healthz`, `/readyz`) con motivos por comprobación.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación de mercado automatizada: el motor recopila señales en vivo y extrae oportunidades candidatas con el LLM configurado; el score determinista permite comparar oportunidades de forma reproducible entre ejecuciones.
- Auditoría de decisiones de inversión o producto: cada score incluye valores por categoría, contribuciones ponderadas, avisos y explicación legible, de modo que un analista puede reconstruir por qué una oportunidad puntuó alto o bajo.
- Despliegue en local sin coste de API: con Ollama en ejecución, el sistema funciona sin ninguna clave de pago; `/readyz` informa exactamente qué dependencia falta.
- SaaS multi-tenant para equipos: cada registro crea una organización separada, con roles `viewer < member < admin < owner`, claves de proveedor cifradas en reposo (Fernet con derivación PBKDF2) y aislamiento por `org_id` en cada consulta.
- Integración en pipelines internos: la API REST versionada con bearer token, paginación (máximo 200 filas) y filtros permite consumir oportunidades desde otras herramientas o dashboards corporativos.
- Escaneos programados de categorías: el modo daemon ejecuta escaneos en segundo plano y el modo `--scan ai` lanza un escaneo puntual de una categoría concreta, útil para monitorización continua de nichos.
- Validación de la lógica sin red: la suite de 121 tests (unitarios, integración, migración y seguridad) se ejecuta completamente offline con transportes LLM y herramientas de búsqueda simulados, lo que facilita integrarla en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona un arnés de evaluación (`python -m agent.eval.harness`) que cubre el scorer determinista y, si hay proveedor configurado, la calidad del LLM; la pista de calidad del LLM se omite (no se simula) cuando no hay proveedor, para no reportar cifras ficticias.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al repositorio en sí; depende del proveedor LLM externo o del modelo servido en Ollama.
- GPU recomendadas: no disponibles para el repositorio; si se usa Ollama local, los requisitos vienen determinados por el modelo elegido en Ollama.
- Cabe en GPU de consumo: sí, siempre que el modelo servido en Ollama o el proveedor remoto lo permita; la aplicación es un servicio Python/FastAPI.
- Opciones de despliegue: ejecución directa con `python run_saas.py --no-browser` o `python main.py` en sus distintos modos; servicio FastAPI con endpoints `/healthz` y `/readyz`; integración con Ollama para inferencia local.
- Latencia y throughput estimados: no disponibles; dependen del proveedor LLM y de la recolección de señales en vivo.

## Comparativa con modelos similares

| Proyecto | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Opportunity Hunter AI v2.0.0 | Aplicación FastAPI + LLM externo | no aplica | depende del proveedor | MIT | Descubrimiento de oportunidades con scoring determinista |
| Frameworks de agentes genéricos (p. ej. LangChain, CrewAI) | Librería de orquestación | no aplica | depende del proveedor | MIT/Apache-2.0 | Orquestación de LLM sin scoring de dominio específico |
| Herramientas de investigación de mercado con LLM | Aplicación | no aplica | depende del proveedor | variable | Extracción de insights sin separación estricta entre LLM y puntuación |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparación anterior es cualitativa y basada en la categoría del proyecto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no publica pesos, no se puede descargar para inferencia directa y su calidad depende enteramente del proveedor LLM configurado.
- Solo declara soporte de inglés (`language: en`); no se documentan capacidades multilingües.
- Riesgo de alucinación mitigado pero no eliminado: el sistema degrada hechos sin URL y marca temporal a hipótesis y limita la confianza a 0,45 sin hechos verificables, pero la calidad de la evidencia depende de las fuentes recolectadas.
- La superficie REST v1 en `/legacy` está desactivada por defecto y requiere token de administrador si se reactiva.
- Las claves de proveedor por organización se cifran en reposo, pero su gestión y rotación quedan en manos del operador.
- El límite de cuerpo de petición es de 1 MiB y las listas se paginan a un máximo de 200 filas; conviene tenerlo en cuenta para integraciones con volúmenes altos.
- La licencia MIT permite uso comercial, pero el proyecto depende de servicios de terceros (proveedores LLM, búsqueda) cuyos términos hay que respetar por separado.
- Repositorio con 51 descargas y 1 like en el momento de la consulta: ecosistema pequeño, sin validación externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/sushan98/opportunity-hunter-ai-model
- Documentación de arquitectura: `ARCHITECTURE.md` (en el repositorio)
- Informe de actualización: `docs/UPGRADE-REPORT.md` (en el repositorio)
- Referencia de API: `docs/API.md` (en el repositorio)
- Ollama (proveedor local opcional): https://ollama.com
