# pgg3/Qwen3.5-9B-DeltaSoftmax

## Resumen

Qwen3.5-9B-DeltaSoftmax es un checkpoint de adaptacion de atencion publicado por pgg3 que equipa el backbone congelado Qwen/Qwen3.5-9B con un mecanismo denominado Delta-Softmax Attention en sus 8 capas de atencion completa. El checkpoint anade solo 33,96 millones de parametros (un 0,38 % adicional sobre el modelo base) y ocupa unos 130 MB en FP32, distribuidos en 120 tensores repartidos entre las capas 3, 7, 11, 15, 19, 23, 27 y 31.

El problema que resuelve es el crecimiento lineal de la cache KV en contextos largos: Delta-Softmax sustituye la cache clasica por un pool de memoria de tamano fijo (configurable en 2048 MB, 640 MB o sin limite) con borrado selectivo por paginas alineadas (B = 16) y Survival-Time RoPE, de modo que el coste por token pasa a ser de 0,0 B/tok una vez lleno el pool. Segun la model card, el modelo mantiene o mejora el rendimiento del backbone en LongBench v2 (55,47 % sin limite y 54,87 % con pool de 2048 MB frente a 53,28 % con memoria completa) y en la suite EvalScope de 5 tareas (80,13 % sin limite y 78,86 % con 2048 MB frente a 77,60 %).

Es relevante porque demuestra que se puede aplicar un mecanismo de memoria constante sobre un modelo ya entrenado sin reentrenar el backbone, con una penalizacion de velocidad de decodificacion del 3,1 % y una reduccion de 12,0x del estado activo a 262K tokens (689 MB planos). El proyecto esta asociado al paper arXiv:2612.20844 y a un runtime propio con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Delta-Softmax Attention en 8 capas de atencion completa (capas 3, 7, 11, 15, 19, 23, 27 y 31); backbone Qwen3.5-9B congelado |
| Parametros totales | 33.956.096 parametros en el checkpoint de adaptacion (0,38 % sobre el backbone); parametros del backbone Qwen3.5-9B: no disponible en la informacion proporcionada |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 262K tokens segun la model card (evaluado en RULER 128K y LongBench v2); longitud maxima nominal del backbone: no disponible |
| Tipos de cuantizacion | KV cache en BF16, INT8, FP8 e INT4 (modo `quant_mode` del runtime); pesos en MLX 4-bit y MLX 8-bit para Apple Silicon; checkpoint principal en FP32 |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el backbone es Qwen3.5-9B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 120 tensores FP32); variantes MLX 4-bit y 8-bit |

## Arquitectura y entrenamiento

El modelo no modifica los pesos del backbone Qwen/Qwen3.5-9B, que permanece 100 % congelado. Lo que anade es un modulo de borrado (erasure module) de 33,96 millones de parametros que se inserta en las 8 capas de atencion completa del backbone. Delta-Softmax Attention combina un borrado esferico por paginas alineadas (B = 16) con Survival-Time RoPE: las entradas persistentes mantienen decaimiento exactamente nulo, mientras que los borradores obsoletos se expulsan fisicamente del pool de memoria. El resultado es una cache KV de tamano acotado por un limite configurable (`pool_mb`) en lugar de crecer con la longitud de la secuencia.

El entrenamiento se realizo con rollouts 100 % on-policy generados por el propio Qwen/Qwen3.5-9B sobre un banco de prompts abierto y descontaminado que incluye Open-MOPD-Data, DocQA-RL-1.6K, SWE-rebench y Hermes Function Calling. La model card no indica el numero total de tokens de entrenamiento ni si se empleo RLHF o DPO. La innovacion tecnica principal es la escalabilidad a memoria constante: el estado activo a 262K tokens se comprime a 689 MB planos con 0,0 B/tok, con una penalizacion del 3,1 % en velocidad de decodificacion.

## Capacidades

