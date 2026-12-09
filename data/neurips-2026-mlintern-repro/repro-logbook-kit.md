# Neurips-2026-MLIntern-Repro/repro-logbook-kit

## Resumen

`repro-logbook-kit` no es un modelo de lenguaje, sino un kit de herramientas y un conjunto de estándares para reproducir artículos de investigación en aprendizaje automático con la ayuda de un agente de codificación. Lo publica la organización Neurips-2026-MLIntern-Repro y su objetivo es que una reproducción sea verificable por terceros: cada número que aparece en el cuaderno de bitácora (logbook) procede de una ejecución capturada, no de una tabla copiada a mano. El kit está pensado para retos de reproducibilidad, grupos de lectura y trabajos de curso, y funciona con cualquier artículo.

El resultado de aplicar el kit es un logbook publicado como Hugging Face Space estático, con páginas de explicación para no especialistas, protocolo del artículo, perfilado de datos, veredictos por afirmación (VERIFIED, FALSIFIED o INCONCLUSIVE), registro de iteraciones, callejones sin salida, ejecuciones y una conclusión con el bundle de reproducción identificado por su SHA-256. La herramienta se apoya en Trackio, la librería de seguimiento de experimentos de Gradio, y en skills en Markdown que un agente como Claude Code puede seguir paso a paso.

La relevancia del kit es metodológica: convierte la reproducibilidad en un proceso repetible y auditable, con puertas de validación (gates) antes de publicar y un auditor adversarial previo a la publicación. No hay pesos, ni arquitectura de red, ni parámetros entrenados; por tanto, las secciones de especificaciones técnicas, arquitectura, capacidades de modelo, benchmarks y requisitos de hardware se rellenan con "no disponible" o se reinterpretan en clave de herramienta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un kit de skills, agentes y scripts) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible en la model card; la documentación y las skills están redactadas en inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no hay pesos; el contenido son ficheros Markdown, scripts Python y plantillas) |

Otros datos del repositorio: ID `Neurips-2026-MLIntern-Repro/repro-logbook-kit`, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-09. Etiquetas: `reproducibility`, `trackio`, `neurips-2026`, `tool`, `license:apache-2.0`, `region:us`. Pipeline no disponible.

## Arquitectura y entrenamiento

El kit se organiza en dos espacios de trabajo con dos sesiones de agente diferenciadas. El repositorio del kit es donde se gestiona la ejecución: se lanzan el constructor, las puertas de validación y los pasos de publicación, guiados por la skill `manage-reproduction`, y un agente `logbook-auditor` realiza una auditoría adversarial previa a la publicación. El espacio de trabajo (workspace) es donde ocurre la reproducción: una sesión separada que solo ve la plantilla `CLAUDE.md`, la skill `repro-logbook`, cuatro skills de datos, el fichero `TASK.md` y el artículo. Esa sesión descarga el código de los autores y los datos desde fuentes públicas, escribe el logbook y nunca publica; al no ver nada privado, su traza puede publicarse.

La plantilla del workspace incluye: `CLAUDE.md` con instrucciones para la sesión; `.claude/skills/repro-logbook/` con el estándar del logbook (la skill principal); las skills de datos `explore-data`, `create-viz`, `build-dashboard` y `validate-data` (Apache-2.0, con aviso en `_vendor/NOTICE.md`); `tools/tl.py`, un wrapper de la CLI de Trackio que fuerza finales de línea LF en Windows para que las celdas rendericen; y `tools/check_pages.py`, que comprueba que cada página renderizará y debe ejecutarse tras cada lote de escritura de celdas. El kit añade `TASK.template.md` (tarjeta de tarea con afirmación, criterio y plan), la skill `manage-reproduction` y el agente `logbook-auditor.md` de solo lectura.

El estándar que impone el kit se resume en: cada número debe estar capturado por `trackio logbook run` (comando exacto, código fuente del script y salida real); una sola modificación por iteración partiendo del protocolo exacto del artículo como línea base; perfilado de datos antes de cualquier experimento; escala honesta (escala completa cuando sea posible, o escala de juguete declarada medida a dos o más tamaños con la tendencia hacia el número del artículo y la incertidumbre reportada); una falsificación requiere script, una comprobación de respuesta conocida del pipeline y el tipo de problema nombrado; lenguaje llano en cada página; y privacidad por construcción, con escaneo de fugas de todo lo que se publica y limpieza y escaneo de la traza antes de adjuntarla.

## Capacidades

