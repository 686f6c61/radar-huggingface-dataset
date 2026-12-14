# Snapkitty/Sovereign-Event-Bus

## Resumen

Sovereign Event Bus (SEB) es un repositorio de referencia multi-lenguaje publicado por el autor Snapkitty en Hugging Face bajo el identificador `Snapkitty/Sovereign-Event-Bus`. A pesar de su alojamiento en la plataforma, no se trata de un modelo de lenguaje: es una implementación de referencia orientada a la coordinación determinista de eventos, la ejecución condicionada por políticas, la revisión humana y la entrega de evidencias auditables. El proyecto explora cómo un evento puede transitar desde un sobre de autoridad explícito hasta un resultado auditable a través de Rust, Erlang, Ada, Lean y adaptadores para sistemas empresariales heredados.

El repositorio se organiza en torno a cinco preguntas de ingeniería: si un evento puede transportar su intención, autoridad, evidencia y estado de continuación en un único sobre inspeccionable; si el enrutamiento y las decisiones de política pueden ser lo bastante deterministas para reproducirse; si runtimes nativos, gestionados y heredados pueden compartir un contrato de eventos estable; si las transiciones de alto impacto pueden exigir una decisión humana explícita; y si la evidencia de implementación puede conectarse a modelos formales sin reclamar más garantías de las que la evidencia sostiene.

Es relevante ahora porque aborda un problema creciente en sistemas de agentes autónomos: la trazabilidad y el control de autoridad sobre acciones automatizadas. No obstante, el propio autor advierte que SEB está en endurecimiento activo y no es un broker de eventos listo para producción, ni una frontera de confianza criptográfica, ni un almacén WORM, ni una verificación formal completada. El tamaño del repositorio es de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; implementación de referencia multi-lenguaje (Rust, Erlang/OTP, Ada, Lean 4) para coordinación de eventos |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | No aplica (código fuente; sin pesos publicados) |

## Arquitectura y entrenamiento

SEB no entrena ningún modelo. Su arquitectura es la de un conjunto de experimentos de componentes separados que, en su intención, deberían componerse en una única ruta de eventos: productor, sobre de evento, decisión de autoridad y política, enrutamiento determinista, adaptador de ejecución acotado o revisión humana cuando la política lo exija, y finalmente recibo, traza y evidencia durable. Los componentes se distribuyen en `seb/contracts` (formas candidatas entre lenguajes), `seb/kernel` (interfaces de append, cadena, offset y segmento), `seb/runtime` (supervisión OTP y coordinación por agente), `seb/reasoning` (eventos A2A y líneas temporales de traza), `seb/universe` (índices de artefactos y puertas de promoción), `seb/human_touch` (objetos de revisión y aprobación), `seb/verification/lean4` (invariantes formales) y `seb/adapters` (integración con plataformas heredadas).

El estado registrado el 2026-07-25 indica que solo dos suites de biblioteca Rust pasan sus tests: `seb/reasoning` con 18 tests y `seb/universe` con 15 tests. El resto de componentes presentan puertas abiertas: el runtime Erlang/OTP no tiene compilación, test ni release validados; el kernel Ada no tiene build portable y su persistencia está desconectada; la crate de revisión humana no compila; la verificación en Lean 4.7.0 falla en el build por defecto y contiene `sorry` en los ficheros de prueba; los adaptadores empresariales (RPG/ILE, COBOL, PL/I) no se han probado en IBM i ni z/OS. No existe actualmente un ejecutable que una todas las cajas en una sola ruta de petición, y la codificación canónica de cable, la entrada de firma, la autoridad de claves, el contrato de persistencia y la semántica de fallos deben unificarse antes de tratar los componentes como un sistema.

## Capacidades

- Coordinación determinista de eventos mediante sobres que transportan intención, autoridad, evidencia y estado de continuación.
- Ejecución condicionada por políticas con decisiones de enrutamiento reproducibles.
- Flujos de revisión humana para transiciones de alto impacto, modelados en `seb/human_touch`.
- Registro de trazas y líneas temporales orientadas a razonamiento en `seb/reasoning`.
- Indexación de artefactos y modelado de puertas de promoción en `seb/universe`.
- Modelado de invariantes seleccionados en Lean 4 para verificación formal (incompleto).
- Adaptadores documentados para plataformas empresariales heredadas (RPG/ILE fiscal, copybook COBOL, declaraciones PL/I).
- Plantillas de contratos y generación de código para Rust, TypeScript, Python, Lean y OpenAPI.
- No incluye generación de texto, razonamiento lingüístico, código generativo, matemáticas, visión, audio, tool calling de modelos ni capacidades multilingües propias de un LLM.

## Casos de uso

