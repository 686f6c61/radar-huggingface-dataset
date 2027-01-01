# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada del modelo Qwen2.5-7B-Instruct-1M de Alibaba, adaptada especificamente para aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el formato de bloque flotante BFP4/BFP8 de Xylolabs. El modelo mantiene la arquitectura y las capacidades del Qwen2.5-7B-Instruct-1M original, incluida su ventana de contexto extendida de 1 millon de tokens, pero sus pesos estan empaquetados en tiles 32x32 optimizados para la NPU de Tenstorrent.

La cuantizacion se aplica de forma selectiva: en la variante BFP4, las capas MLP usan `bfloat4_b` mientras que la atencion usa `bfloat8_b` y el resto permanece en BF16, reduciendo el peso empaquetado a 6,269 GB con una divergencia KL media de 0,03451 frente a BF16. Existe tambien una variante BFP8 de 9,121 GB con KL 0,00154. Es relevante porque demuestra la viabilidad de ejecutar modelos de 7B con contexto de 1M en hardware NPU no NVIDIA, con metricas publicadas de rendimiento y consumo energetico (1,273 J/token en una Blackhole p300c).

La licencia Apache 2.0 y el soporte mediante `tensix-runner` (v0.4.0 o superior, con Dual-Chunk Attention) lo convierten en una opcion practica para despliegues en hardware Tenstorrent, aunque su ecosistema de ejecucion es mucho mas reducido que el de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen2.5-7B-Instruct-1M), cuantizacion block floating point para Tensix |
| Parametros totales | No disponible en la informacion proporcionada (el recuento del Hub no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens (heredada del modelo base Qwen2.5-7B-Instruct-1M; Dual-Chunk Attention en tensix-runner v0.4.0+) |
| Tipos de cuantizacion | BFP4 (MLP `bfloat4_b`, atencion `bfloat8_b`, resto BF16) y BFP8 (atencion y MLP `bfloat8_b`, resto BF16) |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen2.5 soporta varios idiomas, pero la card declara solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados 32x32 (`tensix_pack.json`, `quant4.json`), safetensors; desembalable a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct-1M, un transformer decoder-only de la familia Qwen2.5 con ventana de contexto de 1 millon de tokens. Xylolabs no ha reentrenado el modelo: aplica cuantizacion post-entrenamiento con su herramienta `tensix-bfp-gptq` para producir pesos en formato block floating point empaquetados en tiles 32x32 compatibles con el flujo `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent.

Las capas MLP se cuantizan a `bfloat4_b`, la atencion a `bfloat8_b`, y el resto de componentes se mantienen en BF16. La model card reporta una divergencia KL media frente a BF16 de 0,03451 en la variante BFP4 y 0,00154 en BFP8, medida sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se detallan en la informacion disponible los datos de entrenamiento original de Qwen2.5 ni si hubo RLHF/DPO.

El despliegue requiere `tensix-runner` v0.4.0 o superior (que incorpora Dual-Chunk Attention para el contexto extendido) y los kernels de `tensix-kernels`. La run se puede trazar (`--trace`) y la card reporta 32/32 coincidencias exactas greedy entre modo eager y trazado.

## Capacidades

- Generacion de texto en ingles (idioma declarado en la model card).
- Contexto extendido de 1 millon de tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Hereda las capacidades de instruccion de Qwen2.5-7B-Instruct-1M: seguimiento de instrucciones, razonamiento y generacion de codigo, aunque la card no las detalla explicitamente.
- Ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole p300c y plataformas compatibles con tt-metal/ttnn).
- Dos niveles de cuantizacion (BFP4 y BFP8) para equilibrar huella de memoria y fidelidad.
- Desembalaje a BF16 mediante `tensix-bfp-gptq` para flujos fuera de Tensix.
- No se documentan en la model card tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Inferencia de modelos de 7B en hardware Tenstorrent: despliegue de un asistente de texto sobre una o dos Blackhole p300c usando `tensix-runner`, aprovechando las metricas publicadas de throughput (59,07 tok/s tg128 en 1 chip, 77,72 tok/s en 2 chips).
- Procesamiento de documentos largos en ingles: con 1M de tokens de contexto se pueden analizar informes, expedientes o libros completos sin troceado agresivo.
- Evaluacion energetica de IA: el consumo medido de 75,9 W por chip y 1,273 J/token permite estudios comparativos de eficiencia frente a GPUs NVIDIA.
- Prototipado con `oTensix`: el modelo esta registrado como `qwen2.5-1m:7b`, util para pilotos de agentes que necesiten contexto masivo.
- Despliegue en entornos air-gapped o sin GPU: al no requerir CUDA, puede instalarse en equipos con Tenstorrent QuietBox u otras configuraciones soportadas.
- Investigacion sobre cuantizacion block floating point: la pareja BFP4/BFP8 con KL reportada sirve como caso de estudio reproducibile con `tensix-bfp-gptq`.
- Fine-tuning o evaluacion secundaria: al desembalar a BF16 se puede integrar en pipelines de Transformers habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica metricas de divergencia y rendimiento:

| Metrica | Valor |
|---|---|
| KL media a BF16 (BFP4) | 0,03451 |
| KL media a BF16 (BFP8) | 0,00154 |
| Tamano empaquetado BFP4 | 6,269 GB |
| Tamano empaquetado BFP8 | 9,121 GB |
| pp512 (1 chip, BFP4) | 4.309,19 tok/s |
| pg128/tg128 d0 (1 chip, BFP4) | 59,07 tok/s |
| tg128 d4096 (1 chip, BFP4) | 54,72 tok/s |
| tg512 (1 chip, BFP4) | 59,61 tok/s |
| pp512 (2 chips, BFP4) | 7.087,96 tok/s |
| tg128 d0 (2 chips, BFP4) | 77,72 tok/s |
| tg128 d4096 (2 chips, BFP4) | 70,91 tok/s |
| Consumo de placa (1 chip) | 75,9 W |
| Energia por token (1 chip) | 1,273 J/token |

Medido en una Tenstorrent Blackhole p300c (QuietBox 2), con `tensix-runner` de 2026-12-21, decodificacion de usuario unico trazada, mediana de 3 ejecuciones.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c, Wormhole), no GPUs convencionales.
- Huella de pesos empaquetados: 6,269 GB (BFP4) o 9,121 GB (BFP8). El repositorio ocupa 13,2 GB en total; la VRAM equivalente no aplica al no ser GPU NVIDIA.
- Configuraciones validadas: una o dos chips Blackhole p300c; la card solo reporta pruebas en QuietBox 2.
- No cabe en GPUs de consumo en su formato nativo Tensix; para RTX 4090 u otras GPUs seria necesario desembalar a BF16 con `tensix-bfp-gptq` y usar un runtime generico, sin datos de rendimiento disponibles.
- Opciones de despliegue: `tensix-runner` v0.4.0+ (incluye Dual-Chunk Attention), `tensix-kernels`, `tt-metal`, `ttnn`, `tt-forge` y `oTensix` (nombre corto `qwen2.5-1m:7b`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI documentado en la informacion disponible.
- Latencia y throughput: 59,07 tok/s en decodificacion de 128 tokens (1 chip, BFP4) y 77,72 tok/s con 2 chips; power de prefilling 4.309,19 tok/s en 1 chip.
- La primera ejecucion compila los kernels y es mas lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct-1M BFP4 (este) | No disponible | 1M | Tensix BFP4, 6,269 GB | Apache 2.0 | KL 0,03451 vs BF16 |
| Xylolabs Qwen2.5-7B-Instruct-1M BFP8 | No disponible | 1M | Tensix BFP8, 9,121 GB | Apache 2.0 | KL 0,00154 vs BF16 |
| Qwen/Qwen2.5-7B-Instruct-1M | 7B (nominal) | 1M | BF16 original | Apache 2.0 | Modelo base oficial |
| Alternativas GGUF/AWQ de la familia Qwen2.5-7B | ~7B | 128K o 1M segun variante | GPU/CPU, llama.cpp/vLLM | Apache 2.0 | No disponible en la informacion proporcionada |

No se dispone de comparativas oficiales frente a cuantizaciones AWQ, GPTQ o GGUF en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles en la model card, aunque el modelo base es multilingue.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03451 respecto a BF16; en tareas sensibles conviene usar BFP8 (KL 0,00154) o desembalar.
- El modelo es una cuantizacion post-entrenamiento: hereda las alucinaciones, sesgos y limitaciones del Qwen2.5-7B-Instruct-1M original.
- El formato de pesos es propietario de Tenstorrent Tensix; fuera de ese hardware requiere conversion a BF16, con incremento de memoria y perdida de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero los cambios deben reflejarse en `NOTICE`.
- Marca registrada: proyecto comunitario no afiliado a Tenstorrent; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No verificado el recuento de parametros del Hub; no inferir tamano o VRAM a partir de el.
- Despliegue limitado a `tensix-runner` v0.4.0+; versiones anteriores no soportan Dual-Chunk Attention necesario para el contexto de 1M.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desembalaje: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks: ./BENCHMARKS.md (en el repositorio del modelo)
