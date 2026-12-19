# RaulMermans/virtual-insanity

## Resumen

Virtual Insanity es un proyecto de ejecución de agentes híbridos "local-first" desarrollado en público por RaulMermans. No se trata de un modelo de lenguaje entrenado, sino de un framework de orquestación de agentes que separa el control determinista (validación, políticas, presupuestos, terminación) de las propuestas generadas por un modelo. El repositorio de Hugging Face actúa como instantánea (snapshot) de la documentación del proyecto, con un tamaño de 0.0 GB, lo que confirma que no contiene pesos de modelo.

La implementación actual es un runtime LangGraph acotado que soporta tres modalidades de ejecución: herramientas programáticas (acceso a ficheros, CSV, JSON, PDF), control de navegador estructurado mediante Playwright con fixtures sintéticos, e interacción visual con escritorio aislado mediante Xvfb en Docker. La versión actual es `0.6.0a1` (Sprint 7, 18 de diciembre de 2026) e incluye un SDK de Python experimental restringido con perfiles de capacidad aplicados en tiempo de ejecución.

Su relevancia radica en el enfoque de seguridad: el modelo solo propone acciones y los controles deterministas deciden si pueden ejecutarse. El modelo no puede concederse permisos a sí mismo; el enrutamiento se deriva del registro de herramientas de confianza. La inferencia en vivo se realiza exclusivamente contra Ollama local, sin fallback a la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (framework de orquestación de agentes sobre LangGraph; no es un modelo de lenguaje) |
| Parámetros totales | No disponible (no es un modelo con pesos propios) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo local que se conecte vía Ollama) |
| Tipos de cuantización | No disponible (depende del modelo servido por Ollama, p. ej. `hf-qwen3-0.6b-bf16`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica que la licencia está pendiente de aprobación del propietario) |
| Formato de pesos | No aplica (el repo contiene documentación; tamaño 0.0 GB) |

## Arquitectura y entrenamiento

Virtual Insanity no es un modelo entrenado, por lo que no hay datos de entrenamiento, tokens procesados ni fases de RLHF/DPO. La arquitectura del sistema es un grafo LangGraph con un bucle acotado: la misión y un workspace explícito entran en el runtime, el modelo propone una acción, un módulo de enrutamiento y política con presupuesto decide si se admite, y en caso afirmativo se ejecuta una herramienta de la lista blanca. Las decisiones de enrutamiento están tipadas y sujetas a un techo de tres interruptores; `allowed_modalities` limita la ejecución y `adaptive_routing` mantiene las modalidades habilitadas como opcionales salvo que se listen en `required_capabilities`.

Las innovaciones técnicas destacables incluyen: contratos de misión tipados con política fail-closed, trazas locales en JSONL, oráculos de verificación de confianza, herramientas mutantes aisladas en procesos independientes, calificadores independientes, y la modalidad visual ejecutada en un worker Xvfb aislado en Docker (nunca sobre el escritorio del host). El SDK experimental (`VirtualInsanity`) aplica perfiles de capacidad (`restricted-preview` por defecto, `experimental-visual` opcional), recuperación de artefactos acotada al workspace y telemetría de solo lectura respetuosa con la privacidad.

## Capacidades

- Generación de texto y razonamiento delegados al modelo local conectado vía Ollama (por ejemplo, Qwen3 0.6B en BF16).
- Ejecución de herramientas programáticas: ficheros de workspace, CSV, JSON, PDF y artefactos con verificación de confianza.
- Control de navegador estructurado mediante Playwright con Chromium en modo fixture (sin perfil de usuario, sin internet abierto).
- Interpretación de pantalla y control de escritorio en modalidad visual aislada (worker Xvfb en Docker).
- Enrutamiento adaptativo entre modalidades con `--adaptive-routing`, `--require-capability` y `--allow-modality`.
- Gateway de investigación opcional (`--enable-research`) con búsqueda en Wikipedia por defecto.
- Modo `--dry-run` que ejecuta el grafo de humo compilado sin modelo y sin efectos secundarios.
- CLI `vi-agent` con subcomandos `doctor`, ejecución dry-run y ejecución en vivo con `--provider` y `--model`.
- Sesiones perezosas (`--lazy-sessions`) que difieren el arranque de navegador y escritorio hasta que se selecciona una herramienta.
- SDK de Python restringido con `read_artifact()` acotado al workspace y `telemetry()` privada.

## Casos de uso

