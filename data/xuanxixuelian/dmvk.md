# xuanxixuelian/dmvk

## Resumen

DMVK (Deterministic Mathematical Verification Kernel, "núcleo determinista de verificación matemática") es una herramienta de verificación matemática exacta escrita en Rust sin dependencias externas, publicada por el usuario xuanxixuelian en Hugging Face bajo el identificador `xuanxixuelian/dmvk`. No es un modelo de lenguaje: es un motor de cálculo y comprobación de proposiciones matemáticas con trayectoria de auditoría criptográfica (cadena de hashes SHA-256), pensado para que un sistema de IA pueda proponer cualquier fórmula y obtener un veredicto producido únicamente por el núcleo, sin que el modelo pueda alterar reglas, definiciones o resultados.

Su propuesta central es la "frontera de confianza auditable": recibir expresiones mediante entrada de texto restringida, verificarlas con aritmética racional exacta (sin punto flotante en las decisiones algebraicas), con aritmética de intervalos estricta para búsqueda de contraejemplos y, cuando el entorno lo permite, con una segunda comprobación independiente en Lean 4 (versión 4.37.1 con Mathlib) que eleva el veredicto a `PROVEN`. La versión documentada es 0.2.0 y el despliegue no requiere GPU.

Es relevante ahora porque ataca uno de los fallos clásicos de los LLM en matemáticas: afirmar equivalencias sin tener en cuenta el dominio de definición o presentar ausencia de contraejemplo como demostración. DMVK formaliza siete estados de conclusión (`PROVEN`, `EXACT`, `CERTIFIED`, `REFUTED`, `CONDITIONAL`, `UNKNOWN`, `INVALID`) y se expone a agentes mediante un servidor MCP con 13 herramientas, de modo que un agente solo puede enviar cadenas de entrada y nunca declarar el veredicto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal: sistema de cálculo simbólico con capas (base bigint/racional/SHA-256, representación AST, semántica, numérica, científica, núcleo de veredicto, evidencia y capa externa Lean/MCP/servidor) |
| Parametros totales | No aplica (no es un modelo de aprendizaje automático) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; acepta proposiciones de una línea y lotes de hasta 50 proposiciones vía `dmvk_verify_batch` |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (la documentación está en chino e inglés; la interfaz de entrada es sintaxis matemática propia) |
| Licencia | No disponible |
| Formato de pesos | No aplica; distribución como código fuente Rust con cero dependencias externas y archivos de despliegue (`deploy/studio/`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: DMVK es un núcleo algorítmico. Su arquitectura por capas separa la base aritmética (BigInt con Algoritmo D de Knuth, racionales y SHA-256 implementados a mano), la representación (parser, Math IR, sistema de tipos estricto y JSON), la semántica (polinomios multivariantes, normalización de funciones trascendentes y extracción independiente del dominio), la capa numérica (aritmética de intervalos estricta y búsqueda de contraejemplos), una capa científica (cálculo simbólico, álgebra lineal exacta, análisis, teoría de números y comprobación dimensional en siete dimensiones) y una capa de veredicto con un único módulo (`kernel`) autorizado a emitir conclusiones.

Los detalles técnicos destacables incluyen el uso de aritmética racional de precisión arbitraria en toda decisión algebraica (el decimal `1.5` se analiza como `3/2`), el seguimiento independiente del dominio para que una simplificación nunca amplíe el dominio de validez, un acumulador de exponentes para `exp(a)·exp(b) = exp(a+b)`, reglas de reescritura algebraica que unifican la identidad pitagórica y las raíces, y aritmética de intervalos con redondeo hacia fuera (`next_up`/`next_down`) y cotas de Taylor con resto de Lagrange que no asumen la precisión de libm. La comprobación independiente traduce la proposición a código Lean 4 y solo emite `PROVEN` si el kernel de Lean compila correctamente; Mathlib y sus dependencias se resuelven desde el proyecto Lake.

## Capacidades

- Verificación de identidades y relaciones matemáticas con siete estados de conclusión distintos de un simple verdadero/falso.
- Búsqueda de contraejemplos estrictos dentro del dominio (`dmvk_refute`).
- Diferenciación simbólica: derivadas parciales, de orden superior, gradiente, Hessiano y desarrollo de Taylor (`dmvk_derive`).
- Álgebra lineal exacta sobre racionales: determinante, rango, forma escalonada reducida, inversa, resolución de sistemas y polinomio característico (`dmvk_matrix`).
- Cálculo: raíces, límites (regla de L'Hôpital), integración simbólica y sumatorias finitas (`dmvk_solve`).
- Teoría de números y combinatoria: primalidad, factorización, función de Euler, exponenciación modular, inverso modular y números combinatorios (`dmvk_number`).
- Comprobación de consistencia dimensional en siete dimensiones, capaz de rechazar errores físicos como `E=m*v` (`dmvk_dimensions`).
- Certificados de no negatividad SOS (certificados de Gram exactos) e integración simbólica verificable.
- Exposición a agentes de IA mediante MCP sobre stdio y sobre HTTP (JSON-RPC 2.0), con 13 herramientas; ninguna acepta parámetros de conclusión, estado o certificado.
- Auditoría: cadena de hashes SHA-256 de solo adición, validación completa (`dmvk_audit`) y recuento de registro (`dmvk_ledger`).
- Exportación de certificados en JSON y LaTeX para anexos de artículos.
- Interfaz web local (`dmvk serve`, puerto 8377) con vista de pasos de la demostración y grafo de dependencias.
- Autocomprobación de regresión con 21 casos (`dmvk selftest`).

## Casos de uso

- Moderación de salidas matemáticas de un LLM: un agente propone una identidad generada por el modelo y DMVK devuelve `EXACT`, `CONDITIONAL` o `REFUTED`; el sistema solo muestra al usuario resultados con veredicto del núcleo y descarta el resto.
- Tutores de matemáticas y evaluación automática: corregir simplificaciones de estudiantes detectando casos de dominio, por ejemplo `(x²-1)/(x-1) = x+1` como `CONDITIONAL` en lugar de correcta.
- Documentación científica asistida: generar certificados LaTeX (`dmvk latex` o `dmvk_cert_latex`) para anexos de demostración de identidades trigonométricas, integrales y desarrollos de Taylor.
- Cálculo de ingeniería con trazabilidad: comprobar derivadas, gradientes y Hessianos de una función objetivo y guardar la cadena de auditoría como evidencia reproducible en una tubería de CI.
- Verificación de fórmulas físicas y dimensionales: filtrar expresiones antes de incorporarlas a simulatorios o materiales docentes mediante `dmvk_dimensions`.
- Cumplimiento y pruebas reproducibles: uso de `dmvk verify --no-lean` y `dmvk batch claims.txt --json` para pruebas de aceptación en un entorno concreto donde no se dispone de Lean.
- Integración en agentes vía MCP: registrar el servidor HTTP en un cliente MCP (el ejemplo usa el despliegue de ModelScope con cabecera `Authorization: Bearer`) para que el agente consulte capacidad y honestidad antes de formular proposiciones.
- Seguridad y no repudio: consulta independiente de la cadena de auditoría para confirmar que un veredicto no fue alterado tras su emisión (`dmvk check cert.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una batería de aceptación propia de 21 casos (`dmvk selftest`) que cubre trampas de dominio, resultados falsificados y entradas ilegales, sin cifras de rendimiento ni comparaciones frente a sistemas de referencia.

## Requisitos de hardware

- GPU: no requiere ninguna. El núcleo está escrito en Rust y la documentación declara explícitamente "sin GPU".
- CPU y memoria: no disponibles; no se publican cifras de consumo.
- Comprobación Lean 4: requiere una instalación local de Lean 4.37.1 con Mathlib y capacidades de compilación a través de Lake; la documentación indica que Mathlib 4.37.1 estaba instalada en la máquina de desarrollo y que se comprueba mediante una importación real.
- Despliegue: binario de línea de comandos (`dmvk verify`, `batch`, `selftest`, `ledger`, `spec`, `check`, `latex`, `serve`, `mcp`), servidor MCP por stdio y por HTTP en `POST /mcp`, servidor HTTP local con `DMVK_BIND` (por defecto `127.0.0.1`) y variable `PORT`, y contenedor Docker (puerto 7860) para el espacio de ModelScope.
- Límite conocido de despliegue: la imagen del espacio de ModelScope no incluye Lean ni Mathlib por tamaño, por lo que en línea el veredicto degrada a `EXACT`, `CONDITIONAL`, `REFUTED`, `UNKNOWN` o `INVALID` y nunca se emite `PROVEN` falsamente.
- Latencia y rendimiento: no disponibles.

## Comparativa con modelos similares

| Sistema | Naturaleza | Verificación formal independiente | Exposición a agentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DMVK 0.2.0 | Núcleo de cálculo simbólico en Rust, sin dependencias | Sí, opcional con Lean 4.37.1 y Mathlib; estado `PROVEN` solo si el kernel compila | MCP con 13 herramientas (stdio y HTTP) | No disponible | Hugging Face `xuanxixuelian/dmvk` y espacio de ModelScope |
| SymPy | Biblioteca de matemática simbólica en Python | No incluye comprobador formal; tampoco certificados de auditoría con cadena de hashes | No dispone de servidor MCP propio documentado aquí | No disponible en esta ficha | Ampliamente disponible |
| Lean 4 con Mathlib | Asistente de demostración y biblioteca formal | Es la referencia formal empleada por DMVK | No disponible en esta ficha | No disponible en esta ficha | Ampliamente disponible |
| Coq / Rocq | Asistente de demostración formal | Verificación formal nativa | No disponible en esta ficha | No disponible en esta ficha | Ampliamente disponible |

La comparación con los sistemas anteriores se ofrece solo como referencia de categoría: no se han publicado en la documentación disponible mediciones comparativas entre DMVK y esas herramientas.

## Limitaciones y advertencias

- La documentación advierte de que el objetivo es una frontera de confianza auditable y demostrable, no que el software esté libre de errores.
- No se indica licencia en los metadatos de Hugging Face ni en la model card; no puede asumirse uso comercial sin confirmación del autor.
- No se especifican idiomas soportados ni se documenta un etiquetado de pipeline; la ficha de Hugging Face no declara tipo de modelo ni tarea, por lo que clientes que intenten cargarlo como modelo de lenguaje fallarán.
- Cobertura sintáctica acotada: la gramática admite tipos `Real`, `Int` y `Nat`, las relaciones `=`, `==`, `!=`, `<`, `<=`, `>`, `>=`, las constantes `pi` y `e` y una lista cerrada de funciones (`sin`, `cos`, `tan`, `cot`, `sec`, `csc`, `exp`, `ln`, `log`, `log10`, `sqrt`, `abs`, `asin`, `acos`, `atan`, `sinh`, `cosh`, `tanh`, `pow`, `min`, `max`); las expresiones fuera de ese alcance pueden devolver `INVALID` o `UNKNOWN`.
- `UNKNOWN` no es una demostración: la propia documentación insiste en que no encontrar contraejemplo no equivale a que el enunciado se cumpla.
- La verificación con Lean solo está disponible si el entorno local tiene Mathlib y las estrategias se habilitan al compilar `import Mathlib` correctamente; en el espacio de ModelScope se degrada y no habría `PROVEN`.
- La capa web (`/trace` y `proof_explorer.html`) no demuestra por sí misma las transformaciones matemáticas ni autentica el origen de las trazas: solo comprueba la estructura y la cadena de hashes de un JSON importado.
- El límite de lote en `dmvk_verify_batch` es de 50 proposiciones, lo que condiciona el rendimiento en verificaciones masivas.
- La documentación menciona el acceso al dominio de ModelScope con restricciones: `.ms.show` devuelve 403 con `curl` por defecto y requiere cabecera de navegador o el dominio `api-inference` con token.
- Riesgo de seguridad: no hay herramienta MCP que permita borrar o modificar el registro de auditoría, pero tampoco se detallan mecanismos de control de acceso en el servidor HTTP local más allá de la variable `DMVK_BIND`.

## Enlaces

- Hugging Face: https://huggingface.co/xuanxixuelian/dmvk
- Espacio de ModelScope: https://www.modelscope.cn/studios/xuanxixue/dmvk
- Aplicación desplegada: https://xuanxixue-dmvk.ms.show
- Dominio de API para scripts: https://studio-xuanxixue-dmvk.api-inference.modelscope.net
- Documentación de despliegue en el repositorio: `deploy/studio/` (según la model card)
- Ejemplo de configuración MCP: `mcp-config.example.json` (según la model card)
- Lean 4: https://lean-lang.org (referencia de la versión 4.37.1 citada; no incluida como enlace en la model card)
