# riaandebeer/tekmerion

## Resumen

Tekmerion es un sistema de investigacion escrito en Rust, desarrollado por el usuario riaandebeer, orientado a la construccion de pruebas formales sobre codigo maquina (machine-code proof construction), la comprobacion independiente de certificados y la gestion del ciclo de vida de la evidencia formal. La idea central es separar tres problemas que habitualmente se confunden: generar una prueba, decidir si es valida y determinar si sigue siendo aplicable al artefacto que realmente se ejecuta. Cada uno de esos problemas tiene su propia frontera de confianza.

El sistema construye pruebas para rutinas aritmeticas reales, aprovecha la estructura de la aritmetica multiprecision (acarreos, prestamos, pesos de limb y residuos modulares) para reducir el coste de la demostracion, y desarrolla una ruta de comprobacion nativa cuya solidez se demuestra a su vez en Lean. La evidencia se vincula a los enunciados, artefactos y dependencias concretos, de modo que un cambio invalida exactamente la garantia afectada.

La relevancia actual del proyecto es metodologica: la version publicada es la 0.5.7 (etiqueta v0.5.7, preparada el 19 de diciembre de 2026 sobre la rama de desarrollo staging) y el autor la declara explicitamente como software de investigacion, sin certificacion de seguridad ni cualificacion para produccion. El repositorio de Hugging Face ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta. No se trata de un modelo de lenguaje: es una herramienta de verificacion formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: sistema de verificacion formal en Rust con modelo abstracto en Lean; no disponible como arquitectura de modelo |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica, no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (no es un modelo multilingue; interfaz y documentacion en ingles) |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | No aplica; el proyecto se distribuye como crate de Rust (crates.io) y codigo fuente |

## Arquitectura y entrenamiento

Tekmerion no se entrena con datos: no es un modelo estadistico. Es un sistema de demostracion asistida y comprobacion de certificados. Su arquitectura tecnica combina un comprobador nativo escrito en Rust con un modelo abstracto formalizado en Lean, donde se ha demostrado la solidez de los certificados abstractos. El autor indica que las tres divergencias de lenguaje XCII.627 entre el comprobador ejecutable en Rust y el modelo Lean estan corregidas (XCII.651), pero que el refinamiento ejecutable depende todavia de los supuestos A1–A11 y G3.

El motor de prueba emplea propagacion de cotas exactas con dependencias, seleccion de premisas dirigida por objetivos (goal-directed premise selection) que produce explicaciones, contradiccion comprobada directamente en el kernel cuando la propagacion la encuentra, y en caso contrario una repeticion con premisas reducidas a traves del solucionador de certificados existente. Incluye explicacion del redondeo entero, manejo de negacion de igualdades, restauracion de `cmr_contra_ref`, limites deterministas y un fallback fail-closed al contexto completo. El milestone T11.142 anade three solvers exactos de certificados con zero-skipping de simplex (T11.141) y enrutado certificado de Karatsuba escalar.

Los resultados reportados en la model card son medibles: los cuatro capturas CMUL cierran (`===CLOSED===`) bajo limites sin cambios de 4G / 900 s; la captura interna P521 pasa de 457,699 s a 431,250 s (−5,8 %), con CPU de tacticas de 396,866 s a 372,402 s, pivotes de 385.919 a 356.872 y frecuencia de fallback del 26,7 % al 9,2 %. La cobertura de objetivos admitidos pasa de 287 a 288 sobre 898, con 255 autocontenidos aceptados y 33 pendientes de reparacion. La suite offline completa se situa en 4809 passed / 2 failed / 9 ignored, con los dos fallos de determinismo del freeze corregidos y reverificados.

## Capacidades

- Construccion de pruebas formales de correccion para rutinas aritmeticas reales, en particular aritmetica multiprecision (CMUL, TOMONT).
- Seleccion de premisas dirigida por objetivos con explicaciones generadas y propagacion de cotas exactas con dependencias.
- Comprobacion independiente de certificados mediante un comprobador nativo en Rust, con frontera de confianza separada del productor de la prueba.
- Verificacion de solidez de la propia ruta de comprobacion: el modelo abstracto esta demostrado en Lean.
- Vinculacion de evidencia a enunciados, artefactos y versiones de dependencias, con invalidacion precisa ante cambios (identidad antes de admision).
- Explotacion de estructura aritmetica (acarreos, prestamos, pesos de limb, residuos modulares) antes de recurrir a solvers generales.
- Enrutado certificado de Karatsuba escalar y zero-skipping de simplex exacto en los solvers de certificados.
- Suite de pruebas extensa: 4809 tests pasados en la suite offline, con pruebas de freeze, aislamiento y admision.
- Registro de decisiones, recibos (receipts) y auditorias de exposicion de objetivos, con mecanismos de reserva y preregistro.
- No dispone de generacion de texto, razonamiento conversacional, codigo general, vision, audio, tool calling ni soporte de agentes.

## Casos de uso

