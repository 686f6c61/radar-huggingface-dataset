# unigilby/Inkling-2-Mini-SiOQ-5.5bpw-nax

## Resumen

Inkling-2-Mini-SiOQ-5.5bpw-nax es una cuantizacion de Silicon-Optimized Quantization (SiOQ) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario unigilby. Se trata de un empaquetado de pesos de precision mixta en formato propietario SIOQ0001, disenado especificamente para maximizar el ancho de banda de memoria en Apple Silicon (Metal 4.1 NAX) y, en particular, en un Apple M5 Pro con 64 GB de memoria unificada. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad de vision (image-text-to-text), orientado a conversacion y razonamiento.

La relevancia de esta ficha no esta en un modelo nuevo, sino en una receta de cuantizacion que comprime el modelo base a 5,52 bits por peso (bpw) sobre 26.389 mil millones de parametros totales, manteniendo los expertos MoE en NVFP4/MXFP8 originales y el tronco denso en Q6_g64. El resultado son 16,97 GiB de pesos que caben en memoria unificada de un Mac, con carga en frio de 10,4 s y soporte de contexto de 262.144 tokens con cuatro asientos concurrentes en 41,56 GiB de RAM.

El checkpoint se sirve exclusivamente mediante el runtime gilby/TensorFold (libreria tensorfold, escrita en Zig) y no incluye ficheros safetensors. Incluye decodificacion especulativa mediante un drafter externo (incoai/Inkling-2-Mini-DFlash2) y comparte licencia Apache-2.0 con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (image-text-to-text); tronco denso Q6_g64 y expertos MoE enrutados |
| Parametros totales | 26.389 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), con 4 asientos concurrentes verificados |
| Tipos de cuantizacion | SiOQ 5.52 bpw efectivos; tronco denso Q6_g64; expertos MoE NVFP4/MXFP8 sin perdida; KV cache Q8_g32 Global-8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | SIOQ0001 (3 shards page-aligned de 16 KiB, 0 ficheros .safetensors) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos (MoE) con codificador de vision, disenado para tareas conversacionales y de imagen-texto. Esta publicacion no reentrena el modelo: repaqueta los pesos originales. El tronco denso (145 tensores en model-00000.sioq) se cuantiza a Q6_g64, mientras que los expertos MoE enrutados, el modulo MTP (multi-token prediction) y el codificador de vision multimodal se repaquetan sin perdida a partir de los formatos upstream ModelOpt NVFP4 y MXFP8.

La innovacion tecnica principal es el formato SiOQ: un contenedor de pesos zero-copy con mmap alineado a paginas de 16 KiB, orientado a la ISA Metal 4.1 NAX de Apple. Incluye un kernel cooperativo matmul2d para prefill (TF_INK2_PREFILL_1024=1) y una cache de prefijo en disco (.sioq-kv) con snapshots Q8. El checkpoint se evalua con decodificacion especulativa mediante el drafter DFlash2 (0,922 GiB BF16, cuantizado en runtime a 4 bits), con paridad greedy de 0 bytes frente a la generacion sin drafter. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento extendido: el modelo emite razonamiento interno aunque se solicite desactivarlo mediante chat_template_kwargs.enable_thinking=false (observado en 34 items de la suite de calidad).
- Vision e imagen-texto: pipeline image-text-to-text con codificador visual repaquetado; gate de vision PASS.
- Capacidad multimodal de entrada de imagenes junto con texto.
- Decodificacion especulativa con drafter externo DFlash2 para acelerar la generacion.
- Soporte de cache de prefijo en disco para reanudar contextos largos con paridad byte a byte.
- Capacidades de codigo y matematicas: la suite de calidad reporta 85/100 en GSM8K y 60,65 tok/s en decodificacion de codigo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en un Apple M5 Pro de 64 GB con 47,58 tok/s en chat, sin depender de la nube y con contexto de 256K tokens.
- Analisis de documentos largos: con 262.144 tokens de contexto y cache de prefijo en disco, se puede cargar un corpus extenso una vez y reanudar consultas con 12,90 ms de recarga de prefijo de 4K.
- Procesamiento de imagenes y texto combinados: el pipeline image-text-to-text permite describir, analizar o responder preguntas sobre imagenes junto a instrucciones textuales.
- Generacion de codigo en local: con 60,65 tok/s en decodificacion de codigo y decodificacion especulativa, es adecuado para autocompletado o generacion de fragmentos en un entorno de desarrollo en Mac.
- Razonamiento matematico asistido: la suite reporta 98,8% de acierto en GSM8K entre los items completados, util para tutoria o resolucion de problemas paso a paso.
- Despliegue de un servidor de inferencia personal: el runtime TensorFold expone un servidor HTTP (puerto 8080) con 4 asientos paralelos, apto para uso interno o prototipado sin infraestructura GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de SiOQ frente al modelo base (KL de 0,002431 y 97,89% de acuerdo top-1 en 95 posiciones).

