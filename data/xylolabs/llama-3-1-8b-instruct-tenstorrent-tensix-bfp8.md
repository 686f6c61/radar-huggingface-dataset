# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo meta-llama/Llama-3.1-8B-Instruct realizada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo conserva la arquitectura transformer densa del original (8.030.261.248 parametros) y se distribuye en dos variantes de punto flotante en bloque: bfp8 y bfp4, empaquetadas en formato safetensors y pensadas para el stack tt-metal, ttnn y tt-forge.

El objetivo es ofrecer una version de Llama 3.1 8B Instruct que quepa y funcione eficientemente en hardware Tensix, reduciendo el espacio en disco y el ancho de banda de memoria respecto al BF16 original (16,06 GB) sin degradar en exceso la calidad. La variante bfp8 ocupa 9,517 GB empaquetada con una divergencia media KL de 0,00085 frente a BF16, mientras que bfp4 ocupa 7,146 GB con KL de 0,02282, todavia por debajo de la referencia Q4_K_M de llama.cpp (0,03235).

Es relevante para desarrolladores que trabajan con hardware Tenstorrent, ya que permite desplegar un modelo de instrucciones de 8B con contexto largo de 128.000 tokens sobre NPUs Tensix, con scripts de empaquetado y verificacion incluidos y soporte para el pipeline tt-transformers de tt-metal v0.81.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4) en punto flotante en bloque; resto de tensores en bf16 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (con index.json, quant4.json y scripts pack_tensix.py / verify_grid.py) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: transformer decoder-only denso con atencion por grupos (GQA), 32 cabezas de atencion, 8 cabezas KV, capas MLP con gate/up/down y tokenizer multilingue. El modelo base fue entrenado por Meta con RLHF y DPO para alineamiento a instrucciones, e incorpora soporte nativo de contexto de 128.000 tokens.

Xylolabs no reentrena el modelo: aplica cuantizacion de punto flotante en bloque (block floating point) adaptada al formato de tensor de Tensix. En la carpeta bfp8 se cuantizan atencion y MLP a bfloat8_b manteniendo el resto en bf16; en bfp4 se usa bfloat4_b para gate/up del MLP, bfloat8_b para atencion, down del MLP y LM head, y bf16 para el resto. La validacion de calidad se hace con divergencia KL sobre 16.056 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de 1,5 veces la KL de la referencia Q4_K_M. Se incluyen scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) para comprobar que el round-trip en dispositivo reproduce los valores originales.

## Capacidades

- Generacion de texto e instrucciones en ocho idiomas (en, de, fr, it, pt, hi, es, th).
- Razonamiento multi-paso y respuesta a prompts conversacionales mediante plantilla de chat de Llama 3.1.
- Generacion de codigo y explicaciones tecnicas, heredadas del modelo base Instruct.
- Aritmetica y resolucion de problemas matematicos de nivel medio, segun las capacidades del modelo original.
- Soporte de tool calling / function calling a traves del formato de plantilla de Llama 3.1 Instruct.
- Capacidad de agente y razonamiento multi-turno con contexto largo (hasta 128.000 tokens).
- Ejecucion en NPUs Tensix mediante ttnn y tt-metal, con precision configurable por capa (bfp4/bfp8/bf16).
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp8 o bfp4 con tt-transformers sobre tt-metal v0.81.1 para servir Llama 3.1 8B Instruct en NPUs Tensix, reduciendo huella de memoria frente a BF16.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 128.000 tokens, utiles para historiales largos o documentacion de producto inyectada en el prompt.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD o asistentes de IDE que aprovechan el tool calling del modelo base para consultar APIs y ejecutar acciones.
- Procesamiento de documentos multilingues: resumen y extraccion de informacion en espanol, aleman, frances, italiano, portugues, hindi y tailandes, gracias al tokenizer multilingue de Llama 3.1.
- Investigacion en cuantizacion: comparacion de la calidad bfp8 frente a bfp4 y Q4_K_M usando las metricas KL publicadas y los scripts de verificacion incluidos.
- Prototipado en entornos con NPU de bajo consumo: la variante bfp4 (7,146 GB) permite ejecutar el modelo en configuraciones Tensix con menos memoria DRAM.
- Evaluacion de pipelines de inferencia en tt-metal: uso de simple_text_demo.py con precision_cfg por capa para medir rendimiento y fidelidad en batch-1.

## Benchmarks y rendimiento

| Metrica | bfp4 | bfp8 | BF16 (referencia) | Q4_K_M (referencia) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 7,146 | 9,517 | 16,06 | 4,921 |
| KL media frente a BF16 | 0,02282 | 0,00085 | 0 | 0,03235 |

La KL se calcula sobre 16.056 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: bfp8 requiere unos 9,5 GB empaquetados; bfp4 unos 7,1 GB; el modelo BF16 de referencia ocupa 16,06 GB.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix; el modelo no esta pensado para GPU convencional, aunque la carga en transformers con dtype bfloat16 es posible como referencia.
- No cabe de forma nativa en GPUs de consumo como solucion Tensix; en GPU consumer solo tendria sentido como verificacion en bf16 (necesitaria al menos 16 GB, p. ej. RTX 4090).
- Despliegue: tt-metal v0.81.1, ttnn, tt-forge y tt-transformers con la opcion --use_hf_rope; tambien carga con transformers y AutoModelForCausalLM para inspeccion.
- Scripts incluidos: pack_tensix.py y verify_grid.py para empaquetar matrices y verificar el round-trip en dispositivo (opcion --device).
- Latencia y throughput: no disponible en la informacion proporcionada; el demo simple_text_demo.py permite medir rendimiento en batch-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix (bfp8) | 8,03 B | 128.000 | safetensors bfp8/bfp4 | Llama 3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | safetensors BF16 | Llama 3.1 | Hugging Face |
| unsloth/Llama-3.1-8B-Instruct (BF16) | 8,03 B | 128.000 | safetensors BF16 | Llama 3.1 | Hugging Face |
| Q4_K_M de llama.cpp (referencia de cuantizacion) | 8,03 B | 128.000 | GGUF | Llama 3.1 | llama.cpp |

La diferencia principal frente a las alternativas es el formato de cuantizacion orientado a Tensix (bfloat8_b/bfloat4_b) y el stack de ejecucion (tt-metal/ttnn), no la capacidad del modelo, que es identica al Llama 3.1 8B Instruct original.

## Limitaciones y advertencias

- El modelo hereda los sesgos y riesgos de alucinacion de Llama 3.1 8B Instruct; la cuantizacion anade una pequena degradacion adicional (KL 0,00085 en bfp8 y 0,02282 en bfp4).
- La variante bfp4 tiene mayor perdida de fidelidad que bfp8; conviene validar la calidad en la tarea concreta antes de usarla en produccion.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y obligaciones de atribucion; revisar LICENSE y USE_POLICY.md antes de desplegar.
- El modelo esta optimizado para hardware Tenstorrent Tensix; su uso en GPU convencional no aprovecha el formato de bloque y requiere conversion a bf16.
- Requiere versiones concretas del stack (tt-metal v0.81.1 y --use_hf_rope); cambios de version pueden romper la compatibilidad de pesos y scripts.
- El soporte de idiomas se limita a los ocho declarados; el rendimiento en otros idiomas no esta garantizado.
- La validacion KL se hizo sobre ingles y coreano, no sobre el resto de idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Referencia BF16 (unsloth): https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
