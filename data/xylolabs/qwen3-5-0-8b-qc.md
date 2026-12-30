# Xylolabs/Qwen3.5-0.8B-QC

## Resumen

Xylolabs/Qwen3.5-0.8B-QC es un paquete de context binaries cuantizados para la NPU Qualcomm Hexagon, derivado de Qwen/Qwen3.5-0.8B (revision `2fc06364715b`) y distribuido por el proyecto independiente Xylolabs. No es un modelo nuevo: es una reempaquetado en formato ONNX Runtime QNN (`onnxruntime-qnn`) pensado para ejecutarse en aceleradores Hexagon mediante QNN, no en GPU ni CPU convencional.

El paquete contiene dos context binaries con pesos compartidos, en configuracion AR=8 y AR=1, con precision W8A16, estado recurrente UINT16 y cache KV UINT8, mas una LM head tambien W8A16, repartidos en dos dominios de proteccion FastRPC y con `ctx_len=1024`. El modelo base es un decoder hibrido de 24 capas que combina 18 capas Gated DeltaNet con 6 capas de atencion GQA con RoPE parcial.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de lenguaje de menos de mil millones de parametros, con estado recurrente y cache KV reducida, en hardware Qualcomm DragonWing de gama IoT (QCS6490), a 14,19 tok/s en decodificacion y 18,07-69,43 tok/s en prefill con `pp128`. Es un caso de despliegue en el borde, no un candidato para servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder hibrido: 18 capas Gated DeltaNet y 6 capas GQA con Partial-RoPE (24 capas) |
| Parametros totales | 0,8B (segun nombre del modelo base; no se detalla desglose en la model card) |
| Parametros activos | No aplica en el paquete; el modelo base declara MoE disperso como parte de su arquitectura hibrida, sin cifra disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024` en los context binaries) |
| Tipos de cuantizacion | W8A16 en pesos de shards y LM head; estado recurrente UINT16; cache KV UINT8 |
| Idiomas soportados | Ingles, chino, coreano y multilingue (model card base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Context binaries QNN / ONNX Runtime QNN (repo de 1,3 GB; shards y head suman 767,3 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformador hibrido: 18 de sus 24 capas son Gated DeltaNet (redes de estado con atencion linear recurrente) y 6 son capas de atencion con Grouped Query Attention y RoPE parcial. Esta combinacion reduce el coste de atencion de contexto largo y explica que el paquete pueda mantener un estado recurrente en UINT16 y una cache KV comprimida a UINT8 en lugar de decenas de gigabytes de KV cache en BF16. La card base describe tambien un MoE disperso, aprendizaje multimodal con fusion temprana y entrenamiento con RL a escala de millones de agentes, sin cifras de tokens ni de dataset.

El paquete QC se obtiene por cuantizacion del modelo base: dos context binaries con pesos compartidos (uno con `AR=8` para prefill y otro con `AR=1` para decodificacion), divididos en dos dominios FastRPC, mas una LM head W8A16. Segun la card, durante el proceso de calibracion se excluyeron 4 de las 96 preguntas de verificacion porque sus prompts contienen su contenido. No se detalla metodologia de calibracion (GPTQ/BFP segun los repositorios enlazados), ni datos de RLHF o DPO especificos de este empaquetado.

## Capacidades

- Generacion de texto autoregresiva en el chip, con ventana de 1024 tokens.
- Prefill paralelizado mediante `--use-ar-prefill` (hasta 8 tokens de una vez) y paso a paso por defecto.
- Capacidades heredadas del modelo base: razonamiento, codigo, matematicas y comprension visual declaradas por Qwen para Qwen3.5, aunque el empaquetado QC es de texto (`pipeline_tag: text-generation`).
- Multilingue: ingles, chino, coreano en la card del paquete; la base declara cobertura de 201 idiomas y dialectos.
- Arquitectura hibrida que permite mantener el estado en memoria reducida (UINT16) sin recomputar todo el contexto.
- No se documenta soporte de tool calling, function calling ni modo agente en el paquete. La card base menciona agentes y razonamiento multi-paso como capacidades de Qwen3.5.
- Ejecucion en NPU Qualcomm Hexagon HTP v68 en modo `burst` con un unico nucleo Cortex-A78 asignado (`taskset -c 4`).

## Casos de uso

- Asistentes embebidos sin conexion en dispositivos con QCS6490: el paquete ocupa 767,3 MB de binarios y un RSS de 428 MB, lo que permite desplegarlo en placas DragonWing con memoria limitada.
- Q&A local en ingles, chino y coreano: con 58-61 respuestas correctas sobre 92 preguntas cortas en la evaluacion publicada, sirve para consultas factuales simples y sumas, no para tareas complejas.
- Clasificacion y etiquetado en el borde: ventana de 1024 tokens suficiente para resenias, tickets o mensajes cortos, ejecutando en NPU mientras la CPU queda libre.
- Prototipado de agentes sobre hardware: la arquitectura Gated DeltaNet admite estado recurrente compacto, interesante para probar flujos multi-turno en dispositivos de baja memoria.
- Validacion de pipelines ONNX Runtime QNN: los dos dominios FastRPC y los dos context binaries (AR=8 y AR=1) sirven como referencia reproducible para medir throughput de prefill y decode en Hexagon.
- Evaluacion comparativa de cuantizacion: la tabla de exactitud (61/92 en BF16 frente a 61/92 del paquete) permite estudiar la perdida real de W8A16 con estado UINT16.
- Investigacion de modelos hibridos de menos de 1B parametros: sirve como banco de pruebas para delta networks en inferencia de baja latencia.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, un nucleo Cortex-A78, `pp128`/`tg32`, `ctx_len=1024`, 2 dominios de proteccion):

| Hardware | Precision | Binarios (shards+head) | Prefill (`pp128`) | Decode (`tg32`) | RSS / Temp |
|---|---:|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 767,3 MB | 18,07 tok/s (por defecto) / 69,43 tok/s (`--use-ar-prefill`) | 14,19 tok/s | 428 MB / 55,1 °C |

Exactitud, 92 preguntas cortas en ingles y coreano con decodificacion greedy:

| Modelo | Correctas | Texto identico al original |
|---|---:|---:|
| Qwen/Qwen3.5-0.8B, BF16 | 61 de 92 | no disponible |
| Este paquete, QCS6490 | 61 de 92 | 63 |
| Este paquete con `--use-ar-prefill` | 61 de 92 | 70 |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar publicados para este empaquetado en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) validada; el paquete depende de `onnxruntime-qnn` y de `fastrpc` (1.0.7 en la placa; `sudo apt install fastrpc-dev`).
- Memoria: 767,3 MB de binarios en disco y 428 MB de RSS en ejecucion segun la medicion.
- No cabe en GPU consumer ni en x86: no es un checkpoint GGUF o safetensors, sino context binaries QNN.
- CPU: se asigna un nucleo Cortex-A78 con `taskset -c 4`; no se documentan requisitos de CPU x86.
- Despliegue: ONNX Runtime con el proveedor QNN, script `run_qwen3_5_qcs6490.py` y `qnn_multipd.py` incluidos en el repo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y throughput: 14,19 tok/s en decode y 69,43 tok/s en prefill con `--use-ar-prefill` en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el mismo hardware | Licencia | Formato |
|---|---:|---:|---|---|---|
| Qwen/Qwen3.5-0.8B (BF16) | 0,8B | No disponible en la card | 61/92 exactitud; no hay tok/s en NPU | Apache 2.0 | Transformers / safetensors |
| Xylolabs/Qwen3.5-0.8B-QC | 0,8B | 1024 | 61/92 exactitud; 14,19 tok/s decode, 69,43 tok/s prefill | Apache 2.0 | ONNX Runtime QNN |
| Alternativas QNN del mismo rango | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos publicados en la informacion disponible sobre otros empaquetados QNN comparables que permitan una comparativa numerica real.

## Limitaciones y advertencias

- Hardware especifico: solo se ha medido en QCS6490 DragonWing (Hexagon HTP v68); no hay garantia de funcionamiento en otros chips Qualcomm ni en x86 o GPU.
- Contexto reducido a 1024 tokens, muy por debajo de lo que admite Qwen3.5 en GPU, lo que descarta tareas con contexto largo.
- Riesgo de alucinacion y exactitud limitada: 61 de 92 respuestas correctas en preguntas cortas, lo que deja margen de error relevante para produccion.
- Evaluacion de exactitud solo en 92 preguntas cortas en ingles y coreano, no representativa de tareas de codigo o razonamiento.
- No se documentan sesgos especificos del paquete; el modelo base declara entrenamiento multilingue de 201 idiomas y dialectos, con cobertura efectiva no medida.
- Licencia Apache 2.0 heredada de Qwen3.5-0.8B; permite uso comercial, pero el proyecto es independiente y no cuenta con respaldo de Qualcomm.
- Changelog del 29 de diciembre de 2026: `run_qwen3_5_qcs6490.py` y `qnn_multipd.py` se sustituyeron porque las versiones anteriores podian colgar la placa; los ficheros de pesos anteriores al 27 de diciembre de 2026 deben descargarse de nuevo.
- Dos dominios de proteccion FastRPC: la configuracion de reparto de memoria entre dominios debe revisarse si se adapta a otras placas.
- Sin soporte documentado de tool calling ni de agentes en el paquete; no se comprueba esa capacidad en las pruebas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat Qwen: https://chat.qwen.ai
