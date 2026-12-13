# Snapkitty/quantum-kernel

## Resumen

"Quantum Kernel Engine" (publicado en Hugging Face como `Snapkitty/quantum-kernel`) no es un modelo de lenguaje: es un repositorio de código que implementa un pipeline completo de *quantum kernel SVM* (máquina de vectores de soporte con kernel cuántico) construido desde cero, sin depender de Qiskit, Cirq ni PennyLane. Lo desarrolla el usuario Snapkitty y el código fuente vive en GitHub (`SNAPKITTYWEST/quantum-kernel`). El objetivo es compilar mapas de características cuánticos a OpenQASM 3.0 nativo para hardware IBM Heron r3, con mitigación de errores en circuito (ZNE) y estimación directa de fidelidad (DFE).

El repositorio incluye un compilador propio ("MetaQASM") que descompone manualmente las puertas al conjunto nativo RZ/SX/CX, una representación intermedia en JSON ("QuantumIR v0.1") que documenta explícitamente las pérdidas semánticas de la bajada, y un ejecutor en Rust con simulador de vector de estado. También incorpora una extensión topológica que mapea datos clásicos a trenzas (TDA → braid map → lattice surgery).

Es relevante por su enfoque de "dependencias cero" y auditabilidad criptográfica, pero conviene subrayar que el repositorio aparece con 0 descargas, 0 likes y un tamaño de 0.0 GB, por lo que no hay evidencia de uso ni de validación externa en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de computación cuántica (feature map + SWAP test/DFE + SVM); no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | snapkitty-tri-license (BSL-1.1 / AGPL-3.0 / MPL-2.0 según el badge del README) |
| Formato de pesos | no disponible (el repo contiene código: Go, Julia, Python, Rust, JSON, OpenQASM 3.0) |

## Arquitectura y entrenamiento

El pipeline parte de datos clásicos en R^d y aplica un mapa de características `U_Phi(x) = prod_l [U_ent * U_rot(x)]` (implementado en Julia con Yao.jl). Ese circuito se baja a "QuantumIR v0.1", un JSON plano y secuencial con una lista obligatoria de elementos `unsupported` (por ejemplo, paralelismo KronBlock serializado, parámetros diferenciables eliminados, anidamiento ChainBlock aplanado). Después, el compilador MetaQASM emite OpenQASM 3.0 nativo para IBM Heron r3 usando solo RZ, SX y CX, con descomposiciones manuales de RY, H, CZ y X.

La mitigación de errores se hace en circuito: ZNE con un factor de ruido como variable clásica y estiramiento de CX, y extrapolación de Richardson por interpolación de Lagrange en ruido cero. La estimación de fidelidad usa DFE con solo n qubits (frente a 2n+1 del SWAP test), con medición a mitad de circuito, reset condicional y rotación de base Pauli elegida con el generador cuántico de números aleatorios de la ANU (fluctuaciones de vacío). El ejecutor en Rust incluye simulador de vector de estado y genera un "KernelReceipt" criptográfico (SHA-256 + Ed25519). No hay datos de entrenamiento en el sentido de modelos de ML: el "entrenamiento" es el ajuste clásico del SVM sobre la matriz de kernel estimada.

## Capacidades

- Compilación de circuitos cuánticos a OpenQASM 3.0 nativo para IBM Heron r3 (RZ/SX/CX).
- Descomposición manual de puertas (RY, H, CZ, X) sin transpilador externo.
- Representación intermedia JSON con lista explícita de semántica no soportada.
- Mitigación de errores en circuito mediante ZNE y extrapolación de Richardson.
- Estimación directa de fidelidad (DFE) con n qubits y medición a mitad de circuito.
- Generación de aleatoriedad cuántica real vía ANU QRNG para selección de bases Pauli.
- Simulación de vector de estado en Rust y ejecución de "hello world" de 5 qubits en Go.
- Emisión de recibos criptográficos auditables (SHA-256 + Ed25519).
- Extensión topológica: TDA (Vietoris-Rips, códigos de persistencia H0/H1), mapeo a generadores de Artin, movimientos de Markov y lattice surgery.
- No soporta generación de texto, razonamiento, código, visión ni tool calling: no es un LLM.

## Casos de uso

