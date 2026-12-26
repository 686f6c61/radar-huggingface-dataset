# reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt es un paquete de cuantización en formato Basalt v2 (archivo único) del modelo multimodal de 30.000 millones de parámetros Muse Glimmer 1.5 30B Uncensored, publicado por el usuario reah74 el 23 de diciembre de 2026. El objetivo es comprimir el modelo base para que ejecute inferencia de texto con una ventana de contexto de 128.000 tokens y decodificación especulativa DFlash2 dentro de una única GPU de 16 GB de VRAM, algo imposible con el checkpoint original en BF16 o NVFP4.

El autor publica tres variantes con precisión mixta STQ (Hadamard/trellis, formato PAIR1): dos inspiradas en asignación de tasas RCO (2,53311 y 2,76505 bits por peso efectivos) y una tercera con un calendario STQ de mayor precisión (3,09155 bpw, atención a ~3,50 bpw). Todas se codifican directamente desde los pesos BF16 del modelo no censurado, no desde GGUFs requantizados. La relevancia actual está en que demuestra que un modelo multimodal de 30B con visión puede caber en hardware de consumo a 16 GB manteniendo contexto largo, aunque con compromisos entre fidelidad de pesos, memoria y velocidad.

El modelo hereda la arquitectura multimodal original (texto + codificador de visión) de Meta Muse Glimmer 1.5 30B, con un drafter DFlash2 cuantizado de forma independiente desde el asistente BF16 original. La licencia es Apache-2.0, lo que permite uso comercial, y los idiomas declarados son inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + codificador de visión); cuantización STQ PAIR1 Hadamard/trellis con precisión mixta; decodificación especulativa DFlash2 |
| Parametros totales | ~30.000 millones (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en texto; 64.000 tokens recomendado en visión con DFlash2 en GPU de 16 GB (128K falló en visión) |
| Tipos de cuantizacion | STQ PAIR1 (trellis/Hadamard), precisión mixta: 2,53311 bpw (B), 2,76505 bpw (A), 3,09155 bpw (C; atención ~3,50 bpw). Embeddings y cabeza de salida en NVFP4; norma y visión sin cuantizar en STQ |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (`-DFlashBF16.basalt`), archivo único; repo de 68,8 GB; librería `basalt` |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de 30B parámetros, derivado de Meta Muse Glimmer 1.5 30B y su checkpoint NVFP4, más el modelo no censurado de OpenUncensored. Incluye un codificador de visión para tareas image-text-to-text. La cuantización se aplica a las 260 proyecciones densas STQ (52 capas × atención fusionada Q/gate/K/V, salida de atención, gate/up/down del FFN), codificadas directamente desde los safetensors BF16 del modelo no censurado.

Las variantes A y B usan asignaciones de tensores RCO públicas como señales de importancia, mapeadas a tasas STQ discretas (pasos nominales de 0,125 bpw), con pendiente 0,75, offsets 0,36/0,34 y tasa mínima de 2,125 bpw para evitar un acantilado de calidad de PAIR1. La variante C reproduce el calendario de tasas de 260 tensores del paquete STQ 3.00bpw-Attn3.50 sin asignación RCO. El drafter DFlash2 se cuantizó de forma independiente desde el asistente BF16 original de Meta, no desde el asistente NVFP4 legado. No se dispone de datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento multimodal image-text-to-text mediante codificador de visión.
- Inferencia de contexto largo de hasta 128K tokens en texto (64K recomendado con visión en 16 GB).
- Decodificación especulativa DFlash2 con drafter dedicado para acelerar la generación.
- Compatible con el motor Basalt sin forks ni parches personalizados en la build probada.
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes ni modo de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales de contexto largo en GPU de consumo: el modelo mantiene 128K tokens de ventana en texto con pico de 12,7–14,4 GiB de VRAM, adecuado para resumir documentos extensos o mantener hilos multi-turno prolongados en una RTX 4090 o similar.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados junto con texto, con contexto de visión de hasta 64K tokens.
- Generación de código y asistencia técnica en local: un modelo de 30B en 16 GB ofrece calidad superior a modelos de 7–13B para autocompletado y explicación de código sin depender de la nube.
- Investigación sobre cuantización extrema: las tres variantes con diferentes tasas bpw (2,53, 2,77 y 3,09) permiten estudiar el compromiso entre fidelidad de pesos (NMSE 0,02977 / 0,01806 / 0,01292) y velocidad (192,4 / 125,5 / 148,6 tok/s a 128K).
- Evaluación de decodificación especulativa DFlash2: el drafter cuantizado independientemente desde BF16 permite medir ganancias de throughput en un entorno controlado de 16 GB.
- Despliegue de modelos no censurados para investigación de seguridad y alineamiento: la variante Uncensored permite estudiar comportamientos sin filtros de contenido en un entorno local aislado.
- Prototipado de aplicaciones multilingües inglés-coreano en hardware de consumo, aprovechando la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas internas de VRAM, velocidad y NMSE de cuantización:

| Variante | STQ bpw real | Tamaño de archivo | VRAM pico 128K | Decodificación 128K | Visión dinámica + spec 16 GB |
|---|---:|---:|---:|---:|---|
| B — RCO-IQ3_XXS | 2,53311 | 12,222 GiB | 12,71 GiB | 192,4 tok/s | 128K superado |
| A — RCO-IQ3_S | 2,76505 | 12,902 GiB | 13,38 GiB | 125,5 tok/s | 128K superado |
| C — STQ 3.00bpw-Attn3.50 | 3,09155 | 13,857 GiB | 14,37 GiB | 148,6 tok/s | 64K superado; 128K fallido |

| Métrica de cuantización | A | B | C |
|---|---:|---:|---:|
| NMSE mediano de dequantización vs BF16 no censurado (25 tensores) | 0,01806 | 0,02977 | 0,01292 |
| Datos y vectores STQ | 8,100 GiB | 7,421 GiB | 9,057 GiB |

Las mediciones provienen de una sola ejecución por variante en una carga de texto de 128K; el autor advierte que no son velocidades garantizadas ni rankings exhaustivos de inteligencia. El menor NMSE de C indica reconstrucción más fiel de los pesos muestreados, no necesariamente mejor rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,71 GiB (variante B), 13,38 GiB (A) y 14,37 GiB (C) de pico en contexto de 128K, según mediciones del autor.
- GPU recomendadas: el autor valida en una única GPU de 16 GB sin especificar modelo concreto; por VRAM encajan RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 5080 (16 GB) y GPUs profesionales de 16 GB o más.
- Compatibilidad con GPU de consumo: sí, el diseño apunta explícitamente a 16 GB de VRAM; las tres variantes caben en GPUs de 16 GB para texto a 128K.
- Opciones de despliegue: motor Basalt (MIT) con formato Basalt v2; el autor indica que no requirió forks ni parches personalizados en la build probada. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 192,4 tok/s (B), 125,5 tok/s (A) y 148,6 tok/s (C) en decodificación a 128K con el nuevo drafter, en una sola ejecución.
- Repo de 68,8 GB, aunque cada archivo `.basalt` individual ocupa entre 12,222 y 13,857 GiB; solo es necesario descargar una variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt (este) | 30B | 128K (64K visión en 16 GB) | STQ PAIR1 mixta + NVFP4 | Apache-2.0 | Hugging Face, 18.024 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | No disponible en la información | BF16 | Apache-2.0 | Hugging Face |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B | No disponible | GSQ-RCO GGUF | Apache-2.0 | Hugging Face |
| florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt | 30B | No disponible | STQ Basalt | Apache-2.0 | Hugging Face |
| Meta Muse Glimmer 1.5 30B (original) | 30B | No disponible | BF16 / NVFP4 | Apache-2.0 | Hugging Face |

Todos los comparables pertenecen a la misma familia y no se disponen de benchmarks de tarea que permitan comparar rendimiento inteligente entre ellos.

## Limitaciones y advertencias

- Los benchmarks de tareas no están publicados; las métricas de velocidad y VRAM son de una sola ejecución y el autor no garantiza su reproducibilidad.
- La cuantización STQ a 2,53–3,09 bpw implica pérdida de fidelidad de pesos (NMSE medido entre 0,01292 y 0,02977 en 25 tensores muestreados) con posible impacto en tareas sensibles a precisión.
- Con visión dinámica y DFlash2 en 16 GB, la variante C falla a 128K de contexto; solo funciona a 64K. Las variantes A y B pasan 128K, pero los tests de visión usan contexto máximo configurado con petición corta, no contexto completamente ocupado.
- Las variantes A y B no son implementaciones exactas de GSQ-RCO ni archivos GGUF GSQ-RCO; las etiquetas IQ3_S/IQ3_XXS se refieren a tablas de asignación de origen, no al formato de peso almacenado.
- El modelo es una variante "Uncensored", lo que implica ausencia de filtros de contenido; no es adecuado para despliegue directo al público sin moderación externa.
- Idiomas limitados a inglés y coreano; no se documenta soporte para castellano.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; si la aplicación los requiere, deben verificarse independientemente.
- El repo completo pesa 68,8 GB; descargar solo el archivo `.basalt` deseado (12,222–13,857 GiB) evita tráfico innecesario.
- Las variantes originales RCO han sido reemplazadas por los archivos `-DFlashBF16.basalt`; las mediciones históricas se conservan solo para comparación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-RCO-STQ-Basalt
- Variante A (RCO-IQ3_S-STQ-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_S-STQ-DFlashBF16.basalt
- Variante B (RCO-IQ3_XXS-STQ-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_XXS-STQ-DFlashBF16.basalt
- Variante C (STQ-3.00bpw-Attn3.50-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-STQ-3.00bpw-Attn3.50-DFlashBF16.basalt
- Modelo base no censurado: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Meta Muse Glimmer 1.5 30B original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Meta Muse Glimmer 1.5 30B NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Meta Muse Glimmer 1.5 30B assistant BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Meta Muse Glimmer 1.5 30B NVFP4 assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Referencia RCO (tensor allocation): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main/tensor-allocation
- Referencia STQ Basalt: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Formato PAIR1 y codebook Sushi: https://github.com/beamivalice/sushi
- Atribución trellis ExLlamaV3: https://github.com/turboderp-org/exllamav3
