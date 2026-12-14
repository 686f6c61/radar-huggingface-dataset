# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, empaquetada por Xylolabs para su ejecucion en NPUs Tensix de Tenstorrent. El modelo base es un transformer causal de 4 mil millones de parametros especializado en razonamiento ("thinking mode" con cadenas de razonamiento extendidas), con una ventana de contexto de 256K tokens y entrenado con tecnicas de post-entrenamiento que mejoran matematicas, ciencia, codigo e instrucciones.

La contribucion de este repositorio no es el modelo en si, sino el formato de pesos: las capas de atencion y MLP se han cuantizado a `bfloat4_b` (block floating point de 4 bits) y el resto se mantiene en bf16, almacenado como tiles nativos de Tensix. Esto permite ejecutar el modelo en hardware Tenstorrent Blackhole (por ejemplo, un TT-QuietBox 2) con un consumo de 54,2 W en decodificacion y un throughput de 40,2 tok/s a batch 1.

Es relevante para quienes trabajan con aceleradores Tenstorrent y necesitan desplegar modelos de razonamiento en hardware de bajo consumo, ya que ofrece una alternativa cuantizada con perdida de calidad medida (KL de 0,04599 frente a bf16) y una variante BFP8 mas precisa (KL de 0,00087). La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), cuantizado a block floating point para Tensix |
| Parametros totales | 4B (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion y MLP, resto bf16; variante bfloat8_b (BFP8) en atencion y MLP, resto bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el calculo de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), safetensors en el repo; descomprimibles a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal de 4B parametros con atencion completa, entrenado en dos fases (pretraining y post-training) por Alibaba Qwen. La version 2507 incrementa la longitud de las cadenas de razonamiento y mejora el rendimiento en tareas que requieren conocimiento experto (logica, matematicas, ciencia, codigo), ademas de reforzar el seguimiento de instrucciones, el uso de herramientas y el contexto largo de 256K tokens. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion de este repositorio es la cuantizacion block floating point para la arquitectura Tensix de Tenstorrent. Las capas de atencion y MLP se almacenan como tiles `bfloat4_b` o `bfloat8_b` con un exponente compartido por bloque, y el resto de pesos permanece en bf16. Los pesos se empaquetan en formato nativo TT-NN y se cargan con `tensix-runner` (version e4361257 o posterior), o bien se descomprimen a un checkpoint bf16 mediante `tensix_bfp.packed` de `tensix-bfp-gptq` para usarlos con Transformers. La verificacion en dispositivo reporta 32 tokens greedy identicos a Transformers sobre los mismos pesos, y las capas 0, 18 y 35 con PCC de al menos 0,99994.

## Capacidades

- Generacion de texto con modo de razonamiento extendido (cadenas de pensamiento largas), orientado a tareas complejas.
- Razonamiento logico, matematicas, ciencia y codigo, con mejoras notables respecto a Qwen3-4B original segun la model card del modelo base.
- Contexto largo de hasta 256K tokens para comprension de documentos extensos.
- Uso de herramientas y function calling (tool usage) reforzado en el post-training.
- Seguimiento de instrucciones y alineacion con preferencias humanas.
- Capacidades multilingues: la model card del modelo base no detalla la lista de idiomas; el calculo de KL de esta cuantizacion cubre ingles y coreano.
- Modo thinking con etiquetas think para separar el razonamiento de la respuesta final.
- Inferencia en NPU Tensix con decodificacion trazada (traced decode) y sin MTP (multi-token prediction) en las mediciones publicadas.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de varios pasos con cadenas de razonamiento largas, adecuado para herramientas educativas o de verificacion formal donde se necesita ver el proceso, no solo el resultado.
- Generacion y revision de codigo: con soporte de tool calling y contexto de 256K, puede integrarse en pipelines que analizan repositorios completos o aplican parches multi-archivo.
- Analisis de documentos extensos: informes, contratos o articulos de investigacion que superan la ventana tipica de 32K-128K tokens, aprovechando el contexto de 256K del modelo base.
- Despliegue en hardware de bajo consumo: en una NPU Blackhole de Tenstorrent con 54,2 W en decodificacion, encaja en escenarios de edge o centros de datos con restricciones energeticas.
- Asistente tecnico con razonamiento verificable: al exponer el modo thinking, permite auditar el razonamiento en dominios cientificos o de ingenieria.
- Prototipado de agentes multi-paso: el modelo base mejora el uso de herramientas y el seguimiento de instrucciones, lo que facilita construir agentes que encadenan llamadas a APIs.
- Evaluacion de cuantizacion en aceleradores: util como referencia para medir el impacto de BFP4 frente a BFP8 (KL de 0,04599 frente a 0,00087) en cargas de razonamiento.

