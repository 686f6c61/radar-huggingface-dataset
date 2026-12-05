# Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tensix-BFP8 es una cuantizacion del modelo meta-llama/Llama-3.1-8B-Instruct realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer decoder-only densa de Llama 3.1 con 8.030.261.248 parametros, pero sus pesos se almacenan en formatos de coma flotante por bloques (block-floating-point) bfloat8_b y bfloat4_b, nativos del hardware Tensix, en lugar de los formatos convencionales de llama.cpp o GPTQ.

El objetivo es permitir la ejecucion eficiente del modelo sobre aceleradores Tenstorrent (a traves de tt-metal, ttnn y tt-forge) reduciendo el peso del modelo de 16,06 GB en BF16 a 9,517 GB en la variante bfp8 y 7,146 GB en la variante bfp4, con una degradacion de calidad medida en terminos de divergencia KL respecto a la referencia BF16.

Es relevante porque demuestra un flujo de cuantizacion especifico para hardware alternativo a GPU, con verificacion de fidelidad numerica y scripts de empaquetado abiertos (pack_tensix.py, verify_grid.py, Apache-2.0). El repositorio integra las variantes BFP4 y BFP8 en una sola publicacion desde el 27 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, no confirmada en la model card) |
| Tipos de cuantizacion | bfloat8_b (bfp8), bfloat4_b (bfp4), bf16 en capas residuales |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (con metadatos de formato en quant4.json e indice de shards) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion multi-cabeza agrupada (GQA), normalizacion RMSNorm y activacion SwiGLU en el MLP. Xylolabs no reentrena el modelo; aplica una cuantizacion post-entrenamiento con representacion de coma flotante por bloques (block-floating-point) que comparte exponente por bloque de valores, formato que el hardware Tensix procesa de forma nativa mediante ttnn.bfloat8_b y ttnn.bfloat4_b.

La distribucion de precision es asimetrica por variante. En bfp8 se cuantizan atencion y MLP a bfloat8_b, dejando el resto en bf16. En bfp4 se cuantizan gate/up del MLP a bfloat4_b, mientras que atencion, down_proj del MLP y la cabeza LM quedan en bfloat8_b, con el resto en bf16. La fidelidad se evalua con divergencia KL sobre 16.056 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M de llama.cpp. Los valores reportados son 0,00085 (bfp8) y 0,02282 (bfp4) frente a 0,03235 de Q4_K_M y 0 de BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Llama 3.1.
- Razonamiento y respuesta a instrucciones heredados del modelo base Instruct.
- Generacion de codigo y matematicas segun las capacidades del modelo base (no verificadas de forma independiente en esta publicacion).
- Soporte multilingue para ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion en NPU Tenstorrent Tensix mediante tt-metal v0.81.1 y tt-transformers, con configuracion de precision por capa (precision_cfg y fidelity_cfg).
- Verificacion de fidelidad numerica del empaquetado mediante verify_grid.py y round-trip opcional con --device.
- Compatibilidad con transformers para carga en bf16 sobre GPU/CPU como referencia.
- No se documenta soporte explicito de tool calling, agentes, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado en formatos nativos bfloat8_b y bfloat4_b, por lo que se carga directamente en DRAM de la NPU mediante ttnn.as_tensor sin conversion adicional, aprovechando el motor Tensix.
- Inferencia de texto en entornos con restricciones de memoria: la variante bfp8 ocupa 9,517 GB empaquetada y bfp4 7,146 GB, lo que permite alojar el modelo completo en DRAM de tarjetas Tenstorrent de menor capacidad que la necesaria para BF16 (16,06 GB).
- Servicio de chat multilingue: cubre ocho idiomas declarados (incluido espanol) con la plantilla de chat de Llama 3.1, adecuado para asistentes conversacionales en esos mercados.
- Evaluacion de cuantizacion en hardware no-GPU: util para investigadores que comparan la degradacion KL de formatos block-floating-point frente a Q4_K_M en tareas de texto plano y con plantilla.
- Prototipado en pipelines tt-forge: el repositorio incluye scripts de empaquetado y verificacion que permiten integrar el modelo en flujos de compilacion y validacion sobre tt-metal.
- Referencia de fidelidad para futuras cuantizaciones: los valores KL publicados (0,00085 y 0,02282) sirven como linea base para validar nuevas variantes bfp4/bfp8 sobre el mismo conjunto de evaluacion.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 7,146 | 0,02282 |
| bfp8 | 9,517 | 0,00085 |
| BF16 (unsloth) | 16,06 | 0 |
| Q4_K_M (llama.cpp) | 4,921 | 0,03235 |

La KL se calcula sobre 16.056 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 9,517 GB para bfp8 y 7,146 GB para bfp4 en formato empaquetado; en BF16 la referencia ocupa 16,06 GB.
- Hardware objetivo: NPU Tenstorrent Tensix con tt-metal v0.81.1 y tt-transformers; se requiere --use_hf_rope en la demo de texto.
- GPU: no se especifican GPU recomendadas; la carga via transformers con dtype bfloat16 y device_map="auto" es posible como referencia, pero el modelo esta optimizado para Tensix.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: tt-metal/tt-transformers (objetivo principal), transformers (referencia en bf16), scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona una prueba de rendimiento batch-1 en simple_text_demo.py sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Tensix-BFP8 (este) | 8,03 B | no disponible | bfp8 / bfp4 (safetensors) | llama3.1 | Hugging Face, 260 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | no disponible | bf16 | llama3.1 | Hugging Face (oficial) |
| unsloth/Llama-3.1-8B-Instruct (BF16) | 8,03 B | no disponible | bf16 | llama3.1 | Hugging Face |
| Q4_K_M (llama.cpp) | 8,03 B | no disponible | GGUF Q4_K_M | llama3.1 | Distribucion comunitaria |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con alternativas.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL media de 0,00085 en bfp8 y 0,02282 en bfp4 frente a 0 de BF16; la variante bfp4 supera en divergencia a Q4_K_M (0,03235) solo parcialmente y puede afectar a tareas sensibles a precision.
- El modelo esta disenado para hardware Tenstorrent Tensix; su uso en GPU requiere cargar la variante en bf16, lo que anula la ventaja de tamano.
- Requiere versiones concretas de software (tt-metal v0.81.1, --use_hf_rope) y configuraciones de precision por capa que deben ajustarse manualmente si se cambia de carpeta.
- La licencia llama3.1 impone restricciones de uso comercial y la Acceptable Use Policy de Meta; es necesario revisar LICENSE y USE_POLICY.md antes de produccion.
- Riesgo de alucinacion y sesgos heredados del modelo base Instruct; no se documentan mitigaciones adicionales en esta publicacion.
- La evaluacion de fidelidad se limita a texto en ingles y coreano; el comportamiento en los demas idiomas declarados (incluido espanol) no esta verificado en la model card.
- No se documentan capacidades de tool calling, agentes o vision; no deben asumirse en produccion.
- El repositorio tiene un volumen de descargas bajo (260) y una sola valoracion, lo que limita la validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Referencia BF16 (unsloth): https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
