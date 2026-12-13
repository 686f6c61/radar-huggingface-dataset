# Snapkitty/pure-validity

## Resumen

Pure-validity es un motor de verificación formal autocontenido publicado por el desarrollador Snapkitty bajo el identificador `Snapkitty/pure-validity`. Aunque aloja su código en Hugging Face, no se trata de un modelo de lenguaje neuronal: es un proyecto de software que implementa un compilador para un lenguaje fuente minimalista (archivos `.nf`), un solucionador SAT basado en DPLL con aprendizaje de cláusulas (CDCL) y un backend que emite certificados de resolución verificables por un kernel de confianza de aproximadamente 80 líneas de código.

El principio de diseño central es la separación entre búsqueda y decisión: el solucionador, complejo y potencialmente defectuoso, propone pruebas, mientras que el kernel, deliberadamente pequeño y auditable, las acepta o rechaza. Esta arquitectura sigue la tradición de los sistemas LCF y de los kernels de demostración tipo HOL, pero aplicada a lógica proposicional codificada sobre la puerta NAND como único primitivo.

La relevancia del proyecto radica en su enfoque pedagógico y de ingeniería: demuestra cómo construir una cadena de confianza completa desde la sintaxis fuente hasta el certificado de prueba sin depender de Z3, Lean, Coq ni ninguna biblioteca de resolución SMT externa. El núcleo está escrito en Haskell, el backend en Fortran y sus únicas dependencias son contenedores estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Compilador + solucionador SAT (DPLL/CDCL) + kernel verificador de resolución |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (código fuente Haskell y Fortran) |

## Arquitectura y entrenamiento

El sistema se organiza en cinco etapas encadenadas. Un lexer y un parser (`Language/Lexer.hs`, `Language/Parser.hs`) transforman el texto fuente en un AST de módulo con sentencias. Un elaborador (`Language/Elaborator.hs`) convierte ese AST en una representación intermedia booleana basada exclusivamente en árboles NAND, resolviendo nombres e inlineando aplicaciones de funciones. A continuación, una transformación de Tseitin (`SAT/CNF.hs`) traduce la fórmula booleana a forma normal conjuntiva introduciendo variables auxiliares para preservar la equisatisfacibilidad. Sobre esa CNF opera el solucionador CDCL, que genera una traza de resolución. Finalmente, el kernel verifica cada paso de resolución de forma independiente.

El lenguaje fuente `.nf` admite únicamente NAND como primitiva, con construcciones para definir circuitos (`def`), enunciar propiedades (`prove`), verificar sin nombrar (`assert`), constantes booleanas, comentarios de línea y declaración de módulo. La cadena de herramientas se compila con Cabal y se ejecuta sobre archivos de ejemplo como `examples/gates.nf`, que verifica 16 propiedades derivadas de las puertas NOT, AND, OR y XOR construidas a partir de NAND.

No se dispone de información sobre datos de entrenamiento, ajuste fino, RLHF ni DPO, dado que no es un modelo entrenado. La innovación técnica destacable es la separación estricta entre solucionador y kernel: un fallo en el solucionador produce un fallo seguro (no se encuentra prueba), mientras que un fallo en el kernel produciría una aceptación indebida de validez, que los autores identifican como el único riesgo real de inconsistencia.

## Capacidades