- Generacion de texto autoregresiva con soporte de modo thinking (la evaluacion de LongBench v2 usa 32K de cadena de pensamiento).
- Razonamiento matematico y cientifico: evaluado en GPQA-D, HMMT Feb25 y HMMT Nov25.
- Seguimiento de instrucciones: evaluado en IFEval e IFBench.
- Contexto largo con memoria acotada: hasta 262K tokens con pool fijo de 2048 MB o 640 MB.
- Tool calling y function calling: el dataset de entrenamiento incluye Hermes Function Calling y SWE-rebench.
- Capacidades de agente y razonamiento multi-paso: el entrenamiento con SWE-rebench apunta a tareas de ingenieria de software.
- Generacion en streaming con telemetria de memoria (`prefill_and_generate_stream`).
- Despliegue en Apple Silicon mediante MLX 4-bit/8-bit y runtime PyTorch MPS Metal.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles (la model card indica que el backbone es pure-text).

## Casos de uso

- Atencion al cliente automatizada con historiales largos: el modelo puede mantener conversaciones multi-turno de hasta 262K tokens con un pool de memoria fijo de 2048 MB, evitando el crecimiento de VRAM que sufren las caches KV clasicas en sesiones prolongadas.
- Analisis de documentos extensos en produccion: con 54,87 % en LongBench v2 usando pool de 2048 MB, es adecuado para resumen y QA sobre contratos, informes o expedientes que superan la ventana tipica de 32K-128K.
- Generacion de codigo asistida en pipelines de CI/CD: el entrenamiento con SWE-rebench y Hermes Function Calling permite integrarlo en flujos de revision de parches y llamadas a herramientas, con la ventaja de que el estado de memoria no crece con el tamano del repositorio analizado.
- Razonamiento matematico y cientifico en entornos con VRAM limitada: los resultados en HMMT (83,33 % en Feb25) y GPQA-D (82,32 %) permiten usarlo como motor de resolucion de problemas en GPUs de 16 GB o menos con cuantizacion INT4/FP8 de la cache KV.
- Despliegue en portatiles Apple Silicon: las variantes MLX 4-bit (4,82 GiB) y MLX 8-bit (8,99 GiB) habilitan inferencia local en Macs de 16 GB y 24 GB respectivamente, util para prototipado y demos sin GPU dedicada.
- Agentes de larga duracion con memoria persistente: el mecanismo de borrado con decaimiento nulo en hechos persistentes permite mantener hechos estables en el pool mientras se expulsan borradores obsoletos, escenario tipico de agentes que ejecutan tareas multi-paso.
- Evaluacion comparativa de mecanismos de atencion: el checkpoint sirve como referencia reproducible para investigar atencion con memoria constante frente a StreamingLLM (68,49 % en RULER 128K frente a 27,90 %).

## Benchmarks y rendimiento

Suite EvalScope 1.15.1 (BF16):

| Modelo | Pool | GPQA-D | HMMT Feb25 | HMMT Nov25 | IFEval | IFBench | Media 5 tareas |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B (memoria completa) | Sin limite | 81,82 | 73,33 | 80,00 | 91,50 | 61,33 | 77,60 |
| Qwen3.5-9B-DeltaSoftmax | Sin limite | 82,32 | 83,33 | 80,00 | 91,31 | 63,67 | 80,13 |
| Qwen3.5-9B-DeltaSoftmax | 2048 MB | 82,32 | 80,00 | 76,67 | 91,31 | 64,00 | 78,86 |

LongBench v2 (503 preguntas, 32K de cadena de pensamiento):

| Modelo | Pool | Pico KV (MB) | Short (180) | Med. (215) | Long (108) | Global (503) |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (memoria completa) | Sin limite | 2.918/5.024 | 61,11 | 49,77 | 47,22 | 53,28 |
| Qwen3.5-9B (StreamingLLM) | 640 MB | 638/640 | 49,44 | 30,70 | 37,04 | 38,77 |
| Qwen3.5-9B-DeltaSoftmax | Sin limite | 3.003/5.183 | 61,67 | 53,95 | 48,15 | 55,47 |
| Qwen3.5-9B-DeltaSoftmax | 2048 MB | 1.745/2.048 | 62,22 | 51,63 | 49,07 | 54,87 |
| Qwen3.5-9B-DeltaSoftmax | 640 MB | 638/640 | 61,67 | 36,28 | 43,52 | 46,92 |

