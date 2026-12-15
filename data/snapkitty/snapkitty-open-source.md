# Snapkitty/snapkitty-open-source

## Resumen

SnapKitty es un repositorio de investigación publicado en Hugging Face bajo el identificador `Snapkitty/snapkitty-open-source` que, pese a estar etiquetado en el pipeline como `text-generation`, no contiene un modelo de lenguaje convencional con pesos entrenados y publicados. Se trata de una síntesis de investigación que agrupa varios componentes: el ICP-DAG (un DAG de gobernanza con diez invariantes de integridad implementado en Answer Set Programming y MUMPS), una propuesta experimental de atención basada en SUBLEQ, demostraciones formales en Lean 4, un sistema multiagente clásico denominado quantum swarm, formalizaciones de computación cuántica topológica y transformaciones XSLT de metaprogramación.

El autor es Snapkitty (Ali Parr y Jessica Westerhoff, según la cita BibTeX) y la librería declarada es `snapkitty`, no una librería estándar de inferencia como `transformers`. El repositorio declara únicamente el idioma inglés y licencia AGPL-3.0 para el código y la documentación, con componentes del núcleo de investigación bajo BSL-1.1, AGPL-3.0 y MPL-2.0, además de una patente pendiente y una oferta de licencia comercial propietaria.

Su relevancia es acotada y de carácter investigador: la propia model card advierte explícitamente de que no se han ejecutado benchmarks de la atención SUBLEQ frente a softmax, ni de latencia, ni de tasa de alucinación, ni de FLOPs, y pide no citar el repositorio como evidencia de mejoras de rendimiento sin ejecutarlos antes. No se proporcionan parámetros, longitud de contexto, tipos de cuantización ni formato de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer con pesos publicados; el repositorio agrupa un DAG de gobernanza (ICP-DAG), una propuesta experimental de atención SUBLEQ, formalizaciones en Lean 4 y transformaciones XSLT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | AGPL-3.0 (codigo y documentacion); BSL-1.1 / AGPL-3.0 / MPL-2.0 (nucleo de investigacion); patente pendiente |
| Formato de pesos | no disponible (no se publican pesos; el repositorio contiene codigo Rust, Python, Lean 4, MUMPS, ASP, XSLT y un binario WASM de 44 KB) |

## Arquitectura y entrenamiento

No hay información sobre entrenamiento: no se declaran datos, número de tokens, composición del dataset ni fases de RLHF o DPO, porque el repositorio no describe un modelo entrenado sino un conjunto de artefactos de investigación. Los componentes técnicos documentados son el ICP-DAG, que actúa como puerta de gobernanza con diez invariantes de integridad y se implementa en Answer Set Programming (requiere Clingo) y en MUMPS (requiere GT.M o Caché); la atención SUBLEQ, que sustituye la softmax por vectores de activación convertidos en programas SUBLEQ con enrutamiento entero en lugar de distribuciones de probabilidad; el EntropyGovernor, un `LogitsProcessor` de Python instalable mediante `pip install snapkitty-entropy[hf]`; y una cadena de propagación del límite de entropía `H ≤ 0.20` nats a través de cinco capas (XML, Rust generado, runtime de Python, prueba en Lean 4 y ensamblador `.rasm`).

Las demostraciones formales en Lean 4 incluyen la conmutatividad del punto fijo de Jordan, el límite de entropía `H < 0.20` nats y una recurrencia de dimensión de Fibonacci, todas con cero `sorry`. La model card también declara honestamente qué no funciona: la síntesis de trenzas en Lean 4 está toda en `sorry` y HybridQuantumSAT es un stub. El quantum swarm se describe como un sistema clásico de inferencia multiagente con entropía cuántica real procedente de ANU QRNG, y se aclara de forma explícita que no es un ordenador cuántico.

## Capacidades

- Gobernanza de pipelines de IA mediante el ICP-DAG: ningún paso se ejecuta sin atravesar el grafo de integridad.
- Filtrado de calidad con el filtro ERE en JavaScript, declarado como funcional.
- Control de entropía de logits en generación de texto mediante el `LogitsProcessor` EntropyGovernor para modelos de Hugging Face.
- Máquinas virtuales experimentales: SUBLEQ VM en Rust/WASM (4 tests en verde) y Resonance ISA VM en Rust (3 tests en verde).
- Verificación formal en Lean 4 de propiedades de entropía y de la conmutatividad del punto fijo de Jordan.
- Simulación clásica de anyones de Fibonacci y control de acceso mediante trenzas B₃ en Rust (4 tests en verde).
- Metaprogramación con más de siete transformaciones XSLT que generan Rust, C y HTML a partir de especificaciones XML.
- Traza de flujo de trabajo `sovereignStep` con seis libros de contabilidad WORM y ordenación de Kahn.
- No se declaran capacidades de tool calling, function calling, agentes conversacionales, visión, audio ni modo de razonamiento extendido propiamente dichos.