- Investigación en kernels cuánticos: usar el pipeline para estimar matrices de kernel y entrenar SVMs sobre datos clásicos, comparando con kernels clásicos en problemas pequeños (5 qubits en el demo).
- Prototipado en sandbox sin dependencias: el README indica que corre en Kimi, Replit o local, lo que permite probar el flujo Yao → IR → QASM3 sin instalar Qiskit ni Cirq.
- Auditoría de compilación cuántica: el QuantumIR con lista `unsupported` y el KernelReceipt permiten trazar qué se perdió en la bajada y verificar la integridad del resultado.
- Estudio de mitigación de errores: el ZNE en circuito con variable clásica de ruido sirve para experimentar con extrapolación a ruido cero en hardware real o simulado.
- Enseñanza de compiladores cuánticos: las descomposiciones manuales a RZ/SX/CX y la emisión de OpenQASM 3.0 son material didáctico concreto.
- Experimentos de topología aplicada: la extensión TDA → braid → lattice surgery permite explorar mapeos de datos a operaciones topológicas en heavy-hex.
- Verificación de aleatoriedad: el uso de ANU QRNG frente a PRNG es un caso de estudio sobre fuentes de entropía en algoritmos cuánticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README menciona un demo de 5 qubits con ruido de disparo, pero no aporta métricas de fidelidad, precisión de clasificación ni tiempos.

## Requisitos de hardware

- No requiere GPU: el ejecutor es un simulador de vector de estado en Rust y el demo usa 5 qubits.
- El consumo de memoria del simulador escala exponencialmente con el número de qubits (2^n amplitudes); con 5 qubits es trivial, pero no hay datos publicados de escalado.
- Para ejecución en hardware real se apunta a IBM Heron r3 (acceso vía IBM Quantum), aunque el repo no incluye credenciales ni integración de envío.
- Opciones de despliegue: Go (`go run main.go`), Julia con Yao.jl (`julia quantum_kernel.jl`), Python (`qir_to_openqasm3.py`) y sandboxes tipo Kimi o Replit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Enfoque | Dependencias | Licencia | Madurez |
|---|---|---|---|---|
| Quantum Kernel Engine (este) | Kernel SVM cuántico, compilador propio a Heron | Cero | Tri-license (BSL-1.1 / AGPL-3.0 / MPL-2.0) | 0 descargas, 0 likes |
| Qiskit (IBM) | SDK completo de circuitos y transpilación | Muchas | Apache 2.0 | Ampliamente usado |
| PennyLane (Xanadu) | Diferenciación automática de circuitos | Varias | Apache 2.0 | Ampliamente usado |
| Cirq (Google) | Framework de circuitos para hardware de Google | Varias | Apache 2.0 | Ampliamente usado |

No hay datos de rendimiento comparativo disponibles para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo de ML entrenado: no genera texto, código ni responde preguntas.
- El repositorio muestra 0 descargas y 0 likes, sin evidencia de validación por terceros.
- El tamaño del repo es 0.0 GB, lo que sugiere que el contenido puede no estar realmente alojado o que la métrica no se ha actualizado.
- La licencia "snapkitty-tri-license" es personalizada; el badge indica BSL-1.1, AGPL-3.0 y MPL-2.0, pero las condiciones exactas de uso comercial deben verificarse en `LICENSE.tri`.
- El README afirma "dependencias cero", aunque el pipeline Julia usa Yao.jl y requiere instanciar el proyecto con Pkg.
- Los resultados del demo de 5 qubits incluyen ruido de disparo y no constituyen una validación de escalabilidad.
- El uso de ANU QRNG introduce dependencia de un servicio externo de entropía.
- No hay información sobre sesgos, alucinación ni limitaciones idiomáticas porque no aplica a un motor de kernels cuánticos.
- La extensión topológica (TDA → braid → lattice surgery) se describe de forma conceptual; no se aportan resultados experimentales.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/quantum-kernel
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/quantum-kernel
- Licencia: https://huggingface.co/Snapkitty/quantum-kernel/blob/main/LICENSE.tri
- OpenQASM 3.0: https://openqasm.com/
- IBM Quantum (Heron r3): https://quantum.ibm.com/
- ANU QRNG: https://qrng.anu.edu.au/
