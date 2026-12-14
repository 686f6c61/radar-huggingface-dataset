# Snapkitty/license-policy-engine

## Resumen

`Snapkitty/license-policy-engine` no es un modelo de lenguaje ni una red neuronal: es un motor de reglas declarativo escrito en Prolog que razona sobre compatibilidad de licencias de software. Lo publica Snapkitty (Snapkitty Collective LLC) bajo una licencia propia denominada `snapkitty-tri-license`, que combina BSL-1.1, AGPL-3.0, MPL-2.0 y una opción comercial. El repositorio de Hugging Face se usa como canal de distribución del código y de la política, no como alojamiento de pesos.

El problema que aborda es concreto: dado un caso de uso (por ejemplo, envolver el código en un SaaS) o un árbol de dependencias con licencias heterogéneas, decidir qué licencia aplica y si la combinación es legalmente viable. Lo resuelve modelando la compatibilidad como un grafo y explotando el motor de resolución de Prolog (unificación, backtracking, cláusulas de Horn) en lugar de cadenas de condicionales imperativas.

Es relevante para equipos que mantienen proyectos con estrategia multi-licencia y necesitan automatizar la verificación en CI/CD. No hay parámetros, contexto, cuantizaciones ni idiomas que reportar: las filas correspondientes de la tabla de especificaciones se marcan como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de reglas declarativo en Prolog (SWI-Prolog); no es una red neuronal |
| Parametros totales | no aplicable (no es un modelo de ML) |
| Parametros activos | no aplicable |
| Longitud de contexto | no aplicable |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponibles |
| Licencia | snapkitty-tri-license (BSL-1.1 + AGPL-3.0 + MPL-2.0 + licencia comercial) |
| Formato de pesos | no aplicable; se distribuye código fuente Prolog (`license_policy.pl`) |

## Arquitectura y entrenamiento

La "arquitectura" es un conjunto de hechos y reglas Prolog. El núcleo define una taxonomía de licencias (`license/1`), un mapeo de caso de uso a licencia (`use_case/2`), reglas de compatibilidad binaria (`compatible/2`) y una API de consulta con `select_license/2` y `check_compatibility/2`. La ejecución se hace invocando `swipl` con el fichero `license_policy.pl` y un subcomando (`matrix`, `select`, `check`).

El autor justifica Prolog por la naturaleza del dominio: cierre transitivo sobre el grafo de compatibilidades, satisfacción de restricciones sobre árboles de dependencias y razonamiento declarativo con backtracking. No hay datos de entrenamiento, dataset, RLHF ni proceso de ajuste; el comportamiento queda determinado íntegramente por las cláusulas escritas a mano. La extensión se hace añadiendo hechos, por ejemplo `use_case(embedded_device, bsl_1_1).`

## Capacidades

- Mapeo de casos de uso a licencia recomendada: `saas_wrapper` a AGPL-3.0, `enterprise_restricted` a BSL-1.1, `file_level_mod` a MPL-2.0, `copyleft_bypass` a comercial y `open_source_redistribution` a AGPL-3.0.
- Generación de matriz de compatibilidad entre licencias y tipos de dependencia (propietaria, source-available, AGPL, MPL).
- Verificación puntual de compatibilidad entre dos licencias mediante el subcomando `check`.
- Integración en pipelines de CI/CD mediante GitHub Actions con `swipl` instalado en el runner.
- Invocación desde otros lenguajes por `subprocess`: hay ejemplos de Python y Rust.
- Extensión declarativa del conjunto de reglas añadiendo hechos Prolog.
- No soporta tool calling, agentes, razonamiento multi-paso generativo, visión, audio ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Verificación de licencias en CI/CD: un workflow de GitHub Actions ejecuta `swipl ... -- matrix` y `-- check agpl_3_0 mit` en cada push, bloqueando merges cuando una dependencia introduce una combinación incompatible.
- Elección de licencia para un nuevo producto: el equipo introduce el caso de uso (`saas_wrapper`, `enterprise_restricted`, etc.) y obtiene la licencia recomendada sin revisar manualmente el texto de cada licencia.
- Auditoría de árboles de dependencias: recorrer las licencias de las dependencias transitivas y consultar `check_compatibility/2` par a par para detectar conflictos antes de una release.
- Empaquetado como servicio gestionado: determinar si el uso previsto activa la cláusula de red de AGPL-3.0 o si requiere la licencia comercial.
- Modificación parcial de ficheros: decidir si MPL-2.0 (copyleft a nivel de fichero) permite combinar los ficheros modificados con código propietario.
- Documentación de política interna: generar la matriz de compatibilidad como artefacto versionado que el equipo legal y el equipo de ingeniería consultan como fuente única de verdad.
- Integración en herramientas propias: invocar el motor desde un script Python o Rust para incorporar la decisión de licencia a un linter o a un bot de revisión de pull requests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de ML, no aplican MMLU, HumanEval, GSM8K ni métricas equivalentes. Tampoco se han publicado medidas de latencia o throughput del motor Prolog.

## Requisitos de hardware

- No requiere GPU ni VRAM: la carga es la de un intérprete SWI-Prolog resolviendo consultas sobre un conjunto pequeño de hechos.
- CPU: cualquier máquina capaz de ejecutar SWI-Prolog; los ejemplos de CI usan `ubuntu-latest` en GitHub Actions.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja y contenedores pequeños.
- Despliegue: instalación de `swipl` (por ejemplo `apt-get install -y swi-prolog`) y ejecución del fichero `license_policy.pl`; invocable por `subprocess` desde Python, Rust u otros lenguajes.
- Latencia y throughput: no disponibles; por la naturaleza del problema se espera un coste despreciable frente a cualquier servicio de red, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Herramienta | Enfoque | Verificación de compatibilidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| license-policy-engine (Snapkitty) | Reglas Prolog, razonamiento sobre grafo | Sí, `check` y `matrix` | snapkitty-tri-license (BSL/AGPL/MPL/comercial) | Hugging Face, código fuente |
| Herramientas tipo escáner de licencias (p. ej. FOSSA, ScanCode) | Análisis estático de árboles de dependencias | Detección de licencias y políticas configurables | Comercial o Apache-2.0 según herramienta | no disponible en la información proporcionada |
| Listas de compatibilidad estáticas (p. ej. tablas SPDX) | Documentación manual | Consulta manual, sin motor de inferencia | Estándar abierto | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona sobre lenguaje natural y no debe evaluarse como LLM.
- La corrección depende por completo de las reglas escritas a mano; la model card solo muestra un subconjunto de hechos y no documenta la cobertura completa de licencias (por ejemplo, no aparece MIT en las reglas de compatibilidad, aunque sí en un ejemplo de CI).
- La salida `mpl_2_0 is compatible with proprietary` y similares son afirmaciones del motor, no asesoramiento legal; no sustituyen la revisión de un abogado.
- La licencia `snapkitty-tri-license` es no estándar y combina BSL-1.1, AGPL-3.0, MPL-2.0 y una opción comercial; el uso comercial requiere contacto con Snapkitty Collective LLC y puede implicar obligaciones de disclosure de código.
- La model card contiene una dirección de correo y un ejemplo de workflow truncado (el bloque YAML aparece interrumpido por la sección comercial), lo que indica documentación incompleta.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de mantenimiento continuado.
- No hay información sobre idiomas soportados ni sobre internacionalización de los mensajes del motor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/license-policy-engine
- Fichero de licencia: https://huggingface.co/Snapkitty/license-policy-engine/blob/main/LICENSE
- Contacto comercial indicado en la model card: A.parr@belespritdaccord.uk
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
