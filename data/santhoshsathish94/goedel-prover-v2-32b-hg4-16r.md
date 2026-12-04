# Santhoshsathish94/Goedel-Prover-V2-32B-HG4-16R

## Resumen

Goedel-Prover-V2-32B-HG4-16R es una conversión cuantizada del modelo Goedel-Prover-V2-32B, desarrollado originalmente por Goedel-LM y publicado por el usuario Santhoshsathish94 en Hugging Face. Se trata de un modelo especializado en demostración formal de teoremas sobre Lean 4, construido a partir de la familia Qwen3 (según los tags del repositorio) y afinado específicamente para la búsqueda de pruebas formales. El problema que resuelve es el de la automatización de demostraciones matemáticas verificables por máquina, un área donde los modelos de propósito general rinden por debajo de los especializados.

La contribución principal de esta ficha concreta no es el modelo base, sino el proceso de compresión aplicado: una conversión mediante la técnica Clover HG4-16R combinada con Shrinkage-LDLQ que reduce los pesos de 61,0 GiB en BF16 a 15,76 GiB, un factor de compresión de 3,88x. El autor reporta una similitud coseno HG de 0,996236 y una mejora de 21,29 dB en SQNR frente a una cuantización INT4 ingenua (que obtendría 0,991650). El objetivo declarado es permitir la búsqueda de pruebas formales en Lean 4 sobre una única GPU de 24 GB de VRAM.

Es relevante ahora porque permite ejecutar un modelo de 32B parámetros especializado en razonamiento formal en hardware de consumo o en GPUs de gama profesional de 24 GB (como la RTX 4090 o la A10G), algo inviable con el modelo original en BF16. La licencia Apache 2.0 facilita su uso comercial e integración en pipelines de verificación formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3, según tags) |
| Parametros totales | 32B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HG4-16R con Shrinkage-LDLQ (4 bits, formato propietario Clover) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 16,9 GB, presumiblemente safetensors cuantizados) |

## Arquitectura y entrenamiento

El modelo base Goedel-Prover-V2-32B es un transformer denso de 32B parámetros derivado de la familia Qwen3, afinado para la generación de demostraciones formales en Lean 4. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el ajuste del modelo base. Los tags indican especialización en theorem proving y Lean 4, lo que sugiere un corpus de entrenamiento centrado en matemáticas formales y tácticas de Lean.

La innovación técnica de esta variante reside en el esquema de cuantización Clover HG4-16R con Shrinkage-LDLQ, que combina una cuantización a 4 bits con una corrección por descomposición LDLQ y un ajuste de shrinkage para minimizar la degradación de pesos. El autor reporta una similitud coseno HG de 0,996236 respecto al modelo BF16 original y un SQNR de +21,29 dB frente a INT4 ingenuo. No se dispone de información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia en la model card.

## Capacidades

- Generación de demostraciones formales en Lean 4: el modelo está especializado en la búsqueda y construcción de pruebas verificables por el comprobador de Lean 4.
- Razonamiento matemático formal: orientado a tácticas, lemas y estructuras de prueba en el ecosistema Lean.
- Búsqueda de pruebas multi-paso: adecuado para estrategias de búsqueda iterativa con verificación intermedia.
- Integración con pipelines de verificación formal: los tags clover, hg4 y lean4 indican compatibilidad con el ecosistema de herramientas Clover.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque la búsqueda de pruebas puede enmarcarse en un bucle agente-verificador.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Automatización de demostraciones en Lean 4: el modelo puede generar tácticas y pruebas completas para teoremas propuestos, verificadas posteriormente por el kernel de Lean 4. Su cuantización a 15,76 GiB permite ejecutarlo en una GPU de 24 GB, lo que abarata el ciclo de verificación.
- Asistencia a matemáticos en formalización: dado un enunciado informal, el modelo propone una estructura de prueba formal que el investigador revisa y refina, acelerando la formalización de resultados.
- Búsqueda de pruebas en entornos con recursos limitados: al caber en una RTX 4090 o A10G, permite desplegar un prover de 32B en estaciones de trabajo sin clústeres multi-GPU.
- Integración en CI/CD para verificación de librerías matemáticas: el modelo puede generar parches de prueba para lemas pendientes en repositorios como Mathlib, con verificación automática en el pipeline.
- Generación de ejercicios y soluciones verificadas: útil en plataformas educativas que necesitan soluciones formalmente correctas y comprobables por máquina.
- Investigación en síntesis de pruebas: como modelo base cuantizado para experimentar con estrategias de búsqueda (best-first, MCTS) sin incurrir en el coste de memoria del BF16.
- Benchmarking de técnicas de cuantización: la variante HG4-16R sirve como referencia para comparar la degradación de capacidades de razonamiento formal bajo compresión a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización: similitud coseno HG de 0,996236 y SQNR de +21,29 dB frente a INT4 ingenuo (0,991650). No se proporcionan resultados en benchmarks de theorem proving como miniF2F, ProofNet o LeanWorkbook.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para los pesos cuantizados (15,76 GiB), más overhead de activaciones y KV cache; el autor indica que cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB), A10G (24 GB), L4 (24 GB); para mayor throughput, A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4090 y en GPUs de 24 GB; no cabe en GPUs de 16 GB o menos sin offloading.
- Opciones de despliegue: no disponible en la información; el formato Clover HG4-16R es propietario y probablemente requiere el runtime de Clover, no necesariamente compatible con vLLM, llama.cpp u Ollama directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goedel-Prover-V2-32B-HG4-16R | 32B | no disponible | HG4-16R (4 bits) | Apache 2.0 | Hugging Face |
| Goedel-Prover-V2-32B (base) | 32B | no disponible | BF16 (61,0 GiB) | Apache 2.0 | Hugging Face |
| DeepSeek-Prover-V2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros provers formales (DeepSeek-Prover, Kimina-Prover) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el tamaño (3,88x menor) y el requisito de VRAM (24 GB frente a >60 GB).

## Limitaciones y advertencias

- Especialización estrecha: el modelo está afinado para Lean 4 y probablemente rinde mal en tareas generales de texto, código o matemáticas informales.
- Riesgo de alucinación en pruebas: puede generar tácticas sintácticamente válidas pero lógicamente incorrectas; toda salida debe verificarse con el kernel de Lean 4.
- Degradación por cuantización: aunque el autor reporta alta fidelidad (coseno 0,996236), no se han publicado benchmarks que confirmen la preservación del rendimiento en theorem proving real.
- Formato propietario: la cuantización Clover HG4-16R puede requerir un runtime específico, limitando la portabilidad frente a GGUF o AWQ.
- Idiomas soportados no documentados: la model card no especifica cobertura multilingüe.
- Contexto no documentado: se desconoce la ventana máxima, lo que afecta a la planificación de pruebas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el proceso de cuantización.
- Repositorio con pocas descargas (22) y sin likes: menor validación comunitaria frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Santhoshsathish94/Goedel-Prover-V2-32B-HG4-16R
- Modelo base: https://huggingface.co/Goedel-LM/Goedel-Prover-V2-32B
