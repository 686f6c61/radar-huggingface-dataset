# Snapkitty/rowm-polymorphic-notebook

## Resumen

ROWM (Read-Once-Write-Many Polymorphic Notebook Iterator) es un proyecto de entorno de ejecución verificable publicado en Hugging Face por el usuario Snapkitty (autores Ahmad Ali Parr y Jessica SNAPKITTYWEST). No se trata de un modelo de lenguaje con pesos entrenados, sino de un artefacto de software: un cuaderno ejecutable que coordina ejecución multi-lenguaje, verificación formal, validación de protocolos y generación de evidencia inmutable. El repositorio de Hugging Face no contiene pesos, tokenizador ni pipeline de inferencia asociado.

La propuesta arquitectónica separa la ejecución de la autoridad: un motor de conocimiento Prolog/Datalog actúa como fuente canónica de verdad para capacidades, transiciones de protocolo, autorización, procedencia y preparación para release. Los componentes de ejecución realizan tareas acotadas, los sistemas de prueba generan artefactos de evidencia externos y los recibos se almacenan en un libro mayor sellado criptográficamente con Ed25519 y SHA-512.

El proyecto declara soporte para más de 30 lenguajes compilados a bytecode unificado sobre un sustrato SUBLEQ, verificación simbólica de invariantes de bucle, validación de pruebas basada en el isomorfismo de Curry-Howard y checkpoints WORM con hashing Blake3. Su relevancia actual es acotada: se trata de una herramienta para desarrolladores interesados en entornos de evidencia reproducible, no de un modelo fundacional evaluable en tareas de generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; entorno de ejecución con motor Prolog/Datalog, sustrato SUBLEQ y componentes WebAssembly |
| Parámetros totales | No disponible (no aplica) |
| Parámetros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantización | No disponible (no aplica) |
| Idiomas soportados | No disponibles en la ficha; la model card declara ejecución en 30+ lenguajes de programación |
| Licencia | AGPL-3.0 |
| Formato de pesos | No disponible (no hay pesos; el repositorio incluye código fuente, binarios WASM y artefactos HTML/SVG) |

## Arquitectura y entrenamiento

No existe entrenamiento en el sentido habitual. La arquitectura descrita combina un motor de conocimiento Prolog/Datalog con siete predicados centrales (agentes, capacidades, transiciones, pruebas y preparación de release), un sustrato de ejecución SUBLEQ de una sola instrucción con memoria Von Neumann y seguimiento de automodificación, y un motor de macros GNU M4 con sandboxing y propagación de estado entre celdas. La verificación simbólica extrae invariantes de bucle mediante ejecución simbólica e interpretación abstracta sobre dominio de intervalos, y la validación de pruebas se apoya en el isomorfismo de Curry-Howard con rollback automático ante fallo de prueba.

La cadena de recibos la genera un orquestador no recursivo con recibos de ejecución en ocho etapas. La autorización se implementa mediante un punto de entrada `dispatch_gated/5` con niveles de confianza de agente, arrendamiento de capacidades y expiración/revocación. La preparación para release exige una lista de verificación de 12 puntos y sincronización de versión en cuatro capas (fuente, protocolo, evidencia y conocimiento). El frontend incluye componentes WebAssembly en Rust (`unicode-engine.rs` y `crypto-engine.rs`, con 198 KB de binario y 50 pruebas unitarias declaradas) y un motor Tau Prolog con más de 12 predicados de consulta. La model card declara la remediación de seis hallazgos de seguridad críticos (SEC-001 a SEC-006), incluyendo hashing determinista canónico sin marcas de tiempo, firmas Ed25519 con versionado de claves, protección contra replay mediante tuplas (nonce, contexto, contador), detección de manipulación de celdas con cadena de Merkle y verificación de hash padre, e integridad de la cadena de recibos con hashes enlazados.

## Capacidades

- Ejecución multi-lenguaje declarada para más de 30 lenguajes (Python, Rust, Haskell, Ada, Agda, Lean, Prolog, Scheme, BQN, HolyC, EmojiCode, entre otros) compilados a bytecode unificado.
- Sustrato SUBLEQ con ejecución determinista, memoria Von Neumann y seguimiento de automodificación.
- Verificación simbólica de invariantes de bucle mediante interpretación abstracta en dominio de intervalos.
- Validación de pruebas con tipado Curry-Howard y rollback automático ante fallo.
- Checkpoints WORM con hashing Blake3 para rollback.
- Motor de macros M4 con sandboxing y propagación de estado entre celdas.
- Motor de autoridad Prolog/Datalog con arrendamiento de capacidades, expiración y revocación.
- Cadena de recibos con firmas Ed25519 y hashing SHA-512 determinista (128 caracteres hexadecimales).
- Cuaderno interactivo en navegador con editor de celdas, grafo de dependencias y navegador de metadatos.
- Caja de chat JIT con WebLLM y Tau Prolog para consultas simbólicas.
- Preservación de Unicode con normalización NFC y soporte del plano astral.
- Capacidades experimentales no validadas de extremo a extremo: kernel de Jupyter, README.subleq ejecutable, pruebas de equivalencia entre lenguajes e invocación de verificadores externos (Agda, Ada/SPARK, Lean 4).

## Casos de uso

