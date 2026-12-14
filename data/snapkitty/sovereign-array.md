# Snapkitty/sovereign-array

## Resumen

Sovereign Array no es un modelo de lenguaje neuronal, sino un artefacto publicado en Hugging Face bajo el pipeline `text-generation` que contiene una especificación formal en Lean 4 y una implementación en C++ de una capa de computación de arrays con semántica verificada. Lo desarrolla el usuario Snapkitty (repositorio GitHub SNAPKITTYWEST/sovereign-array) y se presenta como un "lenguaje de arrays" derivado de una revisión arquitectónica de la propuesta Unimath Array, conservando los isomorfismos válidos con teoría de tipos dependientes y descartando lo que el autor denomina "conflaciones fatales" (Abjad, raíz digital, magia NP, univalence como sustituto de SIMD).

El artefacto incluye módulos Lean 4 (`Array.lean`, `Broadcast.lean`, `Softmax.lean`, `NandAttention.lean`, `SimplexNorm.lean`) con teoremas que afirman cero `sorry`, y una implementación C++ (`sovereign_array.cpp`) con pruebas de `pmap2`, softmax, broadcasting, compuerta NAND y atención. La relevancia es limitada y muy específica: sirve como material de estudio sobre semántica denotacional de arrays en teoría de tipos dependientes y sobre verificación formal de kernels, no como modelo generativo.

