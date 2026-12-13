# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix es una distribucion cuantizada del modelo denso Qwen/Qwen3.6-27B, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base, desarrollado por el equipo Qwen, es un transformer denso de 27.000 millones de parametros orientado a generacion de codigo de nivel flagship, y esta variante anade pesos empaquetados en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) compatibles con la pila tt-metal/ttnn.

El repositorio incluye dos carpetas independientes: `bfp4/`, con atencion, DeltaNet y MLP en bfloat4_b y el resto en bf16 (18,788 GB empaquetados), y `bfp8/`, con la misma seleccion de capas en bfloat8_b (30,963 GB empaquetados). La cuantizacion se valida mediante divergencia KL frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano, con un limite de 1,5 veces la referencia Q4_K_M.

La relevancia de esta ficha es doble: por un lado documenta el rendimiento real del modelo sobre hardware Tenstorrent Blackhole (TT-QuietBox 2), con 1.300 tok/s de prefill y 10,9 tok/s de decodificacion; por otro, advierte de una limitacion importante: la torre de vision no se ejecuta todavia en el dispositivo, de modo que las capacidades multimodales del modelo base no estan disponibles en esta distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas DeltaNet (modelo base Qwen3.6-27B) |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion, DeltaNet y MLP; resto en bf16 |
| Idiomas soportados | no disponible (validacion KL sobre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn) |
| Tamano del repo | 104,3 GB |
| Carpeta bfp4 | 18,788 GB empaquetados; KL medio a BF16 de 0,03097 |
| Carpeta bfp8 | 30,963 GB empaquetados; KL medio a BF16 de 0,00081 |
| Pipeline | image-text-to-text (modelo base) |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (Tensix NPU) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de 27.000 millones de parametros que combina capas de atencion con capas DeltaNet, una variante de atencion lineal recurrente. La model card de esta distribucion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce aqui.

La innovacion tecnica de esta variante es el pipeline de cuantizacion de Xylolabs (repositorio `tensix-bfp-gptq`), que convierte los pesos a formatos de bloque bfloat4_b y bfloat8_b nativos de tt-metal y los empaqueta en tensores TILE_LAYOUT para DRAM del dispositivo. La validacion incluye una comprobacion de ida y vuelta (round-trip) de los valores empaquetados y una verificacion de equivalencia numerica: en el dispositivo, 32 tokens generados con decodificacion greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 32 y 63 presentan un PCC de al menos 0,99999.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.6-27B, con enfasis declarado en codigo de nivel flagship.
- Capacidades multimodales image-text-to-text en el modelo base, no operativas en esta distribucion: la torre de vision no se ejecuta en el dispositivo Tensix.
- Inferencia en precision mixta sobre Tenstorrent: atencion, DeltaNet y MLP en BFP4 o BFP8, resto en bf16.
- Ejecucion con transformers en CPU/GPU mediante `dtype="bfloat16"` y `device_map="auto"` sobre las carpetas empaquetadas.
- Ejecucion nativa en Tensix mediante ttnn, con conversion de matrices a `ttnn.bfloat4_b` o `ttnn.bfloat8_b`.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones con roles.
- Compatibilidad con tensor parallel en placas de dos chips Blackhole (p300c).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent existente: organizaciones con placas Wormhole o Blackhole pueden servir Qwen3.6-27B sin GPUs, usando la carpeta `bfp8/` para maxima fidelidad (KL de 0,00081) o `bfp4/` para reducir huella a 18,788 GB.
- Generacion de codigo en entornos de inferencia dedicada: el modelo base esta orientado a codigo; sobre Blackhole ofrece 1.300 tok/s de prefill, adecuado para completar funciones o generar tests en pipelines internos.
- Evaluacion comparativa de precision de cuantizacion: las metricas KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano permiten decidir entre BFP4 y BFP8 segun la tolerancia a degradacion.
- Prototipado de asistentes conversacionales multi-turno: el soporte de plantilla de chat y la ejecucion en transformers permiten validar prompts antes de portar el modelo a Tensix.
- Investigacion en cuantizacion de bloque: el repositorio `tensix-bfp-gptq` y los scripts `pack_tensix.py` y `verify_grid.py` sirven como referencia reproducible para empaquetar otros modelos.
- Servicio de inferencia de baja potencia: el consumo medido de 101,6 W en decodificacion sobre Blackhole hace viable el despliegue en entornos con restricciones energeticas frente a GPUs de datacenter.
- Procesamiento de texto en ingles y coreano: la validacion KL cubre ambos idiomas, lo que respalda su uso en aplicaciones de texto en esas lenguas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), dos chips en tensor parallel, batch 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0:

