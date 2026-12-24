# xuanxixuelian/dmvk

## Resumen

DMVK (Deterministic Mathematical Verification Kernel) es un sistema de verificacion matematica determinista desarrollado por el usuario xuanxixuelian y publicado en Hugging Face bajo el identificador `xuanxixuelian/dmvk`. No es un modelo de lenguaje: es un kernel de computacion simbolica escrito en Rust, sin dependencias externas, que expone su funcionalidad como CLI, servidor MCP (Model Context Protocol) y aplicacion web. Su proposito es actuar como oraculo verificable para sistemas de IA: un modelo generativo puede proponer cualquier formula, pero la conclusion matematica la emite unicamente el kernel.

La version documentada es la 0.2.0. El nucleo combina aritmetica racional de precision arbitraria, aritmetica de intervalos estricta, busqueda de contraejemplos y, opcionalmente, un kernel formal independiente en Lean 4.37.1 para emitir el veredicto `PROVEN`. El sistema define siete estados de conclusion (`PROVEN`, `EXACT`, `CERTIFIED`, `REFUTED`, `CONDITIONAL`, `UNKNOWN`, `INVALID`) y una regla de honestidad explicita: la ausencia de contraejemplo no se reporta como `EXACT`, sino como `UNKNOWN`.

Es relevante porque aborda el problema de los errores aritmeticos y las alucinaciones numericas de los LLM mediante una separacion estricta de responsabilidades: la IA solo puede enviar cadenas de entrada, y ningun veredicto, estado o certificado puede ser inyectado como parametro. Todo veredicto queda registrado en una cadena de hashes SHA-256 de solo adicion, auditable a posteriori.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: kernel de computacion simbolica determinista en capas (bigint/rational/sha256, AST/parser, polinomios y normalizacion, intervalos y refutacion, calculo y algebra lineal, kernel de veredicto, certificados y ledger) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica; acepta expresiones matematicas y lotes de hasta 50 proposiciones en modo batch via MCP) |
| Tipos de cuantizacion | no disponible (no aplica; no hay pesos) |
| Idiomas soportados | Interfaz y documentacion en chino; sintaxis de entrada con identificadores matematicos y palabras clave en ingles (`var`, `where`, tipos `Int`/`Nat`/`Real`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; el proyecto se distribuye como binario Rust, con Docker y despliegue en ModelScope) |

## Arquitectura y entrenamiento

