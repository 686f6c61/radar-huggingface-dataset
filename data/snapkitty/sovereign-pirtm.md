# Snapkitty/sovereign-pirtm

## Resumen

`Snapkitty/sovereign-pirtm` no es un modelo de lenguaje, sino un repositorio alojado en Hugging Face que contiene el nucleo de un compilador escrito en C++20 para el ecosistema SnapKitty. El autor, Snapkitty, lo describe como un "compiler core" con un dialecto MLIR propio (PIRTM), un functor de multiplicidad con exponentes racionales, recibos de contractividad mediante SHA-256, una capa de control denominada "sedona spine", un puente FFI hacia Lean 4 para verificacion de pruebas y generacion de codigo hacia LLVM IR y WebAssembly. La relevancia es, por tanto, la de una herramienta de infraestructura de compilacion, no la de un modelo generativo.

El repositorio no incluye pesos, tokenizador, configuracion de transformer ni artefactos de inferencia. Sus etiquetas (`quantum-computing`, `c++`, `mlir`) apuntan a un proyecto de investigacion en compiladores y verificacion formal, no a un modelo de IA. Cualquier evaluacion como modelo de lenguaje carece de sentido con los datos disponibles: no hay parametros, no hay contexto, no hay benchmarks y no hay pipeline declarado.

Esta ficha se redacta igualmente con la estructura solicitada, indicando de forma explicita "no disponible" en todos los campos propios de un modelo de IA que no aparecen en la informacion proporcionada, y describiendo con rigor lo que el repositorio si contiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo de IA; compilador C++20 con dialecto MLIR (PIRTM) y lowering a LLVM IR / WebAssembly |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (segun metadatos de Hugging Face); la model card menciona ademas una "Sovereign Source" en `SOVEREIGN.md` |
| Formato de pesos | no disponible (el repositorio contiene codigo fuente, no pesos) |

## Arquitectura y entrenamiento

El pipeline descrito en la model card parte de un lenguaje fuente propio (SnapKitty / PIRTM DSL), pasa por un lexer/parser (Antlr4 o escrito a mano) y se materializa en el dialecto MLIR `pirtm`, con operaciones como `operator_atom`, `binary_add`, `binary_sub`, `binary_mul`, `binary_div`, `constant`, `yield`, `return`, `stratum_boundary` y `successor`. Sobre ese dialecto se aplican tres componentes: un functor de multiplicidad que calcula `p^m` con `m` en `Q` (Rational64), un modulo de contractividad que emite recibos criptograficos SHA-256 encadenados en un arbol de Merkle y un validador de admisibilidad por etapas.

La parte baja del pipeline incluye la "sedona spine" (aplicacion de cierres FFI con cruce unico, guardas RAII y etiquetas de fase), el control "zeno-finton" con una funcion de ganancia de decaimiento exponencial `κ(t) = κ₀ · e^(-αt)`, un puente FFI hacia Lean 4 para verificar pruebas y, finalmente, el lowering de MLIR a LLVM IR y WebAssembly. No hay informacion sobre datos de entrenamiento, tokens, RLHF, DPO ni innovaciones propias de modelos generativos, porque el artefacto no es un modelo entrenado.

## Capacidades

- Compilacion de un DSL propio (SnapKitty / PIRTM) a traves de un dialecto MLIR personalizado.
- Aritmetica con exponentes racionales mediante el functor de multiplicidad (`p^m`, `m ∈ Q`).
- Emision de recibos criptograficos SHA-256 con encadenamiento tipo Merkle para trazabilidad de transformaciones.
- Validacion de admisibilidad de AST con generacion de recibos de rechazo.
- Aplicacion de cierres FFI con garantias de cruce unico y guardas RAII.
- Verificacion de pruebas formales mediante puente FFI a Lean 4.
- Generacion de codigo a LLVM IR y WebAssembly.
- No dispone de generacion de texto, razonamiento, codigo generativo, vision, audio, tool calling ni capacidades multilingues.

## Casos de uso

- Investigacion en compiladores verificables: el dialecto PIRTM y el puente a Lean 4 permiten experimentar con pipelines en los que cada transformacion deja un recibo SHA-256 auditable.
- Prototipado de lenguajes con semantica de contractividad: util para disenar DSLs donde las funciones deban demostrar propiedades de contraccion antes de compilar.
- Ensenanza de MLIR: el repositorio sirve como ejemplo completo de dialecto propio, lowering y codegen a WebAssembly.
- Verificacion formal en entornos academicos: la integracion con Lean 4 permite conectar pruebas mecanizadas con un compilador real.
- Experimentos de control con decaimiento exponencial: la funcion `κ(t) = κ₀ · e^(-αt)` puede estudiarse como mecanismo de ganancia en sistemas de control embebidos.
- Distribucion en navegador: el lowering a WebAssembly abre la puerta a ejecutar el DSL compilado en entornos web sin backend nativo.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, analisis de documentos ni ninguna tarea de inferencia de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen metricas de MMLU, HumanEval, GSM8K ni de rendimiento de compilacion (tiempos de lowering, tamano de binarios o throughput de codegen) en la model card ni en los metadatos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, no hay pesos ni inferencia neuronal.
- GPU recomendadas: no aplica; el proyecto es un compilador C++20 que se ejecuta en CPU.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: compilacion nativa con LLVM 17 y toolchain C++20; salida adicional a WebAssembly para ejecucion en navegador o runtimes WASM.
- Latencia y throughput: no disponibles; no se publican mediciones de compilacion.

## Comparativa con modelos similares

No disponible. No se conocen modelos de IA comparables porque el artefacto no es un modelo. Como referencia de categoria, podria compararse con otros proyectos de dialectos MLIR personalizados o con compiladores verificados (por ejemplo, iniciativas basadas en Lean o Coq), pero la informacion proporcionada no incluye datos de rendimiento ni de madurez que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: no genera texto, no razona y no responde a prompts.
- La model card esta truncada en el bloque del functor de multiplicidad, por lo que la descripcion tecnica esta incompleta.
- Existe ambiguedad de licencia: los metadatos de Hugging Face indican AGPL-3.0, mientras que la model card muestra una insignia "Sovereign Source" que remite a `SOVEREIGN.md`; conviene revisar ese fichero antes de cualquier uso comercial.
- El proyecto tiene cero descargas y cero likes, y fue creado en septiembre de 2026 con actualizacion en octubre de 2026; no hay evidencia de adopcion ni de mantenimiento comunitario.
- No se publican pruebas, benchmarks ni ejemplos de extremo a extremo mas alla de fragmentos de MLIR.
- Riesgo de alucinacion: no aplica al no ser un modelo generativo; el riesgo relevante es de documentacion incompleta o contradictoria.
- Para produccion, la ausencia de versionado de releases, de tests y de una licencia inequivoca son caveats importantes.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-pirtm
- Repositorio GitHub citado en la model card: https://github.com/SNAPKITTYWEST/sovereign-pirtm
- LLVM: https://llvm.org/
- Estandar C++: https://isocpp.org/
- Fichero de licencia mencionado: `SOVEREIGN.md` (en el repositorio, sin URL directa en la informacion disponible)
