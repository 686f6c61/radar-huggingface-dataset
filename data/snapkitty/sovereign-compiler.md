# Snapkitty/sovereign-compiler

## Resumen

`Snapkitty/sovereign-compiler`, tambien denominado `root-fontana`, es un compilador constitucional escrito en Rust (edicion 2021) con certificacion formal en Lean 4, desarrollado por el autor Snapkitty para el ecosistema SnapKitty. No es un modelo de lenguaje: no contiene pesos neuronales ni se distribuye en formato safetensors o GGUF, sino que es un proyecto de software cuyo repositorio se aloja en Hugging Face con las etiquetas `compilers`, `rust` y `lean4`.

El sistema implementa un lenguaje de dominio especifico llamado Fontana DSL, con un pipeline que va del parseo de gramatica BNF a la generacion de AST, comprobacion de admisibilidad, emision de recibos criptograficos SHA-256 y ejecucion determinista. Su propuesta diferencial es combinar un motor de gobernanza con pruebas mecanizadas en Lean 4 (axiomas constitucionales, contractividad, fronteras de estrato y verificacion), de modo que cada artefacto compilado quede sellado en un registro append-only con trazabilidad inmutable.

En el momento de la consulta el repositorio registra 0 descargas y 0 likes, con creacion el 3 de septiembre de 2026 y ultima actualizacion el 7 de octubre de 2026. La licencia es propietaria y personalizada (`snapkitty-tri-license`, etiquetada como `other`), lo que condiciona cualquier evaluacion de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: compilador e interprete de DSL (Rust) con pruebas formales en Lean 4. No es una red neuronal |
| Parametros totales | No disponible (no es un modelo de pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card no declara idiomas naturales) |
| Licencia | `snapkitty-tri-license` (etiqueta `other`; enlace a `LICENSE.tri`) |
| Formato de pesos | No aplica: codigo fuente Rust y Lean 4, sin pesos distribuidos |

## Arquitectura y entrenamiento

El proyecto se organiza en modulos Rust y ficheros de prueba Lean 4. Los modulos Rust son `witness` (tipo `UnifiedWitness` y testigos WORM), `archivum` (registro inmutable append-only), `governance` (motor de gobernanza con flujos de aprobacion), `contractivity` (recibos criptograficos SHA-256), `observatory` (telemetria y metricas), `execution` (motor de ejecucion determinista) y `fontana-dsl` (gramatica, AST y admisibilidad). Los ficheros Lean 4 son `RootFontana.lean` (axiomas constitucionales), `Contractivity.lean`, `Strata.lean` y `Verification.lean`.

El flujo de compilacion parte de un artefacto fuente en JSON o Fontana DSL, pasa por un parser guiado por gramatica BNF hacia un AST, aplica una comprobacion de admisibilidad y produce un `UnifiedWitness` que agrega artefacto, etiqueta y recibo. Desde ahi el sistema escribe en el ledger, aplica las reglas de gobernanza, genera recibos SHA-256, expone telemetria y ejecuta en un runtime determinista. La gramatica define declaraciones de tipo `artifact`, `governance` y `execute`, con tipos primitivos `int`, `string`, `bool` y `hash`, y operadores `+`, `-`, `*`, `/` y `==`.

No hay informacion sobre datos de entrenamiento, ajuste por RLHF o DPO, ni sobre innovaciones de decodificacion: no es un modelo entrenado. La innovacion tecnica declarada es la verificacion formal en Lean 4 de propiedades de contractividad y de fronteras de estrato, junto con la emision de recibos criptograficos para trazabilidad.

## Capacidades

