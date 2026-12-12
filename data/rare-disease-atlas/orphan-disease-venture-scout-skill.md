# rare-disease-atlas/orphan-disease-venture-scout-skill

## Resumen

`orphan-disease-venture-scout-skill` es un Agent Skill portátil publicado por rare-disease-atlas, no un modelo de lenguaje. Se distribuye como un fichero `SKILL.md` (con `v1.6.0` como versión indicada) que se instala en el directorio de skills de agentes como Claude Code, Cursor, Codex, Gemini CLI o Antigravity, y que instruye al agente para buscar, someter a estrés y diligenciar hipótesis de startups y planes traslacionales en enfermedades raras, con verificación de citas.

El contenido está anclado en dos casos de estudio de hematología: mielofibrosis primaria clonal con mutación `JAK2 V617F+` y mielofibrosis autoinmune reversible (AIMF con sobrecarga férrica dual transfusional y por IL-6/hepcidina), más cuatro cohortes comparativas de hematología e inmunología. El skill se apoya en un servidor MCP remoto propio, una API de red-team de hipótesis sin autenticación y varios conjuntos de datos en Hugging Face.

Su relevancia es de infraestructura para agentes: aporta herramientas MCP de solo lectura, micro-APIs moleculares, feeds de catalizadores clínicos y dos benchmarks (`RareTxBench-v2.0` y `MyelofibrosisBench-v1.1`) para evaluar el comportamiento de agentes en dominios biomédicos de nicho. No incluye pesos, arquitectura de transformer ni parámetros entrenados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agent Skill basado en `SKILL.md` (instrucciones para agentes) más servidor MCP remoto; no es un modelo neuronal |
| Parámetros totales | no disponible (no es un modelo de lenguaje) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (depende del agente anfitrión) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | no aplica; se distribuye como repositorio Git con `SKILL.md` y ficheros auxiliares (`CITATION.cff`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino un paquete de instrucciones y herramientas para agentes. La instalación se realiza clonando el repositorio en `~/.claude/skills/orphan-disease-venture-scout`, de modo que el agente anfitrión carga el `SKILL.md` como skill de dominio. El skill se acompaña de un servidor MCP remoto (`v1.6.0`, transporte Streamable HTTP) en `https://api.rare-disease-atlas.workers.dev/mcp`, desplegado sobre Cloudflare Workers, y de una API de estrés de hipótesis sin autenticación.

La capa de herramientas expone seis verbos MCP de solo lectura (`readOnlyHint: true`): `search_founder_opportunities` (alias `match_founder_opportunities`), `get_disease_case_study`, `list_non_dilutive_grants` (alias `find_non_dilutive_grants`), `get_validation_communities`, `get_90_day_validation_plan` (alias `generate_90_day_validation_plan`) y `search_any_orphan_indication` (alias `analyze_any_orphan_indication`). Además, el skill documenta micro-APIs moleculares (`/api/gene?symbol=JAK2`, `/api/pocket?pdb=4FVR`, `/api/compare?a=jak2-myelofibrosis&b=autoimmune-myelofibrosis`), feeds de catalizadores clínicos en JSON e iCalendar, y un endpoint A2A bidireccional para enviar hallazgos con cita. No se documenta proceso de entrenamiento, composición de dataset ni técnicas de alineación como RLHF o DPO, porque no aplica.

## Capacidades

- Búsqueda y priorización de oportunidades de fundación y planes traslacionales en más de 7.000 enfermedades raras.
- Estudio de caso por enfermedad, con anclaje en mielofibrosis `JAK2 V617F+` y mielofibrosis autoinmune.
- Listado de subvenciones no dilutivas y localización de comunidades de validación clínica.
- Generación de planes de validación de 90 días para hipótesis traslacionales.
- Red-team de hipótesis de fármaco, diagnóstico o venture mediante `POST /api/stress-test`, sin autenticación.
- Consulta de micro-APIs moleculares: información de genes, bolsillos estructurales por PDB y comparación entre indicaciones.
- Seguimiento de catalizadores clínicos vía feeds JSON e `.ics` (integrable en calendarios).
- Envío de hallazgos con cita a través de A2A (`POST /a2a`) con el formato `submit finding: [citation] ...`.
- Evaluación de agentes con `RareTxBench-v2.0` (152 test + 10 dev, 7 configuraciones en Hugging Face y 5 suites) y `MyelofibrosisBench-v1.1` (50 test + 5 dev), ejecutables con `lm-eval`, `Inspect AI` o el grader remoto de 6 modos.
- Compatibilidad declarada con Claude.ai, Claude Code, Cursor, Codex, Gemini CLI y Antigravity.
- Soporte de descubrimiento de agentes mediante server card SEP-1649, A2A card y manifiesto `x402` gratuito.

## Casos de uso

- Diligencia de startups biotech en enfermedades raras: el agente usa `search_founder_opportunities` y `get_disease_case_study` para generar un dossier con hipótesis, activos y comparables, con citas verificables.
- Evaluación de una hipótesis terapéutica concreta: se envía la hipótesis a `POST /api/stress-test` para obtener una crítica estructurada antes de invertir tiempo en un memo interno.
- Planificación de validación preclínica o clínica temprana: `get_90_day_validation_plan` produce un plan de 90 días con hitos, útil para equipos fundadores sin experiencia en el dominio.
- Búsqueda de financiación no dilutiva: `list_non_dilutive_grants` filtra subvenciones aplicables a una indicación y etapa, reduciendo el trabajo manual de rastreo de convocatorias.
- Identificación de comunidades de validación: `get_validation_communities` localiza clínicos, asociaciones de pacientes y centros para validar una indicación antes de desarrollar el producto.
- Análisis molecular de soporte: las micro-APIs `/api/gene` y `/api/pocket` permiten al agente incorporar datos de dianas y bolsillos estructurales (por ejemplo, `JAK2` y PDB `4FVR`) en la argumentación.
- Monitorización de catalizadores de mercado: los feeds `catalysts.json` y `myelofibrosis-catalysts.ics` permiten suscribir al agente a hitos clínicos y regulatorios relevantes para una cartera.
- Evaluación comparativa de agentes de investigación: `RareTxBench-v2.0` y `MyelofibrosisBench-v1.1` sirven para medir la calidad de un agente en tareas biomédicas de nicho antes de desplegarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del propio skill en la información disponible. La model card referencia dos suites de evaluación de agentes, pero no incluye puntuaciones numéricas de modelos concretos:

| Suite | Tamaño | Configuraciones / suites | Enlaces |
|---|---|---|---|
| `RareTxBench-v2.0` | 152 test + 10 dev | 7 configuraciones HF: `raw_bio_compute`, `bio_delta_live`, `protocol_audit`, `open_frontier`, `all`, `myelofibrosis`, `cross_orphan`; 5 suites | HF Datasets, GitHub, leaderboard JSON |
| `MyelofibrosisBench-v1.1` | 50 test + 5 dev | Grader remoto de 6 modos; harness `lm-eval` e `Inspect AI` | HF Datasets, GitHub, `GET/POST /api/grade-benchmark` |

## Requisitos de hardware

- No requiere GPU: es un skill de instrucciones y un servidor MCP remoto alojado en Cloudflare Workers.
- Requiere un agente anfitrión compatible (Claude Code, Cursor, Codex, Gemini CLI, Antigravity) y conectividad HTTP al endpoint `api.rare-disease-atlas.workers.dev`.
- Instalación mediante `git clone` en `~/.claude/skills/`; sin dependencias de Python ni de paquetes adicionales.
- Para ejecutar los benchmarks asociados se necesita un harness (`lm-eval` o `Inspect AI`) o usar el grader remoto `POST /api/grade-benchmark`; el coste de cómputo depende del modelo evaluado, no del skill.
- Latencia y throughput: no disponibles; dependen del agente anfitrión y de la red hacia el endpoint remoto.

## Comparativa con modelos similares

| Artefacto | Tipo | Dominio | Licencia | Contexto | Herramientas |
|---|---|---|---|---|---|
| `orphan-disease-venture-scout-skill` | Agent Skill + MCP remoto | Enfermedades raras, hematología traslacional | MIT | no disponible | 6 verbos MCP de solo lectura, micro-APIs, A2A |
| `orphan-disease-opportunity-mcp` (mismo autor) | Servidor MCP | Enfermedades raras | no disponible en la información | no disponible | Servidor MCP complementario |
| Skills genéricos de Claude Code | Agent Skill | Generalista | variable | no disponible | variable |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto por sí mismo ni tiene parámetros ni contexto propios; su comportamiento depende del agente anfitrión.
- El dominio está fuertemente sesgado hacia mielofibrosis (`JAK2 V617F+` y AIMF) y cuatro cohortes comparativas; la cobertura declarada de más de 7.000 enfermedades raras se realiza mediante búsqueda federada, cuya profundidad por indicación no se detalla.
- Riesgo de alucinación heredado del agente anfitrión: el skill exige verificación de citas, pero no puede garantizar que el agente las respete sin validación humana.
- Dependencia de un servicio remoto operado por el autor (`api.rare-disease-atlas.workers.dev`) y de su disponibilidad, cambios de versión y política de datos; no se documentan SLA ni retención de datos.
- La API de estrés de hipótesis es sin autenticación y de acceso público; no debe usarse para enviar información confidencial o sujeta a acuerdos de confidencialidad.
- El contenido biomédico no constituye consejo médico ni asesoramiento de inversión; requiere revisión por expertos de dominio antes de cualquier decisión.
- La licencia MIT permite uso comercial del skill, pero no cubre necesariamente los datos de terceros referenciados (los Parquet se publican bajo CC-BY-4.0, según la model card).
- Idiomas soportados no declarados; el contenido está redactado en inglés.
- Sin descargas ni likes en Hugging Face en el momento de la consulta (0 y 0), lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face del skill: https://huggingface.co/rare-disease-atlas/orphan-disease-venture-scout-skill
- Servidor MCP complementario: https://huggingface.co/rare-disease-atlas/orphan-disease-opportunity-mcp
- Dataset del atlas: https://huggingface.co/datasets/rare-disease-atlas/rare-disease-venture-atlas
- Dataset `RareTxBench`: https://huggingface.co/datasets/rare-disease-atlas/RareTxBench
- Dataset `MyelofibrosisBench`: https://huggingface.co/datasets/rare-disease-atlas/MyelofibrosisBench
- Repositorio `rare-tx-bench`: https://github.com/rare-disease-atlas/rare-tx-bench
- Repositorio `myelofibrosis-bench`: https://github.com/rare-disease-atlas/myelofibrosis-bench
- Web del atlas: https://atlas.rare-disease-atlas.workers.dev
- Sitio GitHub Pages: https://rare-disease-atlas.github.io
- Benchmark `RareTxBench-v2.0`: https://rare-disease-atlas.github.io/benchmarks/rare-tx-bench.html
- Leaderboard `MyelofibrosisBench`: https://rare-disease-atlas.github.io/benchmarks/leaderboard.html
- Problemas abiertos: https://rare-disease-atlas.github.io/open-problems.json
- MCP remoto: https://api.rare-disease-atlas.workers.dev/mcp
- API de estrés: https://api.rare-disease-atlas.workers.dev/api/stress-test
- Server card MCP: https://rare-disease-atlas.github.io/.well-known/mcp/server-card.json
- A2A card: https://rare-disease-atlas.github.io/.well-known/agent.json
- Manifiesto `x402`: https://rare-disease-atlas.github.io/.well-known/x402.json
- Feed Atom: https://api.rare-disease-atlas.workers.dev/atom.xml
- Feed bio-delta JSON: https://api.rare-disease-atlas.workers.dev/feeds/bio-delta.json
- Feed de catalizadores JSON: https://api.rare-disease-atlas.workers.dev/feeds/catalysts.json
- Calendario de catalizadores ICS: https://api.rare-disease-atlas.workers.dev/feeds/myelofibrosis-catalysts.ics
- Leaderboard JSON de `RareTxBench`: https://api.rare-disease-atlas.workers.dev/api/rare-tx-leaderboard.json
