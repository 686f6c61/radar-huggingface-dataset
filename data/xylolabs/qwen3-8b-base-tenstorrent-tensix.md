# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix es una redistribución cuantizada de Qwen3-8B-Base, el modelo denso de 8.200 millones de parámetros de la familia Qwen3. El paquete, publicado por Xylolabs, convierte los pesos originales en formatos de bloque de punto flotante (`bfloat4_b` y `bfloat8_b`) optimizados para la arquitectura Tensix de los aceleradores Blackhole y Wormhole de Tenstorrent, mediante un pipeline propio de GPTQ sobre el formato BFP.

El valor principal de esta publicación es que permite ejecutar un modelo de 8B en hardware de Tenstorrent (por ejemplo, una TT-QuietBox 2 con cuatro Blackhole p300c) con una huella reducida: 6,404 GB en BFP4 y 9,877 GB en BFP8, frente a los ~16 GB en BF16. Se mantiene una degradación de calidad muy baja medida en KL: 0,04163 para BFP4 y 0,00161 para BFP8 sobre 8.184 posiciones de texto en inglés y coreano.

Es relevante porque ofrece una alternativa abierta a las GPU de NVIDIA o AMD para servir modelos de contexto largo (32.768 tokens) en hardware de Tenstorrent, con licencia Apache 2.0 heredada del modelo base y soporte de decodificación trazada en `tensix-runner`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA; capas Qwen3 con qk layernorm |
| Parámetros totales | 8.200 millones (8,2B); 6,95B sin embeddings |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | BFP4 (atención y MLP en `bfloat4_b`, resto BF16) y BFP8 (atención y MLP en `bfloat8_b`, resto BF16) |
| Idiomas soportados | No disponible en la ficha; el modelo base se entrenó con 119 idiomas según la documentación de Qwen |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (`bfp4-packed/` y `bfp8-packed/`), formato BFP propio de Xylolabs sobre tensores de Tenstorrent; requiere `tensix_bfp.packed unpack` |
| Número de capas | 36 |
| Cabezas de atención | 32 para Q, 8 para KV (GQA) |
| Tamaño del repo | 13,8 GB |
| Modelo base | Qwen/Qwen3-8B-Base |

## Arquitectura y entrenamiento

El backbone es Qwen3-8B-Base, un transformer causal denso de 36 capas con atención de grupos (GQA, 32 cabezas de consulta y 8 de clave/valor) y normalización QK layernorm. Qwen lo entrenó con un corpus de 36 billones de tokens en 119 idiomas, con un proceso de preentrenamiento en tres fases: fase 1 de modelado de lenguaje general, fase 2 centrada en STEM, código y razonamiento lógico, y fase 3 de extensión a secuencias de hasta 32k tokens. Los hiperparámetros se ajustaron mediante estudios de scaling law para modelos densos y MoE.

Sobre esa base, Xylolabs aplica su pipeline de cuantización BFP (publicado como `tensix-bfp-gptq`). Las matrices de atención y MLP se comprimen a bloque de punto flotante de 4 u 8 bits, mientras que el resto de tensores (embeddings, cabeceras, layernorms) permanecen en BF16. El paquete incluye kernels de paso fijo para Blackhole p300c a 180 W, con decodificación trazada y sin MTP activado; la decodificación codiciosa coincide 32/32 con la implementación de Transformers y el PCC mínimo por capa es ≥ 0,999956. Hay variantes para 1, 2 y 4 chips con paralelismo de tensor (FABRIC_1D_RING para TP2/TP4).

## Capacidades

- Generación de texto autoregresiva en contexto de hasta 32.768 tokens.
- Razonamiento, matemáticas, código y conocimiento general reforzados en la fase 2 de preentrenamiento del base.
- Capacidades multilingües: el base cubre 119 idiomas, aunque la ficha cuantizada no enumera un subconjunto específico.
- Soporte para el pipeline `text-generation` con generación codiciosa determinista (32/32 coincidencia con Transformers según la model card).
- Compatibilidad con `tensix-runner` y el entorno oTensix (nombre corto `qwen3-base:8b`).
- No se declaran capacidades de tool calling, modo thinking, visión ni audio en esta publicación; el modelo mencionado es la variante Base, sin posentrenamiento instructivo documentado aquí.

## Casos de uso