- Verificación formal de propiedades proposicionales expresadas sobre circuitos NAND.
- Elaboración de definiciones de circuitos booleanos con resolución de nombres e inlineado.
- Transformación de fórmulas booleanas a CNF mediante transformación de Tseitin.
- Búsqueda de pruebas con solucionador SAT CDCL (aprendizaje de cláusulas, propagación unitaria, backtracking, reinicios y ordenación de decisiones).
- Emisión de certificados de resolución verificables de forma independiente.
- Verificación de certificados por un kernel de confianza de aproximadamente 80 líneas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso neuronal, capacidades multilingües ni modo de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Docencia de verificación formal: el proyecto sirve para ilustrar en un curso la cadena completa desde sintaxis fuente hasta certificado verificado, con un kernel lo bastante pequeño como para ser auditado en una sesión.
- Auditoría de kernels de confianza: investigadores pueden estudiar las 80 líneas del kernel para evaluar el modelo de confianza LCF aplicado a lógica proposicional.
- Prototipado de lenguajes de verificación: el lenguaje `.nf` y su elaborador sirven como base para experimentar con nuevas construcciones o primitivas antes de migrar a sistemas más grandes.
- Generación de benchmarks educativos: el conjunto de 16 propiedades de `gates.nf` puede usarse como prueba de humo para validar instalaciones de la cadena Cabal.
- Estudio comparativo de solucionadores SAT: el CDCL integrado permite experimentar con heurísticas de decisión y reinicio sin dependencias externas.
- Integración en pipelines de investigación sobre certificados: el formato de resolución emitido puede alimentar verificadores independientes o servir de referencia para implementaciones en otros lenguajes.
- Análisis de seguridad de software crítico a pequeña escala: verificación de propiedades de circuitos booleanos elementales donde se requiera una cadena de confianza mínima y auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta que la suite de ejemplo `examples/gates.nf` verifica 16 de 16 propiedades, y que el proyecto cuenta con 20 tests en estado passing.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo neuronal.
- GPU recomendadas: no aplica; la ejecución es en CPU.
- Cabe en cualquier equipo consumer: el binario compilado con Cabal y sus dependencias de contenedores estándar no requieren aceleración por hardware.
- Opciones de despliegue: compilación con Cabal (`cabal build`, `cabal run pure-validity -- examples/gates.nf`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; dependen del tamaño de la fórmula CNF y del comportamiento del solucionador CDCL.

## Comparativa con modelos similares

| Sistema | Tipo | Dependencias | Kernel de confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pure-validity | Verificador proposicional con SAT CDCL | Solo contenedores (Haskell/Fortran) | ~80 LOC | AGPL-3.0 | Hugging Face + GitHub |
| Z3 | Solucionador SMT | Biblioteca C++ extensa | No aplica (no produce certificados verificables por defecto) | MIT | GitHub |
| Lean 4 | Asistente de pruebas dependiente de tipos | Ecosistema Mathlib | Kernel pequeño pero complejo | Apache-2.0 | GitHub |
| Coq/Rocq | Asistente de pruebas | Ecosistema amplio | Kernel de confianza | LGPL-2.1 | GitHub |

La comparación es aproximada: Pure-validity opera solo en lógica proposicional, mientras que Z3, Lean y Coq cubren lógica de primer orden o teorías dependientes de tipos. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales; cualquier expectativa de uso como LLM es incorrecta.
- El alcance lógico se limita a lógica proposicional codificada sobre NAND; no soporta cuantificadores, teorías aritméticas ni tipos dependientes.
- La licencia AGPL-3.0 impone obligaciones de copyleft fuerte: el uso en servicios en red puede exigir la publicación del código fuente derivado; revisar compatibilidad antes de uso comercial.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face, sin comunidad documentada ni soporte oficial; la madurez y el mantenimiento a largo plazo no están garantizados.
- No hay información publicada sobre sesgos, alucinación o limitaciones idiomáticas porque no aplica a un modelo neuronal; el riesgo relevante es un fallo en el kernel que acepte pruebas inválidas.
- El backend en Fortran y el núcleo en Haskell implican una cadena de compilación específica; la portabilidad a otros entornos no está documentada.
- No se especifican límites de tamaño de fórmula ni tiempos de resolución; fórmulas CNF grandes pueden agotar recursos o no terminar en tiempo razonable.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/pure-validity
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/pure-validity
- Ejemplo de puertas lógicas: `examples/gates.nf` dentro del repositorio
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
