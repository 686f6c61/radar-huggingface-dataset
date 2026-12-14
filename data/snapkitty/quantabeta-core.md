# Snapkitty/quantabeta-core

## Resumen

QuantaBeta Core es un proyecto publicado en Hugging Face por el usuario Snapkitty que se presenta como un pipeline de finanzas cuantitativas "soberano y determinista" para la minería de factores alfa. No es un modelo de lenguaje: la model card describe una arquitectura por capas que combina álgebra simbólica de características en Rust con aritmética racional exacta, búsqueda de invariantes aritméticos verificados con LiquidHaskell, y validación formal en Lean 4 sin `sorry`. El repositorio tiene un tamaño de 0.0 GB y cero descargas, lo que indica que no contiene pesos ni artefactos de modelo descargables en el momento de la consulta.

La tesis central del autor es que el alfa de mercado es estructura aritmética y no patrón estadístico, y que las congruencias de particiones de Ramanujan, los valores propios de operadores de Hecke y las identidades de Rogers-Ramanujan funcionan como filtros ejecutables sobre series de retornos. El pipeline prohíbe explícitamente el uso de `f64` en todas sus capas y sustituye la aritmética IEEE 754 por racionales de precisión arbitraria de GMP y redondeo dirigido de MPFR, con el objetivo de obtener resultados idénticos a nivel de bit en cualquier máquina.

La relevancia actual del proyecto es discutible: se trata de una propuesta metodológica y de ingeniería de software con verificación formal, no de un modelo entrenado con parámetros, contexto o capacidades de generación. La información disponible no incluye arquitectura de red neuronal, número de parámetros, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline por capas: Rust (`rug::Rational`), Haskell (LiquidHaskell), Lean 4; no es una red neuronal |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | sovereign-source-license (BSL con transición a AGPL-3.0 el 2029-01-01, según los badges de la model card) |
| Formato de pesos | no disponible; el repositorio ocupa 0.0 GB y no contiene pesos |

## Arquitectura y entrenamiento

La model card describe seis capas numeradas, de las cuales solo se detallan parcialmente la capa 1 (álgebra simbólica de características con `rug::Rational` sobre GMP), la capa 2 (búsqueda de invariantes aritméticos con LiquidHaskell), la capa 5 (validación formal en Lean 4 sin `sorry`) y la capa 6 (registro de factores sellado en WORM). No hay información sobre las capas 3 y 4 en el material proporcionado. El flujo declarado sustituye el bucle "agente LLM de investigación → generación de código → backtest" por "búsqueda de invariantes aritméticos → código con prueba adjunta → factores formalmente validados".

No existe entrenamiento en el sentido habitual: no se mencionan tokens, composición de dataset, RLHF, DPO ni ajuste alguno. La innovación técnica declarada es la invariante aritmética de no usar coma flotante, con tipos concretos por tipo de cálculo: `rug::Rational` para características de series de retornos, `rug::Integer` para contabilidad de PnL, `rug::Float` con redondeo dirigido `Round::Down`/`Round::Up` de MPFR para entropía, intervalos racionales `[L, U]` para el ratio de Sharpe y `SymLog2 { coeff: Rational, base: Integer }` para entropía simbólica sin evaluación. El autor afirma que la misma entrada produce salida idéntica a nivel de bit en cualquier máquina.

## Capacidades

