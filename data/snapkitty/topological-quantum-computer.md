# Snapkitty/topological-quantum-computer

## Resumen

Topological Quantum Computer: Fibonacci Anyon Model es un paquete de investigacion staged publicado en Hugging Face por el usuario Snapkitty (Ahmad Ali Parr). No es un modelo de lenguaje ni una red neuronal: es un marco de formalizacion matematica y simulacion para computacion cuantica topologica basada en la categoria de anyones de Fibonacci (teoria de Chern-Simons SU(2)_3), conectado a un compilador de oraculos reversibles denominado Q-Lambda y a un backend de estimacion de recursos. El repositorio combina pruebas formales en Lean 4, implementaciones en Python y cuatro fases de experimentos de validacion.

La pregunta central que aborda el proyecto es si un ordenador cuantico topologico de anyones de Fibonacci ofrece ventaja practica para criptoanalisis de estilo SHA. La respuesta que el propio autor documenta es negativa: la busqueda generica de preimagenes de SHA no obtiene ventaja mas alla de la aceleracion de raiz cuadrada tipo Grover, y los costes de compilacion de trenzas, coherencia y correccion de errores dominan mucho antes de que el ataque sea relevante. El resultado negativo se presenta explicitamente como la contribucion del trabajo.

El paquete declara estado de "staged research release" en version v1.0.1, con licencia triple (BSL-1.1 / AGPL-3.0 / MPL-2.0) bajo el nombre snapkitty-tri-license. No dispone de descargas ni likes en el momento de la consulta, y no se ha publicado ninguna model card con especificaciones de parametros, contexto o cuantizacion, ya que no corresponde a la categoria de modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (no es un modelo neuronal); marco de formalizacion y simulacion de computacion cuantica topologica con anyones de Fibonacci |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | snapkitty-tri-license (BSL-1.1 / AGPL-3.0 / MPL-2.0) |
| Formato de pesos | No disponible (codigo fuente Python y Lean 4; no hay pesos) |

## Arquitectura y entrenamiento

El proyecto modela la categoria de anyones de Fibonacci derivada de la teoria de Chern-Simons SU(2)_3, con reglas de fusion tau x tau = 1 + tau, 1 x tau = tau y 1 x 1 = 1, y dimension cuantica del anyon tau igual a phi = (1+sqrt(5))/2. La formalizacion en Lean 4 cubre cinco superficies: reglas de fusion y conteos de dimension de Fibonacci (FibonacciAnyon.lean), definiciones de codificacion de qubits logicos con 3 y 4 anyones tau y teoremas de contabilidad de anyones fisicos (LogicalQubits.lean), estructura de operaciones de trenza con palabras para H, X, S, CNOT y CCX y teoremas de longitud (BraidCompilation.lean), enumeracion de puertas QIR con funcion de coste de trenza (QuantumGates.lean) e integracion (Main.lean). El teorema de universalidad (densidad) de las trenzas no se demuestra en el repositorio, sino que se cita a Freedman-Larsen-Wang (2002).

En la parte Python, el compilador Q-Lambda incluye lexer, parser, sintetizador de QIR y una pasada de "uncompute" para reversibilidad; los modulos topologicos traducen QIR a secuencias de trenzas de Fibonacci y estiman recursos en anyones y operaciones de trenza. Se incluye un oraculo reversible para SHA-520 (variante reducida) y una implementacion de busqueda de Grover, con un simulador MPS y soporte opcional de Qiskit Aer. Los costes de trenza documentados son: H con 5 operaciones, T con 300 operaciones (aproximacion de Solovay-Kitaev), CNOT con 5 operaciones y Toffoli (CCX) con 16 operaciones. No se describe ningun proceso de entrenamiento con datos, RLHF ni DPO, al no tratarse de un modelo aprendido.

## Capacidades

- Formalizacion verificable en Lean 4 de reglas de fusion, codificacion de qubits logicos y costes de compilacion de trenzas, con compilacion correcta de todos los teoremas incluidos.
- Compilacion de un DSL reversible (Q-Lambda) a representacion intermedia cuantica (QIR) con pasada de uncompute.
- Traduccion de puertas QIR a secuencias de trenzas de anyones de Fibonacci y estimacion de recursos (numero de anyones y operaciones de trenza).
- Construccion de oraculos reversibles para SHA-520 en version de rondas reducidas y busqueda de Grover asociada.
- Simulacion cuantica de rondas reducidas mediante Qiskit Aer (opcional) y simulador MPS.
- Validacion clasica con vectores de prueba de SHA-520-r.
- Analisis de falsabilidad con criterios explicitos sobre el algoritmo y la arquitectura.
- No incluye generacion de texto, vision, audio, tool calling, razonamiento de multiples pasos ni capacidades multilingues.

