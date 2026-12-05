# xi-zhao/QwenQPU

## Resumen

QwenQPU es un modelo derivado de Qwen3.5-4B-Qwenputer que incorpora un módulo de simulación cuántica de pesos fijos dentro de la propia arquitectura del transformer. Lo desarrolla el usuario xi-zhao y su objetivo es resolver un problema muy concreto: que un modelo de lenguaje pueda ejecutar circuitos cuánticos (compuertas H, X, T y CNOT) y devolver probabilidades de eventos con precisión numérica, en lugar de limitarse a "describir" el circuito. La propuesta es que Qwen genere la especificación del circuito y que cuatro capas estándar añadidas realicen el almacenamiento de amplitudes, la ejecución de compuertas y la lectura de probabilidades.

El checkpoint por defecto (revisión r5) contiene 36 capas, 483 tensores en 29 shards FP32 y un tokenizador de 333.702 tokens, con un peso total de 36.671.706.112 bytes. El dato de safetensors del repositorio indica 9.167.926.528 parámetros totales, aunque la model card describe el payload de pesos en bytes y no desglosa el recuento de parámetros por componente. El repositorio ocupa 55,5 GB.

La relevancia actual del modelo es acotada pero interesante: demuestra que se pueden inyectar operadores numéricos deterministas como capas adicionales de un LLM y obtener respuestas con error máximo de 1,42e-5 frente a referencias de Qiskit, manteniendo el forward estándar de `Qwen3_5ForCausalLM`. Es un experimento de investigación, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5) con 4 capas estándar añadidas para simulación cuántica; 36 capas totales |
| Parametros totales | 9.167.926.528 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint publicado es FP32 |
| Idiomas soportados | no disponible |
| Licencia | component-specific-terms (other), con enlace a LICENSES.md |
| Formato de pesos | safetensors (29 shards FP32 en la revisión r5) |

## Arquitectura y entrenamiento

La arquitectura parte del checkpoint divagr1925/Qwen3.5-4B-Qwenputer (revisión 2d9068508f2b680badb7abcded96fdd107e9ba5d), que tiene 43 capas y hidden size 3968, incluyendo parámetros CPU compilados originales. QwenQPU retiene 32 capas de lenguaje heredadas y añade cuatro capas estándar de Qwen: una para almacenamiento de amplitudes, una para ejecución de H/X/T/CNOT, una para lectura de probabilidad de eventos y la integración en el forward. El modelo usa el forward estándar `Qwen3_5ForCausalLM` sin `trust_remote_code`.

El módulo cuántico no se entrena: sus coeficientes son constantes construidas. Las compuertas H, X y T son matrices reales fijas que actúan sobre pares de amplitudes complejas, y CNOT aplica una X controlada mediante máscara. La red de compuertas pequeña se aplica en distintas posiciones del vector de estado, actualizando el estado compuerta a compuerta. El host (Qwen) parsea instrucciones, suministra números aleatorios, agrega conteos y programa la generación de lenguaje; el registro cuántico y el estado del decoder de lenguaje son independientes. Los coeficientes exactos FP32 se almacenan como JSON junto al código del runtime en el bundle histórico.

No se documenta en la información disponible un proceso de entrenamiento con RLHF, DPO ni un corpus de tokens concreto para las capas añadidas. La release anterior (composite) usaba ocho shards de pesos de lenguaje de 18.715.279.016 bytes y un bundle con `quantum_gates.json` de 48 coeficientes FP32; esa release sigue recuperable en la revisión 78dfa7bcc58f6a66da3ba78a5b86aa5eb917aadf.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-4B (no cuantificados en la información disponible).
- Ejecución de circuitos cuánticos: compuertas H, X, T y CNOT sobre un registro de amplitudes complejas.
- Cálculo de probabilidades de eventos cuánticos con precisión numérica (error máximo observado de 1,42e-5 frente a Qiskit).
- Muestreo de resultados de medición y agregación de conteos (por ejemplo, 534 ceros y 490 unos en un GHZ de 16 qubits con 1024 shots).
- Generación de especificaciones de circuito a partir de lenguaje natural, con el módulo cuántico devolviendo la respuesta numérica.
- Separación entre estado cuántico y estado del decoder de lenguaje, lo que permite diálogos lenguaje-a-circuito-a-conteos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Verificación de circuitos cuánticos pequeños: dado un circuito descrito en texto, el modelo lo parsea, lo ejecuta en las capas cuánticas y devuelve la probabilidad del evento, útil como comprobación rápida frente a un simulador externo.
- Docencia de computación cuántica: permite construir diálogos donde el alumno describe un circuito (por ejemplo H–T–H) y obtiene la probabilidad calculada, con la ventaja de que el resultado numérico lo produce un módulo determinista y no una alucinación del LLM.
- Prototipado de pipelines híbridos clásico-cuántico: sirve para experimentar con la interfaz lenguaje-a-circuito antes de conectar hardware real o simuladores como Qiskit.
- Generación de casos de prueba para simuladores: el modelo puede producir especificaciones de circuitos y sus probabilidades de referencia, que luego se usan para validar implementaciones propias.
- Investigación en neuro-simbólico: entorno controlado para estudiar cómo un LLM delega operaciones numéricas exactas a módulos de pesos fijos y cómo afecta eso a la fidelidad de la respuesta.
- Reproducción de experimentos de precisión: con presupuesto de 16.384 predicciones por tarea y umbral de 5e-5, sirve para replicar el benchmark de 48 tareas emparejadas y comparar contra la variante solo-lenguaje.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 48 tareas de circuito emparejadas (mismo pesos de lenguaje en ambas condiciones, umbral de 5e-5 frente a Qiskit, techo de 16.384 predicciones por tarea):

