# unigilby/Qwen4-35B-A3B-SiOQ-9.1bpw-sm12x

## Resumen

Qwen4-35B-A3B-SiOQ-9.1bpw-sm12x es una cuantizacion de alta fidelidad del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario unigilby bajo licencia Apache 2.0. Se trata de una arquitectura MoE (mixture of experts) multimodal de tipo image-text-to-text, con 35.900 millones de parametros totales y 3.000 millones activos por token (de ahi el sufijo A3B). El checkpoint original se ha reempaquetado en el formato propietario SIOQ0001 v0.9.0 (Silicon-Optimized Quantization), un contenedor de pesos con mmap de copia cero y kernels CUDA especificos para la arquitectura Blackwell de NVIDIA.

La relevancia de esta publicacion radica en su receta de cuantizacion: en lugar de emplear NVFP4 de 4 bits, promueve todos los expertos MoE enrutados y los expertos MTP integrados a FP6 E2M3 nativo (6,25 bpw), alcanzando 9,1 bits por peso efectivos en el conjunto del modelo. Segun el autor, esto eleva la fidelidad numerica frente a la referencia BF16 sin cuantizar hasta un 61,46 % de coincidencia exacta en el token Top-1, frente al 51,04 % del NVFP4 estandar. El resultado es un checkpoint de 41,13 GB que cabe en los 128 GiB de memoria unificada de una DGX Spark GB10 (sm_121a) y ofrece 93 tok/s en decodificacion y mas de 3.200 tok/s en prefill.

El modelo esta pensado para despliegues en hardware Blackwell de estacion de trabajo y en la DGX Spark, no para GPUs de consumo convencionales, y depende de la pila de ejecucion TensorFold (rama sioq) en lugar de vLLM, llama.cpp o TGI. No se dispone de informacion sobre los idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP integrado |
| Parametros totales | 35,9 mil millones (incluye tabla PLE de 10,7 mil millones) |
| Parametros activos | 3 mil millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (configuracion de servido verificada) |
| Tipos de cuantizacion | FP6 E2M3 nativo (6,25 bpw) con escalas UE8M0 por bloque de 32; 9,1 bpw efectivos; KV cache fp4_e4m3_block16; vision encoder en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SIOQ0001 v0.9.0 (3 shards .sioq page-aligned de 4 KiB; 0 ficheros .safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades de vision (pipeline image-text-to-text) y un cabezal de decodificacion especulativa MTP (multi-token prediction) empaquetado dentro del propio checkpoint. La cuantizacion afecta a tensores densos, mixer, hyper-connection y lm_head, asi como a las 41 capas de expertos MoE enrutados y MTP, todas ellas en FP6 E2M3; las tablas PLE se almacenan en mmap de copia cero y el codificador de vision multimodal se mantiene en BF16 sin perdida. El autor no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica principal es el formato SIOQ (Silicon-Optimized Quantization): un contenedor de pesos mmap de copia cero con kernels CUDA nativos para sm_121a, graficos de decodificacion CUDA y decodificacion especulativa MTP integrada con paridad exacta greedy frente a la ejecucion sin drafter. La carga en frio tarda 33,09 s con solo 0,79 GiB de RSS en host gracias al mmap, y los kernels E2M3 para MoE evitan el derrame de registros en la GPU.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y matematicas: el quality suite reporta 96/100 en GSM8K y 64/100 en MMLU.
- Generacion de codigo: probado en las pruebas de paridad especulativa con sondas de codigo, matematicas y JSON.
- Vision multimodal: pipeline image-text-to-text con codificador de vision BF16 sin cuantizar.
- Decodificacion especulativa MTP integrada, sin necesidad de descargar un drafter separado.
- Modo thinking conmutable (thinking on/off) segun los parametros de las pruebas.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada.

## Casos de uso

- Inferencia multimodal en DGX Spark: el checkpoint esta optimizado para los 128 GiB de memoria unificada de la GB10 y permite servir vision y texto con 131K de contexto en una sola maquina de escritorio, sin GPU de datacenter.
- Asistente conversacional de contexto largo: con 131.072 tokens de ventana y 89-93 tok/s en decodificacion, es adecuado para resumir documentos extensos o mantener conversaciones con historial amplio en local.
- Generacion de codigo en local: las pruebas de paridad cubren sondas de codigo y el modelo soporta decodificacion especulativa con paridad exacta greedy, lo que permite integrarlo en editores o pipelines de revision sin depender de la nube.
- Razonamiento matematico y resolucion de problemas: el 96/100 en GSM8K del quality suite lo hace util para asistentes de calculo y tutoria, siempre con validacion posterior.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre capturas, diagramas o formularios combinados con texto largo.
- Servicio concurrente de baja latencia: con 4 streams concurrentes a 170,95 tok/s agregados y prefill de 3.200 tok/s, es viable para prototipos de API interna con varios usuarios.
- Despliegue en estaciones de trabajo Blackwell: para equipos con GPUs sm_12x que necesiten un modelo MoE de 35B con vision sin salir del entorno local.

## Benchmarks y rendimiento

Resultados verificados por el autor en NVIDIA DGX Spark GB10 (sm_121a, 128 GiB), con contexto de 131.072, paralelismo 4 y vision activada:

| Metrica | Resultado | Protocolo |
|---|---:|---|
| Decodificacion T=1.0, c=1 (codigo / chat) | 93,12 / 89,11 tok/s | 3 semillas, top_p=0.95, top_k=20, thinking off |
| Decodificacion greedy T=0 con MTP (codigo / chat) | 93,22 / 102,22 tok/s | Paridad exacta frente a no-drafts (38,16 / 40,28 tok/s) |
| Agregado concurrente c=4 | 170,95 tok/s | 4 streams con 131K de contexto |
| Prefill en frio pp2K / pp8K | 3.262,7 / 3.214,9 tok/s | TTFT de 1,36 s / 5,58 s |
| Carga en frio / RSS host | 33,09 s / 0,79 GiB | mmap SIOQ0001 v0.9.0 |
| Coincidencia Top-1 frente a BF16 | 61,46 % (118/192) | +10,42 pp sobre NVFP4 estandar (51,04 %) |
| Quality suite de 228 items | 188/228 (82,5 %) | T=0, thinking off; gsm8k 96/100, mmlu 64/100, instructions 20/20, long_context 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K oficiales) del modelo base en la informacion disponible; los datos anteriores son mediciones propias del autor de la cuantizacion.

