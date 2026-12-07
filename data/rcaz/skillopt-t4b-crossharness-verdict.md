# RCaz/skillopt-t4b-crossharness-verdict

## Resumen

`RCaz/skillopt-t4b-crossharness-verdict` no es un modelo de lenguaje, sino un artefacto de reproducibilidad publicado en Hugging Face. Contiene el veredicto de un intento de reproducir la Tabla 4(b) del artículo "SkillOpt: Executive Strategy for Self-Evolving Agent Skills" (arXiv:2605.23904, NeurIPS 2026 Spotlight), centrado en la transferencia bidireccional de habilidades (skills) congeladas de SpreadsheetBench entre los harness Codex y Claude Code.

El resultado publicado es "NOT-RUN" (no ejecutado, inconcluyente por inviabilidad). Ninguna de las seis condiciones de la matriz experimental fue medida, por lo que los numeros del articulo no quedan ni verificados ni refutados. El autor documenta tres causas: los dos harness son productos cerrados que requieren claves de API (OpenAI y Anthropic) no disponibles, los artefactos de skill congelados no existen en el repositorio oficial, y el coste estimado de tokens de API (cientos de dolares) fue rechazado.

Es relevante para la comunidad de reproducibilidad en IA porque ejemplifica un fallo de reproducibilidad estructural: dependencia de APIs propietarias, ausencia de artefactos intermedios y coste de evaluacion no acotado. El artefacto incluye el protocolo recuperado del articulo y una ruta de reanudacion concreta para futuros intentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un artefacto de reproducibilidad) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene documentacion de veredicto, no pesos) |

## Arquitectura y entrenamiento

El artefacto no entrena ningun modelo. Documenta el protocolo experimental del articulo SkillOpt referido a la Tabla 4(b): despliegue cruzado de una skill entrenada en un harness y evaluada en otro, con el modelo objetivo y las tareas de test fijos. Las condiciones son tres por harness (sin skill, directa, transferida) sobre SpreadsheetBench con exito duro como metrica y denominadores completos.

El autor confirma que el repositorio oficial de Microsoft (commit `dc0b5e654cafa1073a2819086151c1e0d13012f0`) incluye los backends `codex_exec` y `claude_code_exec`, la configuracion `configs/spreadsheetbench/default.yaml`, `scripts/train.py` y un verificador de reproducibilidad, pero carece de artefactos de skill congelados. La guia `docs/guide/offline-reproducibility.md` declara que no se incluye ninguna ejecucion historica, y el Issue #326 solicita registros por item, instantaneas de codigo y artefactos de skill.

## Capacidades

- No aplica: el artefacto no tiene capacidades de generacion, razonamiento ni codigo.
- Documenta un veredicto de reproducibilidad con estado explicito (NOT-RUN) y justificacion de inviabilidad.
- Recupera y describe el protocolo experimental del articulo (Tabla 4(b), seccion 4.3, apendice C).
- Identifica dependencias bloqueantes: claves `OPENAI_API_KEY` y `ANTHROPIC_API_KEY`, artefactos de skill inexistentes y coste de API.
- Proporciona una ruta de reanudacion en cinco pasos con criterios verificables.
- Enlaza trabajo previo relacionado del mismo autor (`RCaz/skillopt-repro`) sobre la afirmacion LiveMath del mismo articulo.

## Casos de uso

- Auditoria de reproducibilidad de articulos: usar el veredicto como plantilla para documentar por que una reproduccion no puede ejecutarse y que haria falta para reanudarla.
- Planificacion de presupuesto de evaluacion: el documento estima el coste en cientos de dolares por la matriz de tareas x condiciones x sesiones agenticas completas, util para dimensionar intentos futuros.
- Revision por pares de artefactos: sirve como ejemplo de trazabilidad entre afirmacion del articulo, commit fijado y estado de los artefactos liberados.
- Diseno de liberaciones reproducibles: el autor senala que la ausencia de artefactos congelados y de presupuesto de tokens por tarea impide la verificacion, criterio aplicable a nuevos papers.
- Formacion de investigadores: caso practico de dependencia de APIs cerradas en evaluaciones agenticas y de como documentar el bloqueo.
- Coordinacion de issues upstream: la ruta de reanudacion referencia el Issue #326 del repositorio oficial, util para priorizar peticiones a los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no mide ninguna condicion; los numeros del articulo citados (Codex→Claude Code 22,1 % / 80,4 % / 81,8 %; Claude Code→Codex 27,5 % / 85,0 % / 71,1 %) se recogen como afirmaciones del paper, no como resultados verificados.

## Requisitos de hardware

- No aplica inferencia de modelo: no hay pesos ni grafo de computo.
- Para reanudar la reproduccion se requieren claves de API de OpenAI y Anthropic, y un presupuesto de sesion estimado de 5 a 10 dolares solo para sandboxes de orquestacion y prueba de humo.
- El entrenamiento de las dos skills directas via el bucle SkillOpt consume aproximadamente 21,4 millones de tokens cada una segun la Tabla 6 del articulo.
- La matriz completa de seis condiciones a n=50 estratificado con repeticiones implica coste de orden de cientos de dolares en cuentas de API.
- No se requieren GPU locales para el artefacto en si; el computo ocurre en los servicios de API de los harness.

## Comparativa con modelos similares

| Artefacto | Tipo | Estado | Dependencias | Coste declarado |
|---|---|---|---|---|
| RCaz/skillopt-t4b-crossharness-verdict | Veredicto de reproducibilidad | NOT-RUN | Claves OpenAI y Anthropic, artefactos inexistentes | 0,00 USD ejecutados; cientos estimados |
| RCaz/skillopt-repro | Reproduccion a escala reducida (LiveMath) | Claim 1 apoyado en direccion | Menores; sin harness cerrados | No disponible |
| Repositorio oficial microsoft/SkillOpt | Codigo del articulo | Sin artefactos congelados | Backends codex_exec y claude_code_exec | No disponible |

## Limitaciones y advertencias

- El artefacto no verifica ni refuta los numeros del articulo; cualquier uso debe tratar la Tabla 4(b) como no confirmada.
- Depende de productos cerrados (Codex CLI y Claude Code CLI) que exigen claves de API, lo que impide reproducibilidad offline.
- Los artefactos de skill congelados no existen en el repositorio oficial, por lo que las condiciones "transferidas" requieren reentrenar las skills.
- La licencia no esta declarada; no se puede asumir uso comercial sin consultar al autor.
- El coste de evaluacion no esta acotado por el articulo (presupuesto de tokens por tarea no especificado), lo que dificulta planificar reproducciones.
- No se han publicado resultados de benchmarks propios; no debe citarse como evidencia empirica.

## Enlaces

- Hugging Face: https://huggingface.co/RCaz/skillopt-t4b-crossharness-verdict
- Articulo SkillOpt: https://arxiv.org/abs/2605.23904
- Codigo oficial: https://github.com/microsoft/SkillOpt
- Issue #326 del repositorio oficial: https://github.com/microsoft/SkillOpt/issues/326
- Trabajo previo relacionado: https://huggingface.co/buckets/RCaz/skillopt-repro