- Compilacion de artefactos descritos en Fontana DSL o JSON con aplicacion de reglas de gobernanza.
- Generacion de testigos WORM (`UnifiedWitness`) con hash de artefacto, etiqueta y estado de aceptacion.
- Verificacion de recibos de contractividad mediante SHA-256.
- Registro inmutable append-only de operaciones (modulo Archivum).
- Motor de gobernanza con flujos de aprobacion declarativos (`allow <condicion> -> <accion>`).
- Ejecucion determinista de pasos definidos en bloques `execute`.
- Telemetria y metricas a traves del modulo Observatory.
- Pruebas formales en Lean 4 de axiomas constitucionales, contractividad, estrato y verificacion.
- Interfaz de linea de comandos con subcomandos `compile`, `witness` y `verify`.
- No dispone de capacidades de generacion de texto, razonamiento en lenguaje natural, codigo generativo, vision, audio ni tool calling en el sentido de un LLM.

## Casos de uso

- Auditoria de artefactos de software: el subcomando `fontana witness` produce un testigo con hash SHA-256 y etiqueta de aceptacion, lo que permite demostrar que un artefacto concreto fue evaluado y admitido por la gobernanza en una fecha determinada.
- Trazabilidad regulatoria en cadenas de suministro de software: el modulo Archivum mantiene un registro append-only de decisiones, adecuado para entornos donde se exige un historial no reescribible de aprobaciones.
- Politicas de despliegue automatizadas: las declaraciones `governance` con reglas `allow ... -> ...` permiten codificar condiciones de admision y bloquear ejecuciones que no las cumplan antes de llegar al runtime.
- Verificacion de integridad de recibos: el subcomando `fontana verify receipt.json` recalcula y comprueba recibos criptograficos, util en pipelines de CI/CD que necesitan validar que un artefacto no ha cambiado entre etapas.
- Ejecucion reproducible en entornos de investigacion: el motor `execution` es determinista, por lo que los resultados de una misma especificacion Fontana DSL deberian ser identicos entre ejecuciones, algo relevante para experimentos que requieren reproducibilidad.
- Formacion y prototipado en metodos formales: los ficheros Lean 4 incluidos sirven como base para demostrar propiedades de contractividad y de separacion por estratos en proyectos academicos o internos.
- Observabilidad de sistemas de gobernanza: el modulo Observatory expone telemetria y metricas que permiten monitorizar cuantas compilaciones se aceptan, rechazan o quedan pendientes de aprobacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM: el proyecto no distribuye pesos de red neuronal ni requiere GPU para su funcionamiento descrito.
- Requiere toolchain de Rust (edicion 2021) para `cargo build --release` y de Lean 4 con `lake` para `lake build`.
- El consumo de recursos depende del tamano de los artefactos Fontana DSL y del volumen del ledger Archivum, no del hardware de aceleracion.
- No se especifican GPU recomendadas, latencia ni throughput en la documentacion disponible.
- Opciones de despliegue: compilacion nativa con Cargo y ejecucion del binario `fontana`; no se mencionan contenedores, vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de proyecto.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye proyectos comparables de compiladores con certificacion formal en Lean 4 ni datos de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como sustituto de un LLM en tareas de generacion, razonamiento o atencion al cliente.
- La licencia `snapkitty-tri-license` es propietaria y esta etiquetada como `other`; no se detallan en la informacion disponible los terminos de uso comercial, por lo que debe revisarse `LICENSE.tri` antes de cualquier adopcion en produccion.
- El proyecto presenta 0 descargas y 0 likes, sin evidencia publica de adopcion ni de mantenimiento por parte de terceros.
- La documentacion disponible no detalla el alcance real de las pruebas Lean 4 (que axiomas se demuestran y bajo que supuestos), por lo que no puede asumirse que la verificacion formal cubra todo el pipeline.
- No se declaran idiomas soportados ni localizacion de mensajes de error o documentacion.
- El modulo de ejecucion se describe como determinista, pero no se aportan especificaciones de reproducibilidad ni tests publicos que lo respalden.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no aplican a un compilador; en su lugar, el riesgo principal es la madurez del software y la ausencia de auditoria externa.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-compiler
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-compiler
- Licencia: https://huggingface.co/Snapkitty/sovereign-compiler/blob/main/LICENSE.tri
- Lean 4: https://lean-lang.org/
- Rust: https://www.rust-lang.org/
