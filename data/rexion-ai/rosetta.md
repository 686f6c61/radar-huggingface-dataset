# rexion-ai/rosetta

## Resumen

Rosetta es un adaptador LoRA de rango 32 desarrollado por rexion-ai (autor: Rahul Chandelkar) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un Looped-MoE de 26.400 millones de parametros totales y 3.400 millones activos. El adaptador esta especializado en descompilacion de binarios y ingenieria inversa: dado el pseudocodigo C que produce Ghidra 12.2 a partir de un binario, el modelo genera codigo C funcionalmente equivalente que compila y se comporta de forma identica al original.

La relevancia del modelo reside en su metodo de entrenamiento: un pipeline de aprendizaje por refuerzo en cuatro etapas (GSPO, Decomp-SDPO con profesor privilegiado, GSPO anclado en KL y KL-GSPO calibrado por longitud) verificado contra un oraculo diferencial de ejecucion que combina fuzzing en sandbox `bwrap`, AddressSanitizer (ASan/UBSan) y una metrica de paridad de fallos (Crash-Parity). Esto lo diferencia de aproximaciones supervisadas previas, ya que la recompensa se basa en comportamiento observable del binario, no en similitud textual con el codigo fuente.

El adaptador ocupa 1.415,75 MB (434 tensores) y se distribuye con licencia Apache-2.0. Esta pensado para investigadores en seguridad, analistas de malware y equipos de respuesta a incidentes que necesitan recuperar codigo fuente de binarios sin simbolos (modo `--no_signature`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Looped-MoE (modelo base Inkling-2-Mini) |
| Parametros totales | 26.400 millones (modelo base); adaptador LoRA de rango 32 con 434 tensores |
| Parametros activos | 3.400 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el dominio de trabajo es codigo C y pseudocodigo de descompilador) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` (PEFT) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un Looped-MoE de 26.400 millones de parametros totales con 3.400 millones activos por token. Sobre el se aplica un adaptador LoRA de rango 32 que modifica 434 tensores, con un peso total de 1.415,75 MB. El adaptador se entrena exclusivamente para la tarea de descompilacion, por lo que no se espera que preserve capacidades generales del modelo base fuera de ese dominio.

El entrenamiento sigue un pipeline RLVR (reinforcement learning with verifiable rewards) en cuatro etapas: (1) GSPO inicial, (2) Decomp-SDPO con un profesor privilegiado, (3) GSPO anclado en KL para evitar deriva respecto al modelo base y (4) KL-GSPO con calibracion de longitud. La funcion de recompensa se calcula mediante un oraculo diferencial: el codigo C generado se compila, se ejecuta en un sandbox `bwrap` endurecido con ASan/UBSan y se compara su comportamiento (incluida la paridad de fallos, Crash-Parity) con el del binario original sobre entradas generadas por fuzzing. Los datos de entrenamiento provienen del dataset `rexion-ai/rosetta-datasets`, con 5.908 ejemplos de entrenamiento y 10 splits de evaluacion. El paper asociado es arXiv:2612.12500.

## Capacidades

- Descompilacion de binarios a codigo C funcionalmente equivalente, partiendo del pseudocodigo de Ghidra 12.2.
- Trabajo en modo ciego (`--no_signature`), es decir, sin nombres de simbolos ni informacion de depuracion.
- Generacion de codigo C compilable que pasa verificacion diferencial de ejecucion y de paridad de fallos.
- Reparacion iterativa: con los mismos pesos, el modo Rosetta-Repair realiza hasta 3 turnos ciegos de correccion sobre el codigo generado.
- Analisis de seguridad: identificacion de vulnerabilidades verificadas con PoC sobre binarios simbolizados (`func0`).
- Razonamiento multi-paso orientado a la tarea (compilar, ejecutar, comparar, corregir) como parte del bucle de RL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues generales: no disponibles; el dominio es codigo C y pseudocodigo de descompilador.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Analisis de malware: el modelo permite recuperar codigo C legible de muestras binarias sin simbolos, lo que facilita la revision manual por parte de analistas y la busqueda de indicadores de comportamiento malicioso.
- Respuesta a incidentes: ante un binario sospechoso encontrado en produccion, el adaptador genera una version C compilable que se puede auditar y comparar con el original mediante el oraculo diferencial.
- Recuperacion de codigo fuente perdido: para software legacy del que solo se conserva el ejecutable, Rosetta produce una aproximacion funcional que sirve como base para mantenimiento o reimplementacion.
- Auditoria de seguridad de dependencias binarias: integrado en pipelines de CI/CD, puede descompilar librerias de terceros y alimentar analisis estaticos o revisiones de vulnerabilidades.
- Investigacion en descompilacion: sirve como referencia reproducible para comparar metodos supervisados y de RL, con un verifier publico en GitHub y datasets abiertos.
- Formacion y docencia en ingenieria inversa: el modelo permite generar pares (binario, C equivalente) verificados para construir ejercicios y material didactico.
- Deteccion de vulnerabilidades en firmware: aplicable a binarios de dispositivos embebidos donde no se dispone de fuentes, generando candidatos a PoC verificables.

## Benchmarks y rendimiento

Resultados publicados en la model card, en modo estrictamente ciego (`--no_signature`) con Ghidra 12.2 gratuito:

| Benchmark | Rosetta (e=0.55, 1 pasada) | Rosetta (e=0.95, 1 pasada) | Base (e=0.35, sin RL) | SK2Decompile-6.7B | Rosetta-Repair (3 turnos ciegos) |
|---|---:|---:|---:|---:|---:|
| HumanEval Track B (656, re-ejecucion / fuzz) | 86,59% / 81,40% | 86,59% / 83,54% | 76,83% / 77,74% | — | — |
| HumanEval Track A (656, re-ejecucion / fuzz) | 76,98% / 72,10% | 78,20% / 74,09% | 63,41% / 63,57% | 58,99% / 57,47% | 88,87% / 88,11% |
| 8-Bench agrupado (1.481, fuzz estricto) | 79,47% | 81,09% | 73,19% | 57,60% | 90,48% |
| OOD-454 (454, fuzz estricto) | 89,87% | 91,41% | 86,56% (e=0.95: 87,67%) | 50,44% | 95,59% |
| PoC verificados Qwen3.8-27B (108 vulnerabilidades, `func0` simbolizado) | 77/108 (71,3%) | 78/108 (72,2%) | 71/108 (e=0.95) | 56/108 (51,9%) | 76/108 (70,4%) |

## Requisitos de hardware

- El adaptador LoRA pesa 1,5 GB, pero requiere cargar el modelo base Inkling-2-Mini (26.400 millones de parametros totales, 3.400 millones activos) para inferencia.
- VRAM estimada para el modelo base en BF16: en torno a 52-55 GB solo para pesos, mas overhead de activaciones y cache KV; con cuantizacion de 8 bits se reduce aproximadamente a 27-28 GB, y a 4 bits a unos 14-16 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantizacion 8 bits; RTX 4090 24 GB o RTX 5090 32 GB con cuantizacion 4 bits.
- Cabe en GPU de consumo (RTX 4090, RTX 5090) solo con cuantizacion agresiva y posible offload de capas a CPU.
- Despliegue: al ser un adaptador PEFT, se carga con `transformers` + `peft`; para servirlo en produccion se puede combinar con vLLM, TGI o llama.cpp (previa conversion del modelo fusionado a GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado principal (fuzz estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rosetta (este modelo) | 26,4B totales / 3,4B activos + LoRA r32 | no disponible | 81,09% en 8-Bench; 91,41% en OOD-454 | Apache-2.0 | Hugging Face (adaptador) |
| SK2Decompile-6.7B | 6,7B | no disponible | 57,60% en 8-Bench; 50,44% en OOD-454 | no disponible | no disponible |
| Modelo base Inkling-2-Mini (sin RL) | 26,4B totales / 3,4B activos | no disponible | 73,19% en 8-Bench; 86,56% en OOD-454 | no disponible | Hugging Face |
| Qwen3.8-27B (referencia de vulnerabilidades) | 27B | no disponible | 71/108 PoC verificados (con e=0.95) | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para descompilacion de binarios; no se debe esperar un rendimiento generalista en otras tareas.
- El dominio de entrada es el pseudocodigo de Ghidra 12.2; otros descompiladores (IDA, Binary Ninja, RetDec) pueden degradar la calidad de forma no medida.
- Los benchmarks publicados son del propio autor; no se han replicado de forma independiente en la informacion disponible.
- El modo de reparacion multi-turno (Rosetta-Repair) mejora los resultados, pero multiplica el coste computacional por el numero de turnos.
- Riesgo de alucinacion: el modelo puede generar codigo C que compile pero no sea funcionalmente equivalente; por eso el flujo recomendado incluye verificacion diferencial con el oraculo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de idioma: el modelo opera sobre codigo C y pseudocodigo; no se ha evaluado su comportamiento en otros lenguajes de programacion.
- La licencia Apache-2.0 cubre el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base Inkling-2-Mini.
- El uso en produccion requiere integrar el verifier (sandbox `bwrap`, ASan/UBSan) para validar las salidas; sin el, la fiabilidad del codigo generado no esta garantizada.
- El pipeline de RL asume acceso a ejecucion diferencial; entornos sin capacidad de ejecutar binarios no pueden aprovechar la verificacion automatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rexion-ai/rosetta
- Dataset: https://huggingface.co/datasets/rexion-ai/rosetta-datasets
- Paper (PDF): https://rosetta.rcx86.me/PAPER.pdf
- Pagina del proyecto: https://rosetta.rcx86.me/
- Codigo y verifier: https://github.com/HACKE-RC/rosetta
- Referencia arXiv: arXiv:2612.12500
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
