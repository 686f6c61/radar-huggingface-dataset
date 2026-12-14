# Snapkitty/sovereign-multiplicity

## Resumen

sovereign-multiplicity es una biblioteca de C++20 publicada por el usuario Snapkitty (SnapKitty Collective LLC) en Hugging Face. A pesar de estar alojada en un repositorio de modelos, no se trata de un modelo de lenguaje: es un functor de multiplicidad que implementa exponenciación con exponente racional sobre enteros de 64 bits, detección de desbordamiento y cálculo de raíces n-ésimas mediante búsqueda binaria. El paquete incluye el tipo `Rational64 { p: i64, q: i64 }` con reducción automática por algoritmo de Euclides.

El objetivo declarado es proporcionar aritmética determinista y segura frente a overflow dentro del ecosistema SnapKitty, con un conjunto de invariantes explícitos: determinismo, ausencia de recursión y forma canónica de los racionales. La relevancia práctica es acotada: se trata de una utilidad matemática de propósito específico, no de un sistema de IA generativa, y no ofrece capacidades de texto, código, visión ni razonamiento.

La ficha de Hugging Face registra cero descargas y cero likes, licencia AGPL-3.0 con opción de licencia comercial propietaria, y etiquetas de verificación formal y C++. No se dispone de información sobre arquitectura de red neuronal, parámetros, contexto ni datos de entrenamiento, porque el artefacto no es un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Biblioteca de C++20; functor aritmético (no es una red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; el código y la documentación están en inglés) |
| Licencia | AGPL-3.0, con licencia comercial propietaria alternativa de SnapKitty Collective LLC |
| Formato de pesos | no disponible (código fuente C++ y binarios compilados con CMake; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El componente central es la clase `Multiplicity`, que recibe una base `uint64` y un exponente `Rational64(p/q)` y devuelve un resultado `uint64` junto con un indicador booleano de overflow. El flujo interno reduce la fracción mediante el máximo común divisor (algoritmo de Euclides), distingue el caso de exponente entero (exponenciación binaria en O(log n)), aplica búsqueda binaria con refinamiento de Newton para raíces n-ésimas y ejecuta una comprobación de ancho de bits antes de calcular para anticipar desbordamientos. Los exponentes negativos se resuelven como `1 / base^(p/q)` con división entera, de modo que `2^(-1)` devuelve 0.

No existe entrenamiento, dataset, RLHF ni ajuste alguno: el artefacto es código determinista escrito a mano. Las invariantes declaradas son determinismo (misma entrada, misma salida), seguridad frente a overflow, forma canónica de los racionales y ausencia total de recursión. La model card incluye un diagrama ASCII del pipeline y una tabla de detalles de implementación, pero no documenta benchmarks de rendimiento ni comparaciones con bibliotecas aritméticas consolidadas.

## Capacidades

- Exponenciación entera de base `uint64` con exponente racional `p/q` y reducción automática de la fracción.
- Cálculo de raíces cuadradas, cúbicas y n-ésimas mediante búsqueda binaria con refinamiento de Newton.
- Detección de desbordamiento previa al cálculo mediante análisis de ancho de bits, devolviendo un flag booleano en lugar de un resultado corrupto.
- Manejo de exponentes negativos con división entera (truncamiento hacia cero).
- Interfaz de línea de comandos de demostración: `./multiplicity 27 1/3` imprime `27^(1/3) = 3`.
- Suite de pruebas con 8 casos declarados como correctos, ejecutable con `--verbose`.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Aritmética de precisión en pipelines de verificación formal: el functor puede integrarse como primitiva en comprobadores que necesiten elevar enteros a potencias racionales con garantía de no desbordamiento, usando el flag `overflow` para descartar ramas inválidas.
- Cálculo de raíces en algoritmos numéricos embebidos: sistemas con requisitos de determinismo estricto (por ejemplo, control industrial o simulación reproducible) pueden usar la raíz n-ésima por búsqueda binaria en lugar de funciones de coma flotante dependientes de la plataforma.
- Normalización de ratios y escalados: la reducción canónica de `Rational64` sirve para mantener ratios exactos en cálculos de conversión de unidades o escalado de magnitudes sin acumular error de redondeo.
- Sustituto seguro de `pow` en código C++ crítico: en lugar de confiar en el comportamiento indefinido del desbordamiento de enteros, el llamador recibe un booleano explícito y puede gestionar el error.
- Docencia y ejemplos de aritmética exacta: el binario de demostración y los tests sirven como material didáctico para ilustrar exponenciación binaria, gcd y búsqueda de raíces.
- Componente de build en proyectos CMake: se integra mediante `cmake .. && make -j$(nproc)` en proyectos que ya usen C++20 y necesiten una dependencia pequeña y auditable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara 8 tests superados y las complejidades algorítmicas teóricas (exponenciación binaria O(log n), búsqueda binaria para raíces), sin cifras de latencia ni throughput.

## Requisitos de hardware

- VRAM: no aplica; es una biblioteca de CPU sin aceleración por GPU.
- GPU recomendadas: ninguna; no hay soporte CUDA, ROCm ni Metal documentado.
- GPU de consumo: irrelevante para este artefacto.
- Despliegue: compilación con CMake y un compilador compatible con C++20 (GCC, Clang o MSVC). No hay integración con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del tamaño de los operandos y del hardware, sin cifras publicadas.

## Comparativa con modelos similares

| Aspecto | sovereign-multiplicity | Boost.Multiprecision | GMP (GNU MP) | std::pow (enteros) |
|---|---|---|---|---|
| Tipo de artefacto | Biblioteca C++20 específica | Biblioteca C++ header-only | Biblioteca C/C++ de precisión arbitraria | Función de la biblioteca estándar |
| Exponente racional | Sí, `Rational64` | Sí, vía adaptadores | Sí, con funciones `mpq` | No (solo coma flotante) |
| Detección de overflow | Explícita, previa al cálculo | Depende del tipo | Precisión arbitraria (no aplica) | Comportamiento indefinido en enteros |
| Licencia | AGPL-3.0 + comercial | Boost Software License | LGPLv3 / GPLv2 | Estándar C++ |
| Madurez y adopción | 0 descargas, 0 likes | Ampliamente adoptada | Estándar de facto | Universal |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no procesa lenguaje natural ni imágenes. Cualquier expectativa de uso como LLM es incorrecta.
- Precisión limitada a `uint64` (y `i64` en el numerador y denominador del racional); no hay precisión arbitraria.
- Los exponentes negativos se truncan a cero por división entera, lo que puede sorprender a quien espere aritmética racional exacta.
- La licencia AGPL-3.0 impone obligaciones de compartición de código fuente, incluido el uso en red; el uso comercial propietario requiere una licencia de pago de SnapKitty Collective LLC.
- Proyecto sin adopción verificable (cero descargas y cero likes en el momento de la consulta), sin auditoría externa ni historial público de incidencias.
- Ausencia de benchmarks frente a alternativas consolidadas como GMP o Boost.Multiprecision, por lo que no hay evidencia publicada de corrección más allá de los 8 tests declarados.
- El repositorio mezcla metadatos de Hugging Face propios de un modelo con el contenido real de una biblioteca, lo que puede inducir a error en pipelines automatizados de descubrimiento de modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-multiplicity
- Repositorio fuente: https://github.com/SNAPKITTYWEST/sovereign-multiplicity
- Contacto para licencia comercial: A.parr@belespritdaccord.uk
- Estándar C++20: https://isocpp.org/
