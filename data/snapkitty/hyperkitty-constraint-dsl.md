# Snapkitty/hyperkitty-constraint-dsl

## Resumen

FormalConstraintDSL (publicado en Hugging Face como Snapkitty/hyperkitty-constraint-dsl) no es un modelo de lenguaje, sino un lenguaje de especificacion formal basado en XML para sistemas deterministas y respaldados por pruebas. Lo desarrolla el usuario Snapkitty dentro del proyecto HyperKitty OS y define dominios, estados prohibidos, invariantes, un predicado de validez booleano, fases de pipeline y requisitos de prueba que cualquier artefacto debe satisfacer antes de desplegarse.

Tecnicamente, todo el kernel de restricciones se compila a un unico primitivo universal, la puerta NAND, y se ejecuta mediante un motor XSLT (XPath 3.1) que genera codigo determinista en bash, C, Rust o Lean 4 a partir de la especificacion. Incluye una demostracion en HOL Light sobre la entropia de la superficie K3 (0,8314 nats) que viola la cota H <= 0,20 nats y es rechazada formalmente.

Es relevante ahora como propuesta de "contrato formal para agentes": en lugar de indicar al agente que construya, se define que esta permitido que exista y el agente actua como compilador contra el contrato. El repositorio de Hugging Face tiene 0 GB y 0 descargas, por lo que se trata de un proyecto incipiente y sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lenguaje de especificacion XML con motor de ejecucion XSLT (XPath 3.1); no es una red neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | BSL 1.1 (Business Source License 1.1), con transicion indicada a MIT en 2029 segun la insignia de la model card |
| Formato de pesos | no disponible (no hay pesos; artefactos XML, XSLT y codigo generado) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos. El sistema se compone de: un esquema XML que describe dominios, elementos prohibidos, invariantes, predicado de validez, pipeline y requisitos de prueba; un kernel booleano que reduce toda la logica a NAND (con NOT, AND, OR e IMPLIES derivados); y un motor XSLT (`xslt/polyglot-codegen.xsl`) que lee simultaneamente JSON, XML y SGML mediante XPath 3.1 y emite codigo determinista para distintos lenguajes destino. El codigo generado incorpora comprobaciones de restricciones embebidas como prueba de su propia validez.

La innovacion destacable es la verificacion formal: la cota de entropia H <= 0,20 nats se justifica como umbral de determinismo verificable, y la superficie K3 (numeros de Hodge 1, 0, 0, 1, 20, 1, 0, 0, 1; entropia de Shannon 0,8314 nats) se demuestra en HOL Light como violacion de la cota, extrayendo una constante OCaml verificada (`k3_entropy_violates_bound = true`) que nunca se calcula en tiempo de ejecucion. La model card menciona cuatro modos de fallo documentados que motivaron las restricciones, aunque el contenido detallado no esta disponible en la informacion proporcionada.

## Capacidades

- Especificacion declarativa de contratos formales en XML: dominios, estados prohibidos, invariantes, predicado de validez, pipeline y requisitos de prueba.
- Evaluacion booleana de validez de estados y artefactos mediante un kernel NAND universal e independientemente verificable.
- Generacion de codigo determinista (mismo input, mismo output) hacia bash, C, Rust, Lean 4 y otros objetivos mediante XSLT y XPath 3.1.
- Fusion de datos heterogeneos (JSON, XML, SGML) en una sola transformacion.
- Editor visual con tres tipos de nodo (puerta NAND, agente valido/rechazado y nodo de prueba) que genera especificaciones y evalua validez en tiempo real.
- Verificacion formal con HOL Light y extraccion de constantes OCaml verificadas.
- No dispone de generacion de texto, razonamiento, codigo conversacional, vision, tool calling ni capacidades multilingues propias de un LLM.

## Casos de uso