- Automatización de análisis de datos locales: el modelo puede procesar ficheros CSV de entrada (`--input ./examples/fixtures/sales.csv`) y escribir resultados en un directorio de salida explícito (`--output-dir`), con consentimiento de escritura acotado al workspace y sin acceso a shell ni al sistema de ficheros del host.
- Pruebas de extremo a extremo de agentes en CI: el modo `--dry-run` ejecuta el grafo de humo sin modelo ni efectos secundarios, lo que permite validar contratos de misión y políticas en pipelines de integración continua sin coste de inferencia.
- Orquestación de tareas con presupuesto y terminación acotada: al separar control determinista de propuestas del modelo, el sistema garantiza terminación y respeto de presupuestos, adecuado para entornos donde bucles ilimitados de agentes son inaceptables.
- Investigación documental con recuperación controlada: el Research Gateway opcional (`--enable-research`) permite búsquedas en Wikipedia por defecto, útil para misiones que requieren contexto externo sin abrir internet arbitrario.
- Automatización de navegador sobre sitios sintéticos: con `--enable-browser --browser-fixture`, se pueden validar flujos de interacción estructurada con Playwright contra fixtures controlados, útil para pruebas de regresión de agentes web.
- Interacción con escritorio aislado: la modalidad visual en worker Xvfb permite experimentar con interpretación de pantalla sin riesgo para el escritorio del host, apropiado para investigación en agentes visuales.
- Integración en aplicaciones Python: el SDK restringido (`VirtualInsanity`) con perfiles `restricted-preview` y `experimental-visual` permite incrustar el runtime en servicios propios con garantías de aislamiento.
- Validación de modelos locales pequeños: el ejemplo verificado con `hf-qwen3-0.6b-bf16` vía Ollama demuestra que el framework puede operar con modelos de menos de 1.000 millones de parámetros en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la calificación del SDK restringido pasó todas las puertas requeridas (`SPRINT_07_RESTRICTED_SDK_QUALIFIED`), pero no se proporcionan métricas numéricas de rendimiento, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el framework (depende del modelo local conectado vía Ollama; el ejemplo usa Qwen3 0.6B en BF16, que requiere aproximadamente 1,2 GB de VRAM).
- GPU recomendadas: no disponibles; el proyecto no especifica requisitos de GPU y la inferencia se delega a Ollama en `127.0.0.1`.
- Compatibilidad con GPU de consumo: no disponible explícitamente, aunque el modelo de ejemplo (0.6B) cabe en cualquier GPU de consumo con más de 2 GB de VRAM.
- Opciones de despliegue: Ollama local (proveedor en vivo), proveedor scripted para tests, y ejecución del CLI `vi-agent` con Python 3.12 y `uv`. No se mencionan vLLM, llama.cpp, TGI ni otros servidores.
- Latencia y throughput estimados: no disponibles.
- Requisitos adicionales: Python 3.12, `uv`, Playwright con Chromium instalado, y Docker para la modalidad visual aislada.

## Comparativa con modelos similares

| Proyecto | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Virtual Insanity | Framework de agentes | LangGraph acotado, 3 modalidades, control determinista | Pendiente de aprobación | Hugging Face (snapshot) y GitHub |
| OpenHands (antes OpenDevin) | Framework de agentes | Agente de código con sandbox Docker | MIT | GitHub |
| Browser-use | Framework de agentes | Control de navegador con LLM | MIT | GitHub y PyPI |
| LangGraph | Librería de orquestación | Grafos de estado para agentes | MIT | PyPI |

No se dispone de datos comparativos de rendimiento entre estos proyectos en la información proporcionada. La diferencia principal de Virtual Insanity frente a alternativas es la separación estricta entre propuestas del modelo y control determinista con política fail-closed, además del aislamiento de la modalidad visual en un worker Docker.

## Limitaciones y advertencias

- La licencia está pendiente de aprobación del propietario, lo que impide determinar si el uso comercial está permitido.
- No es un modelo de lenguaje: no tiene pesos, no se entrena y no puede evaluarse con benchmarks de LLM.
- El repositorio de Hugging Face tiene 0.0 GB y 0 descargas; es un snapshot de documentación, no un artefacto desplegable.
- No implementado: internet abierto en navegador, control del escritorio del host, inferencia en la nube, OSWorld, FastAPI, MCP, ingestión de Reeprov y checkpoints durables.
- El SDK es experimental y restringido; el round-trip gráfico completo del motor y los flujos GUI multi-paso complejos están deshabilitados en el SDK público.
- Las ejecuciones en vivo sin `--provider` se rechazan; no hay fallback a la nube, lo que limita el despliegue a entornos con Ollama local.
- La modalidad de navegador solo opera contra fixtures sintéticos, sin perfil de usuario ni internet abierto, por lo que no sirve para automatización web real.
- La modalidad visual usa Xvfb aislado y no el escritorio del host, lo que restringe su aplicabilidad a tareas reales de escritorio.
- El proyecto está en desarrollo activo (versión `0.6.0a1`, Sprint 7), con cambios frecuentes de API y comportamiento.
- Riesgo de alucinación: no evaluado en la información disponible; depende del modelo local conectado.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/RaulMermans/virtual-insanity
- Repositorio GitHub: https://github.com/RaulMermans/virtual-insanity
- Guía del SDK: docs/SDK.md (en el repositorio)
- Arquitectura: docs/ARCHITECTURE.md (en el repositorio)
- Estrategia de evaluación: docs/evals/evaluation-strategy.md (en el repositorio)
- Roadmap: docs/ROADMAP.md (en el repositorio)
- Estado: docs/STATUS.md (en el repositorio)
- Informe Sprint 6: docs/sprints/sprint-06-implementation-report.md (en el repositorio)
- Documentación de uv: https://docs.astral.sh/uv/