| Metrica | BFP8 (`bfp8/`) |
|---|---|
| Prefill pp512 (tok/s) | 1.300 |
| Primer token con prompt de 512 tokens (ms) | 393,9 |
| Decodificacion tg128 (tok/s) | 10,9 |
| Decodificacion a profundidad 4096 (tok/s) | 10,8 |
| Potencia en decodificacion (W) | 101,6 |

Precision de cuantizacion (KL medio a BF16 sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, plantilla plana y de chat):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 | 18,788 | 0,03097 |
| BFP8 | 30,963 | 0,00081 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. El rendimiento medido corresponde a una placa p300c con dos chips Blackhole en tensor parallel.
- Huella de pesos: 18,788 GB para BFP4 y 30,963 GB para BFP8 empaquetados; el repositorio completo ocupa 104,3 GB.
- GPU consumer: no es el destino previsto. La ejecucion en transformers con `device_map="auto"` requiere memoria suficiente para los pesos en bf16, muy por encima de una RTX 4090 de 24 GB para un modelo de 27B.
- Software de despliegue: tt-metal v0.81.1 (demo `models/demos/qwen38_27b_qb2/demo/text_demo.py`), TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; tambien transformers para ejecucion fuera del dispositivo.
- Throughput medido: 1.300 tok/s de prefill y 10,9 tok/s de decodificacion en Blackhole con BFP8.
- Latencia al primer token: 393,9 ms con un prompt de 512 tokens.
- Consumo: 101,6 W en decodificacion.
- vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato empaquetado en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.6-27B-Tenstorrent-Tensix (BFP8) | 27B denso | no disponible | bfloat8_b / bf16 | Apache 2.0 | Tenstorrent Wormhole y Blackhole |
| Qwen3.6-27B-Tenstorrent-Tensix (BFP4) | 27B denso | no disponible | bfloat4_b / bf16 | Apache 2.0 | Tenstorrent Wormhole y Blackhole |
| Qwen/Qwen3.6-27B (base) | 27B denso | no disponible | bf16 original | Apache 2.0 | GPU y CPU |
| Alternativas de 27B en formato GGUF Q4_K_M | 27B | no disponible | Q4_K_M | segun modelo base | GPU consumer y CPU |

La comparativa se limita al modelo base y a su referencia de cuantizacion Q4_K_M citada en la model card; no se dispone de datos de rendimiento de terceros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision no se ejecuta en el dispositivo Tensix: las capacidades image-text-to-text del modelo base no estan disponibles en esta distribucion, que solo procesa prompts de texto.
- El rendimiento publicado corresponde exclusivamente a Blackhole (TT-QuietBox 2) con BFP8; no hay cifras para Wormhole ni para BFP4.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03097 frente a BF16, muy superior a la de BFP8 (0,00081); para tareas sensibles a la precision conviene BFP8 o el modelo base.
- La validacion de idiomas se limita a ingles y coreano; el comportamiento en castellano no esta documentado.
- No se detallan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el fichero NOTICE, tal como indica la model card.
- El repositorio es una distribucion de pesos, no un servicio; el usuario debe construir tt-metal y disponer de hardware Tenstorrent para aprovechar las cifras de rendimiento.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de referencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/LICENSE
