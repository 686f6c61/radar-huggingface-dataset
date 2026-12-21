# xuanxixuelian/dmvk

## Resumen

DMVK (Deterministic Mathematical Verification Kernel) es un sistema de verificacion matematica determinista escrito en Rust sin dependencias externas, desarrollado por el usuario xuanxixuelian. No es un modelo de lenguaje: es una herramienta de calculo simbolico y comprobacion de proposiciones matematicas disenada para ser invocada por sistemas de IA mediante un servidor MCP (Model Context Protocol), de modo que la IA pueda proponer formulas pero no pueda alterar ni falsear el veredicto.

El proyecto propone una frontera de confianza auditable: el nucleo de decision es unico, determinista y sin IA, con aritmetica racional de precision arbitraria (sin punto flotante en las decisiones algebraicas), seguimiento independiente de dominios de definicion, aritmetica de intervalos estricta y una segunda implementacion de comprobacion en Lean 4 (version 4.37.1). Los veredictos no son binarios: distingue entre `PROVEN`, `EXACT`, `CERTIFIED`, `REFUTED`, `CONDITIONAL`, `UNKNOWN` e `INVALID`, con una regla de honestidad explicita: no encontrar contraejemplo no equivale a demostrar la proposicion.

Su relevancia actual radica en el problema de las alucinaciones matematicas en modelos de lenguaje. DMVK se ofrece como capa de verificacion externa que un agente puede consultar (13 herramientas MCP) para obtener veredictos, certificados en LaTeX y una cadena de auditoria SHA-256 append-only. Version 0.2.0, sin GPU, licencia MITNC-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo neuronal). Sistema de verificacion simbolica en Rust, con capas bigint/rational, AST, polinomios, intervalos, kernel de decision y puente a Lean 4 |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (procesa una proposicion o un lote de hasta 50 en MCP; sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Sintaxis matematica ASCII (operadores, funciones trigonometricas, `pi`, `e`, decimales exactos). Documentacion en chino e ingles |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | No aplica. Binario Rust compilado, sin dependencias externas; certificados en JSON y LaTeX |

## Arquitectura y entrenamiento

DMVK no se entrena: es un sistema de reglas y algoritmos deterministas. Su arquitectura se organiza en capas: base (BigInt con algoritmo D de Knuth, Rational, SHA-256 propios), representacion (AST e IR matematica, parser, JSON), semantica (polinomios multivariantes con acumulador de exponentes para `exp`, normalizacion con reglas de reescritura como Pitagoras y radicales, extraccion de dominio), numerica (intervalos estrictos con `next_up`/`next_down` y cotas de Taylor con resto de Lagrange, busqueda de contraejemplos), cientifica (calculo simbolico, matrices racionales exactas, analisis, teoria de numeros, comprobacion dimensional de siete dimensiones), decision (modulo `kernel`, unico autorizado a emitir veredictos) y evidencia (certificados, libro de hashes SHA-256 append-only).

El punto tecnico diferenciador es la separacion entre valor y dominio: la simplificacion de una expresion racional no puede relajar su dominio de definicion, de modo que `(x^2-1)/(x-1) = x+1` devuelve `CONDITIONAL` hasta que se anade `where x != 1`, momento en que pasa a `EXACT`. La verificacion independiente se delega en Lean 4 (4.37.1); solo si el kernel de Lean compila la traduccion de la proposicion el veredicto se eleva a `PROVEN`. El sistema admite entrada con tipos (`Real`, `Int`, `Nat`), multiplicacion implicita (`2x`, `(x+1)(x-1)`) y una lista de funciones trigonometricas, exponenciales, logaritmicas y de potencia.

## Capacidades

- Verificacion de proposiciones matematicas con veredicto de siete estados (`PROVEN`, `EXACT`, `CERTIFIED`, `REFUTED`, `CONDITIONAL`, `UNKNOWN`, `INVALID`).
- Busqueda de contraejemplos con intervalos estrictos y ruta exacta racional previa para expresiones puramente racionales.
- Diferenciacion simbolica: derivadas parciales, de orden superior, gradiente, hessiano y series de Taylor.
- Algebra lineal exacta sobre racionales: determinante, rango, forma escalonada reducida, inversa, resolucion de sistemas y polinomio caracteristico.
- Analisis: raices, limites (regla de L'Hopital), integracion simbolica con reglas basicas y sumas finitas.
- Teoria de numeros: primalidad, factorizacion por division de prueba, funcion de Euler, exponenciacion modular, inverso modular y numeros combinatorios.
- Comprobacion de consistencia dimensional en siete dimensiones (detecta errores fisicos como `E=m*v`).
- Servidor MCP sobre stdio con JSON-RPC 2.0 y 13 herramientas para agentes de IA.
- Interfaz web local (`dmvk serve`, puerto 8377) y CLI con subcomandos `verify`, `batch`, `selftest`, `ledger`, `spec`, `check`, `latex`.
- Certificados exportables en JSON y LaTeX, con cadena de auditoria SHA-256 verificable y deteccion de manipulacion o borrado de entradas.
- Sin dependencia de GPU ni de modelos de IA en el proceso de calculo.

## Casos de uso

- Verificacion de respuestas matematicas de un LLM en produccion: un agente genera una identidad o ecuacion y llama a `dmvk_verify` via MCP; si el veredicto es `REFUTED` o `UNKNOWN`, el sistema puede rechazar o marcar la respuesta antes de mostrarla al usuario.
- Tutoria o evaluacion de ejercicios de algebra: comprobacion de igualdades racionales con seguimiento de dominio, distinguiendo entre equivalencia valida en todo el dominio (`EXACT`) y equivalencia condicionada (`CONDITIONAL`), lo que evita validar simplificaciones incorrectas.
- Generacion de apendices LaTeX para articulos: `dmvk latex` produce certificados listos para incluir en la seccion de pruebas, con huella de auditoria.
- Integracion en pipelines de CI para documentacion tecnica: `dmvk batch claims.txt --json` verifica lotes de hasta 50 afirmaciones matematicas en cada commit y falla si alguna resulta `REFUTED` o `INVALID`.
- Calculo simbolico asistido en entornos sin GPU: derivadas, gradientes, hessianos y matrices exactas en portatiles o servidores modestos, con resultados reproducibles y auditables.
- Auditoria de razonamiento de agentes: la cadena SHA-256 append-only permite reconstruir que proposiciones se verificaron, con que veredicto y en que orden, sin posibilidad de borrado desde las herramientas MCP.
- Comprobacion dimensional en problemas de fisica o ingenieria: `dmvk_dimensions` bloquea ecuaciones dimensionalmente inconsistentes antes de que un modelo las propague.
- Analisis numerico con garantias: la aritmetica de intervalos estricta proporciona cotas certificadas (`CERTIFIED`) en lugar de estimaciones de punto flotante sin cota de error.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta resultados de pruebas internas:

| Prueba | Resultado |
|---|---|
| Pruebas unitarias | 189 / 189 correctas |
| Aceptacion del kernel por CLI | 21 / 21 correctas |
| Autocomprobacion extendida por CLI (diferenciacion, determinante, raices, integral, dimensiones, primalidad) | 6 / 6 correctas |
| Pruebas extremo a extremo de MCP | 13 herramientas invocables; `initialize`, `verify` y `audit` operativos |
| Compilacion | Cero avisos |

## Requisitos de hardware

- No requiere GPU: el calculo es CPU puro sobre aritmetica de enteros y racionales de precision arbitraria.
- Memoria: no se especifica; el consumo depende del tamano de las expresiones (limite de 20 000 terminos polinomicos y coeficientes de angulo doble hasta 64).
- CPU: cualquier procesador moderno; el binario Rust sin dependencias externas tiene una huella pequena.
- Para la verificacion `PROVEN` se requiere un entorno Lean 4 (4.37.1) instalado; sin el, el sistema funciona pero no puede elevar proposiciones a `PROVEN` y devuelve `EXACT` o `UNKNOWN` segun el caso.
- Despliegue: binario CLI, servidor MCP sobre stdio (`dmvk mcp`) y servidor HTTP local (`dmvk serve --port 8377`).
- Latencia y rendimiento: no disponibles en la informacion proporcionada.
- Nota: la model card indica que Mathlib no esta instalado por falta de espacio en disco, por lo que `ring`, `norm_num` y `field_simp` no estan disponibles en el entorno de referencia.

## Comparativa con modelos similares

No disponible. DMVK no es un modelo de lenguaje y la informacion proporcionada no incluye comparaciones con otras herramientas de verificacion simbolica (como SymPy, Mathematica, Lean 4 por si solo o sistemas de demostracion automatica). Los unicos datos comparativos internos son las pruebas de aceptacion frente a casos trampa de dominio y falsas identidades.

## Limitaciones y advertencias

- Sin Mathlib, las identidades polinomicas no lineales no pueden ser verificadas por Lean 4; Lean solo cubre proposiciones numericas concretas (`decide`), aritmetica lineal entera (`omega`), reescrituras simples (`simp`) y contraejemplos concretos.
- Las propiedades no triviales de `asin`, `acos`, `atan` y funciones similares se degradan a simbolos independientes y devuelven `UNKNOWN`.
- Los exponentes simbolicos y las variables como divisor requieren `field_simp`, no disponible: devuelven `UNKNOWN`.
- La busqueda de contraejemplos no esta disponible con mas de 4 variables; los limites de coeficientes de angulo doble (64) y de terminos polinomicos (20 000), al alcanzarse, devuelven `UNKNOWN`.
- La integracion simbolica solo cubre reglas basicas (polinomios, `sin`/`cos`/`exp`, `1/x`); no implementa el algoritmo de Risch completo.
- La factorizacion de enteros usa division de prueba con limite 200 000; enteros grandes quedan fuera de alcance.
- `dmvk check` es una reejecucion autoconsistente del mismo kernel; la verificacion verdaderamente independiente es la de Lean 4.
- La licencia MITNC-1.0 (MIT + NO CLAUDE) anade una restriccion especifica sobre el uso con Claude; conviene revisar el texto completo de `LICENSE` antes de un despliegue comercial.
- El proyecto no declara que el software este libre de errores; su propuesta es una frontera de confianza auditable y reproducible, no una garantia absoluta.
- No se dispone de datos sobre sesgos, alucinacion o comportamiento multilingue porque no es un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xuanxixuelian/dmvk
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