No se dispone de información sobre arquitectura de red neuronal, parámetros, contexto ni datos de entrenamiento porque el artefacto no es un modelo entrenado. Cualquier evaluación como modelo de lenguaje debe considerar esta naturaleza híbrida y los tags del repositorio (`custom`, `code`, `formal-verification`, `lean4`, `python`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; especificación formal en Lean 4 (v4.19) más implementación C++ de kernels de arrays (pmap2, broadcast, softmax, NAND attention) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en (inglés, según metadatos de la model card) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible; el repositorio contiene código fuente Lean 4 (`.lean`), C++ (`.cpp`, `.h`) y CMake, no pesos |

## Arquitectura y entrenamiento

El artefacto se organiza en capas: una especificación en Lean 4 que modela arrays como funciones dependientes `I → α` con `I : Type` finito, el broadcasting como pullback a lo largo de una proyección `π : J → I`, las operaciones vectorizadas como `Π`-mapas puntuales y la igualdad de arrays mediante extensionalidad funcional. El módulo `SimplexNorm.lean` corrige tres errores de categoría de la propuesta previa: sustituye la integral `∫ dx` sobre `ZMod 9` por `Finset.sum`, reemplaza el colímite homotópico por un `faceCentroid` exacto sobre el soporte del símplex y aclara que la suma de Riemann equivale a softmax con temperatura, sin ganancia asintótica.

El kernel se implementa en C++ con CMake y pruebas (`sovarr_test`, 7 comprobaciones) y el autor menciona como objetivo compilar los `Π`-mapas a kernels SIMD/GPU mediante Futhark, Accelerate o MLIR, con verificación de refinamiento entre kernel rápido y kernel de especificación. No hay datos de entrenamiento, tokens, RLHF ni DPO porque no existe un proceso de entrenamiento de modelo. La innovación declarada es la verificación formal de kernels de arrays y la separación entre principio lógico (univalence) y efecto computacional (SIMD).

## Capacidades

- Especificación formal en Lean 4 de arrays, broadcasting, softmax y atención NAND con teoremas declarados sin `sorry`.
- Implementación C++ de `pmap2`, broadcasting, softmax y `nand_attention`, con pruebas unitarias.
- Modelado de broadcasting como pullback y de operaciones vectorizadas como `Π`-mapas.
- Geometría exacta del símplex mediante `faceCentroid` y puente formal entre softmax uniforme y centroide de cara.
- Extracción de circuitos NAND universales orientada a ASIC/FPGA según la hoja de ruta del autor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: no es un modelo generativo.
- Capacidades multilingües: no disponibles; el material está en inglés.

## Casos de uso

- Estudio de semántica denotacional de arrays: usar los módulos Lean para comprender cómo se modelan shapes, indexado y broadcasting en teoría de tipos dependientes, con teoremas comprobables en Lean 4.
- Verificación de kernels numéricos: emplear la separación especificación/kernel para probar equivalencia entre una implementación rápida y una referencia, útil en equipos que ya usan Lean o métodos formales.
- Docencia de métodos formales aplicados a computación científica: los ejemplos de softmax y centroide de cara sirven para ilustrar errores de categoría comunes (integrar sobre tipos discretos, confundir relajación LP con IP).
- Prototipado de kernels de atención: la especificación de `NandAttention` puede servir como referencia para experimentos de extracción de circuitos, aunque sin rendimiento medido.
- Evaluación crítica de propuestas de "lenguajes de arrays" alternativos: el README documenta explícitamente qué afirmaciones se rechazan y por qué, lo que resulta útil como checklist de revisión.
- Integración en pipelines C++ existentes: la cabecera `sovereign_array.h` y CMake permiten compilar y ejecutar las pruebas en entornos con MinGW o toolchains estándar, como base para experimentos acotados.
- Referencia para investigación en verificación de operadores de normalización: el módulo `SimplexNorm.lean` documenta formalmente la relación entre softmax y distribuciones uniformes sobre caras del símplex.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README solo menciona que las pruebas C++ pasan 7 de 7 comprobaciones y que la build de Lean verifica "zero-sorry array kernel"; no hay métricas de latencia, throughput ni comparación con modelos o kernels de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni modelo neuronal.
- GPU recomendadas: no aplica para el artefacto actual; la hoja de ruta menciona compilación a SIMD/GPU vía Futhark, Accelerate o MLIR, sin implementación publicada.
- Cabe en cualquier equipo capaz de compilar C++ y Lean 4; no requiere GPU.
- Opciones de despliegue: compilación local con CMake (`cmake -S . -B build`, `cmake --build build`) y `lake build` para Lean 4 v4.19. No hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Criterio | Sovereign Array | Modelos de lenguaje pequeños (p. ej. variantes de 1-3B) | Librerías de arrays verificadas (p. ej. Futhark, Lean mathlib) |
|---|---|---|---|
| Naturaleza | Especificación formal + kernels C++ | Red neuronal entrenada | Lenguaje/kernel con verificación parcial |
| Parámetros | no aplica | Miles de millones | no aplica |
| Contexto | no aplica | Miles de tokens | no aplica |
| Licencia | AGPL-3.0 | Varía (MIT, Apache, etc.) | Varía |
| Disponibilidad | Repositorio GitHub y Hugging Face, 0 descargas | Amplia | Amplia en ecosistemas académicos |
| Rendimiento medido | No publicado | Benchmarks públicos | Depende del proyecto |

La comparación con modelos de lenguaje no es significativa porque el artefacto no genera texto; se incluye únicamente para contextualizar la etiqueta `text-generation` del repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: la etiqueta `text-generation` y el pipeline asociado pueden inducir a error; no genera texto ni responde a prompts.
- El README contiene afirmaciones de verificación ("zero sorry") que no se han auditado de forma independiente; el propio autor reconoce un stub aritmético pendiente en `SimplexNorm.lean`.
- No hay pesos, tokenizador ni configuración de inferencia; cualquier intento de cargarlo con `transformers` o similares fallará.
- La licencia AGPL-3.0 impone obligaciones fuertes de copyleft para uso en red y distribución; revisar compatibilidad antes de integrarlo en productos propietarios.
- Documentación y comentarios solo en inglés; no hay soporte declarado de otros idiomas.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o revisión por terceros; madurez y mantenimiento no verificables.
- Riesgo de sobreinterpretación: las afirmaciones sobre NP, univalence y SIMD deben leerse con cautela; el propio README corrige conflaciones previas, lo que sugiere que la propuesta original contenía errores.
- No apto para producción como componente de IA; su valor es educativo y de investigación en métodos formales.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-array
- GitHub: https://github.com/SNAPKITTYWEST/sovereign-array
- Referencias internas mencionadas en la model card: Paper I (HuntingtonAlg), Paper II (Simplex/Softmax), Paper III (NAND Attention); no se proporcionan URL directas en la información disponible.