DMVK no se entrena: es un sistema determinista construido por capas explicitamente separadas. En la base se implementan manualmente BigInt (algoritmo D de Knuth), racional de precision arbitraria, SHA-256, servidor HTTP y JSON, de modo que el conjunto es auditable linea a linea y la compilacion es reproducible sin dependencias externas. Sobre esa base, la capa de representacion proporciona un AST (Math IR) con sistema de tipos estricto y parser; la capa semantica gestiona polinomios multivariables, normalizacion de funciones trascendentes y extraccion de dominio; la capa numerica implementa aritmetica de intervalos estricta y busqueda de contraejemplos; y las capas cientificas cubren derivacion simbolica (parciales, orden alto, gradiente, Hessiano, Taylor), algebra lineal exacta con racionales (determinante, rango, RREF, inversa, resolucion de sistemas, polinomio caracteristico), analisis (raices, limites por L'Hopital, integracion simbolica, sumas finitas), teoria de numeros y comprobacion de dimensiones fisicas en siete dimensiones.

Tres decisiones tecnicas destacan. La primera es el seguimiento independiente del dominio: la simplificacion de una funcion racional no amplia su dominio de definicion, de modo que `(x^2-1)/(x-1) = x+1` se clasifica como `CONDITIONAL` y solo pasa a `EXACT` con la restriccion `where x != 1`. La segunda es el uso de un acumulador de exponentes de `exp` en los monomios, que hace que `exp(a)*exp(b) = exp(a+b)` se cumpla por construccion en la multiplicacion de polinomios, y no por reescritura heuristica. La tercera es la aritmetica de intervalos con redondeo dirigido (`next_up`/`next_down` en IEEE-754) y expansiones de Taylor con cota de Lagrange para `exp`, `ln`, `sin` y `cos`, sin asumir la precision de libm. El kernel de veredicto es el unico modulo autorizado a emitir conclusiones, y una segunda implementacion en Lean 4.37.1 puede revalidar la llama denominada `PROVEN`. El registro de evidencias es una cadena SHA-256 de solo adicion.

## Capacidades

- Verificacion de identidades y proposiciones matematicas con estados diferenciados (`PROVEN`, `EXACT`, `CERTIFIED`, `REFUTED`, `CONDITIONAL`, `UNKNOWN`, `INVALID`).
- Distincion entre igualdad algebraica y equivalencia valida en dominio; restricciones mediante la clausula `where`.
- Calculo exacto con racionales de precision arbitraria; los literales decimales como `1.5` se interpretan como `3/2` sin pasar por coma flotante.
- Busqueda de contraejemplos estricta y modo `dmvk_refute` dedicado.
- Derivacion simbolica: derivadas parciales, de orden superior, gradiente, Hessiano y expansion de Taylor.
- Algebra lineal exacta: determinante, rango, RREF, inversa, resolucion de sistemas y polinomio caracteristico.
- Analisis: busqueda de raices, limites (L'Hopital), integracion simbolica y sumas finitas, con generacion y revalidacion de certificados de integral y de certificados Gram (SOS) para no negatividad.
- Teoria de numeros y combinatoria: primalidad, factorizacion, funcion de Euler, exponenciacion modular, inverso modular y numeros combinatorios.
- Comprobacion de consistencia dimensional en siete dimensiones, que rechaza errores fisicos como `E=m*v`.
- Generacion de certificados en JSON y LaTeX, con huella digital y registro de auditoria.
- Servidor MCP con 13 herramientas accesibles por stdio (JSON-RPC 2.0) y por HTTP (`POST /mcp`), disenado para que un modelo de IA lo consulte.
- Interfaz web local (`dmvk serve`, puerto 8377 por defecto) con vista de traza de demostracion y grafo de dependencias entre pasos.
- Verificacion de integridad de la cadena de auditoria (`dmvk ledger --verify-only`, `dmvk_audit`).

## Casos de uso

- Tutoria matematica asistida por IA: un LLM formula igualdades trigonometricas o algebraicas y delega en `dmvk_verify`; el estudiante recibe no solo un veredicto, sino la diferencia entre identidades validas en todo su dominio (`sin(x)^2 + cos(x)^2 = 1`, `EXACT`) y simplificaciones que alteran el dominio (`(x^2-1)/(x-1) = x+1`, `CONDITIONAL`), evitando que el modelo "confirme" un paso incorrecto.
- Agentes de razonamiento con uso de herramientas: exposicion via MCP (stdio o `POST /mcp`) para que frameworks de agentes dispongan de 13 herramientas tipadas; al no aceptar parametros de veredicto ni de certificado, el modelo no puede fabricar una conclusion, lo que reduce el riesgo de alucinacion numerica en flujos de varios pasos.
- Control de calidad de contenido cientifico: verificacion por lotes de `dmvk batch` sobre un fichero de proposiciones (hasta 50 por llamada MCP) para auditar articulos, notas tecnicas o tareas de ejercicios antes de su publicacion, con salida en JSON.
- Revision de derivaciones en pipelines de LLM para fisica e ingenieria: `dmvk_dimensions` detecta magnitudes incorrectas como `E=m*v` y `dmvk_derive` comprueba gradientes, Hessianos y Taylor de forma exacta, util para validar salidas de un asistente de modelado fisico.
- Verificacion de no negatividad en optimizacion: los endpoints `/sos` y `/sos/check` generan y revalidan certificados Gram exactos para expresiones como `x^2 + 2*x + 1 >= 0`, aplicable en la validacion de funcs de coste y cotas de error en pipelines de investigacion.
- Algebra de sistemas y control digital: `dmvk_matrix` resuelve exactamente sistemas con coeficientes racionales (determinante, inversa, RREF, polinomio caracteristico), adecuado para comprobar soluciones de problemas de control o ecuaciones de balances en scripts de CI.
- Trazabilidad para compliance y auditoria tecnica: la cadena SHA-256 de solo adicion registra cada consulta y su huella, y `dmvk ledger --verify-only` o `dmvk_audit` permiten comprobar su integridad; util en entornos regulados donde se exige evidencia reproducible de cada validacion matematica.
- Generacion de material didactico y apendices de articulos: `dmvk_cert_latex` y `dmvk latex` producen certificados LaTeX directamente insertables en un articulo o informe, con estados `EXACT`/`PROVEN`/`CONDITIONAL` explicitos.
- Interpretes de calculo web autoalojados: `dmvk serve` levanta una interfaz local con calculadora, explorador de demostraciones y API HTTP (incluidos `/integrate` y `/sos`); el despliegue Docker en ModelScope permite exponerla publicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una bateria de auto-test `dmvk selftest` con 21 casos que cubren trampas de dominio, resultados falsificados y entradas invalidas, sin cifras de rendimiento ni comparaciones publicadas.

## Requisitos de hardware

- GPU: no requerida. El propio autor indica explicitamente que el sistema no necesita GPU.
- VRAM estimada: no aplica; el proceso es CPU puro con aritmetica de enteros y racionales de precision arbitraria.
- Hardware de referencia: cualquier maquina que ejecute el binario Rust o el contenedor Docker. El despliegue en ModelScope Studio usa una imagen de tipo Docker con puerto 7860.
- Version completa con Lean 4 y Mathlib: la imagen de ModelScope no incluye Lean ni Mathlib por limite de tamano, de modo que la verificacion formal que produce `PROVEN` solo esta disponible en despliegue local.
- Opciones de despliegue: binario CLI (`dmvk verify`, `dmvk batch`, `dmvk selftest`), servidor MCP por stdio (`dmvk mcp`) o por HTTP (`POST /mcp`), interfaz web local (`dmvk serve --port 8377`, configurable con `DMVK_BIND` y `PORT`) y contenedor Docker.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Sistema | Naturaleza | Verificacion formal | Interfaz para IA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DMVK 0.2.0 | Kernel simbolico en Rust, sin dependencias | Lean 4.37.1 opcional (estado `PROVEN`); resto mediante racionales exactos, intervalos y contraejemplos | MCP con 13 herramientas (stdio y HTTP), CLI, web | no disponible | Hugging Face, ModelScope Studio, repositorio deployable |
| SymPy | Biblioteca de algebra simbolica en Python | No ofrece verificacion formal ni estados de honestidad | Via envoltorios de terceros | BSD | PyPI |
| Wolfram Language | Sistema comercial de algebra computacional | Limitada, no orientada a certificados formales | API comercial | Propietaria | De pago |
| Lean 4 / Mathlib | Asistente de demostracion formal | Si, completo, por construccion | No simbolico por defecto | Apache 2.0 | Libre, pero con curva de aprendizaje y consumo alto |

La diferencia fundamental de DMVK frente a una biblioteca de algebra simbolica es la separacion entre proponente y verificador: el modulo `kernel` es el unico que emite veredictos y las herramientas MCP no aceptan veredictos ni certificados como parametro. Frente a Lean 4 puro, DMVK actua como capa de verificacion orientada a LLM, con interpretacion de expresiones cotidianas y gradacion de estados, mientras que Lean se emplea solo como kernel independiente para el estado `PROVEN`.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo de pesos: no genera texto, codigo ni respuestas abiertas. Cualquier expectativa de "chat" o de generacion es incorrecta.
- El propio autor matiza que el proyecto busca una frontera de confianza auditable y demostrable, no afirma ausencia absoluta de errores en el software.
- `UNKNOWN` significa que el metodo actual no puede decidir; no equivale a proposicion falsa ni verdadera, y debe propagarse como incertidumbre en cualquier aplicacion posterior.
- El dominio de una expresion se extrae de forma independiente; una restriccion irrelevante (`where y > 0`) no amplia el dominio y el veredicto se mantiene en `CONDITIONAL`. Esto puede sorprender a usuarios que esperan un `EXACT` tras anadir una clausula cualquiera.
- En el despliegue alojado (ModelScope Studio) no hay Lean ni Mathlib: los veredictos se degradan a `EXACT`, `CONDITIONAL`, `REFUTED`, `UNKNOWN` o `INVALID` y nunca se emite `PROVEN`; las capacidades formales completas exigen instalacion local.
- La API del dominio `.ms.show` devuelve 403 con clientes HTTP por defecto (por ejemplo `curl` sin cabeceras de navegador); para scripts hay que usar el dominio `api-inference` con `Authorization: Bearer <token>` de ModelScope.
- El acceso al endpoint MCP publico requiere un token de ModelScope; no hay acceso anonimo documentado.
- Las vistas de traza y explorador de demostraciones (`/trace`, `proof_explorer.html`) no demuestran por si mismas las transformaciones matematicas ni autentican el origen de la traza: solo realizan comprobaciones estructurales y de cadena de hashes.
- `/integrate` y `/sos` aceptan unicamente expresiones dentro del ambito soportado explicitamente; no sirven como oraculo universal de integrales o de no negatividad.
- La licencia no esta declarada en la ficha de Hugging Face (`region:us` es una etiqueta de region, no una licencia); no hay permiso explicito de uso comercial y conviene contactar con el autor antes de integrarlo en producto.
- La documentacion esta en chino y no hay version en espanol; la sintaxis de entrada usa palabras clave en ingles y tipos propios (`Real`, `Int`, `Nat`).
- La fecha de creacion (20 de diciembre de 2026) y el numero de descargas (0) indican un proyecto muy reciente y sin validacion externa documentada; no consta revision por pares ni auditoria independiente de terceros.
- La expresion de evidencia en la cadena de hashes es de aparicion controlada por el propio sistema; auditar su integridad no valida la correccion de los algoritmos subyacentes.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/xuanxixuelian/dmvk
- ModelScope, espacio: https://www.modelscope.cn/studios/xuanxixue/dmvk
- Aplicacion desplegada: https://xuanxixue-dmvk.ms.show
- API dedicada de modelos: https://studio-xuanxixue-dmvk.api-inference.modelscope.net
- Directorio de despliegue mencionado en la model card: `./deploy/studio/` (relativo al repositorio)
- Configuracion MCP de ejemplo mencionada: `mcp-config.example.json`, con extremo MCP en `https://studio-xuanxixue-dmvk.api-inference.modelscope.net/mcp`
