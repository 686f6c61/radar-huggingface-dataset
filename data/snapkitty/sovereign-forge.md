# Snapkitty/sovereign-forge

## Resumen

Sovereign Forge es un kernel de verificación escrito en C99 que comprueba testigos (witnesses) de álgebra lineal mediante aritmética entera exacta de 64 bits con detección explícita de desbordamiento. Lo desarrolla el usuario Snapkitty y se publica en Hugging Face bajo licencia Business Source License 1.1. No es un modelo de lenguaje: es una pieza de infraestructura de verificación formal que recalcula el invariante definitorio de una operación en lugar de confiar en el solver que produjo la respuesta.

El kernel cubre tres obligaciones de verificación: inversa de matriz (A × X = I), solución de sistema lineal (A × x = b) y mínimos cuadrados (Aᵀ(Ax − b) = 0). Devuelve códigos de estado deterministas (PASS, FAIL, OVERFLOW, además de errores de forma, entrada nula, fallo de asignación y límites de dimensiones u operaciones). La superficie de auditoría es reducida, en torno a 2.000 líneas de núcleo verificador, y el proyecto acompaña el código C con pruebas en Lean 4.

Su relevancia actual reside en el nicho de verificación reproducible: resultados exactos sin tolerancia en coma flotante, builds reproducibles y un conjunto de pruebas (77+ pasando, limpio bajo ASan/UBSan) orientado a pipelines donde la confianza en el solver no es aceptable. La ficha se limita a lo declarado en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel de verificación en C99 (no es un modelo neuronal); núcleo verificador de ~2.000 líneas |
| Parametros totales | no disponible (no aplica: no es un modelo de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Business Source License 1.1 (busl-1.1) |
| Formato de pesos | no disponible (no aplica; se distribuye código fuente C y pruebas Lean 4) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: Sovereign Forge es un verificador determinista. El núcleo recalcula el invariante de la obligación declarada usando aritmética int64 con multiplicación, suma y resta comprobadas; el desbordamiento se detecta y se reporta con un código propio (VER_OVERFLOW) en lugar de envolverse silenciosamente. La API expone tres funciones principales (`sov_verify_inv`, `sov_verify_sol`, `sov_verify_lstsq`) que reciben arreglos de enteros y dimensiones, y devuelven un enum `VerifyResult` con ocho estados posibles.

El proyecto incorpora pruebas formales en Lean 4: ocho teoremas de máquina de pila (seguridad de pila, determinismo, preservación de tipos, más cinco sobre desbordamiento, cotas y corrección) y, según la model card, 15 teoremas en total sin términos `sorry`. También declara teoremas de refinamiento C (RefinesInv, RefinesSol), codificación canónica CBOR (RFC 8949), hashing determinista Blake3 y no falsificabilidad de firmas Ed25519. La suite de pruebas se reparte en conformidad (11/11), adversariales (31/31), typecheck (12/12), certificados (10/10) y recibos (8/8), con builds reproducibles bit a bit y arnés libFuzzer.

## Capacidades

- Verificación exacta de inversa de matriz contra el invariante A × X = I.
- Verificación de solución de sistema lineal contra A × x = b.
- Verificación de mínimos cuadrados contra la condición normal Aᵀ(Ax − b) = 0.
- Detección explícita de desbordamiento aritmético con código de error separado.
- Códigos de estado deterministas: misma entrada produce siempre la misma salida.
- Comprobación de formas y dimensiones, entradas nulas, fallos de asignación y presupuestos de operaciones.
- Asignación segura con comprobaciones de desbordamiento.
- Serialización de certificados en CBOR canónico (fase 5, en desarrollo).
- Recibos firmados con Ed25519 y encadenamiento WORM sobre registro append-only (fase 5, con capa de integración añadida).
- Pruebas formales en Lean 4 del modelo de máquina de pila.
- No incluye tool calling, razonamiento multi-paso generativo, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Auditoría de resultados numéricos en pipelines científicos: antes de aceptar la salida de un solver de álgebra lineal, se pasa el testigo por `sov_verify_sol` y se descarta cualquier resultado que devuelva FAIL u OVERFLOW, evitando propagar errores de coma flotante.
- Verificación de regresiones en bibliotecas de álgebra lineal: integrar el kernel en CI para comprobar que las rutas de resolución siguen produciendo soluciones que satisfacen el invariante exacto sobre conjuntos de matrices de prueba.
- Sistemas con requisitos de determinismo: entornos donde la reproducibilidad bit a bit es obligatoria (builds reproducibles, resultados auditables) se benefician de códigos de estado estables y aritmética entera sin tolerancias.
- Generación de recibos de auditoría: con la capa de recibos Ed25519 y WORM, sellar el resultado de cada verificación en un registro append-only firmado para trazabilidad posterior.
- Validación de certificados entre sistemas: emitir certificados CBOR canónicos (RFC 8949) que un tercero pueda verificar de forma independiente sin confiar en el emisor original.
- Docencia e investigación en verificación formal: usar el kernel como ejemplo compacto de refinamiento C a Lean 4, con especificaciones congeladas de semántica de instrucciones, reglas de tipos y política de verificación.
- Componente de una cadena de confianza mayor: actuar como frontera de verificación dentro de una infraestructura que añada pruebas de integridad del runtime y del transporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara métricas de calidad interna: 77+ pruebas pasando, limpio bajo ASan/UBSan, 15 teoremas Lean 4 sin `sorry`, builds reproducibles y arnés libFuzzer sin fallos. No hay cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM: no aplica; no es un modelo neuronal y no requiere GPU para inferencia.
- CPU: cualquier procesador capaz de ejecutar C99; el núcleo es de ~2.000 líneas y opera sobre enteros de 64 bits.
- Memoria: proporcional al tamaño de las matrices de entrada y a los presupuestos de operaciones configurados; no se publican cifras concretas.
- GPU recomendadas: no aplica.
- Cabe en hardware de consumo: sí, al ser código C estándar sin dependencias de aceleradores.
- Despliegue: compilación con `make -f netlister/Makefile.sov`; no hay integraciones declaradas con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada alternativas comparables de la misma categoría (kernels de verificación exacta de testigos de álgebra lineal en C con pruebas Lean 4).

## Limitaciones y advertencias

- No verifica la fiabilidad del solver, la integridad del runtime, la seguridad de la capa de transporte ni la originalidad de los artefactos almacenados; esas garantías corresponden a infraestructura de nivel superior.
- Solo cubre tres clases de obligaciones (inversa, solución y mínimos cuadrados); otras propiedades algebraicas quedan fuera de alcance.
- La aritmética es entera de 64 bits: entradas que desborden se reportan como OVERFLOW en lugar de resolverse, lo que puede requerir reformulación del problema.
- Existen límites de dimensiones y presupuestos de operaciones (VER_DIMS_EXCEEDED, VER_OPS_EXCEEDED) que restringen el tamaño de los problemas verificables.
- Parte del proyecto (ejecución tipada de pila, certificados CBOR canónicos, encadenamiento WORM) figura como en desarrollo, no como disponible.
- La licencia Business Source License 1.1 no es de código abierto pleno: restringe el uso comercial según los términos del archivo LICENSE, que deben revisarse antes de cualquier despliegue en producción.
- El repositorio en Hugging Face registra 0 descargas y 0 likes, y no declara idiomas soportados; el soporte y la madurez del proyecto no están avalados por una comunidad amplia.
- No se han publicado benchmarks externos ni auditorías independientes en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-forge
- Licencia: https://huggingface.co/Snapkitty/sovereign-forge/blob/main/LICENSE
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-forge
- Guía de usuario: docs/USER_GUIDE.md (en el repositorio)
- Documentación para desarrolladores: docs/DEVELOPER.md (en el repositorio)
- Seguridad: docs/SECURITY.md (en el repositorio)
- Arquitectura: docs/ARCHITECTURE.md (en el repositorio)
- Especificaciones congeladas: spec/instruction-semantics.md, spec/type-rules.md, spec/verification-policy.md, spec/proof-certificate.schema.json (en el repositorio)
- Pruebas Lean 4: proofs/lean4/Sovereign/StackMachine.lean (en el repositorio)