- Auditoría reproducible de pipelines de datos: el modelo de recibos sellados con SHA-512 y firmas Ed25519 permite reconstruir la cadena de ejecución de cada celda y verificar post hoc que no se alteró el orden ni el contenido, lo que encaja en entornos regulados que exigen trazabilidad criptográfica.
- Entornos de formación en verificación formal: las celdas con extracción de invariantes de bucle y validación Curry-Howard permiten a estudiantes practicar pruebas de corrección con rollback automático cuando una obligación no se descarga.
- Prototipado de políticas de autorización: el motor Prolog/Datalog con `dispatch_gated/5`, niveles de confianza y revocación sirve para modelar reglas de acceso antes de trasladarlas a un sistema de producción.
- Cuadernos educativos multi-lenguaje: la compilación declarada a bytecode unificado de Python, Rust, Haskell, Prolog o Scheme facilita comparar semánticas en un mismo entorno con preservación de Unicode en el plano astral.
- Validación de integridad de artefactos: los checkpoints WORM con Blake3 y la cadena de Merkle permiten detectar manipulación de celdas en flujos de trabajo colaborativos.
- Asistente simbólico en navegador: la caja de chat JIT con WebLLM y Tau Prolog puede responder consultas sobre dependencias de celdas, reglas de confianza y detección de dependencias circulares sin salir del cliente.
- Investigación en sustratos mínimos: el sustrato SUBLEQ con automodificación trazable resulta útil para experimentos sobre máquinas de una instrucción y determinismo de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara una mejora de rendimiento de 10 a 25 veces respecto a JavaScript para los componentes WebAssembly de Unicode y criptografía, sin cifras absolutas de latencia ni throughput, y sin comparaciones frente a otros entornos de cuadernos.

## Requisitos de hardware

- No se aplican requisitos de VRAM: el artefacto no contiene pesos de modelo neuronal.
- El frontend interactivo está diseñado para ejecutarse en navegador; el binario WebAssembly declarado ocupa 198 KB, por lo que cabe en cualquier equipo convencional.
- La caja de chat JIT depende de WebLLM, que sí requiere un navegador con soporte de WebGPU y una GPU integrada o dedicada; no se especifican modelos ni requisitos mínimos de memoria.
- Para la ejecución del backend (motor Prolog/Datalog, SUBLEQ, M4) no se documentan requisitos de CPU, RAM ni sistema operativo.
- Opciones de despliegue: servidor estático para `frontend/index.html`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Licencia | Contexto | Verificación formal | Disponibilidad |
|---|---|---|---|---|---|
| ROWM Sovereign Notebook | Entorno de cuaderno con motor Prolog/Datalog y SUBLEQ | AGPL-3.0 | No aplica | Invariantes simbólicos y Curry-Howard | Repositorio en Hugging Face y GitHub |
| Jupyter Notebook / JupyterLab | Entorno de cuaderno interactivo | BSD-3-Clause | No aplica | No incorpora verificación formal nativa | Ampliamente adoptado |
| Observable Notebooks | Cuaderno reactivo en JavaScript | Licencia propia | No aplica | No disponible | Servicio alojado |
| Lean 4 / Mathlib | Asistente de pruebas | Apache-2.0 | No aplica | Verificación de pruebas completa | Ecosistema maduro |

La comparación es aproximada: ROWM no es un modelo fundacional y no compite en tareas de generación de texto, código o razonamiento lingüístico. Frente a Jupyter u Observable, su diferenciador declarado es la cadena de evidencia criptográfica y la autoridad declarativa en Prolog; frente a Lean 4, su alcance de verificación es más limitado y varias integraciones con verificadores externos figuran como no probadas.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: no puede evaluarse en tareas de generación, razonamiento o código como un LLM.
- Cero descargas y cero likes en Hugging Face en la fecha de actualización, lo que indica ausencia de validación por parte de la comunidad.
- Varias capacidades clave están marcadas como experimentales o no probadas de extremo a extremo: kernel de Jupyter, README.subleq, pruebas de equivalencia entre lenguajes e invocación real de verificadores Agda, Ada/SPARK y Lean 4.
- La afirmación de soporte para más de 30 lenguajes no viene acompañada de matriz de pruebas ni resultados reproducibles en la información disponible.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en servicios en red puede requerir la publicación del código fuente modificado, lo que condiciona su adopción comercial.
- No se documentan idiomas naturales soportados ni sesgos, al no existir componente de lenguaje entrenado.
- La seguridad se apoya en firmas Ed25519 y hashing SHA-512, pero la implementación de Ed25519 figura como stub en el componente WebAssembly según la propia model card, lo que exige revisión independiente antes de uso en producción.
- No hay evidencia de auditoría externa de los seis hallazgos de seguridad declarados como remediados.
- Riesgo de alucinación no aplicable al núcleo del proyecto, pero sí relevante si se usa la caja de chat con WebLLM, cuyo modelo subyacente no se especifica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/rowm-polymorphic-notebook
- Repositorio en GitHub: https://github.com/SNAPKITTYWEST/rowm-polymorphic-notebook
- Documentación técnica: docs/ (ruta relativa dentro del repositorio)
- Frontend interactivo: frontend/index.html (ruta relativa dentro del repositorio)
- Demo Unicode heredada: isomorphic_notebook.html (ruta relativa dentro del repositorio)
- Recursos gráficos: isomorphic_worm_cryptographic_notebook.svg (ruta relativa dentro del repositorio)
