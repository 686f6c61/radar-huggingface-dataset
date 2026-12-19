# Synchopate/Darwin-Reverse-Engineering-Frozen-GGUF

## Resumen

Darwin Reverse Engineering (Frozen) es un checkpoint GGUF publicado por Synchopate que compila en pesos estandar las capacidades de ingenieria inversa binaria aprendidas por su modulo de aprendizaje continuo Darwin v7.1, construido sobre el modelo base Inkling-2-Mini (de thinkingmachines). El resultado es un modelo de 26.070.385.152 parametros fisicos con 3,4B activos por token, arquitectura MoE de transformer con bucles (24 capas fisicas / 48 logicas), pensado para tareas de reparacion y analisis de codigo binario junto con capacidades generales de generacion de texto.

La relevancia de esta publicacion es de verificabilidad: el motor de aprendizaje continuo, el pipeline de entrenamiento y el compilador de Darwin siguen siendo propietarios, pero este GGUF permite a cualquier investigador ejecutar y auditar el comportamiento en software abierto sin hooks personalizados. El autor reporta mediciones directas sobre el binario congelado (36/36 en el conjunto General-36 y 15/21 en reparacion ciega sobre las 21 tareas discordantes de OOD-454), aunque advierte explicitamente de que no ha re-ejecutado las 433 tareas restantes del suite completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de transformer con bucles (looped transformer), 24 capas fisicas / 48 logicas |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF v3 (checkpoint congelado de 18,20 GiB); no se detalla el esquema de cuantizacion interno |
| Idiomas soportados | Ingles (en), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (fichero unico `Darwin-Reverse-Engineering-Frozen.gguf`, 19.538.982.272 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `inkling2_loop` del base Inkling-2-Mini: un transformer con mezcla de expertos y capas repetidas en bucle, con 24 capas fisicas que se recorren para dar 48 capas logicas y 3,4B parametros activos sobre 26,07B totales. Sobre ese backbone, Synchopate aplico su modulo Darwin v7.1 (originalmente un modulo de aprendizaje continuo con backbone congelado de 21,68 MB) y compilo la competencia resultante directamente en pesos GGUF estandar, de modo que no requiere runtime propietario ni neuronas adicionales.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El autor menciona que la evaluacion de referencia se hizo con un harness OOD-454 de reparacion binaria en dos turnos con oraculo diferencial `clang` ASan/UBSan, y compara contra un LoRA GRPO de rango 32 denominado Rosetta, pero no detalla el corpus de entrenamiento ni el proceso de optimizacion.

## Capacidades

- Generacion de texto conversacional en ingles e italiano.
- Ingenieria inversa binaria: reparacion ciega de tareas de reverse engineering en dos turnos con verificacion diferencial (CEGAR).
- Razonamiento de varios pasos orientado a diagnostico y correccion de codigo compilado.
- Capacidades generales de QA, generacion y controles de compilacion C11 (segun el conjunto General-36 del autor).
- Compatibilidad drop-in con `llama.cpp` b12604+, Ollama, LM Studio y backends CUDA, Metal y Vulkan.
- Aceleracion opcional en CPU y configuraciones hibridas mediante `llama-modchip v4.2.0`.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Reparacion automatica de binarios: el modelo puede recibir un binario y la salida de un oraculo diferencial (ASan/UBSan) y proponer parches en dos turnos, que es exactamente el escenario para el que se certifico en OOD-454.
- Auditoria de seguridad de codigo compilado: analisis de funciones sospechosas y generacion de hipotesis sobre comportamiento indefinido o corrupcion de memoria, aprovechando el entrenamiento especifico en reverse engineering.
- Asistente de desarrollo en C/C++: explicacion de errores de compilacion y propuestas de correccion en pipelines locales, con la ventaja de ejecutarse en CPU sin GPU dedicada.
- Despliegue en portatiles y estaciones sin GPU: con 18,20 GiB en disco cabe en equipos de 24-32 GB de RAM o Macs Apple Silicon de 24 GB o mas, lo que permite uso offline en entornos aislados.
- Investigacion reproducible en aprendizaje continuo: el checkpoint congelado sirve como referencia para comparar tecnicas de adaptacion sobre un backbone fijo sin depender de hooks propietarios.
- Evaluacion de modelos en entornos regulados: al ser Apache 2.0 y GGUF estandar, puede integrarse en infraestructura propia con trazabilidad de SHA-256 y verificacion de integridad.
- Generacion de texto bilingue ingles-italiano: tareas de documentacion tecnica o soporte en esos dos idiomas, aunque el alcance multilingue es limitado.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre este GGUF congelado con `llama-server` estandar (sin flags de runtime Darwin), decodificacion greedy y reparacion ciega CEGAR en dos turnos:

| Subconjunto | Monza-RS v3 Base (GGUF estandar) | Darwin v7.1 Raw Hook | Darwin Reverse Engineering (Frozen) |
|---|---:|---:|---:|
| General-36 (QA20 + GEN10 + CTRL6) | 36/36 | 36/36 | 36/36 (20/20, 10/10, 6/6 C11) |
| OOD-454 Discordant-21: reparacion ciega (CG) | 6/21 (28,6%) | 15/21 (71,4%) | 15/21 (71,4%) |
| OOD-454 Discordant-21: single-shot Pass 1 (1P) | 3/21 (14,3%) | 8/21 (38,1%) | 12/21 (57,1%) |
| Tamano en disco | 14,34 GiB | 14,34 GiB + 21,7 MB | 18,20 GiB (19.538.982.272 bytes) |

El autor cita tambien una certificacion previa de Darwin v7.1 sobre el suite completo OOD-454: 434/454 en reparacion ciega en dos turnos frente a 429/454 de Rosetta (LoRA rango 32 GRPO, p = 0,3593) y 425/454 del Monza Base congelado. No se han re-ejecutado las 433 tareas concordantes del suite sobre este binario compilado, por lo que ese 434/454 no debe atribuirse a este checkpoint sin verificacion independiente.

## Requisitos de hardware

- VRAM/RAM estimada: 18,20 GiB en disco; el autor indica que funciona en hosts de 24-32 GB de RAM, Macs Apple Silicon de 24 GB o mas, o GPUs con 24 GB o mas de VRAM. Contextos largos incrementan el consumo de cache KV.
- GPUs recomendadas: cualquier GPU con 24 GB o mas (por ejemplo RTX 3090, RTX 4090, A100, H100) mediante CUDA, Metal o Vulkan.
- Consumer GPU: cabe en RTX 3090/4090 de 24 GB y en Macs Apple Silicon de 24 GB o mas; no cabe en GPUs de 8-16 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: `llama.cpp` b12604+ (llama-server), Ollama, LM Studio, CUDA, Metal, Vulkan; aceleracion opcional en CPU e hibrido con `llama-modchip v4.2.0`. El autor advierte que el snippet autogenerado de Colab con `llama-cpp-python` no soporta aun la arquitectura `inkling2_loop`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD-454 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin Reverse Engineering (Frozen) | 26,07B totales / 3,4B activos | no disponible | 15/21 CG y 12/21 1P en Discordant-21 (medido en este GGUF) | Apache 2.0 | GGUF publico en Hugging Face |
| Darwin v7.1 Raw Hook | 26,07B + modulo 21,7 MB | no disponible | 434/454 en suite completo (certificado); 15/21 CG y 8/21 1P en Discordant-21 | no disponible | Requiere runtime propietario |
| Inkling-2-Mini-Monza-RS-v3 (base) | 26,07B totales / 3,4B activos | no disponible | 425/454 en suite completo; 6/21 CG en Discordant-21 | no disponible | GGUF publico en Hugging Face |
| Rosetta (LoRA rango 32 GRPO) | no disponible | no disponible | 429/454 en suite completo | no disponible | no disponible |

## Limitaciones y advertencias

- Verificacion parcial: solo se han medido 36 tareas generales y 21 tareas discordantes de OOD-454; las 433 restantes no se re-ejecutaron sobre este GGUF congelado.
- El propio autor reconoce que el modulo Darwin original es propietario y que este checkpoint es una compilacion congelada, sin garantia de que el comportamiento generalice fuera de las tareas evaluadas.
- Sesgos conocidos: no disponibles; el modelo solo declara soporte para ingles e italiano, por lo que el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no documenta si el modelo base Inkling-2-Mini impone condiciones adicionales.
- Compatibilidad: requiere `llama.cpp` b12604+ o software que reconozca la arquitectura `inkling2_loop`; herramientas como `llama-cpp-python` pueden no funcionar todavia.
- El autor solicita explicitamente reportes de discrepancias frente al scorecard de referencia para documentar regresiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synchopate/Darwin-Reverse-Engineering-Frozen-GGUF
- Modelo base (GGUF): https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Scorecard OOD-454 y verificador SHA-256: https://github.com/synchopate/darwin-ood454-scorecard
- Runtime llama-modchip v4.2.0: https://github.com/synchopate/llama-modchip
- Notebook de Colab: https://colab.research.google.com/github/synchopate/llama-modchip/blob/main/notebooks/darwin_re_frozen_colab.ipynb