- Verificacion de rutinas criptograficas de precision extendida: el sistema esta disenado para demostrar correccion de implementaciones de multiplicacion y reduccion modular (CMUL, TOMONT) en P-384 y P-521, donde el coste de prueba es el cuello de botella.
- Auditoria de binarios de bajo nivel: al vincular la evidencia al artefacto y sus dependencias exactas, permite comprobar si una prueba sigue siendo aplicable al binario que realmente se despliega tras un cambio.
- Integracion en pipelines de compilacion de Rust: al distribuirse como crate (crates.io), puede invocarse desde scripts de build o CI para validar certificados de forma fail-closed.
- Investigacion en metodos de satisfaccion modulo teorias y certification: la seleccion de premisas dirigida por objetivos y la propagacion de cotas exactas sirven como banco de pruebas para nuevos tacticas de demostracion.
- Evaluacion de fronteras de confianza en sistemas de prueba: el diseno separa productor, comprobador y sujeto, lo que interesa a quienes disenan arquitecturas de verificacion donde el solver no debe poder admitir enunciados invalidos reportando exito.
- Formacion e investigacion academica: el modelo Lean de la solidez abstracta y la correspondencia con el comprobador en Rust son material directamente reutilizable para estudios de formalizacion y refinamiento ejecutable.
- Analisis de invalidacion de garantias: util para equipos que gestionan bancos de pruebas formales y necesitan saber que parte de la evidencia queda obsoleta ante un cambio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los datos de rendimiento mencionados en la model card corresponden a capturas internas del propio proyecto, no a benchmarks comparativos estandar (MMLU, HumanEval, GSM8K, etc., no aplican a esta herramienta).

| Metrica interna reportada | Valor |
|---|---|
| Capturas CMUL cerradas | 4 de 4 (`===CLOSED===`) bajo 4G / 900 s |
| Captura interna P521 | 457,699 s a 431,250 s (−5,8 %) |
| CPU de tacticas (P521) | 396,866 s a 372,402 s |
| Pivotes (P521) | 385.919 a 356.872 |
| Frecuencia de fallback (P521) | 26,7 % a 9,2 % |
| Presupuesto del evaluador oficial | 150 s (la captura P521 de 431,25 s no lo cumple) |
| Evaluador aislado oficial (decision 0043) | OK, 50,254 s |
| Cobertura de objetivos admitidos | 287 a 288 de 898 |
| Autocontenidos | 255 aceptados, 33 pendientes de reparacion |
| Suite offline | 4809 passed / 2 failed / 9 ignored |
| Auditoria de 17 objetivos retenidos | 14 clean-by-record, 17 guard-refused, 3 development-exposed, 0 proof-exposed |

## Requisitos de hardware

- No aplica VRAM por inferencia: no es un modelo neuronal y no se ejecuta sobre GPU.
- El sistema se ejecuta en CPU; las capturas CMUL reportadas operan bajo un limite de 4 GB de memoria y 900 s de tiempo.
- El evaluador oficial impone un presupuesto de 120 s por problema (con un limite global de 150 s) y produjo un juez vacio en el objetivo ARM, mientras que el objetivo x86 TOMONT P-384 se admitio con `OK` en 50,254 s.
- No se especifican GPU recomendadas ni soporte de aceleracion grafica en la informacion disponible.
- Despliegue: crate de Rust publicado en crates.io (version 0.5.7), con repositorio propio, herramientas en Objective CAML (`tools/bridge_cmul.ml`), modelo en Lean y suite de pruebas offline. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Iteraciones costosas observadas: la captura interna P521 de 431,25 s esta dominada por consultas especulativas refusadas, lo que bloquea el presupuesto de 150 s del evaluador.
- El tamano del repositorio en Hugging Face es de 0,3 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de sistemas comparables (tamano, contexto, rendimiento, licencia y disponibilidad de alternativas como comprobadores o demostradores de codigo maquina), por lo que no se ofrece una tabla comparativa.

## Limitaciones y advertencias

- Software de investigacion: el autor declara explicitamente que no se reclama certificacion de seguridad ni cualificacion para produccion.
- El refinamiento ejecutable depende de los supuestos A1–A11 y G3; la solidez abstracta esta demostrada en Lean, pero la correspondencia con el codigo que se ejecuta es condicional.
- El aislamiento continuo no esta probado: la auditoria de 17 objetivos es clean-by-record, es decir, basada en registros.
- Tres objetivos de la reserva activa estan development-exposed (`arm.bignum_tomont_p521`, `x86.bignum_cmul_p384`, `x86.bignum_cmul_p521`); ninguno quedo proof-exposed ni evaluado previamente.
- El objetivo ARM TOMONT P-384 no fue admitido: paso la comprobacion del kernel pero el evaluador oficial produjo un juez vacio dentro de su presupuesto de 120 s.
- El objetivo x86 TOMONT P-384 no recupera elegibilidad ciega tras la admision (decision 0058).
- La captura interna P521 (431,25 s) supera ampliamente el presupuesto de 150 s del evaluador, por lo que el evaluador oficial no se volvio a ejecutar; el bloqueo exacto queda registrado.
- Trabajo abierto declarado: composicion Montgomery/Karatsuba, descubrimiento en produccion, 16 reparaciones de autocontencion y actualizacion del censo, teorema del codificador en Lean y la investigacion retenida.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial.
- El proyecto no dispone de pipeline, idiomas ni metadatos de modelo estandar en Hugging Face, lo que dificulta su integracion con infraestructura de modelos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riaandebeer/tekmerion
- Crate en crates.io: https://crates.io/crates/tekmerion
- Version publicada 0.5.7: https://crates.io/crates/tekmerion/0.5.7
- Recibos y documentacion de investigacion (referenciados en la model card): `research/receipts/`, incluidos `t11_142_1_goal_directed_premise_selection.md`, `t11_142_4_protected_population_audit_17.md`, `t11_142_5_admission_and_repair.md`, `t11_142_6_validation.md`, `t11_142_closure.md`, `t11_141_1_simplex_zero_skipping.md` a `t11_141_9_final_validation.md` y `t11_141_closure.md`
- Fichero congelado de investigacion: `research/sealed/frozen.json` (SHA-256 8b3faa52…, `verify=ok`)
- Censo de cobertura: `coverage.csv` (SHA-256 fdc493e6…)
- Herramienta de puente CMUL: `tools/bridge_cmul.ml`
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios adicionales ni demos.
