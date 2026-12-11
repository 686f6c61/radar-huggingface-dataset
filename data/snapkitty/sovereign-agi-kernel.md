# Snapkitty/sovereign-agi-kernel

## Resumen

Sovereign AGI Kernel es un artefacto de verificación formal publicado en Hugging Face por el usuario Snapkitty (atribuido en la model card a Ahmad Ali Parr). No es un modelo de lenguaje: es un kernel escrito en Idris 2 y Lean 4 que actúa como única vía de aceptación de afirmaciones matemáticas emitidas por componentes de un sistema al que el autor denomina AGI. La tesis del proyecto es que la corrección de los invariantes se garantiza por el sistema de tipos dependientes, no por monitorización en tiempo de ejecución.

El repositorio define cinco axiomas como tipos (cota de entropía, implicación Active ⇒ Trusted, totalidad de los artefactos, cadena WORM sin constructor de borrado e imposibilidad de importar código no tipado en el kernel). Incluye además un oráculo de cardinalidad basado en Distinct Subset Sum con cuatro aplicaciones de runtime en JavaScript y una integración en Python mediante una puerta de validación.

Es relevante como pieza de ingeniería de confianza formalizable, no como modelo generativo: no publica pesos, no declara parámetros, contexto ni dataset, y su utilidad práctica depende de integrarlo como capa de verificación externa a un LLM convencional. La ficha documenta lo que el autor declara, marcando como no disponible todo dato ausente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kernel formal en Idris 2 (tipos dependientes) con pruebas en Lean 4; runtime auxiliar en JavaScript y puerta de integración en Python |
| Parámetros totales | no disponible (no es un modelo neuronal; no se publican pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no aplica: no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (licencia propia, categoría "other") |
| Formato de pesos | no disponible (código fuente Idris 2, Lean 4, JavaScript y Python) |

## Arquitectura y entrenamiento

La arquitectura es un kernel de verificación con una interfaz formal denominada Reasoning_IDL, que según la model card es la única vía de aceptación de afirmaciones. El flujo declarado es: componente AGI → `verifyClaim()` → SovereignKernel en Idris 2 → cadena de auditoría WORM → ACCEPTED o REJECTED. Los módulos principales son `AgentModel.idr` (implicación Active ⇒ Trusted por construcción), `WORM_Audit.idr` (cadena de hashes append-only sin constructor Remove), `Reasoning_IDL.idr` (interfaz formal) y `SovereignKernel.idr` (oráculo de razonamiento con cota de entropía). En Lean 4 se formaliza la cota greedy del problema Erdős-Straus usada por el oráculo DSS.

No hay entrenamiento en el sentido de machine learning: no se declaran tokens, composición de dataset, RLHF, DPO ni ajuste alguno. La "innovación técnica" declarada es el uso de tipos dependientes al estilo Martin-Löf para que la especificación y la implementación sean el mismo artefacto, con `%default total` en todos los ficheros Idris y ausencia de `sorry`. El runtime implementa un oráculo de cardinalidad Distinct Subset Sum con cuatro aplicaciones (aislamiento de fallos con una reducción de búsqueda declarada del 98 %, tomografía de red con recuento de paquetes de tamaño constante, criptografía de umbral para contar firmantes sin identidad y forense financiera para detección anti-estructuración). La cota de entropía se declara como `LTE n 20` verificada en compilación y validada en la etapa 3 de la CI con umbral H > 0,20.

## Capacidades

- Verificación formal de afirmaciones matemáticas mediante kernel en Idris 2, con rechazo en compilación de programas que violen los invariantes.
- Auditoría append-only mediante cadena WORM cuyo tipo no admite operación de borrado.
- Oráculo de cardinalidad DSS con cuatro aplicaciones de runtime: aislamiento de fallos, tomografía de red, criptografía de umbral y forense financiera.
- Puerta de integración en Python (`agi_gate.py`) para condicionar el razonamiento de un sistema externo a la validación del kernel.
- Pipeline de CI de cinco etapas (comprobación de zonas FORBIDDEN, build de Idris 2, validación de cota de entropía, tests del oráculo y sello WORM).
- Build air-gapped mediante Dockerfile multi-stage y objetivos Makefile para desarrollo local.
- No se declaran capacidades de generación de texto, código, visión, audio, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Verificación de cadenas de razonamiento matemático en pipelines de agentes: se interpone `verifyClaim()` entre la salida del LLM y el consumidor final, de modo que solo las afirmaciones que pasan el kernel Idris 2 se aceptan; adecuado cuando el coste de un error aritmético es alto y se puede tolerar el rechazo de claims no formalizables.
- Auditoría inmutable de decisiones automatizadas: cada aceptación se sella en la cadena WORM, cuya estructura no permite eliminación por tipo; útil en entornos regulados donde se exige registro append-only verificable.
- Aislamiento de fallos en sistemas distribuidos: el oráculo DSS deduce el orden de interacción a partir de la señal de test con una reducción de búsqueda declarada del 98 %, lo que permite localizar el componente defectuoso sin enumerar combinaciones.
- Tomografía de red: estimación del número de paquetes a partir de ACK agregados con tamaño de estado constante, aplicable a monitorización de redes donde no se quiere almacenar por flujo.
- Criptografía de umbral: recuento de firmantes sin revelar identidades, con las garantías de privacidad y solidez que el autor atribuye al oráculo.
- Forense financiera: detección de estructuras de canales para anti-structuring, es decir, para identificar fragmentación deliberada de operaciones a partir de agregados.
- Integración como capa de confianza en un stack de agentes existente: `agi_gate.py` actúa como envoltorio que condiciona la ejecución a la validación del kernel, sin exigir reescribir el agente en Idris 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada por el autor es una reducción de búsqueda del 98 % en la aplicación de aislamiento de fallos del oráculo DSS; no se acompaña de metodología, conjunto de datos ni comparación con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no contiene pesos ni requiere GPU para su función principal.
- GPU recomendadas: no disponible; no se declara uso de aceleración por hardware.
- Viabilidad en GPU de consumo: no aplica al kernel; el runtime JavaScript y la puerta Python se ejecutan en CPU.
- Opciones de despliegue: build nativo con Idris 2 y Lean 4 mediante `make idris`, `make verify`, `make seal` y `make gate`; contenedor air-gapped con el Dockerfile multi-stage proporcionado; ejecución del oráculo con Node.js (`runtime/main.mjs`); integración con Python 3 para `scaffold/agi_gate.py`.
- Latencia y throughput: no disponible. El coste dominante es el tiempo de compilación del kernel y de las pruebas Lean 4, no la inferencia.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Verificación | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sovereign AGI Kernel | Kernel formal Idris 2 + Lean 4 con runtime JS | Tipos dependientes, sin `sorry` declarado | snapkitty-tri-license (propia) | Hugging Face y GitHub del autor |
| Lean 4 / Mathlib | Asistente de pruebas y biblioteca matemática | Pruebas interactivas, `sorry` permitido con aviso | Apache 2.0 | Código abierto, amplia comunidad |
| Coq / Rocq | Asistente de pruebas con cálculo de construcciones | Pruebas interactivas, extracción a código | LGPL 2.1 | Código abierto, amplia comunidad |
| Idris 2 | Lenguaje con tipos dependientes | Totalidad opcional por módulo | BSD 3-Clause | Código abierto, comunidad reducida |

La comparación es estructural, no de rendimiento: no existen métricas publicadas que permitan situar este kernel frente a Mathlib o Coq en cobertura formal. La diferencia declarada es el enfoque de "kernel como única ancla de confianza" con auditoría WORM integrada, frente a asistentes de pruebas de propósito general sin cadena de auditoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; no puede usarse como sustituto de un LLM en ninguna tarea generativa.
- Cero descargas y cero likes en el momento de la consulta; ausencia de validación por terceros y de revisión por pares de las afirmaciones de la model card.
- La afirmación de "cero `sorry`" y de totalidad de los ficheros Idris es una declaración del autor; no se aporta el log de compilación ni un artefacto de CI verificable en la información disponible.
- La licencia snapkitty-tri-license es propia y de categoría "other"; no se detallan en la información disponible los términos de uso comercial, redistribución ni modificación, por lo que es imprescindible leer el fichero LICENSE antes de cualquier uso en producción.
- El término "AGI" en el nombre y en la documentación no está respaldado por ninguna evaluación de capacidades generales; debe interpretarse como denominación del proyecto.
- La reducción del 98 % en búsqueda y las garantías de las cuatro aplicaciones DSS no vienen acompañadas de conjuntos de prueba, tamaños de entrada ni comparación con líneas base.
- Dependencia de cadenas de herramientas poco extendidas (Idris 2 y Lean 4) para el build y la auditoría, lo que eleva el coste de mantenimiento e integración en equipos sin experiencia en tipos dependientes.
- El umbral de entropía H > 0,20 se declara como cota de compilación; su significado operativo y su calibración no se detallan en la información disponible.
- Riesgo de alucinación: no aplica al kernel, pero sí al componente AGI que lo invoca; el kernel solo rechaza lo que no puede formalizar, no corrige afirmaciones mal especificadas que sí compilan.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-agi-kernel
- Licencia: https://huggingface.co/Snapkitty/sovereign-agi-kernel/blob/main/LICENSE
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-agi-kernel
- Perfil del autor en Hugging Face: https://huggingface.co/Snapkitty
