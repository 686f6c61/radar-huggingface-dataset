# rexion-ai/rosetta

## Resumen

Rosetta es un adaptador LoRA de rango 32 (PEFT) desarrollado por rexion-ai sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo Looped-MoE con 26.400 millones de parametros totales y 3.400 millones activos. El adaptador esta especializado en descompilacion ciega (*blind decompilation*): reconstruir codigo C legible y funcionalmente fiel a partir de binarios sin informacion de simbolos ni firmas, un problema clasico de ingenieria inversa y analisis de seguridad.

La innovacion central no reside en el adaptador en si, sino en el pipeline de post-entrenamiento: un proceso de aprendizaje por refuerzo en cuatro etapas (GSPO, Decomp-SDPO con profesor privilegiado, GSPO anclado por KL y KL-GSPO calibrado por longitud) que optimiza contra un oraculo de comportamiento real. Este oraculo combina fuzzing diferencial en sandbox `bwrap`, sanitizadores AddressSanitizer/UBSan y una metrica de *Crash-Parity*, verificando que el codigo descompilado no solo recompile, sino que preserve el comportamiento del binario original.

El resultado es relevante para el campo de la seguridad ofensiva y defensiva: el adaptador supera a SK2Decompile-6.7B y al propio modelo base en todos los benchmarks reportados, con un 86,59% de re-ejecucion correcta en HumanEval Track B y un 91,41% en el conjunto fuera de distribucion OOD-454 bajo fuzzing estricto. El adaptador pesa 1,5 GB y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Looped-MoE |
| Parametros totales | 26.400 millones (modelo base); adaptador de 1.415,75 MB con 434 tensores |
| Parametros activos | 3.400 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (especializado en generacion de codigo C) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base `thinkingmachines/Inkling-2-Mini` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 434 tensores (1.415,75 MB) aplicado sobre `thinkingmachines/Inkling-2-Mini`, un modelo de arquitectura Looped-MoE con 26.400 millones de parametros totales y 3.400 millones activos por token. La naturaleza MoE del base permite que el adaptador especialice el comportamiento con un coste computacional de inferencia relativamente bajo en comparacion con un modelo denso del mismo tamano total.

El entrenamiento sigue un pipeline RLVR (*Reinforcement Learning with Verifiable Rewards*) en cuatro etapas: primero GSPO, despues Decomp-SDPO con un profesor privilegiado, a continuacion GSPO anclado por divergencia KL y finalmente KL-GSPO con calibracion de longitud. La senal de recompensa no proviene de juicios humanos ni de similitud textual, sino de un oraculo de comportamiento: el codigo descompilado se compila, se ejecuta en un sandbox `bwrap` endurecido, se somete a fuzzing diferencial contra el binario original y se valida con AddressSanitizer y UBSan, incluyendo una metrica de Crash-Parity. El dataset asociado (`rexion-ai/rosetta-datasets`) contiene 5.908 ejemplos de entrenamiento y 10 splits de evaluacion, con entradas generadas por Ghidra 12.2 en modo libre y estrictamente ciego (`--no_signature`).

## Capacidades

- Descompilacion ciega de binarios a codigo C funcionalmente equivalente, sin disponer de firmas ni simbolos.
- Generacion de codigo C que recompila y preserva el comportamiento observable del binario original (verificado por fuzzing diferencial).
- Razonamiento multi-paso orientado a reconstruccion de flujo de control, estructuras de datos y logica de funciones.
- Modo de reparacion iterativa (*Rosetta-Repair*): con los mismos pesos, permite hasta 3 turnos ciegos de correccion sobre el codigo generado.
- Analisis de seguridad: identificacion de vulnerabilidades verificadas con PoCs sobre funciones simbolizadas (`func0`).
- Capacidad de operar sobre salida de Ghidra 12.2 en modo libre.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: parcial, mediante el bucle de reparacion multi-turno descrito.
- Capacidades multilingues: no disponible; la salida esta orientada a codigo C.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Analisis de malware: el adaptador permite reconstruir la logica de funciones ofuscadas o sin simbolos de muestras binarias, generando pseudocodigo C que un analista puede revisar, y validando mediante fuzzing que el comportamiento reconstruido coincide con el original.
- Auditoria de seguridad de software propietario: a partir de un binario sin simbolos, Rosetta produce C recompilable que facilita la busqueda de vulnerabilidades y la verificacion de PoCs, como demuestra su resultado de 78/108 PoCs verificadas sobre el conjunto Qwen3.8-27B.
- Recuperacion de codigo fuente perdido: cuando solo se conserva un ejecutable, el adaptador puede generar una aproximacion funcional del C original, util para mantenimiento de sistemas legacy.
- Formacion en ingenieria inversa: el pipeline de reparacion multi-turno (88,87% de re-ejecucion correcta en Track A) permite usar el modelo como tutor que itera sobre el codigo generado hasta que este se comporta como el binario.
- Integracion en pipelines de analisis automatizado: el adaptador se puede encadenar con Ghidra 12.2 en flujos CI/CD de triaje de muestras, ya que el oraculo de verificacion (fuzzing + ASan) es reproducible y automatizable.
- Investigacion en RLVR: el codigo y el verificador publicados en GitHub permiten reutilizar el pipeline de cuatro etapas para otros dominios con recompensas verificables por comportamiento.
- Deteccion de paridad de fallos (*crash parity*): util para comparar si una reimplementacion o parche preserva exactamente los modos de fallo del binario original, relevante en ingenieria de compatibilidad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre descompilacion ciega estricta (`--no_signature`) con Ghidra 12.2 libre. La columna Rosetta corresponde a 1 pasada; Rosetta-Repair a 3 turnos ciegos con los mismos pesos.