- Servicio de chat sobre hardware Tenstorrent: usar una TT-QuietBox 2 (4 Blackhole p300c) con `bfp8-packed/` para atender conversaciones multi-turno con contexto de 32k tokens y un throughput de generación de 103 tok/s estables.
- Inferencia en brownfield de 1 chip: desplegar `bfp4-packed/` en una sola Blackhole p300c para generación con consumo de 83,9 W y 1,034 J/token, útil en entornos con restricciones térmicas o energéticas.
- RAG sobre documentos extensos: explotar los 32.768 tokens de contexto para insertar múltiples pasajes recuperados y generar respuestas con `bfp8-packed/`, que ofrece la mejor relación calidad/consumo (KL 0,00161).
- Generación de código en pipelines de datos: emplear el modelo base para completar código y generar tests en tareas batch, aunque requiere plantillas de prompt externas al no ser instructivo.
- Procesamiento de texto fuera de la nube: ejecutar el modelo en entornos on-premise con un único nodo Blackhole sin GPU NVIDIA, gracias a la licencia Apache 2.0 y a los binarios de kernels publicados.
- Investigación sobre cuantización BFP: usar el paquete y `tensix-bfp-gptq` como referencia reproducible para medir la degradación KL entre BF16, BFP8 y BFP4 en textos en inglés y coreano.
- Evaluación de scripts de despliegue en oTensix: probar integraciones que invocan `qwen3-base:8b` como backend de texto dentro de una plataforma mayor con nombres cortos de modelo.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K. Sí publica métricas de degradación de cuantización (KL sobre 8.184 posiciones en inglés y coreano) y de rendimiento en Blackhole p300c con `ttnn 0.83.0`, decodificación trazada, batch 1:

| Configuración | Chips | pp512 tok/s | tg128 d0 tok/s | d4096 tok/s | Estable tok/s | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |
| `bfp8-packed/` | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 |
| `bfp8-packed/` | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 |

| Formato | Tamaño empaquetado | KL media |
|---|---:|---:|
| BFP4 | 6,404 GB | 0,04163 |
| BFP8 | 9,877 GB | 0,00161 |

No se han publicado resultados de benchmarks en la información disponible para el modelo base en esta ficha.

## Requisitos de hardware

- Inferencia en hardware Tenstorrent: una o varias Blackhole p300c (180 W TDP). Se ha verificado en TT-QuietBox 2 con configuraciones de 1, 2 y 4 chips.
- Huella de pesos empaquetados: 6,404 GB en BFP4 y 9,877 GB en BFP8, lo que permite cargar el modelo en una sola Blackhole p300c en el caso BFP4.
- No se documenta ejecución en GPU NVIDIA/AMD ni en CPU; los formatos BFP propietarios exigen kernels de Tenstorrent.
- Despliegue: `tensix-runner` v0.4.0 o superior, `tensix-kernels` v0.4.0, y descompresión con `tensix_bfp.packed unpack`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 117,57 tok/s estables con 2 chips en BFP4 y 103,49 tok/s estables con 4 chips en BFP8. La primera ejecución compila los kernels y tarda más.
- Consumo: 83,9 W con 1 chip en BFP4 y 246,0 W con 4 chips en BFP8, según tabla del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix | 8,2B (denso) | 32.768 | Apache 2.0 | Tenstorrent Blackhole/Wormhole vía `tensix-runner` |
| Qwen/Qwen3-8B-Base (original BF16) | 8,2B (denso) | 32.768 | Apache 2.0 | GPU/CPU vía Transformers, vLLM, llama.cpp |
| Qwen/Qwen3-8B (instruct) | 8,2B (denso) | 32.768 | Apache 2.0 | GPU/CPU; incluye posentrenamiento instructivo |

El modelo cuantizado comparte parámetros, contexto y licencia con el base, pero sustituye la portabilidad a GPU por un rendimiento y consumo optimizados en Blackhole. No se dispone de datos de comparación frente a otras cuantizaciones (GGUF Q4, AWQ, GPTQ convencional) en la información facilitada.

## Limitaciones y advertencias

- Es una cuantización BFP4/BFP8: la BFP4 introduce una degradación medible (KL 0,04163 frente a 0,00161 en BFP8), por lo que para tareas sensibles conviene BFP8.
- Depende exclusivamente de hardware y software de Tenstorrent (`tensix-runner`, `tensix-kernels`, `ttnn 0.83.0`); no hay soporte documentado para GPU o CPU, lo que limita la portabilidad.
- El modelo es la variante Base, sin ajuste instructivo ni plantillas de chat; no se deben esperar respuestas bien formateadas a instrucciones sin desplegar un formato propio.
- No hay datos publicados de benchmarks de calidad del base ni del cuantizado en esta ficha; la evaluación de calidad se limita a la métrica KL.
- La lista de idiomas de la publicación no está disponible; aunque el base cubra 119 idiomas, no se ha verificado el comportamiento multilingüe tras la cuantización.
- Riesgo de alucinación propio de un modelo de lenguaje de 8B sin posentrenamiento: no se ha documentado ningún ajuste para reducirla.
- Licencia Apache 2.0: permite uso comercial, pero conviene consultar el archivo `NOTICE` por los cambios introducidos por Xylolabs y las marcas registradas de Tenstorrent mencionadas.
- La publicación declara ser un proyecto comunitario independiente, no afiliado ni avalado por Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Pipeline de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado en los tags (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