## Casos de uso

- Investigacion en computacion cuantica topologica: el paquete sirve como base reproducible para estudiar la compilacion de puertas a trenzas de anyones de Fibonacci y comparar costes teoricos con otros enfoques.
- Docencia y divulgacion: las pruebas en Lean 4 y los experimentos en Python permiten ilustrar reglas de fusion, codificacion de qubits logicos y limites de la aceleracion de Grover en un contexto criptografico concreto.
- Verificacion formal de compiladores cuanticos: los teoremas de coste de trenza y las estructuras de BraidOp pueden reutilizarse para comprobar propiedades de longitud en compiladores propios.
- Estimacion de recursos para criptoanalisis: el backend de resource_estimates permite cuantificar el coste en anyones y trenzas de un ataque de preimagen sobre SHA-520-r, util para argumentar por que el ataque completo no es fisicamente practicable.
- Prototipado de DSL reversibles: el compilador Q-Lambda con pasada de uncompute puede adaptarse para experimentar con lenguajes de descripcion de circuitos reversibles.
- Analisis de falsabilidad en proyectos de investigacion: los criterios documentados (sobrecoste superpolinomial en log(1/epsilon), visibilidad interferometrica inferior al 90 por ciento, estado FQH nu=12/5 no realizado) sirven como plantilla para estructurar la evaluacion de propuestas teoricas.
- Auditoria de seguridad de variantes de hash: la implementacion de referencia de SHA-520 en rondas reducidas y el oraculo reversible permiten experimentar con cotas de seguridad de disenos alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es analitico: la busqueda de Grover sobre SHA-520 requiere 2^260 llamadas al oraculo, y la compilacion topologica anade sobrecoste sin ventaja asintotica, por lo que un ataque a rondas completas se considera fisicamente impracticable.

## Requisitos de hardware

- No aplica VRAM para inferencia de un modelo neuronal; el paquete no contiene pesos.
- Ejecucion clasica: Python 3.9 o superior para los modulos qlambda, topological, classical y quantum.
- Simulacion cuantica: Qiskit Aer es opcional y solo se emplea para las rondas reducidas de Grover; los requisitos de memoria dependen del numero de qubits simulados y no se especifican en la informacion disponible.
- Pruebas formales: se requiere Lean 4 y Lake para compilar el directorio lean/ mediante lake build.
- No se documentan GPU recomendadas, latencia ni throughput.
- Opciones de despliegue: instalacion local con pip install -e . y ejecucion de los scripts de experiments/; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este paquete.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada proyectos comparables de la misma categoria con los que establecer una tabla de parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor declara que no es una implementacion fisica ni una afirmacion de que SHA este roto; el resultado es negativo y asi debe interpretarse.
- La existencia fisica de anyones de Fibonacci figura como no probada, y la construccion de un ordenador cuantico topologico tambien.
- El teorema de universalidad de las trenzas no esta demostrado en el repositorio, sino citado a Freedman-Larsen-Wang (2002); no todas las pruebas Lean estan cerradas.
- Los criterios de falsificacion siguen abiertos: el algoritmo se consideraria falsado si el sobrecoste de compilacion de trenzas es superpolinomial en log(1/epsilon) o si domina el coste del oraculo; la arquitectura, si no se realiza el estado FQH nu=12/5 o la visibilidad interferometrica es inferior al 90 por ciento.
- La implementacion de SHA-520 es de rondas reducidas y no constituye criptoanalisis real; el proyecto declara explicitamente "no real cryptanalysis".
- La licencia es triple (BSL-1.1 / AGPL-3.0 / MPL-2.0) bajo el nombre snapkitty-tri-license; es necesario revisar los terminos de cada componente antes de un uso comercial.
- El repositorio no registra descargas ni likes y se encuentra en estado de publicacion de investigacion staged, por lo que no debe tratarse como software estable de produccion.
- No hay datos sobre sesgos, alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/topological-quantum-computer
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/topological-quantum-computer
- Licencia: https://huggingface.co/Snapkitty/topological-quantum-computer/blob/main/LICENSE.tri
- Notas de version: RELEASE_NOTES.md (en el repositorio)
- Documentacion del paquete: PACKAGE.md (en el repositorio)
- Modelo de amenazas: docs/THREAT_MODEL.md (en el repositorio)
- Referencia: Kitaev, A. (2003). Fault-tolerant quantum computation by anyons. Annals of Physics.
- Referencia: Freedman, M. H.; Larsen, M. J.; Wang, Z. (2002). The two-eigenvalue problem and density of Jones representation of braid groups. Communications in Mathematical Physics.
- Referencia: Preskill, J. (2004). Lecture Notes on Topological Quantum Computation, capitulo 9.