| Benchmark | Rosetta (e=0.55) | Rosetta (e=0.95) | Base (sin RL) | SK2Decompile-6.7B | Rosetta-Repair |
|---|---:|---:|---:|---:|---:|
| HumanEval Track B (656, re-exe / fuzz) | 86,59% / 81,40% | 86,59% / 83,54% | 76,83% / 76,68% | — | — |
| HumanEval Track A (656, re-exe / fuzz) | 76,98% / 72,10% | 78,20% / 74,09% | 63,41% / 63,57% | 58,99% / 57,47% | 88,87% / 88,11% |
| 8-Bench Pooled (1.481, fuzz estricto) | 79,47% | 81,09% | 73,19% | 57,60% | 90,48% |
| OOD-454 (454, fuzz estricto) | 89,87% | 91,41% | 86,56% (e=0.95: 87,67%) | 50,44% | 95,59% |
| Qwen3.8-27B Verified PoCs (108 vulnerabilidades) | 77/108 (71,3%) | 78/108 (72,2%) | 71/108 (e=0.95) | 56/108 (51,9%) | 76/108 (70,4%) |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 1,5 GB, pero requiere cargar el modelo base completo de 26.400 millones de parametros. En FP16 el base necesita aproximadamente 53 GB de VRAM; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14 GB. Estas cifras son estimaciones a partir del tamano del modelo, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) para 4 bits con margen limitado para contexto.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, siempre que el contexto sea moderado.
- Opciones de despliegue: al ser un adaptador PEFT, se puede servir con vLLM o TGI fusionando el adaptador en el base, o con llama.cpp/Ollama si se convierte el base a GGUF y se aplica el adaptador. El pipeline de evaluacion del autor usa Ghidra 12.2 y un sandbox `bwrap`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (8-Bench fuzz) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rosetta (sobre Inkling-2-Mini) | 26,4B totales / 3,4B activos + LoRA r=32 | no disponible | 81,09% (e=0.95) | Apache-2.0 | Hugging Face (adaptador) |
| Inkling-2-Mini (base sin RL) | 26,4B totales / 3,4B activos | no disponible | 73,19% | no disponible | Hugging Face |
| SK2Decompile-6.7B | 6,7B | no disponible | 57,60% | no disponible | no disponible |

La comparativa se limita a los modelos incluidos en los benchmarks del autor. No se dispone de datos de otros descompiladores neuronales en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere descargar y cargar el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B parametros), lo que implica un coste de hardware y almacenamiento muy superior al del propio adaptador.
- Los benchmarks se han generado con Ghidra 12.2 en modo libre y estrictamente ciego; el rendimiento puede degradarse con otras versiones de Ghidra, otros descompiladores o binarios con ofuscacion agresiva.
- La evaluacion se centra en codigo C; no hay evidencia publicada de rendimiento sobre C++, Rust, Go u otros lenguajes.
- Riesgo de alucinacion: el modelo puede generar codigo que recompile pero no preserve el comportamiento; por eso el autor insiste en la verificacion por fuzzing diferencial y Crash-Parity, que el usuario debe replicar en produccion.
- No se han publicado analisis de sesgos ni evaluaciones de robustez frente a binarios adversariales o maliciosos.
- Uso dual: la capacidad de descompilar binarios sin simbolos es aplicable tanto a auditoria defensiva como a ingenieria inversa ofensiva; el usuario debe respetar la legalidad aplicable en su jurisdiccion.
- La licencia Apache-2.0 del adaptador no exime de verificar la licencia del modelo base, que no se detalla en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados reportados.
- No se especifican la longitud de contexto, los idiomas soportados ni los formatos de cuantizacion probados del modelo fusionado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/rexion-ai/rosetta
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/rexion-ai/rosetta-datasets
- Paper: https://decomp.rcx86.me/PAPER.pdf
- Pagina del proyecto: https://decomp.rcx86.me/
- Codigo y verificador: https://github.com/HACKE-RC/rosetta
