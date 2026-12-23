# riaandebeer/tekmerion

## Resumen

Tekmerion es un sistema de investigacion escrito en Rust, desarrollado por el usuario riaandebeer, orientado a la construccion de pruebas de correccion sobre codigo maquina (machine-code proof construction), la verificacion independiente de certificados y la gestion del ciclo de vida de la evidencia formal. No es un modelo de lenguaje: es una herramienta de verificacion formal que combina generacion de pruebas para rutinas aritmeticas reales, explotacion de la estructura de la aritmetica multiprecision para reducir el coste de las pruebas y una ruta de comprobacion nativa cuya solidez se demuestra a su vez en Lean.

Su tesis central es que producir una prueba, decidir si es valida y determinar si sigue aplicandose a un artefacto concreto son tres problemas distintos que requieren fronteras de confianza separadas. La evidencia se vincula a los enunciados, artefactos y dependencias que le conciernen, de modo que un cambio invalida de forma precisa solo la garantia afectada. La version publicada es la 0.5.7 (etiqueta v0.5.7), preparada en la rama de desarrollo `staging` a fecha de 19 de diciembre de 2026, y se distribuye como crate de Rust en crates.io.

El proyecto se declara explicitamente como software de investigacion: no reclama certificacion de seguridad ni cualificacion para produccion. El estado de cobertura actual es de 279 de 898 filas aceptadas (31,07 %), con 619 no soportadas, 0 fallos y 0 superadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de verificacion formal en Rust, no un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica; se distribuye como crate de Rust (crates.io) |

## Arquitectura y entrenamiento

Tekmerion no es una red neuronal ni un modelo entrenado, por lo que no hay arquitectura de transformer, MoE o SSM, ni datos de entrenamiento, tokens o fases de RLHF/DPO. Se trata de un sistema de software con tres componentes diferenciados por frontera de confianza: un emisor de pruebas (emitter) que actua como constructor no confiable, un kernel de HOL Light que actua como autoridad de verificacion, y un modelo en Lean sobre el que se demuestra la solidez abstracta del certificado.

El diseno se rige por tres principios: estructura antes que busqueda (explotar acarreos, prestamos, pesos de limb y residuos modulares antes de reducir un problema aritmetico a un solver general), evidencia antes que autoridad (un solver o modelo puede proponer una prueba pero no puede hacer admisible un enunciado invalido solo por reportar exito) e identidad antes que admision (vincular la evidencia a su sujeto y versiones de dependencia exactas). La refinacion ejecutable Rust- Lean queda condicional a los supuestos A1-A11 y G3, y las tres divergencias de lenguaje XCII.627 entre el comprobador Rust en ejecucion y el modelo Lean estan corregidas (XCII.651).

## Capacidades

- Construccion de pruebas de correccion sobre codigo maquina (x86 y ARM).
- Verificacion independiente de certificados mediante un kernel HOL Light como autoridad.
- Comprobacion nativa cuyo camino de solidez se demuestra en Lean.
- Explotacion de estructura aritmetica multiprecision (acarreos, prestamos, pesos de limb, residuos modulares) para reducir el coste de prueba.
- Gestion del ciclo de vida de la evidencia formal: vinculacion a enunciados, artefactos y dependencias, con invalidacion precisa ante cambios.
- Soporte de replay con cierre de dependencias (`PASS 1,2,3`) y registro de diagnosticos (`hyp`, `frees`, `axiom_mask`, `NHYPS`, `NFREES`).
- Cobertura documentada por arquitectura: ARM 128/463 y x86 151/435 en el ledger actual.
- No dispone de generacion de texto, razonamiento general, codigo generativo, vision, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Verificacion de rutinas aritmeticas multiprecision: el sistema construye y comprueba pruebas para rutinas como `bignum_deamont_p256`, `bignum_deamont_p384`, `bignum_cmadd` o `bignum_madd`, con tiempos de evaluador oficial entre 2,7 s y 10,0 s por fila aceptada.
- Auditoria de cadenas de confianza en pipelines de compilacion: al separar emisor no confiable y kernel autoritativo, permite auditar que una prueba reportada como valida no ha sido admitida solo por el exito del productor.
- Gestion de evidencia ante cambios de binario: la vinculacion a versiones de dependencia permite invalidar de forma selectiva la garantia afectada cuando cambia el artefacto, en lugar de invalidar todo el conjunto.
- Investigacion en automatizacion de pruebas: el ledger de cobertura (279/898 aceptadas, 619 no soportadas) sirve como banco de pruebas reproducible para medir el avance de tecnicas de construccion de pruebas.
- Replay independiente de certificados: el cierre de dependencias (`PASS 1,2,3`) permite reproducir una verificacion en un entorno distinto al de generacion.
- Desarrollo de comprobadores nativos verificados: el proyecto mantiene una ruta de comprobacion en Rust cuya solidez se modela en Lean, util para estudiar refinamiento ejecutable.
- Evaluacion de estrategias libres de solver: 210 de las filas aceptadas son `solver-free` frente a 69 `solver-assisted`, lo que permite comparar el coste de ambos enfoques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). Los datos de rendimiento disponibles son del propio ledger de cobertura:

