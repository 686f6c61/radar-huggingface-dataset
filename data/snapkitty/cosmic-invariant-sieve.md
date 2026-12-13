# Snapkitty/cosmic-invariant-sieve

## Resumen

Cosmic Invariant Sieve es un proyecto publicado en Hugging Face por el usuario Snapkitty que se presenta como una infraestructura de verificación formal para código generado por agentes, no como un modelo de lenguaje. El repositorio combina etiquetas de verificación formal, Lean 4 y Python, y describe un pipeline de diez puertas ("gates") que evalúa parches de código mediante demostración matemática en Isabelle/HOL, evaluación de políticas con ASP/Clingo, análisis estructural en Julia y una comprobación adversaria basada en INTERCAL. La idea central es que ningún binario se produce si el código fuente no supera todas las comprobaciones.

El proyecto se autodenomina "compilador con forma de aduana" para código generado por agentes y aplica una política explícita de "sin prueba, sin SAT, sin cadena de préstamos, sin binario". La model card incluye un teorema de corrección con esquema de demostración, una descripción de arquitectura en forma de diagrama de flujo y referencias a documentación adicional en un repositorio de GitHub externo.

No se dispone de información sobre parámetros, arquitectura de red neuronal, contexto, datos de entrenamiento ni pesos. El repositorio no contiene descargas ni interacciones, y la licencia es una licencia propia denominada "sovereign-source-license", lo que limita sustancialmente su evaluación y reutilización. Esta ficha documenta lo que el autor declara, señalando de forma explícita los datos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el proyecto describe un pipeline de verificación, no una arquitectura de red neuronal) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sovereign-source-license (licencia propia; enlace en el repositorio) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La documentación describe una arquitectura de procesamiento por etapas, no un transformer ni un modelo generativo. La entrada, descrita como LaTeX, modelo de código fuente o código generado por agentes, se normaliza a una representación intermedia canónica. A continuación se ejecutan diez puertas secuenciales: análisis sintáctico a IR canónico; compilación de invariantes matemáticos en Isabelle/HOL; comprobación de presencia de tokens de invariante; evaluación de políticas en mundo cerrado con ASP/Clingo; análisis estructural en Julia de estabilidad de tipos, propiedad de recursos, ámbitos de préstamo y efectos declarados; compilación de una comprobación adversaria en INTERCAL; y verificación de que el artefacto nativo de Julia coincide con el hash del fuente. Cualquier fallo en una puerta provoca congelación del fuente, cuarentena, emisión de un recibo y bloqueo de la fusión.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque el proyecto no declara ser un modelo entrenado. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La única innovación declarada es el uso de una "cadena de préstamos" (borrow chain) codificada como suma de comprobación impuesta por el compilador, junto con un recibo que sella la ruta exacta de la prueba. El teorema de corrección se presenta con un esquema de demostración basado en un operador de consecuencia monótono, pero no se aporta una formalización completa verificable en el material disponible.

## Capacidades