## Benchmarks y rendimiento

Rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0):

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 7.288 | 7.190 |
| Primer token, prompt de 512 tokens (ms) | 70,3 | 71,2 |
| Decode tg128 (tok/s) | 40,2 | 38,3 |
| Decode a profundidad 4096 (tok/s) | 37,1 | 35,6 |
| Potencia en decodificacion (W) | 54,2 | 56,9 |
| Tamano empaquetado (GB) | 3,612 | 5,428 |
| KL medio frente a BF16 | 0,04599 | 0,00087 |

El KL se calcula sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, en concreto Blackhole (TT-QuietBox 2, chip p300c). No es un formato para GPU convencional sin descomprimir.
- VRAM estimada: no aplica en el formato empaquetado; el modelo se ejecuta en memoria de la NPU. Los tamanos de carpeta empaquetada son 3,612 GB (BFP4) y 5,428 GB (BFP8).
- GPU recomendadas: no disponibles para el formato Tensix. Para usar el modelo en GPU hay que descomprimir a bf16 con `tensix_bfp.packed unpack` y cargarlo con Transformers, lo que requiere memoria suficiente para un checkpoint bf16 de 4B parametros (el repo completo ocupa 7,5 GB).
- Cabe en GPU de consumo: solo tras descomprimir a bf16; el formato nativo no es compatible con CUDA.
- Opciones de despliegue: `tensix-runner` (e4361257 o posterior) para Tensix; Transformers tras descomprimir a bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 70,3 ms (BFP4) con prompt de 512 tokens; 40,2 tok/s en decodificacion a batch 1; 37,1 tok/s a profundidad 4096; 54,2 W de consumo en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 (este) | 4B | 256K | BFP4 + bf16, tiles Tensix | Apache 2.0 | NPU Tenstorrent Blackhole |
| Qwen3-4B-Thinking-2507 (base) | 4B | 256K | bf16 | Apache 2.0 | GPU/CPU |
| Variante BFP8 del mismo repo | 4B | 256K | BFP8 + bf16, tiles Tensix | Apache 2.0 | NPU Tenstorrent Blackhole |

No se dispone en la informacion proporcionada de comparaciones con otras cuantizaciones (GPTQ, AWQ, GGUF) del mismo modelo base ni con modelos de otros fabricantes en hardware Tenstorrent.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida de calidad medible: KL medio de 0,04599 frente a bf16, unas 50 veces mayor que la variante BFP8 (0,00087). Para tareas sensibles a la precision conviene usar BFP8 o descomprimir a bf16.
- El formato empaquetado solo es compatible con `tensix-runner` y hardware Tensix; no se puede cargar directamente en Transformers, vLLM ni llama.cpp.
- El modelo base tiene un modo thinking con cadenas de razonamiento largas, lo que incrementa la latencia y el consumo de tokens de salida; la model card advierte que esta pensado para tareas de alta complejidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B parametros, especialmente en dominios especializados; el razonamiento extendido no elimina este riesgo.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada; la evaluacion de KL solo cubre ingles y coreano.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- Las mediciones de rendimiento corresponden a un unico chip Blackhole con relojes de fabrica y batch 1; el throughput escalara de forma distinta con batching y con configuraciones multi-chip.
- El recuento de parametros del repo no esta verificado por Hugging Face; el dato de 4B procede del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Model card upstream (version fijada): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y descompresion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai/