## Benchmarks y rendimiento

Resultados medidos en Apple M5 Pro (64 GB, Metal 4.1 NAX) con --parallel 4 --context 262144 --vision y drafter DFlash2 a 4 bits:

| Metrica | Resultado | Notas |
|---|---:|---|
| Decodificacion T=1.0 c=1 (codigo / chat) | 60,65 / 47,58 tok/s | 3 semillas, thinking=off |
| Decodificacion greedy T=0 con drafter (codigo / chat) | 60,94 / 49,66 tok/s | paridad greedy 0 bytes |
| Prefill en frio (pp2K) | 1.038,4 tok/s | +8,5% frente al pack previo |
| Carga en frio del modelo | 10,4 s | mmap zero-copy alineado a 16 KiB |
| Recarga de prefijo .sioq-kv en NVMe (4K) | 12,90 ms | snapshot Q8 de 274,3 MiB |
| Suite de calidad (228 items) | 181/228 (79,4%) | truncamiento a 512 tokens en 34 items |
| GSM8K | 85/100 (98,8% de completados) | 85/86 |
| MMLU | 70/100 (87,5% de completados) | 70/80 |
| Instrucciones (IF) | 18/20 (90,0%) | 18/20 |
| Contexto largo | 8/8 (100%) | 8/8 |
| Divergencia KL / acuerdo top-1 | 0,002431 / 97,89% | 95 posiciones frente al modelo oficial |

## Requisitos de hardware

- Memoria: 16,97 GiB de pesos .sioq; el autor recomienda INKLING2_LOAD_LIMIT_GB=54 y reporta 41,56 GiB de RAM cableada para 4 asientos de 262.144 tokens con KV Q8.
- Hardware objetivo: Apple M5 Pro con 64 GB de memoria unificada y Metal 4.1 NAX. Tambien se indica compatibilidad con otros Macs Apple Silicon, sin cifras verificadas.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato; el runtime TensorFold es especifico de Metal/Apple Silicon.
- Cabe en GPU de consumo: si, en un Mac con memoria unificada suficiente (objetivo verificado: M5 Pro de 64 GB).
- Despliegue: exclusivamente mediante gilby/TensorFold (rama sioq-v08-release), compilado con Zig 0.17.0; servidor HTTP integrado en el binario tensorfold-native.
- Latencia y throughput: 10,4 s de carga en frio, 1.038,4 tok/s de prefill y 47-61 tok/s de decodificacion segun tarea, con drafter a 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-SiOQ-5.5bpw-nax | 26,389B (5,52 bpw) | 262.144 | SIOQ0001 / Apple Silicon Metal NAX | Apache-2.0 | Hugging Face (0 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | 26,389B | no disponible | safetensors upstream | Apache-2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible | no disponible | BF16 (0,922 GiB) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo base y al drafter asociado.

## Limitaciones y advertencias

- Dependencia total del runtime TensorFold y del formato SIOQ0001: no es cargable con transformers, llama.cpp, vLLM, Ollama ni TGI, y no incluye ficheros safetensors.
- Solo funciona en Apple Silicon con Metal 4.1 NAX; el hardware objetivo verificado es un M5 Pro de 64 GB. No hay soporte para GPU NVIDIA o AMD.
- El modelo emite razonamiento extendido incluso con thinking desactivado, lo que provoco truncamientos a 512 tokens en 34 de 228 items de la suite de calidad; en produccion conviene ampliar el limite de generacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de sesgos en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la paridad exacta con el modelo base mas alla de las 95 posiciones medidas.
- Repositorio con 0 descargas y 0 likes: no hay validacion independiente de la comunidad.
- El checkpoint depende de un drafter externo alojado en otro repositorio (incoai/Inkling-2-Mini-DFlash2) para alcanzar el rendimiento reportado.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/Inkling-2-Mini-SiOQ-5.5bpw-nax
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime TensorFold: https://github.com/gilby/TensorFold
