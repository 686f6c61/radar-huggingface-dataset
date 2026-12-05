# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. El modelo conserva la arquitectura transformer decoder-only del original de Meta, con 8.030 millones de parametros, y se distribuye en dos variantes de cuantizacion de bloque en coma flotante (block floating point): BFP4 y BFP8, ambas compatibles con el stack tt-metal, ttnn y tt-forge de Tenstorrent.

El objetivo es permitir el despliegue del modelo Llama 3.1 8B Instruct sobre aceleradores Tensix (como las tarjetas Wormhole y Blackhole) reduciendo la huella de memoria respecto al BF16 original. La variante bfp8 ocupa 9,517 GB empaquetada y la bfp4 7,146 GB, frente a los 16,06 GB del BF16. La fidelidad se mide mediante divergencia KL frente al modelo BF16 sobre 16.056 posiciones de texto en ingles y coreano.

Es relevante para desarrolladores que trabajan con hardware de inferencia no-GPU y necesitan ejecutar un modelo instructivo de 8B con contexto largo y soporte multilingue sobre NPU Tensix. La licencia es la Llama 3.1 Community License, con las restricciones habituales de uso comercial y politica de uso aceptable de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030 millones (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, 128K tokens) |
| Tipos de cuantizacion | BFP4 (bfloat4_b / bfloat8_b mixto), BFP8 (bfloat8_b), BF16 de referencia |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (empaquetado con pack_tensix.py para tt-metal/ttnn) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.1 8B Instruct: un transformer decoder-only con atencion por grupos (GQA), capas MLP con gate/up/down, normalizacion RMSNorm y embeddings de tokens de gran vocabulario. No se ha reentrenado el modelo; se trata de una cuantizacion post-entrenamiento (PTQ) mediante GPTQ adaptado a formato block floating point, segun indica el repositorio de codigo tensix-bfp-gptq.

La cuantizacion aplica distintos formatos por capa. En la variante bfp4, las proyecciones gate/up del MLP usan bfloat4_b, mientras que la atencion, la proyeccion down del MLP y la cabeza LM usan bfloat8_b, y el resto se mantiene en bf16. En la variante bfp8, atencion y MLP usan bfloat8_b y el resto bf16. La fidelidad se valida con divergencia KL media frente a BF16 sobre 16.056 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la KL del Q4_K_M de llama.cpp como referencia.

La innovacion tecnica destacable es el empaquetado nativo para Tensix mediante ttnn (layout TILE, memoria DRAM) y la integracion con tt-transformers de tt-metal v0.81.1, que requiere la opcion `--use_hf_rope`. Se incluyen scripts `pack_tensix.py` y `verify_grid.py` (Apache-2.0) para empaquetar y verificar matrices en el dispositivo.

## Capacidades

- Generacion de texto conversacional e instructiva, heredada de Llama 3.1 8B Instruct.
- Razonamiento de proposito general y respuesta a instrucciones multi-turno mediante plantilla de chat.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte multilingue en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Compatibilidad con tool calling y function calling del modelo base (no verificado especificamente en esta cuantizacion).
- Capacidad de ejecucion sobre NPU Tensix mediante ttnn y tt-transformers.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Llama 3.1 8B Instruct sobre NPU Tensix (Wormhole/Blackhole) usando tt-metal v0.81.1 y tt-transformers, aprovechando la reduccion de huella de memoria de BFP4/BFP8 frente a BF16.
- Inferencia de bajo consumo en edge: la variante bfp4 (7,146 GB) permite servir el modelo en entornos con memoria limitada, manteniendo una KL media de 0,02282 frente a BF16.
- Atencion al cliente multilingue: el modelo cubre ocho idiomas y puede gestionar conversaciones multi-turno con la plantilla de chat de Llama 3.1, util para soporte en espanol, portugues, frances e italiano.
- Generacion de codigo asistida: integrable en pipelines de desarrollo sobre infraestructura Tensix, con salida de texto y codigo del modelo base.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de BFP4/BFP8 en la calidad del modelo, con metricas KL publicadas frente a Q4_K_M.
- Prototipado de agentes y tool calling: el modelo base soporta function calling, lo que permite construir asistentes con llamadas a herramientas sobre aceleradores Tensix.
- Evaluacion comparativa de hardware: util para comparar latencia y throughput de NPU Tensix frente a GPU en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL media frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 7,146 | 0,02282 |
| bfp8 | 9,517 | 0,00085 |
| BF16 (referencia) | 16,06 | 0 |
| Q4_K_M (llama.cpp) | 4,921 | 0,03235 |

La KL se calcula sobre 16.056 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de 1,5 veces la KL de Q4_K_M.

## Requisitos de hardware

- VRAM/memoria estimada: 7,146 GB para bfp4 y 9,517 GB para bfp8 (pesos empaquetados); el BF16 de referencia ocupa 16,06 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) con tt-metal v0.81.1.
- No esta pensado para GPU consumer; la ejecucion en GPU requeriria convertir los pesos empaquetados y no es el flujo documentado.
- Despliegue: tt-metal + tt-transformers (demo `simple_text_demo.py`), con `TT_CACHE_PATH` apuntando a la carpeta de pesos y `--use_hf_rope`.
- Tambien se puede cargar con transformers en bfloat16 para inspeccion, pero no aprovecha la aceleracion Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Tenstorrent-Tensix (este) | 8B | no disponible (base 128K) | BFP4 / BFP8 | Llama 3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | BF16 | Llama 3.1 | Hugging Face |
| Q4_K_M de llama.cpp (referencia de calidad) | 8B | 128K | Q4_K_M | Llama 3.1 | llama.cpp |
| unsloth/Llama-3.1-8B-Instruct (BF16) | 8B | 128K | BF16 | Llama 3.1 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de tareas para comparar con otras familias.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,02282 frente a BF16, mayor que la de BFP8 (0,00085); puede degradar tareas sensibles a precision.
- El modelo hereda los sesgos y riesgos de alucinacion de Llama 3.1 8B Instruct.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales) y obliga a cumplir la politica de uso aceptable.
- El modelo esta optimizado para Tensix; fuera de ese hardware el rendimiento y el flujo de despliegue no estan garantizados.
- La longitud de contexto no se especifica en la ficha; se asume la del modelo base, pero no esta verificada para esta cuantizacion.
- Los idiomas soportados son los declarados; el coreano se usa solo para evaluacion KL, no figura como idioma oficial.
- Requiere versiones concretas de software (tt-metal v0.81.1) y opciones especificas (`--use_hf_rope`), lo que limita la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Referencia BF16: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