- Ejecución de filtros aritméticos sobre series de retornos basados en congruencias de particiones de Ramanujan, en concreto `p(5k+4) ≡ 0 (mod 5)` y `p(7k+5) ≡ 0 (mod 7)`, verificados contra OEIS A000041 según la model card.
- Cálculo de una medida de volatilidad basada en entropía de particiones: `Σ p(fᵢ)/p(window)` sobre frecuencias de buckets de retorno.
- Correlación cruzada mediante operadores de Hecke, `⟨T_n(series_A), series_B⟩`, con el límite de Deligne `|a_p(f)| ≤ 2p^((k-1)/2)` aplicado como filtro duro de rechazo.
- Selección de factores mediante la identidad de Rogers-Ramanujan y el invariante `RamanujanCong(5, 4)`.
- Contabilidad exacta de PnL con enteros GMP y cálculo de Sharpe como intervalo racional con cotas exactas.
- Sellado WORM de factores aceptados y validación formal de criterios de aceptación como teoremas en Lean 4.
- No se declaran capacidades de generación de texto, razonamiento general, código, matemáticas conversacionales, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación de factores cuantitativos: el pipeline permitiría generar y filtrar candidatos de factores sobre series de retornos históricos usando congruencias de particiones como criba aritmética, con la ventaja de que cada candidato rechazado lo es por una razón estructural y no por un umbral estadístico ajustado a mano.
- Auditoría de reproducibilidad en backtesting: al prohibir `f64` y usar racionales GMP, dos equipos con distinto hardware podrían replicar un backtest y obtener resultados idénticos a nivel de bit, lo que facilita la revisión independiente de resultados.
- Verificación formal de criterios de aceptación: un equipo de riesgo podría exigir que cada factor aceptado venga acompañado de una prueba en Lean 4 sin `sorry`, de modo que el criterio de aceptación sea un teorema comprobable por máquina y no una convención documental.
- Registro de linaje de factores: la capa WORM permitiría sellar cada factor aceptado con su procedencia, útil en entornos regulados donde se exige trazabilidad inmutable de las señales usadas en producción.
- Análisis de estructura entre instrumentos: la correlación cruzada con operadores de Hecke se usaría para detectar relaciones no obvias entre series de retornos que compartan una forma modular subyacente, como filtro previo a la construcción de carteras.
- Formación e investigación matemática aplicada: el código de verificación de congruencias y del límite de Deligne serviría como material didáctico o de validación para quienes estudien teoría de particiones y formas modulares con implementaciones ejecutables.
- Evaluación de pipelines alternativos: un equipo que ya opere un bucle de agente LLM podría usar QuantaBeta como referencia conceptual para separar la fase de generación de hipótesis de la fase de validación formal, aunque la integración real requeriría trabajo de ingeniería no documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni modelo neuronal que cargar.
- GPU recomendadas: no disponibles; la model card no menciona requisitos de GPU.
- Cabe en GPU de consumo: no aplica en el sentido de inferencia de modelo; el coste vendría determinado por la compilación y ejecución de código Rust, Haskell y Lean 4, no por memoria de GPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el proyecto se describe como pipeline compilado con dependencias de GMP y MPFR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. QuantaBeta Core no es un modelo de lenguaje ni un modelo entrenado, por lo que no existe una categoría de modelos comparables en parámetros, contexto o rendimiento. Como referencia de pipelines de verificación formal en finanzas cuantitativas, la información proporcionada no incluye alternativas con las que establecer una comparación.

## Limitaciones y advertencias

- El repositorio tiene 0.0 GB y cero descargas; no hay evidencia de que contenga código ejecutable, pesos o artefactos utilizables en el momento de la consulta.
- La model card contiene afirmaciones matemáticas y financieras extraordinarias, como que el alfa de mercado es estructura aritmética, que no están respaldadas por benchmarks, validación externa ni resultados reproducibles en la información disponible.
- No se documentan datos de entrenamiento, evaluación ni comparación con estrategias cuantitativas estándar, por lo que no es posible verificar la eficacia predictiva declarada.
- La licencia "sovereign-source-license" es personalizada y remite a un fichero LICENSE del repositorio; los badges indican BSL con transición a AGPL-3.0 el 2029-01-01, pero las condiciones exactas de uso comercial no se detallan en el material proporcionado y deben revisarse antes de cualquier uso en producción.
- La prohibición de coma flotante es una decisión de diseño con coste computacional potencialmente alto en aritmética racional de precisión arbitraria; no se documentan cifras de rendimiento que permitan evaluar su viabilidad a escala.
- No se declaran idiomas soportados, sesgos, tasas de alucinación ni limitaciones de contexto porque el artefacto no es un modelo generativo; cualquier expectativa en ese sentido es un malentendido sobre la naturaleza del proyecto.
- El proyecto se presenta con un tono de marketing intenso y referencias a premios y publicaciones externas; conviene tratar esas afirmaciones como no verificadas hasta contar con revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/quantabeta-core
- Licencia: https://huggingface.co/Snapkitty/quantabeta-core/blob/main/LICENSE
- Referencia citada en la model card (Zenodo): https://doi.org/10.5281/zenodo.21727363