- Reproducción guiada por agente de un artículo de ML cualquiera, con protocolo, criterio de falsificación y fuentes de código y datos fijadas a revisiones concretas.
- Captura automática de ejecuciones mediante `trackio logbook run`, registrando comando, código fuente y salida real en cada celda.
- Publicación del logbook como Hugging Face Space estático con URL pública, legible en móvil y sin instalación para el lector.
- Figuras interactivas acompañadas de su CSV crudo, de modo que un lector o un agente pueda comprobar qué se representó.
- Bundle de reproducción (código, lock de entorno, logs y resultados) registrado como artefacto con SHA-256 fijo y descargable desde un bucket público.
- Adjuntar y publicar una traza de sesión del agente, limpiada y escaneada, como dataset.
- Página Explainer que cuenta el artículo como historia para no especialistas, con diagramas y un elemento interactivo.
- Perfilado de datos previo a los experimentos, con veredicto "Data ready" o "Data blockers".
- Veredicto único por afirmación (VERIFIED, FALSIFIED o INCONCLUSIVE) con línea de escala.
- Registro de iteraciones con decisión (keep, revert, dead end) y espejo en `results/iterations.csv`.
- Auditoría adversarial previa a la publicación mediante el agente `logbook-auditor`.
- Verificación de renderizado de páginas con `tools/check_pages.py`.
- No incluye tool calling ni function calling en el sentido de un modelo de lenguaje; las skills son ficheros Markdown que el agente sigue.

## Casos de uso

- Retos de reproducibilidad de conferencias: el kit proporciona el estándar, las puertas de validación y el formato de publicación para que cada equipo entregue un logbook verificable en lugar de una tabla de resultados sin trazabilidad.
- Grupos de lectura: la página Explainer convierte el artículo en una historia de cinco minutos con diagrama de funcionamiento y glosario, adecuada para lectores no especialistas.
- Trabajos de curso: el flujo de dos sesiones separa la gestión de la ejecución de la reproducción, de modo que el estudiante puede seguir el proceso paso a paso con `TASK.md` y la skill `repro-logbook`.
- Auditoría de resultados publicados: el agente `logbook-auditor` realiza una revisión adversarial antes de publicar, y cada número se puede rastrear hasta la ejecución que lo imprimió.
- Reejecución por terceros: al fijar código y datos a revisiones concretas y publicar el bundle con SHA-256, cualquier lector puede descargar y reejecutar el mismo entorno.
- Docencia y divulgación: la combinación de Explainer, figuras interactivas con su CSV y glosario permite enseñar el método científico del artículo sin exigir experiencia previa.
- Validación de pipelines de datos: la página Data profile, ejecutada antes de cualquier experimento, compara forma, calidad y recuentos con los declarados en el artículo y bloquea el avance si hay discrepancias.
- Transparencia de agentes: la traza de sesión publicada como dataset permite examinar cómo trabajó el agente, no solo qué concluyó.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de rendimiento de modelos, y su naturaleza de herramienta de reproducibilidad no encaja con las métricas habituales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- No aplica VRAM para inferencia de un modelo: el kit no contiene pesos ni requiere GPU para funcionar.
- El agente que ejecuta la reproducción (por ejemplo, Claude Code) se ejecuta como servicio externo; el kit no especifica requisitos de GPU para el agente.
- La reproducción concreta sí puede requerir hardware según el artículo reproducido; el kit exige declarar la escala y el hardware en la página "Paper and protocol".
- Despliegue del logbook: Hugging Face Spaces estáticos, sin instalación para el lector.
- Herramientas locales: Python para `tools/tl.py` (wrapper de Trackio) y `tools/check_pages.py`; en Windows, `tl.py` fuerza finales de línea LF para que las celdas rendericen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada kits comparables de reproducibilidad con agente y logbook publicado; las alternativas habituales (README con tabla de resultados, cuadernos de Jupyter sueltos) no ofrecen captura de ejecuciones ni bundle con SHA-256, pero no se dispone de datos medidos para una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de visión, audio ni tool calling en el sentido habitual.
- Depende de un agente externo (diseñado para Claude Code); las skills son Markdown y otros agentes pueden seguirlas, pero no se garantiza compatibilidad.
- El flujo exige dos sesiones de agente separadas (kit y workspace); mezclarlas rompe la garantía de privacidad por construcción.
- La publicación se realiza como Hugging Face Space estático; requiere acceso a Hugging Face y a un bucket público para los artefactos.
- El estándar es estricto: una sola modificación por iteración, perfilado de datos previo obligatorio y veredicto único por afirmación; desviarse invalida el logbook.
- La licencia Apache-2.0 permite uso comercial, pero las skills de datos incluidas son de terceros y están sujetas a su propio aviso en `_vendor/NOTICE.md`.
- En Windows, si no se usa `tools/tl.py`, las celdas pueden no renderizar por los finales de línea.
- La calidad del logbook depende de la calidad del artículo reproducido y de la disponibilidad pública de su código y datos; el kit no garantiza que la reproducción sea posible.
- Riesgo de que la traza del agente contenga información sensible si el workspace no está limpio; el kit exige escaneo de fugas y limpieza antes de adjuntarla, pero es una salvaguarda procedural, no técnica.
- El repositorio no declara idiomas soportados; la documentación está en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/repro-logbook-kit
- Trackio (Gradio): https://github.com/gradio-app/trackio
- Claude Code (documentación): https://docs.claude.com/en/docs/claude-code
- Estándar completo del logbook: `workspace-template/.claude/skills/repro-logbook/SKILL.md` (dentro del repositorio)
- Aviso de skills de terceros: `workspace-template/_vendor/NOTICE.md` (dentro del repositorio)