- Puerta de calidad en CI/CD: integrar la evaluacion del predicado de validez como paso obligatorio del pipeline para que ningun artefacto que no cumpla el contrato llegue a produccion, con la ventaja de que la comprobacion es determinista y reproducible.
- Generacion de scripts de despliegue verificados: transformar una especificacion XML en scripts bash con comprobaciones de restricciones embebidas, evitando configuraciones manuales divergentes entre entornos.
- Politicas de agentes autonomos: definir estados prohibidos (telemetria falsa, estados indefinidos, dependencias vetadas) e invariantes como `active => trusted`, de modo que el estado del agente se rechace antes de propagarse si no cumple.
- Auditoria de sistemas con requisitos regulatorios: expresar invariantes contables (`dA + dE == dL + dR`) y requisitos de certificado de prueba como contrato formal, facilitando la trazabilidad de cada transicion.
- Investigacion en verificacion formal: reutilizar el patron de demostracion en HOL Light y extraccion a OCaml para validar propiedades matematicas (como la cota de entropia sobre la superficie K3) y obtener constantes verificadas en tiempo de compilacion.
- Diseno asistido de arquitecturas: usar el editor visual para componer restricciones y evaluar en tiempo real si un estado o agente propuesto supera la cota de entropia de 0,20 nats antes de implementarlo.
- Formacion y prototipado de contratos: servir como lenguaje de especificacion en entornos docentes o de I+D donde se quiera separar la definicion de lo permitido de la implementacion concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un resultado formal: la entropia de Shannon de la distribucion de numeros de Hodge de la superficie K3 es 0,8314 nats, superior a la cota de 0,20 nats, demostrado en HOL Light.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no es un modelo neuronal; no requiere GPU).
- GPU recomendadas: no disponible (no aplica).
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: ejecucion local con `xsltproc` para el motor XSLT, `dune build && dune exec test_k3` para la parte OCaml, y HOL Light para la verificacion formal.
- Latencia y throughput estimados: no disponibles; el autor afirma determinismo (mismo input, mismo output), pero no publica mediciones.

## Comparativa con modelos similares

| Proyecto | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| FormalConstraintDSL (HyperKitty) | Lenguaje de especificacion XML + XSLT + HOL Light | Contrato formal con kernel NAND y cota de entropia | BSL 1.1 (MIT en 2029) | Hugging Face y GitHub, 0 descargas |
| TLA+ | Lenguaje de especificacion formal | Model checking de sistemas concurrentes | MIT | Ampliamente adoptado |
| Alloy | Lenguaje de modelado relacional | Busqueda de contraejemplos con SAT | MIT | Ampliamente adoptado |
| Lean 4 | Asistente de pruebas | Demostracion interactiva y programacion verificada | Apache 2.0 | Ecosistema maduro |

La comparativa es cualitativa: no hay datos de rendimiento publicados para FormalConstraintDSL que permitan una comparacion cuantitativa con TLA+, Alloy o Lean 4.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona de forma conversacional y no dispone de pesos ni de contexto. Cualquier expectativa de uso como LLM es incorrecta.
- El repositorio de Hugging Face tiene 0 GB, 0 descargas y 0 likes, y la fecha de actualizacion es de 2026; se trata de un proyecto sin validacion externa ni comunidad.
- La licencia BSL 1.1 restringe el uso en produccion comercial hasta la transicion a MIT en 2029; hay que revisar los terminos exactos del archivo LICENSE antes de cualquier uso empresarial.
- La justificacion de la cota H <= 0,20 nats como umbral de verificabilidad es una decision de diseno del autor, no un resultado establecido por la literatura; conviene tratarla como hipotesis.
- El uso de XSLT con XPath 3.1 para fusionar JSON, XML y SGML es poco habitual y puede implicar dependencias y limitaciones de herramientas (xsltproc, procesadores XSLT 3.0) que no estan documentadas en la informacion disponible.
- La model card menciona cuatro modos de fallo documentados, pero el contenido detallado no esta disponible; no se pueden evaluar sus garantias empiricas.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de un LLM, pero si existe riesgo de que las especificaciones contengan invariantes incompletos que el predicado de validez no detecte.
- No hay informacion sobre idiomas soportados ni sobre el estado de mantenimiento del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/hyperkitty-constraint-dsl
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/hyperkitty-constraint-dsl
- Proyecto HyperKitty OS: https://github.com/SNAPKITTYWEST/hyperkitty
- Paper (PDF): https://snapkittywest.github.io/hyperkitty/papers/sovereign-routing-algebras.pdf
- Licencia: https://huggingface.co/Snapkitty/hyperkitty-constraint-dsl/blob/main/LICENSE
- Publicacion en LinkedIn citada en la model card: https://www.linkedin.com/embed/feed/update/urn:li:ugcPost:7490583996649656320
