# Snapkitty/sovereign-apollo

## Resumen

Sovereign Apollo es un repositorio publicado en Hugging Face bajo el identificador Snapkitty/sovereign-apollo que, segun su model card, contiene una reconstruccion multilingue y formalmente verificada de los sistemas del Apollo Guidance Computer (AGC) original de 1969. No se trata de un modelo de lenguaje en el sentido habitual: el autor lo presenta como un proyecto de ingenieria en el que distintos sistemas de IA (Claude, Meta, Kimi, Gemini, Grok, Nova Parr y Perplexity) generaron implementaciones en TypeScript, FORTRAN 77, Fortran 2018, R, APL, Ada/SPARK, Idris 2, Lean 4, OpenQASM 3.0 y PTX/SASS.

El repositorio tiene un tamano de 0.0 GB y cero descargas, lo que sugiere que no contiene pesos de modelo descargables ni artefactos de inferencia. Las etiquetas (hardware, ada, fortran, python) y la ausencia de pipeline apuntan a un proyecto de codigo y documentacion, no a un checkpoint entrenado. La licencia es la Sovereign Source License v1.0, una licencia propia del autor, no una licencia open source estandar.

Por tanto, esta ficha debe interpretarse como una evaluacion de un artefacto de software/documentacion alojado en Hugging Face, no de un modelo de IA con parametros, contexto o capacidades de generacion. Cualquier dato sobre arquitectura neuronal, entrenamiento o benchmarks no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo neuronal; el repositorio contiene implementaciones en TypeScript, FORTRAN 77, Fortran 2018, R, APL, Ada/SPARK, Idris 2, Lean 4, OpenQASM 3.0 y PTX/SASS) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Sovereign Source License v1.0 (license_name: sovereign-source-license; license: other) |
| Formato de pesos | No disponible (el repositorio no contiene pesos; tamano de 0.0 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe una arquitectura de red neuronal ni un proceso de entrenamiento. El contenido del repositorio, segun la model card, es una reconstruccion del AGC organizada por capas: una linea base en TypeScript (atribuida a Claude, 16 entregables con replay determinista e inyeccion de fallos), un port a FORTRAN 77 (atribuido a Meta, 19 modulos y unas 1100 lineas de codigo, con `sovapol.exe` y una linea temporal de mision de 22 eventos), un interprete completo del AGC en Fortran 2018 (atribuido a Kimi, con ALU en complemento a uno, trigonometria de Hastings, evaluador POLY y EAC), mecanica orbital en R (atribuido a Ahmad, con propagador de Kepler, MEE, STM, covarianza y armonicos esfericos), un dispatcher en Dyalog APL (atribuido a Gemini, con DANZIG/INDJUMP/DOSTORE como maquina de estados indexada en arrays), una maquina de estados BURNBABY en FORTRAN 77 (atribuida a Grok, con tabla Janet y secuencia de ignicion TIG-35→30→5→0→IGNITION), una capa de GPU en PTX/SASS/Forth/Rust (atribuida a Nova Parr, mapeando la aritmetica en complemento a uno del AGC a tensor cores CUDA sm_80), verificacion en Ada 2012/SPARK (DMPSUB con contratos ghost y prueba de cadena de acarreo), fisica orbital en Fortran 2018 (correccion de Kepler, integrador simplectico Forest-Ruth de cuarto orden y ENCKE), un "Parrgorithm" en Idris 2 (puerta dura SR5 con `RegisterDP28` portando `bounded_prf`, sin `believe_me`), pruebas en Lean 4 (`thrust_requires_astronaut` y `thrust_at_tig_zero`, con cero sorry) y un circuito de ignicion cuantico en OpenQASM 3.0 (variante cuantica de BURNBABY con QRNG de la ANU y colapso de funcion de onda).

No se proporcionan datos sobre volumen de entrenamiento, composicion de dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal, porque el artefacto no es un modelo entrenado. La unica innovacion tecnica documentada es la propia reconstruccion multilingue y la verificacion formal en Lean 4 e Idris 2.

## Capacidades

- No es un modelo generativo: no se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues en el sentido de procesamiento de lenguaje natural.
- El repositorio contiene codigo y pruebas formales en multiples lenguajes (TypeScript, FORTRAN 77, Fortran 2018, R, APL, Ada/SPARK, Idris 2, Lean 4, OpenQASM 3.0, PTX/SASS).
- Incluye, segun la model card, pruebas de determinismo y comparacion diferencial (22/22 MATCH, DETERMINISM OK) sobre el port en FORTRAN 77.
- Incluye pruebas formales en Lean 4 sin sorry y una puerta dura en Idris 2 sin `believe_me`.

## Casos de uso

- Estudio de la arquitectura del AGC: el repositorio permite examinar una reimplementacion documentada de la ALU en complemento a uno, la trigonometria de Hastings y el evaluador POLY, util para investigadores de historia de la computacion.
- Verificacion formal como referencia docente: las pruebas en Lean 4 e Idris 2 sirven como ejemplo practico de especificacion y prueba de invariantes en sistemas criticos.
- Comparacion de paradigmas de lenguaje: las implementaciones en FORTRAN 77, Fortran 2018, APL, R, Ada/SPARK e Idris 2 permiten contrastar como se expresa el mismo algoritmo en lenguajes con modelos de tipos y ejecucion muy distintos.
- Reutilizacion de la mecanica orbital en R: el propagador de Kepler, el MEE, el STM y la covarianza pueden servir como base para simulaciones orbitales docentes, sujeto a la licencia.
- Experimentacion con mapeo a GPU: la capa PTX/SASS que mapea la aritmetica del AGC a tensor cores CUDA sm_80 puede interesar a quienes estudian emulacion de hardware historico sobre aceleradores modernos.
- Circuitos cuanticos didacticos: el circuito OpenQASM 3.0 de ignicion puede usarse como ejemplo de traduccion de una maquina de estados clasica a un circuito cuantico, con las cautelas propias de la simulacion.
- Auditoria de licencia y procedencia: el proyecto es un caso de estudio sobre el uso de licencias no estandar y sobre la atribucion de codigo generado por multiples sistemas de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica mencionada es la comparacion diferencial del port en FORTRAN 77 (22/22 MATCH, DETERMINISM OK), que no constituye un benchmark de modelo.

## Requisitos de hardware

- No aplica VRAM de inferencia: el repositorio no contiene pesos de modelo (0.0 GB).
- Para ejecutar el port en FORTRAN 77 se requiere un compilador de FORTRAN 77 y un entorno capaz de ejecutar `sovapol.exe`; no se detallan requisitos adicionales.
- Para el interprete en Fortran 2018 se requiere un compilador compatible con Fortran 2018.
- Para las pruebas en Lean 4 e Idris 2 se requiere el toolchain correspondiente de cada lenguaje; no se especifican versiones.
- Para la capa PTX/SASS se requiere toolchain de CUDA con soporte para sm_80 (arquitectura Ampere), segun la model card.
- Para el circuito OpenQASM 3.0 se requiere un simulador o SDK compatible con OpenQASM 3.0; no se especifica cual.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, ni latencia o throughput, porque no hay modelo que servir.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada proyectos comparables de reconstruccion formal del AGC con estas caracteristicas, ni alternativas de la misma categoria (modelo de lenguaje) porque el artefacto no es un modelo.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal; carece de pesos, tokenizador y pipeline.
- El repositorio tiene 0.0 GB, lo que sugiere que el contenido real puede estar en el repositorio de GitHub enlazado y no en Hugging Face.
- La licencia Sovereign Source License v1.0 es una licencia propia del autor, no una licencia open source reconocida; el uso comercial y la redistribucion deben revisarse en el texto de la licencia antes de cualquier adopcion.
- No se declaran idiomas soportados ni sesgos, al no tratarse de un modelo de lenguaje.
- Riesgo de alucinacion no aplica al artefacto en si, pero la model card contiene afirmaciones no verificadas de forma independiente (por ejemplo, la atribucion de capas a distintos sistemas de IA) que conviene contrastar con el codigo fuente.
- La verificacion formal declarada (cero sorry en Lean 4, sin `believe_me` en Idris 2) solo cubre las propiedades enunciadas; no garantiza la correccion global del sistema.
- No hay evidencia de mantenimiento, issues resueltos ni uso por terceros (0 descargas, 0 likes), por lo que la madurez del proyecto es baja.
- Las fechas de creacion (2026-09-03) y actualizacion (2026-10-13) son posteriores a la fecha habitual de consulta; conviene verificar su coherencia con el repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-apollo
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-apollo
- Licencia: https://huggingface.co/Snapkitty/sovereign-apollo/blob/main/LICENSE
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, demos o documentacion adicional.
