# Snapkitty/ai-free

## Resumen

UniversalWord, publicado en Hugging Face bajo el identificador `Snapkitty/ai-free`, no es un modelo de lenguaje en el sentido convencional: es un repositorio de código fuente en Lean 4 que implementa un compilador verificado formalmente. Desarrollado por el autor Snapkitty como parte de su "October 2026 drop", el proyecto toma tres lenguajes fuente (Forth, un subconjunto de BCPL y un estilo Wolfram para cálculo escalar y matricial) y los traduce a un lenguaje intermedio común llamado Universal Word IR, centrado en la semántica de la palabra de máquina de ancho fijo.

El repositorio contiene 201 archivos `.lean` que cubren desde la semántica de referencia de cada lenguaje fuente hasta emisores de código para siete máquinas objetivo: x86-64, AArch64, RISC-V, WebAssembly y tres perfiles de microcontrolador bare-metal (RV32, ARM Cortex-M3 y ARM Cortex-M0). Cada etapa del pipeline (frontend, IR, backend, certificados de profundidad de pila) cuenta con módulos Lean que establecen propiedades formales, lo que lo convierte en un artefacto de verificación formal más que en un modelo generativo.

Es relevante para investigadores en compiladores verificados y verificación formal con Lean 4, no para tareas de inferencia de lenguaje natural. No dispone de pesos, tokenizador ni pipeline de generación: la etiqueta de licencia `parr-source-license-no-ai-training-1.0` prohíbe explícitamente el entrenamiento de IA con este material.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de código fuente en Lean 4; compilador verificado, no red neuronal) |
| Parametros totales | No disponible (no es un modelo con parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (el codigo y la documentacion estan en ingles) |
| Licencia | `parr-source-license-no-ai-training-1.0` (licencia "other", prohibe entrenamiento de IA) |
| Formato de pesos | No aplica (archivos `.lean`; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado. El repositorio es un compilador formalizado en Lean 4 con un pipeline en varias etapas: frontends para Forth, BCPL y Wolfram que producen Universal Word IR; un modelo de máquina autoritativo en `WordDialect.Machine`; fragmentos de control de flujo verificados y componibles en `WordIR.Frag`; y backends separados para x86-64, AArch64, RISC-V, WebAssembly, RV32, Cortex-M3 y Cortex-M0. Cada backend incluye su propio modelo de ISA (`X86.Lower`, `A64.Isa`, `RV.Isa`, `CM.Isa`, `RV32.Emit`, etc.) y secuencias de emisión con guardas.

La innovación técnica destacable es la cobertura de pruebas de corrección extremo a extremo sobre siete objetivos, incluidos tres microcontroladores sin sistema operativo, con certificados de profundidad de pila (`WordDialect.Depth`) y un arnés de 32 bits (`backend/common/Harness32.lean`). El proyecto incluye además un script de CI (`scripts/check_inventory.sh`) que falla si algún archivo `.lean` carece de parada en el atlas o si una parada enlaza a un archivo inexistente. No hay datos de entrenamiento, RLHF ni DPO porque no existe fase de entrenamiento.

## Capacidades

- Traducción verificada de programas Forth (definiciones, variables, comentarios, recursión, bucles) a IR y a código máquina de siete objetivos.
- Traducción de un subconjunto de BCPL con expresiones de palabra, indirección, asignación y sentencias.
- Cálculo escalar y matricial estilo Wolfram con ejemplos concretos de producto de matrices y sus ingredientes formales.
- Emisión de ensamblador nativo para x86-64, AArch64, RISC-V y WebAssembly.
- Emisión para microcontroladores bare-metal RV32, ARM Cortex-M3 (Thumb-2) y Cortex-M0, incluida una rutina de división por resta restauradora para el M0 (que carece de instrucción de división).
- Composición de fragmentos de control de flujo verificados con pruebas de corrección reutilizables.
- Certificados de profundidad de pila para el dialecto de palabras.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso generativo ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en compiladores verificados: usar los módulos de `WordIR.Frag` y `WordDialect.Machine` como base para estudiar composición de pruebas de corrección en Lean 4.
- Enseñanza de verificación formal: el atlas numerado con una parada por archivo `.lean` sirve como recorrido guiado para cursos de semántica de lenguajes y pruebas asistidas.
- Desarrollo de backends para arquitecturas sin flags de condición: el modelo RISC-V (`RV.Isa`) ilustra el patrón compare-and-branch aplicable a otras ISAs.
- Portar código a microcontroladores: los perfiles RV32, Cortex-M3 y Cortex-M0 con runtime bare-metal (UART y dispositivo de prueba) sirven de referencia para llevar IR a placas sin sistema operativo.
- Verificación de rutinas aritméticas en hardware limitado: la división por resta restauradora del Cortex-M0 (`CM0.Divide`) es un ejemplo reutilizable para ISAs sin división.
- Auditoría de pipelines de compilación: el script `check_inventory.sh` y las fronteras de confianza documentadas permiten auditar la coherencia entre etapas de un compilador.
- Referencia para implementaciones de Forth y BCPL: los frontends (`Forth.Parse`, `BCPL.Semantics`) documentan gramáticas y semánticas operativas formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de rendimiento de ejecución, latencia ni throughput, dado que no es un modelo de inferencia.

## Requisitos de hardware

- No requiere GPU ni VRAM: es un repositorio de código fuente.
- Para compilar y verificar los archivos `.lean` se necesita una instalación de Lean 4 (toolchain de Lean/Mathlib) y CPU; el coste depende del número de módulos compilados.
- Para ejecutar los emisores y arneses de comparación se requiere un entorno de compilación nativo (x86-64, AArch64, RISC-V, WebAssembly) o emuladores/simuladores de las arquitecturas objetivo.
- Para los perfiles de microcontrolador (RV32, Cortex-M3, Cortex-M0) se necesita hardware real o simulador; el repositorio referencia `docs/HARDWARE.md` para ejecución en placas.
- Opciones de despliegue: no aplica (no hay vLLM, llama.cpp, Ollama ni TGI); el despliegue consiste en clonar el repositorio y compilar con Lean 4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Objetivos | Verificación formal | Licencia |
|---|---|---|---|---|
| UniversalWord (`Snapkitty/ai-free`) | Compilador verificado en Lean 4 | 7 (x86-64, AArch64, RISC-V, Wasm, RV32, Cortex-M3, Cortex-M0) | Sí, en Lean 4 | `parr-source-license-no-ai-training-1.0` |
| CompCert | Compilador verificado en Coq | x86, ARM, RISC-V, PowerPC | Sí, en Coq | Licencia propia no comercial |
| CakeML | Compilador verificado en HOL4 | x86-64, ARM, RISC-V | Sí, en HOL4 | BSD-style |

La comparación es cualitativa: no se dispone de métricas de rendimiento comparables en la información proporcionada. UniversalWord se distingue por cubrir objetivos bare-metal de 32 bits y por su licencia que prohíbe el entrenamiento de IA.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no puede usarse para inferencia de NLP.
- La licencia `parr-source-license-no-ai-training-1.0` prohíbe explícitamente el uso del material para entrenar sistemas de IA; es necesario revisar el texto completo en el enlace de licencia antes de cualquier uso.
- El repositorio está en inglés; no hay documentación ni soporte en castellano.
- El proyecto se describe como parte de un "drop" de octubre de 2026 y presenta 0 descargas y 0 likes, lo que sugiere ausencia de validación por la comunidad.
- El inventario de 201 archivos `.lean` se amplió desde una encuesta inicial de 81; puede haber módulos con cobertura de pruebas desigual.
- Las fronteras de confianza del compilador están documentadas pero no se han auditado de forma independiente en la información disponible.
- No hay datos de sesgos, alucinación ni comportamiento en producción porque no aplica a un compilador.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/ai-free
- Repositorio GitHub (espejo): https://github.com/SNAPKITTYAGENT9NOVA/ai-free
- Commit del espejo: `25c8330`
- Encuesta original de `master`: https://github.com/snapkittyagent9nova/ai-free/tree/93d6d84fe80d3b7f333e31324b35ba27a964b9cc
- Licencia: https://huggingface.co/Snapkitty/ai-free/blob/main/License
- Game plan: `docs/GAME_PLAN.md` (en el repositorio)
- Próximos pasos: `NEXT_STEPS.md` (en el repositorio)
- Documentación de hardware: `docs/HARDWARE.md` (en el repositorio)
- Script de inventario: `scripts/check_inventory.sh` (en el repositorio)