| Metrica | Valor |
|---|---|
| Filas aceptadas | 279 / 898 (31,07 %) |
| ARM | 128 / 463 |
| x86 | 151 / 435 |
| No soportadas | 619 |
| Fallos | 0 |
| Superadas | 0 |
| Procedencia | 129 estructural / 78 portada / 72 mixta |
| Construccion | 235 generadas / 44 trasplantadas |
| Solver | 210 sin solver / 69 asistidas |
| Evaluador oficial OK documentados | 278 / 279 |
| Tiempos de evaluador (filas recientes) | 2,709 s a 10,032 s |

## Requisitos de hardware

- No aplica VRAM ni GPU: es una herramienta de CPU en Rust, no un modelo de inferencia neuronal.
- El repositorio ocupa 0,1 GB, lo que sugiere requisitos de almacenamiento minimos.
- El replay de kernel frio tiene un limite preregistrado de 2 GB de memoria; una de las ejecuciones recientes (`arm.bignum_tomont_p384`, intento 2) alcanzo ese tope con `kernel_verdict=capped` y codigo de retorno 134.
- Despliegue mediante crate de Rust (crates.io, version 0.5.7); no aplican vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de datos de latencia o throughput mas alla de los tiempos de evaluador oficial citados.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion; Tekmerion no pertenece a la categoria de modelos de lenguaje y no hay alternativas de referencia en los datos disponibles.

## Limitaciones y advertencias

- Software de investigacion: no se reclama certificacion de seguridad ni cualificacion para produccion.
- La refinacion ejecutable Rust- Lean es condicional a los supuestos A1-A11 y G3, por lo que la garantia de extremo a extremo no es incondicional.
- Cobertura limitada: 619 de 898 filas siguen sin soporte; solo el 31,07 % esta aceptado.
- El estado de reserva acumula 8 tareas gastadas y 32 activas protegidas; la reserva 1 completo 0 pruebas y 4 rechazos en el clasificador.
- Varias filas aceptadas son diagnosticos `reserve2` expuestos en desarrollo, no resultados ciegos ni sellados.
- Las filas recientes de `bignum_deamont_p384` y `bignum_deamont_p384_alt` se registraron con `human_proof_consulted=no`, pero siguen siendo diagnosticos de desarrollo, no sintesis independiente sellada.
- El intento 1 de la reserva 3 sobre `arm.bignum_tomont_p384` fue rechazado antes del kernel en el enrutado `op_of`/CLI (XCII.728) y anulado de forma append-only tras la correccion generica de enrutado `tomont` (XCII.750).
- No hay datos de licencia, idiomas ni pipeline en la informacion disponible, lo que impide confirmar condiciones de uso comercial.
- No se han identificado sesgos ni riesgo de alucinacion por no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/riaandebeer/tekmerion
- crates.io (version 0.5.7): https://crates.io/crates/tekmerion/0.5.7