## Casos de uso

- Auditoría de integridad en pipelines de IA: el ICP-DAG puede usarse como capa de control que valide cada afirmación, prueba, decisión y ejecución antes de permitir que continúe el flujo, con registro en los seis libros WORM documentados.
- Investigación en mecanismos de atención alternativos: la atención SUBLEQ sirve como banco de pruebas para estudiar enrutamiento entero frente a distribuciones de probabilidad, siempre que el investigador ejecute primero los benchmarks que la model card declara pendientes.
- Control de entropía en generación de texto: el EntropyGovernor, instalable con `pip install snapkitty-entropy[hf]`, permite acotar la entropía de los logits de un modelo de Hugging Face como mecanismo de regulación de la diversidad de salida.
- Verificación formal de propiedades de sistemas: las pruebas en Lean 4 con cero `sorry` (límite de entropía y conmutatividad del punto fijo de Jordan) pueden reutilizarse como base para formalizar invariantes de otros sistemas.
- Generación de código a partir de especificaciones XML: las transformaciones XSLT permiten derivar Rust, C o HTML desde XML, con la cota de entropía propagada entre capas, en flujos de metaprogramación reproducibles.
- Simulación y educación en computación cuántica topológica: las simulaciones clásicas de anyones de Fibonacci y el grupo de trenzas B₃ en Rust son adecuadas para experimentación docente, dado que la propia documentación separa lo establecido de lo experimental.
- Control de acceso basado en trenzas: el componente de trenzas B₃ en Rust, con cuatro tests en verde, puede explorarse como esquema de autorización experimental.
- Prototipado de máquinas virtuales en WebAssembly: el binario WASM de 44 KB y la SUBLEQ VM permiten experimentar con ejecución de bajo nivel en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lo indica de forma explícita: no hay benchmark de atención SUBLEQ frente a softmax, ni comparación de latencia, ni medición de mejora de tasa de alucinación, ni comparación de FLOPs, y pide no citar el repositorio como evidencia de mejoras de rendimiento sin ejecutar esas pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, porque no se publican pesos ni parámetros del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el repositorio no describe inferencia de un LLM.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. El despliegue se realiza ejecutando los componentes por separado: `python python/verify_entropy.py` (solo biblioteca estándar de Python), `pip install snapkitty-entropy[hf]` para el LogitsProcessor, `mumps -run TEST^ICP-DAG` (requiere GT.M o Caché), `cargo test` en `DEVFLOW-FINANCE/snapkitty-wasm` y en `snapkitty-resonance-isa`, y `lake build` para las pruebas de Lean 4. El componente ASP requiere Clingo.
- Latencia y throughput: no disponible; la model card declara que no hay benchmark de latencia.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje con pesos comparables a otros modelos de la misma categoría, y la información proporcionada no incluye alternativas con las que contrastarlo.

## Limitaciones y advertencias

- No es un modelo de lenguaje entrenado: no hay pesos, parámetros, contexto ni cuantizaciones publicadas, pese a la etiqueta `text-generation` del pipeline.
- Ausencia total de benchmarks: sin comparación de atención SUBLEQ frente a softmax, latencia, alucinación ni FLOPs; la model card prohíbe citar el repositorio como evidencia de mejoras de rendimiento sin ejecutarlos.
- Componentes incompletos declarados por el propio autor: la síntesis de trenzas en Lean 4 está toda en `sorry` y HybridQuantumSAT es un stub.
- Las formalizaciones de computación cuántica topológica tienen los axiomas del pentágono y del hexágono incompletos, según la documentación citada.
- El quantum swarm no es un ordenador cuántico: es un sistema clásico multiagente que consume entropía de ANU QRNG.
- Solo se declara inglés como idioma; no hay información sobre sesgos, alucinación ni comportamiento multilingüe.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de compartir código fuente y de uso en red; el uso comercial propietario requiere una licencia comercial de Snapkitty Collective LLC. El núcleo de investigación mezcla BSL-1.1, AGPL-3.0 y MPL-2.0, y se declara una patente pendiente.
- Dependencias de entorno poco habituales: MUMPS (GT.M o Caché), Clingo, Lean 4 y Rust, lo que complica la reproducibilidad en producción.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no consta validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/snapkitty-open-source
- Repositorio GitHub (según la cita BibTeX): https://github.com/SNAPKITTYWEST/snapkitty-open-source
- Contacto para licencia comercial: A.parr@belespritdaccord.uk
- Documentación referenciada en la model card (rutas dentro del repositorio): `docs/REPOSITORY_INVENTORY.md`, `docs/ARCHITECTURE.md`, `docs/QUANTUM_SWARM.md`, `docs/TOPOLOGICAL_QUANTUM.md`, `docs/RESEARCHER_EXPLANATION.md`, `docs/XML_METADATA.md`, `docs/METAPROGRAMMING.md`, `docs/WORKFLOW.md`