Otros datos de la model card: 12,0x de reduccion del estado activo a 262K tokens (689 MB planos a 0,0 B/tok, frente a cache KV completa), penalizacion del 3,1 % en velocidad de decodificacion y 68,49 % en RULER 128K frente a 27,90 % de StreamingLLM.

## Requisitos de hardware

- VRAM para el backbone Qwen3.5-9B: no disponible de forma explicita en la informacion proporcionada; las variantes cuantizadas MLX ocupan 4,82 GiB (4-bit) y 8,99 GiB (8-bit).
- VRAM adicional del checkpoint Delta-Softmax: unos 130 MB en FP32.
- Pool de cache KV configurable: 640 MB, 2048 MB o sin limite (`pool_mb=0.0`). Con `quant_mode` en int8, fp8 o int4 se puede reducir el consumo para GPUs de 16 GB o menos.
- GPU recomendadas: no especificadas en la model card. El quickstart usa CUDA generica; se documenta soporte explicito para Apple Silicon M1-M4 via MLX y PyTorch MPS Metal.
- Cabe en consumer GPU: si, con cuantizacion de la cache KV (int8/fp8/int4) para GPUs de 16 GB o menos; las variantes MLX cubren Macs de 16 GB y 24 GB.
- Opciones de despliegue: runtime propio `delta-softmax` (Apache-2.0) con `Qwen35DeltaSoftmaxForCausalLM`, MLX (4-bit y 8-bit), PyTorch MPS Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: penalizacion del 3,1 % en velocidad de decodificacion respecto a memoria completa; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LongBench v2 | RULER 128K | Memoria KV | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.5-9B (base) | No disponible | No disponible | 53,28 % | No disponible | Crece con la secuencia (pico 2.918/5.024 MB) | Apache-2.0 |
| Qwen3.5-9B + StreamingLLM | No disponible | No disponible | 38,77 % (pool 640 MB) | 27,90 % | Fija (640 MB) | Apache-2.0 |
| Qwen3.5-9B-DeltaSoftmax | 33,96 M adicionales (0,38 %) | Hasta 262K | 55,47 % sin limite / 54,87 % a 2048 MB | 68,49 % | Fija (0,0 B/tok) | Apache-2.0 |

La comparativa se limita al backbone y a la linea base StreamingLLM porque la model card no incluye otros modelos de la misma categoria. No hay datos de benchmarks de otros modelos de 9B en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado de forma especifica en la model card; los benchmarks cubren razonamiento, instrucciones y contexto largo.
- El modelo depende del runtime `delta-softmax`; no es un checkpoint estandar de transformers y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El backbone debe cargarse por separado (`base_model_name_or_path="Qwen/Qwen3.5-9B"`); el checkpoint de 130 MB no es autocontenido.
- Contexto: la evaluacion llega a 128K en RULER y 32K de cadena de pensamiento en LongBench v2; el limite nominal del backbone no se detalla.
- Idiomas: no se especifican; la model card indica que el backbone es pure-text y no detalla cobertura multilingue.
- Con pool de 640 MB el rendimiento cae de forma notable en LongBench v2 (46,92 % frente a 54,87 % con 2048 MB), por lo que conviene dimensionar el pool segun la tarea.
- Licencia Apache-2.0: permite uso comercial, pero el runtime y el backbone tienen sus propias condiciones (ambos Apache-2.0 segun la informacion disponible).
- El numero de descargas y likes del repositorio es 0 en el momento de la consulta; el modelo es muy reciente (creado en diciembre de 2026) y no tiene validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv:2612.20844): https://arxiv.org/abs/2612.20844
- Pagina del proyecto: https://papers.guo-ping.com/delta-softmax/
- Repositorio GitHub del runtime: https://github.com/pgg3/delta-softmax
- Variante MLX 4-bit: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/pgg3/Qwen3.5-9B-DeltaSoftmax-MLX-8bit