| Familia de tarea | Qwen (solo lenguaje) | QwenQPU |
|---|---:|---:|
| No-Clifford (36) | 2/36 | 36/36 |
| Controles Clifford (12) | 2/12 | 12/12 |
| Todas (48) | 4/48 (8,3%) | 48/48 (100%) |

Ejemplos completos: el evento H–T–H devuelve 0,1464464664 frente a la referencia 0,1464466094; cada extremo de un GHZ de seis qubits devuelve 0,5. Sobre las 96 probabilidades de evento devueltas por QwenQPU, el error absoluto máximo fue 1,42e-5.

## Requisitos de hardware

- El checkpoint r5 es FP32 completo: 36.671.706.112 bytes de pesos, más overhead de activaciones y tokenizador; se necesita memoria muy por encima de lo habitual para un modelo de 9.000 millones de parámetros.
- Los runs originales documentados se hicieron en A100 80 GB con PyTorch 2.6.0+cu124 y Transformers 5.19.0.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en FP32 sin cuantización, y no se documentan cuantizaciones GGUF ni versiones reducidas.
- Despliegue: `AutoModelForCausalLM.from_pretrained` con `dtype=torch.float32` y `trust_remote_code=False`; el runtime histórico requiere `install_qwenqpu.py` y ejecuta ejemplos con `checkpoint_ghz.py` y `qwen_local.py`.
- Latencia y throughput: no disponibles.
- Presupuesto de generación: el ejemplo de diálogo usa `--max-generated-tokens 16384`, acumulado entre generación de circuito y respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwenQPU | 9.167.926.528 (safetensors) | no disponible | LLM + capas de simulación cuántica | component-specific-terms | Hugging Face, repo de 55,5 GB |
| Qwen3.5-4B-Qwenputer (base) | no disponible | no disponible | LLM base | no disponible | Hugging Face |
| Qwen (solo lenguaje, misma base) | mismos pesos de lenguaje | no disponible | LLM sin módulo cuántico | no disponible | Uso interno en el benchmark |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Es un experimento de investigación con licencia `component-specific-terms`; el uso comercial requiere revisar LICENSES.md, que puede imponer condiciones distintas por componente.
- El módulo cuántico solo cubre un conjunto reducido de compuertas (H, X, T, CNOT); no es un simulador cuántico general.
- El benchmark se limita a 48 tareas emparejadas y a circuitos pequeños; no hay evidencia de escalado a circuitos grandes o a compuertas arbitrarias.
- El checkpoint es FP32 y muy pesado, lo que dificulta el despliegue en entornos con GPUs de consumo.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni comportamiento multilingüe; el riesgo de alucinación en la parte de lenguaje persiste fuera del ámbito del módulo cuántico.
- La release por defecto (r5) y la release composite histórica tienen estructuras de carga distintas; usar la revisión equivocada o el instalador histórico con el checkpoint r5 puede fallar.
- No se han publicado datos de contexto máximo, cuantizaciones ni latencia, lo que limita la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xi-zhao/QwenQPU
- Modelo base: https://huggingface.co/divagr1925/Qwen3.5-4B-Qwenputer
- Paper (PDF): https://github.com/xi-zhao/OpenQuantum-papers/blob/main/outputs/qwenqpu/paper/main.pdf
- Código y demo: https://github.com/xi-zhao/QwenQPU
- Instrucciones de capas añadidas: https://github.com/xi-zhao/QwenQPU/blob/main/docs/ADDED_LAYERS.md
- Manifiesto de pesos: https://github.com/xi-zhao/QwenQPU/blob/main/evidence/added-layers/weight-manifest.json
- Benchmark de capas añadidas: https://github.com/xi-zhao/QwenQPU/blob/main/docs/BENCHMARK_ADDED_LAYERS.md
- Arquitectura (release histórica): https://github.com/xi-zhao/QwenQPU/blob/main/docs/ARCHITECTURE.md
- Benchmark (release histórica): https://github.com/xi-zhao/QwenQPU/blob/main/docs/BENCHMARK.md
- Licencias: https://github.com/xi-zhao/QwenQPU/blob/main/docs/LICENSES.md