- Verificación formal de invariantes matemáticos mediante Isabelle/HOL, según la documentación del proyecto.
- Evaluación de políticas en mundo cerrado con ASP/Clingo, orientada a comprobar condiciones de admisibilidad.
- Análisis estructural de código en Julia: estabilidad de tipos, propiedad de recursos, ámbitos de préstamo y efectos declarados.
- Comprobación adversaria de integridad mediante un programa INTERCAL que actúa como disparador de seguridad.
- Emisión de recibos de verificación y bloqueo de la producción de binarios cuando falla alguna puerta.
- Integración declarada con flujos de agentes generadores de código, con política de código de agente documentada.
- No se declaran capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Verificación de parches en integración continua: el pipeline puede insertarse como etapa obligatoria antes de fusionar cambios, de modo que un parche que no supere Isabelle/HOL o ASP/Clingo quede en cuarentena y no produzca artefacto.
- Auditoría de código generado por agentes: dado que la política exige prueba formal y análisis de préstamos, el sistema serviría para revisar automáticamente salidas de agentes antes de su despliegue.
- Cumplimiento de invariantes en sistemas críticos: en entornos con requisitos de corrección matemática, las puertas de Isabelle/HOL permiten documentar que cada invariante se ha demostrado, no solo testeado.
- Control de acceso a la compilación: la política de "sin prueba, sin binario" permite usar el pipeline como puerta de seguridad que impide generar artefactos ejecutables a partir de fuentes no verificadas.
- Análisis de propiedad y préstamos en código Julia: las puertas 5 a 8 permiten detectar usos de memoria, efectos no declarados y violaciones de ámbitos de préstamo antes de compilar.
- Trazabilidad y auditoría con recibos: la emisión de un recibo que sella la ruta de prueba facilita la reconstrucción posterior de por qué un parche fue aceptado o rechazado.
- Investigación en verificación formal aplicada: el proyecto puede servir como banco de pruebas para combinar Isabelle/HOL, ASP y análisis estático en un único flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de datos sobre VRAM, GPU recomendadas ni latencia, porque el proyecto no declara ser un modelo de inferencia neuronal.
- El despliegue descrito depende de Isabelle/HOL, ASP/Clingo, Julia e INTERCAL, además de un repositorio Git y un flujo de compilación; no se especifican requisitos de CPU, memoria ni almacenamiento.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de modelo que servir.
- No se indica si cabe en GPU de consumo; la pregunta no aplica al pipeline descrito.

## Comparativa con modelos similares

| Proyecto | Tipo | Verificación formal | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmic Invariant Sieve | Pipeline de verificación de código | Declarada (Isabelle/HOL, ASP, Julia, INTERCAL) | sovereign-source-license | Repositorio de Hugging Face sin descargas |
| Lean 4 | Asistente de demostración | Sí, núcleo de demostración | Apache 2.0 | Ampliamente disponible |
| Coq/Rocq | Asistente de demostración | Sí, núcleo de demostración | LGPL 2.1 | Ampliamente disponible |
| Kani (Rust) | Verificación de modelos | Sí, bounded model checking | Apache 2.0 / MIT | Disponible en GitHub |

La comparación es aproximada: los tres proyectos alternativos son herramientas de verificación establecidas y documentadas públicamente, mientras que Cosmic Invariant Sieve se presenta como un pipeline integrador cuya implementación no se ha podido evaluar con los datos disponibles.

## Limitaciones y advertencias

- No se dispone de pesos, código de instalación reproducible ni resultados de pruebas independientes en la información proporcionada.
- La licencia "sovereign-source-license" es una licencia propia; no se han podido verificar sus términos de uso comercial, redistribución ni modificación a partir de los datos disponibles.
- El teorema de corrección se presenta con un esquema de demostración, no con una formalización completa verificable en el material consultado.
- El uso de INTERCAL como mecanismo de seguridad es una elección inusual y no se documenta su robustez frente a adversarios reales.
- No hay información sobre sesgos, alucinación o limitaciones de idioma, porque el proyecto no declara ser un modelo de lenguaje.
- El repositorio no registra descargas ni interacciones, lo que impide inferir adopción o validación por parte de la comunidad.
- La documentación remite a rutas relativas (`docs/ARCHITECTURE.md`, `docs/BORROW_CHAIN.md`, `docs/AGENT_CODE_POLICY.md`) que no se han podido verificar en el material disponible.
- No se debe asumir que el pipeline es production-ready sin una auditoría independiente del código y de la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/cosmic-invariant-sieve
- Repositorio en GitHub: https://github.com/SNAPKITTYWEST/cosmic-invariant-sieve
- Licencia: https://huggingface.co/Snapkitty/cosmic-invariant-sieve/blob/main/LICENSE
- Documentación de arquitectura: docs/ARCHITECTURE.md (ruta relativa en el repositorio)
- Documentación de cadena de préstamos: docs/BORROW_CHAIN.md (ruta relativa en el repositorio)
- Política de código de agentes: docs/AGENT_CODE_POLICY.md (ruta relativa en el repositorio)
