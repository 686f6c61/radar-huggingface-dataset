# Snapkitty/sovereign-agc

## Resumen

Sovereign AGC es un repositorio publicado en Hugging Face por el usuario Snapkitty que, según su model card, contiene una reconstrucción completa del Apollo Guidance Computer (AGC) implementada desde cero en varios lenguajes de programación de alto nivel: R, Fortran 2018, Ada/SPARK, Idris 2, APL, Lean 4 y OpenQASM 3.0. No se trata de un modelo de lenguaje ni de una red neuronal: no hay pesos, no hay arquitectura transformer y no hay parámetros entrenados. Es un artefacto de software que reimplementa los sistemas matemáticos del ordenador de navegación del programa Apolo a partir de fuentes primarias documentadas.

El contenido abarca mecánica orbital en R (2.350 líneas según la model card), un intérprete del AGC en Fortran 2018 (1.431 líneas), verificación formal en Ada/SPARK y Lean 4, tipos dependientes en Idris 2, un dispatcher interpretativo en APL y circuitos cuánticos en OpenQASM. La model card atribuye distintas partes a diferentes sistemas de IA (Kimi, Gemini, Grok, Nova Parr) bajo dirección humana, y afirma que las partes más difíciles fueron escritas por el autor.

Es relevante únicamente como curiosidad técnica o como material de estudio de ingeniería de software verificado y de mecánica orbital, no como modelo de IA. Cualquier evaluación como modelo de lenguaje carece de sentido: no hay pipeline declarado, no hay idiomas soportados, no hay benchmarks y las descargas y likes son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; no es un modelo de IA. Repositorio de código con implementaciones en R, Fortran 2018, Ada/SPARK, Idris 2, APL, Lean 4 y OpenQASM 3.0 |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | Sovereign Source License v1.0 (etiquetada como "other"); componentes adicionales bajo Apache 2.0 (matemáticas) y MIT (pruebas) según los badges de la model card |
| Formato de pesos | No aplica (código fuente, no pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El repositorio reimplementa el AGC, un ordenador de 1969 con 4.096 palabras de memoria borrable y 36.864 palabras de core rope, aritmética de complemento a uno de 15 bits sin hardware de coma flotante, aproximaciones polinómicas minimax para funciones trascendentes y un controlador de actitud en plano de fases escrito a mano. Según la model card, las implementaciones se basan en fuentes primarias: el proyecto Virtual AGC, el libro de Battin sobre matemáticas de astrodinámica, las versiones Luminary 099 y Colossus 249 del software de vuelo, y las tablas de coeficientes del polinomio de Hastings.

Los componentes descritos incluyen un módulo de símbolos de ensamblador con constantes del AGC (máscara de palabra 0x7FFF, bit de signo 0x4000, cero positivo y cero negativo), una ALU de complemento a uno con end-around carry, mecánica orbital en R con solver de Kepler con Newton y bisección salvaguardados, elementos equinocciales modificados (MEE), integrador RK4, armónicos esféricos gravitatorios completos, matriz de transición de estado y propagación de covarianzas, además de un integrador simpléctico de Forest-Ruth de cuarto orden y una formulación de desviación de Encke con RK4. La model card afirma verificación formal en Lean 4 sin sorry y en Ada/SPARK con contratos ghost, pero no se aportan pruebas independientes de estas afirmaciones.

## Capacidades

- No es un modelo de lenguaje: no genera texto, no razona, no responde a prompts.
- Implementación de mecánica orbital: solver de Kepler universal, conversión entre elementos cartesianos, keplerianos y MEE, propagación con J2, J3 y J4, gravedad por armónicos esféricos y propagación de matrices de covarianza.
- Emulación aritmética del AGC: suma en complemento a uno con doble plegado de acarreo, convenciones de cero negativo y máscaras de 15 bits en Fortran 2018.
- Verificación formal: contratos en Ada/SPARK y demostraciones en Lean 4 según la model card.
- Tipos dependientes en Idris 2 sin `believe_me` ni agujeros, según la model card.
- Dispatcher interpretativo en APL y máquina de estados de ignición de seis programas en la tabla Janet de BURNBABY.
- Extensión cuántica: circuito de ignición en OpenQASM 3.0.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento, al no ser un modelo.

## Casos de uso

- Estudio de mecánica orbital: el código en R sirve para reproducir propagaciones de Kepler, conversiones de elementos y modelos de gravedad con armónicos esféricos en cursos o investigación preliminar, con citas a la literatura astrodinámica.
- Referencia para implementar aritmética de complemento a uno: el módulo Fortran 2018 con end-around carry y doble plegado es útil para quien necesite emular hardware histórico o aritmética de 15 bits en un lenguaje moderno.
- Material didáctico sobre verificación formal: los ejemplos en Ada/SPARK y Lean 4 pueden usarse para ilustrar contratos ghost y pruebas sin sorry, siempre que el lector valide de forma independiente que compilan y verifican.
- Reconstrucción histórica del software Apolo: útil para investigadores interesados en Luminary 099 y Colossus 249 que quieran comparar una reimplementación en alto nivel con el código original del AGC.
- Ejercicio de ingeniería multi-lenguaje: el repositorio documenta cómo se repartió el trabajo entre distintos sistemas de IA y un humano, lo que puede servir como caso de estudio de flujos de trabajo asistidos por IA.
- Exploración de integradores simplécticos: el integrador de Forest-Ruth de cuarto orden y la formulación de Encke pueden reutilizarse en prototipos de dinámica orbital, previa validación numérica.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna tarea de inferencia lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de rendimiento, comparaciones numéricas con el AGC original ni resultados de verificación reproducibles.

## Requisitos de hardware

- No requiere GPU ni VRAM: no hay inferencia de red neuronal.
- Para ejecutar el código en R se necesita un intérprete de R y las dependencias que declare el repositorio; no se especifican en la información disponible.
- Para el código Fortran 2018 se necesita un compilador compatible con Fortran 2018; no se detalla cuál.
- Para Ada/SPARK se requiere GNAT con soporte de SPARK; para Lean 4, la toolchain de Lean; para Idris 2, el compilador de Idris 2; para APL, un intérprete como Dyalog; para OpenQASM, un simulador o SDK compatible.
- Cabe en cualquier ordenador de consumo; el coste computacional depende de los tamaños de propagación (número de satélites, pasos de integración), no de pesos de modelo.
- Opciones de despliegue: ejecución local de scripts y compilación de módulos; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Lenguajes | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sovereign AGC | Reimplementación del AGC y mecánica orbital | R, Fortran, Ada/SPARK, Idris 2, APL, Lean 4, OpenQASM | Sovereign Source v1.0, con partes Apache 2.0 y MIT | Hugging Face y GitHub |
| Virtual AGC | Emulador y software original del AGC | C, ensamblador | Código abierto (según el proyecto) | Público en la web del proyecto |
| Modelos de lenguaje (cualquiera) | Red neuronal generativa | No aplica | Variable | Hugging Face |

La comparación con modelos de lenguaje no procede. Frente al proyecto Virtual AGC, que la propia model card cita como fuente, Sovereign AGC se presenta como una reimplementación desde cero en lenguajes de alto nivel, no como un emulador; no se dispone de una comparación de fidelidad numérica entre ambos.

## Limitaciones y advertencias

- No es un modelo de IA: evaluarlo como modelo de lenguaje, comparar parámetros o medir benchmarks carece de sentido.
- Las afirmaciones de la model card (verificación en Lean 4 sin sorry, SPARK verificado, Idris 2 sin agujeros, exactitud de las tablas de coeficientes) no están respaldadas por artefactos de verificación ni resultados reproducibles en la información disponible.
- La licencia Sovereign Source v1.0 es una licencia propietaria no estándar; antes de cualquier uso comercial debe revisarse el fichero LICENSE, y las partes Apache 2.0 y MIT solo cubren los componentes indicados en los badges.
- El repositorio tiene cero descargas y cero likes, sin pipeline declarado ni idiomas indicados; no hay evidencia de revisión por la comunidad.
- La model card atribuye partes del código a sistemas de IA comerciales; la calidad, corrección y originalidad de esas partes no están verificadas de forma independiente.
- Riesgo de errores numéricos en los integradores y en la aritmética emulada si no se contrastan con el AGC original o con efemérides de referencia; no se aportan tests ni tolerancias.
- No hay garantía de mantenimiento, soporte ni compatibilidad con versiones futuras de los compiladores e intérpretes citados.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-agc
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/sovereign-agc
- Licencia: https://huggingface.co/Snapkitty/sovereign-agc/blob/main/LICENSE
- Licencia de componentes matemáticos (Apache 2.0): https://huggingface.co/Snapkitty/sovereign-agc/blob/main/LICENSE-MATH
- Licencia de pruebas (MIT): https://huggingface.co/Snapkitty/sovereign-agc/blob/main/LICENSE-PROOFS
- Proyecto Virtual AGC (fuente citada): no disponible en la información proporcionada
