# Snapkitty/reverse-quantum-walk

## Resumen

`Snapkitty/reverse-quantum-walk` es un repositorio alojado en Hugging Face que, pese a su identificador y etiquetas propias de un modelo, no contiene pesos de un modelo de lenguaje. Se trata de un proyecto de software formalmente verificado que implementa dinámicas de "reverse quantum walk" sobre una analogía del puente ER = EPR, con un motor en Rust, comprobación de modelos con Kani, pruebas en Lean 4 y Agda, circuitos ZK en Circom y un interlocks en SystemVerilog.

El autor es Jessica L. Westerhoff (SNAPKITTYWEST), junto con Ahmad Ali Parr, y el proyecto se distribuye bajo una licencia propia denominada "snapkitty-tri-license" que combina BSL-1.1, AGPL-3.0 y MPL-2.0. La propuesta técnica central consiste en sustituir las restricciones discretas de campo finito R1CS (`A·B − C = 0 mod p`) por restricciones espaciales continuas sobre ℝᴺ, fragmentando cada elemento escalar de 256 bits en microbits de 1 bit que satisfacen `b·(1−b) = 0`.

Es relevante para desarrolladores e investigadores interesados en verificación formal, circuitos de conocimiento cero y computación cuántica simulada, no como modelo generativo. No hay información sobre arquitectura de red neuronal, parámetros, contexto ni idiomas, por lo que las filas correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; motor de recurrencia en punto fijo Q16.16 (Rust) con kernel CAD Newton-Raphson, circuitos Circom y hardware SystemVerilog |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (BSL-1.1, AGPL-3.0, MPL-2.0) |
| Formato de pesos | no disponible (no contiene pesos; código fuente Rust, Lean 4, Agda, Circom y SystemVerilog) |

## Arquitectura y entrenamiento

El proyecto no entrena ningún modelo. Su arquitectura es una pila de verificación y simulación compuesta por un motor Rust con recurrencia en punto fijo Q16.16 (`SCALE=65536`, `L_EFF_MAX=65530`, `TAU_R_MAX_DRIFT=1024`), una "Primitive Shattering Matrix" que fragmenta valores de 32 bits en 32 microbits con la invariante `b*(1-b)==0`, un kernel CAD que resuelve restricciones `C(X)=0` mediante Newton-Raphson con construcción de jacobiano y proyección de gradiente, y una capa de circuitos ZK en Circom con sumadores de acarreo ondulado de 32 bits y compuertas de deriva `LessEqThan(16)`.

La verificación formal se reparte entre Kani (comprobación de modelos de cotas `l_eff ≤ L_EFF_MAX` y `drift ≤ TAU_R_MAX_DRIFT`), Lean 4 (teorema `step_bounded`, con un `sorry` pendiente de descarga mediante omega y linarith), y Agda (16 invariantes conjuntas con `proof = refl`, incluyendo cota de entropía `H ≤ 0.20 nats`, radio espectral `ρ < 1.0 − 1e-6`, presupuesto Poseidon2 de 5087 R1CS y tamaños Dilithium5 de 2592 bytes de clave pública y 4627 bytes de firma). El hardware SystemVerilog implementa un interlock bit-serial que falla en cerrado si el acumulador de deriva supera el umbral.

## Capacidades

- Simulación de dinámicas de reverse quantum walk sobre una analogía del puente ER = EPR con recurrencia en punto fijo.
- Fragmentación y reconstrucción de elementos de campo escalar de 256 bits en microbits de 1 bit con invariante booleana.
- Resolución de restricciones geométricas continuas mediante kernel CAD con Newton-Raphson.
- Verificación formal de cotas de contracción, deriva y validez de bits con Kani, Lean 4 y Agda.
- Generación de circuitos de conocimiento cero en Circom (R1CS) con compuertas de validez de bit y de deriva.
- Interlock hardware en SystemVerilog que falla en cerrado ante violación de deriva.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso conversacional, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en verificación formal: el proyecto sirve como referencia para combinar Kani, Lean 4 y Agda en una misma base de código, con invariantes documentadas y comprobables mediante `cargo kani`, `lake build` y `agda`.
- Diseño de circuitos ZK: los ficheros `MicrobitFullAdder.circom` y `MicrobitAdderAndDrift.circom` pueden reutilizarse como plantillas para validación de bits y compuertas de rango con acarreo ondulado de 32 bits.
- Prototipado de hardware tolerante a fallos: el módulo `microbit_interlock.sv` ejemplifica un interlock que falla en cerrado ante acumulación de deriva, aplicable a diseños que requieran seguridad funcional.
- Docencia de computación cuántica simulada: la analogía ER = EPR y la recurrencia Q16.16 permiten ilustrar conceptos de contracción, radio espectral y deriva acotada en un entorno ejecutable.
- Auditoría de licencias complejas: el esquema tri-licencia (BSL-1.1, AGPL-3.0, MPL-2.0) sirve como caso de estudio para equipos jurídicos que evalúen compatibilidad en productos comerciales.
- Integración en pipelines de CI: los comandos de verificación (`cargo kani`, `lake build`, `agda`, `circom`) pueden incorporarse a flujos de integración continua para detectar regresiones en las cotas verificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, al no ser un modelo de lenguaje.
- GPU recomendadas: no disponibles; el proyecto no declara requisitos de GPU.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: compilación local con `cargo build` (Rust), `cargo kani` (Kani), `lake build` (Lean 4), `agda` (Agda) y `circom` + `snarkjs` (circuitos ZK).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada, ya que el artefacto no es un modelo de lenguaje sino un proyecto de verificación formal y circuitos ZK.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso esperado como LLM es inviable.
- La prueba Lean 4 `step_bounded` contiene un `sorry` pendiente de descarga, por lo que la verificación formal no está completa en esa capa.
- La licencia "snapkitty-tri-license" combina BSL-1.1, AGPL-3.0 y MPL-2.0; es necesario revisar el fichero LICENSE para determinar obligaciones de uso comercial, que pueden ser incompatibles con productos propietarios.
- El repositorio no declara idiomas soportados ni datos de entrenamiento, al no existir proceso de entrenamiento.
- El proyecto tiene 0 descargas y 0 likes, sin evidencia de adopción ni mantenimiento por parte de terceros.
- Las afirmaciones sobre "reverse quantum walk" y "ER = EPR bridge" son analogías del autor y no deben interpretarse como resultados de física cuántica validados experimentalmente.
- No se han publicado benchmarks ni métricas de rendimiento que permitan evaluar la corrección o eficiencia del motor.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/reverse-quantum-walk
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/reverse-quantum-walk
- Licencia: https://huggingface.co/Snapkitty/reverse-quantum-walk/blob/main/LICENSE
- Organización del autor: https://github.com/SNAPKITTYWEST
