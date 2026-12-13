# Snapkitty/claudes-harness

## Resumen

Claude's Harness for Any AI Model es un repositorio publicado en Hugging Face bajo el identificador `Snapkitty/claudes-harness`. A pesar de su alojamiento en la plataforma, no se trata de un modelo de lenguaje con pesos entrenados, sino de un kernel de identidad declarativo escrito en Prolog (con componentes auxiliares en Rust y runtime asincrono Tokio, segun los badges de la model card) que pretende gobernar el comportamiento de agentes de IA mediante politica expresada como hechos logicos en lugar de codigo imperativo.

El proyecto separa tres capas: identidad (quien es el agente), harness (como se consulta) y adaptador (que agente concreto se ejecuta). La idea central es que el cambio de un agente a otro (Claude, BOB, FORGE, Carto) se realiza sustituyendo un fichero de adaptador, sin modificar el motor de decision. La API expuesta es el predicado `can_run/2`, que evalua si un rol tiene la competencia requerida y si la tarea no figura en la lista de acciones prohibidas.

Es relevante en el contexto de la gobernanza de agentes y el control de acceso basado en politicas, pero conviene subrayar que la informacion disponible no describe ningun modelo neuronal, tamano de parametros, contexto ni datos de entrenamiento. La ficha refleja esa naturaleza: es una herramienta de orquestacion y politica, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel de identidad declarativo en Prolog (SWI-Prolog), con badges que indican Rust y runtime asincrono Tokio |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Doble licencia: Sovereign Source License v1.0 y Apache License 2.0 |
| Formato de pesos | no disponible; el artefacto son ficheros fuente `.pl` (Prolog) |

## Arquitectura y entrenamiento

La arquitectura no es la de un transformer ni de un modelo generativo. Se trata de un motor de reglas en Prolog organizado en tres capas: `core/identity.pl` (hechos de identidad: persona, principios rectores, competencias y acciones prohibidas), `core/harness.pl` (predicados de consulta como `can_run/2`, `harness_report/0`, `audit_principles/0`, `audit_competencies/0` y `audit_prohibitions/0`) y `adapters/*.pl` (adaptadores intercambiables por agente: `claude.pl`, `bob.pl`, `forge.pl`, `carto.pl`).

El flujo de decision es determinista y de dos pasos: primero se comprueba si el rol figura en `competency/1`; si no, se deniega. Si figura, se comprueba si la tarea esta en `prohibited_action/1`; si lo esta, se deniega; en caso contrario, se permite. No hay entrenamiento, ajuste fino, RLHF ni dataset de tokens asociado en la informacion proporcionada. La model card menciona auditoria con sello WORM (write once, read many) y una version v1.0.0, pero no detalla el mecanismo de sellado ni los datos de entrenamiento, que no existen al no ser un modelo estadistico.

## Capacidades

- Evaluacion de permisos mediante el predicado `can_run(Task, Role)`, con salida PERMIT o DENY y traza por consola.
- Generacion de informes de estado del harness con `harness_report/0`, incluyendo persona activa, principios, competencias y prohibiciones.
- Auditoria de las tres capas de politica mediante `audit_principles/0`, `audit_competencies/0` y `audit_prohibitions/0`.
- Intercambio de agente por sustitucion de fichero de adaptador, manteniendo la misma API de consulta.
- Separacion entre politica (datos Prolog) y motor (reglas), lo que permite versionar y testear la politica de forma independiente.
- Soporte declarado de ejecucion asincrona mediante Tokio, segun los badges de la model card.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling del propio modelo ni razonamiento multi-paso mas alla del encadenamiento logico de reglas.

## Casos de uso

- Control de acceso de agentes en produccion: integrar `can_run/2` como guardia previo a la ejecucion de acciones de un agente, de modo que tareas fuera de las competencias del rol se denieguen antes de invocar al modelo subyacente.
- Gobernanza y compliance de asistentes internos: codificar prohibiciones (por ejemplo, asesoramiento medico, legal o financiero) como hechos auditables y revisables por el equipo de riesgo, sin tocar el codigo del orquestador.
- Estandarizacion multi-proveedor: mantener una unica politica de identidad y cambiar el adaptador entre agentes (Claude, BOB, FORGE) para evaluar el mismo conjunto de reglas sobre distintos backends.
- Auditoria reproducible: ejecutar `harness_report/0` en CI para verificar que la politica desplegada coincide con la versionada y que no se han introducido competencias o prohibiciones no revisadas.
- Prototipado de agentes especializados: definir roles como `devops_specialist`, `system_architecture` u `organizational_design` y restringir las tareas permitidas por rol antes de conectar el agente a infraestructura real.
- Formacion y revision de politicas: usar los informes de auditoria como documentacion viva de que puede y no puede hacer cada agente, util para revisiones de seguridad y para explicar decisiones a stakeholders no tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No requiere GPU: el artefacto es codigo Prolog ejecutado por SWI-Prolog.
- Requisito de software: SWI-Prolog (enlace de descarga indicado en la model card). Los badges mencionan Rust y Tokio, por lo que podria requerir toolchain de Rust si se compilan los componentes auxiliares, aunque no se detalla.
- Huella de memoria: no disponible; previsiblemente minima al tratarse de hechos y reglas, sin pesos.
- Despliegue: clonado del repositorio y carga con `swipl -l core/harness.pl`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion de reglas Prolog es determinista y de coste bajo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Claude's Harness | Kernel de politica en Prolog | no aplica | no aplica | Doble: Sovereign Source License v1.0 y Apache 2.0 | Hugging Face y GitHub (segun model card) |
| Guardrails frameworks (por ejemplo, NeMo Guardrails) | Capa de politica y validacion sobre LLM | no aplica | depende del LLM | Apache 2.0 en la mayoria | Amplia |
| OPA / Open Policy Agent | Motor de politicas general (Rego) | no aplica | no aplica | Apache 2.0 | Amplia |

La comparacion es orientativa: no se dispone de datos de rendimiento del proyecto ni de una evaluacion frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; solo evalua permisos sobre hechos declarados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- La licencia es doble y una de las opciones es una licencia propia (Sovereign Source License v1.0); es necesario revisar su texto antes de cualquier uso comercial, ya que puede imponer restricciones no equivalentes a Apache 2.0.
- La model card mezcla badges de Rust y Tokio con un nucleo Prolog sin explicar como se integran; la documentacion tecnica es escasa.
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni limites de contexto porque el artefacto no es estadistico.
- El mecanismo de auditoria con sello WORM se menciona pero no se describe; no es posible verificar su garantia de inmutabilidad.
- Riesgo de dependencia de SWI-Prolog y de la sintaxis Prolog para el mantenimiento de la politica por parte de equipos no familiarizados con programacion logica.
- No hay evidencia publica de pruebas, resultados ni adopcion; tratar como proyecto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/claudes-harness
- Licencia Sovereign Source License v1.0: https://huggingface.co/Snapkitty/claudes-harness/blob/main/LICENSE
- Repositorio GitHub citado en la model card: https://github.com/SNAPKITTYWEST/claudes-harness
- Descarga de SWI-Prolog: https://www.swi-prolog.org/Download.html
