# ufadev/Inkling-2-Mini-VQ4D-v3-W3

## Resumen

Inkling-2-Mini-VQ4D-v3-W3 es una cuantizacion de 3 bits hibrida mediante cuantizacion vectorial de reticulado (lattice vector quantization) del modelo base thinkingmachines/Inkling-2-Mini, un MoE con nucleo en bucle ("looped MoE") de 26,4B parametros. Lo publica el usuario ufadev en Hugging Face con licencia Apache 2.0 y un tamano de repositorio de 8,7 GB (el autor declara ~8,3 GiB de pesos).

El modelo no es un modelo nuevo, sino una version comprimida pensada para ejecutarse en equipos con 16 GB o mas de memoria: Apple Silicon desde 16 GB y GPU NVIDIA RTX 4080/4090/5080 con 16 GB o mas. El objetivo es acercar la fidelidad de la cuantizacion de 3 bits a la de FP16 o Q4_K_M mediante cuantizacion vectorial con tablas de consulta (LUT), lo que permite desplegar un MoE de 26,4B en hardware de consumo.

El paquete combina tres capas de cuantizacion diferentes segun la region del modelo: el nucleo en bucle L06..L17 usa VQ4D-12b-sgn a 3,125 bits por peso, las capas externas (L00..L05 y L18..L23) usan VQ4D-u8 a 2,125 bits por peso, y se anade una LoRA de recuperacion entrenada con destilacion KL. La relevancia practica es la reduccion de huella de memoria a menos de un tercio del modelo base manteniendo una relacion senal-ruido de cuantizacion (SQNR) relativamente alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (transformer con nucleo en bucle, segun model card del cuantizador) |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4D-12b-sgn (3,125 bpw, LUT 2048x4D antipodal) en nucleo L06..L17; VQ4D-u8 (2,125 bpw) en capas externas L00..L05 y L18..L23; LoRA de recuperacion r=32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LUT/safetensors + LoRA en carpeta `lora/`) |

Datos adicionales de la model card: la cuantizacion del nucleo tiene un SQNR declarado de 16,06 dB y la de las capas externas de 10,20 dB. El tamano total declarado es de ~8,3 GiB.

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE de 26,4B parametros con un nucleo en bucle que ejecuta las capas L06..L17 en 3 pasadas. Este cuantizador aplica cuantizacion vectorial 4D con tablas de consulta antipodales de 2048 entradas a 4 dimensiones (`VQ4D-12b-sgn`, 3,125 bits por peso) a ese nucleo, donde la precision es mas critica por las pasadas repetidas, y una cuantizacion menos densa (`VQ4D-u8`, 2,125 bits por peso) a las capas externas, que se ejecutan una sola vez.

Sobre el modelo cuantizado se anade una LoRA de recuperacion de rango 32 entrenada durante 300 pasos con destilacion KL, sobre un dataset compuesto por 40% Python, 30% matematicas y 30% chat. La model card reporta que la perdida descendio de 0,683 a 0,336, lo que indica que la LoRA compensa parte de la perdida de precision introducida por la cuantizacion. No se aportan datos sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion de su dataset original.

## Capacidades

- Generacion de texto en el modelo base (capacidades especificas no detalladas en la model card del cuantizador).
- El cuantizador esta orientado a tareas de codigo Python, matematicas y conversacion (chat), segun la distribucion del dataset de recuperacion de la LoRA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Mode pensar o capacidades especiales: no disponible.

## Casos de uso

- Inferencia local de un MoE de 26,4B en Apple Silicon con 16 GB o mas: el modelo cabe en ~8,3 GiB, por lo que se puede ejecutar en un MacBook con memoria unificada de 16 GB usando `lattice-ml`, sin depender de la nube.
- Despliegue en GPU de consumo (RTX 4080/4090/5080 con 16 GB): la cuantizacion de 3 bits reduce el peso a la mitad respecto a una cuantizacion de 6 bits, permitiendo alojar un MoE de 26,4B completo en una sola GPU.
- Generacion de codigo Python con calidad cercana a Q4_K_M: la LoRA se entreno con un 40% de Python y la region de 3,125 bpw tiene 16,06 dB de SQNR, lo que la hace adecuada para autocompletado de codigo offline.
- Resolucion de problemas matematicos en entornos con memoria limitada: la LoRA incorpora un 30% de datos matematicos y el modelo cuantizado podria usarse en cuadernos locales o herramientas de evaluacion sin GPU de datacenter.
- Chat conversacional offline y mantenimiento de contexto con pocos recursos: el 30% de datos de chat de la LoRA y la reduccion de memoria permiten ejecutar un asistente conversacional local en portatiles con GPU de 16 GB.
- Investigacion en tecnicas de cuantizacion vectorial: la ficha y el repositorio sirven como ejemplo reproducible de cuantizacion hibrida por region (nucleo vs. capas externas) con recuperacion por LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de cuantizacion (SQNR de 16,06 dB en el nucleo y 10,20 dB en las capas externas) y la evolucion de la perdida de la LoRA de recuperacion (0,683 -> 0,336).

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,3 GiB de pesos mas overhead de activaciones y KV cache; no se especifica el overhead.
- GPU recomendadas: NVIDIA RTX 5080 o RTX 4090 (16 GB o mas); Apple Silicon con 16 GB o mas de memoria unificada.
- Cabe en GPU de consumo: si, en estas GPU con 16 GB o mas (RTX 4080/4090/5080). No se mencionan modelos con 8 GB o 12 GB.
- Opciones de despliegue: `lattice-ml` (https://github.com/neolite/lattice-ml) con backends Metal (Apple) y CUDA (NVIDIA). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/cuantizacion | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ufadev/Inkling-2-Mini-VQ4D-v3-W3 | 26,4B (MoE base) | VQ4D hibrido + LoRA | ~8,3 GiB | no disponible | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26,4B (MoE) | Pesos originales (probablemente BF16/FP16) | no disponible | no disponible | no disponible | Hugging Face |
| Cuantizacion Q4_K_M equivalente (referencia declarada por el autor) | 26,4B | 4 bits grupo (GGUF) | mayor que ~8,3 GiB | no disponible | no disponible | no disponible |

El autor declara que la region de 3,125 bpw tiene una fidelidad "cercana a Q4_K_M" pero no se aportan numeros de comparacion. No se dispone de datos de otros modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- El modelo es una cuantizacion de un modelo base; no se han publicado evaluaciones de calidad generativa (MMLU, HumanEval, GSM8K, etc.) que confirmen el rendimiento real frente al modelo original.
- La LoRA de recuperacion se entreno con una distribucion concreta (40% Python, 30% matematicas, 30% chat); el rendimiento en otros dominios o idiomas puede degradarse.
- La cuantizacion de 3 bits puede introducir degradacion en tareas de precision, razonamiento largo o generacion creativa, no medida en la model card.
- Se recomienda `lattice-ml` para cargar el modelo; no hay soporte conocido con vLLM, llama.cpp, Ollama o TGI.
- No se especifica la longitud de contexto nativa del modelo base ni su idioma principal.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no hay informacion sobre los terminos del modelo base thinkingmachines/Inkling-2-Mini, cuyos rios de licencia deberian verificarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 28 de diciembre de 2026, por lo que puede ser una publicacion reciente o no validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufadev/Inkling-2-Mini-VQ4D-v3-W3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de inferencia (lattice-ml): https://github.com/neolite/lattice-ml