## Requisitos de hardware

- VRAM/memoria: 41,13 GB de pesos en disco; el checkpoint esta disenado para caber en 128 GiB de memoria unificada de la DGX Spark GB10. No se especifica el consumo exacto de VRAM en GPUs discretas.
- GPU objetivo: NVIDIA DGX Spark GB10 (sm_121a) y GPUs Blackwell de estacion de trabajo (sm_12x). No es compatible con arquitecturas anteriores (Ampere, Hopper, Ada) segun la informacion del autor.
- GPU de consumo: no disponible; el formato SIOQ y los kernels E2M3 requieren sm_12x, por lo que no se puede ejecutar en RTX 4090 (sm_89) ni en GPUs consumer convencionales.
- Despliegue: exclusivamente mediante TensorFold (rama sioq) compilado con Zig 0.17.0 y CUDA 13.0+. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 93 tok/s en decodificacion c=1, 170,95 tok/s agregados con c=4, 3.200+ tok/s de prefill y TTFT de 1,36 s para 4.444 tokens de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SiOQ-9.1bpw-sm12x (este) | 35,9B totales / 3B activos | 131.072 | FP6 E2M3, 9,1 bpw | Apache 2.0 | Hugging Face, solo TensorFold sm_12x |
| Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x | 35,9B totales / 3B activos | 131.072 | NVFP4, 7,6 bpw | Apache 2.0 | Hugging Face, solo TensorFold sm_12x |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Frente a la variante de 7,6 bpw del mismo autor, este checkpoint mejora la fidelidad Top-1 frente a BF16 (61,46 % frente a 51,04 % del NVFP4 estandar) a costa de un mayor tamano en disco (41,13 GB frente a la variante de 4 bits).

## Limitaciones y advertencias

- Dependencia total de la pila TensorFold (rama sioq): no funciona con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Compatibilidad restringida a sm_121a y sm_12x; no se ejecuta en GPUs Ampere, Hopper o Ada, ni en GPUs de consumo convencionales.
- Fidelidad numerica imperfecta: solo el 61,46 % de coincidencia exacta en el token Top-1 frente a BF16, lo que implica divergencias en generaciones largas o tareas sensibles a la precision.
- El quality suite propio del autor reporta 82,5 % de aciertos, con MMLU en 64/100, lo que sugiere margen de mejora en conocimiento general.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones independientes de sesgo ni de robustez.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Soporte de tool calling y agentes no verificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el formato SIOQ y los kernels asociados dependen del repositorio TensorFold, cuya licencia y condiciones de soporte no se detallan.
- Modelo publicado en diciembre de 2026 con 0 descargas y 0 likes; no hay validacion de la comunidad ni informes independientes de reproducibilidad.
- La carga en frio de 33,09 s y el uso de mmap implican que el rendimiento depende del almacenamiento local y de la gestion de memoria del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-9.1bpw-sm12x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 7,6 bpw del mismo autor: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.6bpw-sm12x
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