- Evaluación de patrones de auditoría para agentes autónomos: el repositorio sirve como material de estudio para diseñar sobres de evento que capturen autoridad y evidencia antes de ejecutar una acción, útil en equipos que investigan trazabilidad de agentes.
- Prototipado de pasarelas de aprobación humana: los tipos de cola, log de auditoría y commit-gateway de `seb/human_touch` pueden inspirar el diseño de flujos donde una transición de alto impacto requiere confirmación explícita, aunque la crate no compile todavía.
- Diseño de contratos multi-lenguaje: las plantillas de `seb/contracts` para Rust, TypeScript, Python, Lean y OpenAPI pueden reutilizarse como punto de partida para definir formas de evento compartidas entre servicios, asumiendo que no existe suite de conformidad que garantice paridad.
- Investigación en verificación formal: los modelos Lean 4.7.0 de `seb/verification/lean4` permiten inspeccionar cómo se especifican invariantes sobre eventos, con la advertencia de que el build falla y las pruebas contienen `sorry`.
- Estudio de integración con sistemas heredados: la documentación de `seb/adapters` sobre RPG/ILE, COBOL y PL/I resulta útil para equipos que planifican puentes entre runtimes modernos y mainframe, aunque no se hayan probado en IBM i ni z/OS.
- Base para experimentos de supervisión OTP: el código de `seb/runtime` con supervisores Erlang/OTP, FSM de agente y gestor de particiones puede servir como referencia conceptual para coordinar agentes concurrentes, sin asumir que el runtime esté operativo.
- Referencia para arquitecturas de evidencia durable: el esquema de recibo, traza y evidencia durable descrito en la arquitectura puede orientar el diseño de almacenes auditables, aunque la persistencia del kernel esté desconectada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación es el paso de 18 tests de biblioteca en `seb/reasoning` y 15 en `seb/universe`, que el autor califica explícitamente como línea base de desarrollo y no como evidencia de extremo a extremo, seguridad, interoperabilidad o producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo neuronal y no requiere GPU para su ejecución.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: no hay servicio desplegable; la evaluación se realiza clonando el repositorio desde GitHub e invocando cada crate mediante su manifiesto con Cargo, por ejemplo `cargo test --manifest-path seb/reasoning/Cargo.toml --lib`.
- Requisito de software: toolchain de Rust con Cargo. No existe workspace raíz de Cargo, por lo que cada crate se invoca por separado.
- Latencia y throughput estimados: no disponible; no existe un ejecutable que una los componentes en una ruta de petición.

## Comparativa con modelos similares

No disponible. SEB no es un modelo de lenguaje y no se han identificado en la información proporcionada alternativas comparables de la misma categoría (implementaciones de referencia para buses de eventos con autoridad, política y evidencia auditable).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona sobre lenguaje natural ni soporta tool calling de LLM. Cualquier expectativa de ese tipo es un error de categoría.
- El autor declara explícitamente que SEB no está listo para producción como broker de eventos, frontera de confianza criptográfica, almacén WORM ni verificación formal completada.
- Solo dos suites de biblioteca Rust pasan tests; los targets de ejemplo no compilan y los comandos con `--all-targets` exponen fallos de integración conocidos.
- El runtime Erlang/OTP no tiene compilación, test ni release validados; el NIF y el proceso de política no son operativos.
- El kernel Ada carece de build portable, su persistencia está desconectada y la verificación y el manejo de claves contienen marcadores de posición.
- La crate de revisión humana no compila; la autorización, el almacenamiento durable y la integración del gateway están incompletos.
- La verificación en Lean falla en el build por defecto y los ficheros de prueba contienen `sorry` y modelos criptográficos simplificados.
- Los adaptadores empresariales no se han probado en IBM i ni en z/OS y los layouts de cable no son interoperables todavía.
- Los generadores de contratos y código son orientados a copia, con supuestos de salida divergentes y sin suite de conformidad que imponga paridad.
- No existe un ejecutable que una todos los componentes; la codificación canónica de cable, la entrada de firma, la autoridad de claves, el contrato de persistencia y la semántica de fallos siguen sin unificar.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes, incluida la publicación del código fuente de modificaciones en servicios en red; debe evaluarse antes de cualquier uso comercial o integración propietaria.
- Sin descargas ni likes registrados y con tamaño de repositorio de 0.0 GB, lo que sugiere un proyecto incipiente y de baja madurez comunitaria.
- Riesgo de sesgo y alucinación: no aplica en el sentido de un LLM, pero la documentación advierte de que no debe inferirse más garantía de la que la evidencia soporta.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/Sovereign-Event-Bus
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/Sovereign-Event-Bus
- Guía de endurecimiento para producción: docs/PRODUCTION_HARDENING.md (referenciada en la model card)
- Guía para desarrolladores: docs/DEVELOPER_GUIDE.md (referenciada en la model card)
- Diagrama de arquitectura: docs/assets/seb-architecture.svg (referenciado en la model card)
- Paper, blog, demo o repositorio adicional: no disponible en la información proporcionada
