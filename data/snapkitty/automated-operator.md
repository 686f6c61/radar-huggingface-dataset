# Snapkitty/automated-operator

## Resumen

AutomatedOperator es un proyecto publicado en Hugging Face por el usuario Snapkitty, aunque su contenido no es un modelo de lenguaje al uso: la model card describe un autómata determinista de satisfacción de restricciones escrito en Rust, con verificación formal en Lean 4, circuitos de conocimiento cero en Circom, y capas cuánticas en Q# y OpenQASM. Su función declarada es sustituir al operador humano en un bucle denominado ALGORITHM_ENGINE, generando objetivos matemáticos válidos bajo restricciones de entropía acotada (≤ 0,20) y con prueba criptográfica asociada.

El repositorio se presenta como una máquina de estados formalizada como tupla (Σ, Q, q₀, δ, F, Γ), donde las transiciones aceptan o rechazan objetivos candidatos y aplican contabilidad de entropía, y la función de selección maximiza una puntuación compuesta por novedad, ajuste de restricciones, complejidad de prueba y alineación soberana. No se proporciona información sobre parámetros, contexto, tokenizador ni pesos: no hay artefactos de modelo neuronal en la información disponible.

La relevancia del proyecto es dudosa como modelo evaluable: las descargas y likes son cero, la licencia es una tri-licencia personalizada con restricciones adicionales (prohibición de entrenamiento de IA, prohibición de forks y obligación de clave de nodo emitida por el licenciante), y la fecha de creación indicada (2026) es posterior a la fecha actual. Esta ficha documenta lo que la model card declara, marcando explícitamente todo lo que no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autómata determinista de satisfacción de restricciones (Rust, no red neuronal); verificación en Lean 4, circuitos Circom, capas Q#/OpenQASM |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (Apache-2.0 OR AGPL-3.0 OR BSL-1.1, con restricciones adicionales) |
| Formato de pesos | no disponible (el repositorio contiene código fuente Rust, Lean, Circom, Q# y OpenQASM) |

## Arquitectura y entrenamiento

La arquitectura descrita es un autómata finito determinista definido formalmente como `AutomatedOperator = (Σ, Q, q₀, δ, F, Γ)`, con espacio de objetivos Σ, estados Q compuestos por historial, objetivo actual, presupuesto de entropía y ancla de confianza, estado inicial q₀ = (∅, ⊥, 0,20, TrustAnchor), función de transición δ que acepta o rechaza candidatos con contabilidad de entropía, conjunto de estados de aceptación F y función de selección Γ que aplica `argmax Score(o, s) = α·Novelty + β·ConstraintTightness + γ·ProofComplexity + δ·SovereignAlignment`. El núcleo se declara `no-std` y determinista, con un puente FFI (`cxx`) hacia C++ para generar testigos Circom y probar con Rapidsnark sobre CUDA.

No se describe ningún proceso de entrenamiento, dataset, número de tokens, RLHF, DPO ni ajuste fino, porque el artefacto no es un modelo entrenado. Las innovaciones técnicas declaradas son la verificación formal con Lean 4.19.0 sin `sorry` para las propiedades P1–P7, un circuito ZK en Circom 2.1.6 que impone entropía ≤ 200.000 (en la representación interna del circuito) y prefijo soberano, muestreo de entropía cuántica en Q# 0.28 y una capa de restricciones cuánticas en OpenQASM 3.0. También se menciona un protocolo propietario ICP-DAG-1.0 y artefactos de prior art PAR-001 a PAR-018.

## Capacidades

- Generación de objetivos matemáticos candidatos a partir de un espacio de primitivas definido por el propio sistema.
- Selección de objetivos que satisfacen invariantes del sistema, con umbral de entropía ≤ 0,20 y filtro de agentes de confianza.
- Alimentación automática de objetivos al protocolo de construcción sin intervención humana.
- Verificación formal de propiedades P1–P7 mediante Lean 4 (compilación con `lake build`, sin `sorry`).
- Generación de pruebas de conocimiento cero del cumplimiento de restricciones mediante circuitos Circom y Rapidsnark.
- Muestreo de entropía cuántica mediante Q# y capa de restricciones en OpenQASM 3.
- Ejecución de simulaciones de 10.000 épocas y pruebas adversarias sobre las propiedades P2, P4, P6 y P7.
- No se declaran capacidades de generación de texto, razonamiento en lenguaje natural, código general, matemáticas conversacionales, visión, audio, tool calling, function calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Verificación de propiedades de sistemas críticos: el repositorio incluye pruebas de Lean 4 y Rust que podrían servir como referencia para equipos que necesiten formalizar invariantes de un autómata y comprobar que se cumplen en simulación y en pruebas adversarias.
- Generación de pruebas ZK en pipelines de investigación: el circuito Circom y el puente FFI con Rapidsnark permiten experimentar con la demostración de que una computación respeta un umbral de entropía sin revelar los datos de entrada.
- Experimentación con computación cuántica aplicada a aleatoriedad: el código Q# y OpenQASM puede usarse en entornos docentes o de laboratorio para estudiar el muestreo de entropía y su integración con restricciones clásicas.
- Estudio de arquitecturas de autómatas deterministas: el diseño `no-std` y la formalización de la tupla de estados son un material didáctico para quienes investigan máquinas de estados verificadas.
- Referencia para auditoría de licencias: la tri-licencia con restricciones adicionales (prohibición de entrenamiento de IA, prohibición de forks, clave de nodo) es un caso de estudio sobre modelos de licenciamiento atípicos en repositorios de Hugging Face.
- Integración en un protocolo propietario ICP-DAG-1.0: únicamente si el usuario obtiene una clave de nodo del licenciante, el autómata podría operar como nodo soberano dentro de ese protocolo.
- No se identifican casos de uso de inferencia de lenguaje natural, atención al cliente, generación de código en producción ni análisis de documentos, porque el artefacto no es un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni equivalentes, y no se aportan cifras de latencia o throughput. Las únicas referencias numéricas son las pruebas internas declaradas (simulación de 10.000 épocas, propiedades P1–P7, umbral de entropía ≤ 0,20), sin resultados reportados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos de modelo neuronal que cargar.
- GPU recomendadas: no se especifican para el núcleo Rust; el probador Rapidsnark requiere CUDA y se menciona compilación con `--features ffi`.
- Cabe en GPU de consumo: no disponible; la compilación del probador ZK con CUDA puede requerir una GPU compatible, pero no se detalla modelo ni memoria mínima.
- Opciones de despliegue: compilación con Cargo (Rust 1.75+), `lake build` para Lean 4.19.0, `circom` 2.1.6 para el circuito, `dotnet run` para Q# 0.28 y visualización del fichero OpenQASM 3.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (autómatas verificados con pruebas ZK y capas cuánticas publicados en Hugging Face). Tampoco se aportan datos que permitan comparar con modelos de lenguaje, ya que el artefacto no compite en esa categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no dispone de tokenizador, contexto ni pesos.
- La licencia tri-licencia impone restricciones adicionales a las tres opciones: prohibición de uso para entrenamiento o ajuste de sistemas de IA sin permiso escrito, prohibición de clonar o crear distribuciones derivadas sin permiso, y obligación de disponer de una clave de nodo soberano emitida por el licenciante (contacto indicado en la model card).
- La licencia BSL-1.1 convierte a Apache-2.0 tras cuatro años desde la primera publicación, pero las restricciones adicionales se declaran aplicables a todas las opciones de licencia.
- El proyecto no tiene descargas ni likes, y la fecha de creación indicada (2026-09-03) es posterior a la fecha actual, lo que impide verificar su estado real.
- No se dispone de información sobre sesgos, alucinación, idiomas soportados ni limitaciones de contexto, porque no hay modelo neuronal subyacente.
- El uso en producción requeriría auditar el código Rust, Lean, Circom, Q# y OpenQASM, así como el puente FFI con C++ y CUDA, sin que la model card aporte resultados de auditoría externa.
- La mención a un protocolo propietario ICP-DAG-1.0 y a artefactos de prior art no verificables añade incertidumbre sobre la madurez y el respaldo del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/automated-operator
- Licencia: https://huggingface.co/Snapkitty/automated-operator/blob/main/LICENSE
- Contacto para clave de nodo: jessica@collectivekitty.com
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
