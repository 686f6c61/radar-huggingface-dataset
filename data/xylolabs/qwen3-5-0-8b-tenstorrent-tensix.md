# Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix

## Resumen

Qwen3.5-0.8B-Tenstorrent-Tensix es una cuantización comunitaria del modelo Qwen/Qwen3.5-0.8B publicada por Xylolabs, orientada específicamente al hardware de aceleración de Tenstorrent (arquitecturas Tensix, chips Blackhole y Wormhole). El repositorio redistribuye los pesos originales en formato de tiles `bfloat4_b` (block floating point de 4 bits) empaquetados, junto con los tensores restantes en BF16/FP32, con el objetivo de ejecutar el modelo sobre `tt-metal`/`ttnn` y el runtime `tensix-runner`.

El modelo base es un transformer multimodal de 0,8 mil millones de parámetros con pipeline `image-text-to-text`, lo que indica soporte de entrada de imagen y texto. La relevancia de esta ficha reside en que demuestra una vía práctica de despliegue de un LLM pequeño en silicio no-GPU: el autor reporta 6.981 tok/s en prefill (pp512) y 252,74 tok/s de decodificación sostenida sobre un único chip Blackhole `p300c` con 47,5 W de consumo, lo que se traduce en 0,188 J/token.

La cuantización introduce una degradación medida de KL media de 0,0864 frente a BF16 y un top-1 del 83,04 % sobre 16.312 posiciones en inglés y coreano. El proyecto es independiente y no está afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); el autor menciona capas Attention, DeltaNet y MLP en la descripción de la cuantización |
| Parametros totales | 0,8B (según el nombre del modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en Attention, DeltaNet y MLP; resto de tensores en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluación de la cuantización cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B es un transformer de 0,8B de parámetros con capacidad multimodal de entrada (imagen y texto). La model card de esta cuantización menciona explícitamente que se cuantizan capas de Attention, DeltaNet y MLP, lo que sugiere que el modelo base incorpora mecanismos de atención lineal o híbrida (DeltaNet) junto con atención estándar. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que esa información pertenece a la model card del modelo base y no se incluye en la información proporcionada.

La innovación técnica de este repositorio es la cuantización a `bfloat4_b` con empaquetado en tiles nativos de Tensix, realizada mediante el pipeline `tensix-bfp-gptq`. Los pesos se almacenan en `bfp4-packed/` con un tamaño de 1,554 GB empaquetados, frente a los 1,6 GB del repositorio completo. El autor reporta que las capas 0, 12 y 23 alcanzan un PCC ≥ 0,999978 y que la decodificación greedy coincide con Transformers en 32/32 tokens, lo que valida la fidelidad numérica de la cuantización. También se ofrece la posibilidad de desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack`.

## Capacidades

- Generación de texto y conversación multi-turno (la evaluación de la cuantización cubre posiciones con y sin plantilla de chat).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3.5-0.8B, aunque no se detallan en la información disponible.
- Capacidades multilingües: la evaluación de la cuantización incluye inglés y coreano; no se confirma la lista completa de idiomas.
- Ejecución en hardware Tenstorrent mediante `ttnn` 0.83.0 y `tensix-runner`.
- Decodificación greedy verificada contra Transformers (32/32 tokens coincidentes).
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Inferencia de borde en hardware Tenstorrent: el modelo está diseñado para ejecutarse en un único chip Blackhole `p300c` con 47,5 W de consumo y 0,188 J/token, lo que lo hace adecuado para despliegues en entornos con restricciones energéticas o sin GPU.
- Servicio de chat de baja latencia: con 6.981 tok/s en prefill (pp512) y 252,74 tok/s de decodificación sostenida, puede atender conversaciones interactivas con requisitos de latencia estrictos en un solo chip.
- Procesamiento de documentos con imagen: al ser un modelo `image-text-to-text`, puede extraer información de capturas, formularios o diagramas en pipelines de digitalización.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de referencia para estudiar el impacto de `bfloat4_b` en modelos pequeños.
- Prototipado de aplicaciones multimodales en entornos de investigación: el tamaño de 0,8B y la licencia Apache 2.0 permiten experimentar sin costes de licencia y con requisitos de memoria reducidos (1,554 GB empaquetados).
- Integración en pipelines de CI/CD para validación de hardware: el script `tensix-runner` permite ejecutar prompts de prueba y verificar la coincidencia greedy contra Transformers, útil como test de regresión en despliegues sobre Tensix.
- Desempaquetado a BF16 para uso en GPU: mediante `tensix_bfp.packed unpack` se pueden recuperar los pesos en BF16 para ejecutar el modelo en infraestructura convencional.

## Benchmarks y rendimiento

Métricas de cuantización (16.312 posiciones en inglés y coreano, plantilla plana y de chat):

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,0864 |
| Top-1 (%) | 83,04 |
| Tamano empaquetado (GB) | 1,554 |

Rendimiento en un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn` 0.83.0, `tensix-runner` ce67aea):

| Metrica | Valor |
|---|---|
| Chips | 1 |
| pp512 (tok/s) | 6.981,06 |
| tg128 d=0 (tok/s) | 225,63 |
| tg128 d=4096 (tok/s) | 185,49 |
| Decodificación sostenida (tok/s) | 252,74 |
| Consumo (W) | 47,5 |
| Energía (J/tok) | 0,188 |
| PCC en capas 0, 12 y 23 | ≥ 0,999978 |
| Coincidencia greedy con Transformers | 32/32 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el destino principal (hardware Tenstorrent); el repositorio ocupa 1,6 GB y los pesos empaquetados 1,554 GB. Para ejecución en GPU tras desempaquetar a BF16, se estima un requisito de memoria en torno a 2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; el modelo está orientado a chips Tenstorrent Blackhole y Wormhole.
- Cabe en consumer GPU: no se confirma en la información proporcionada; el tamaño de 0,8B sugiere que sí sería viable en GPUs de consumo tras desempaquetar, pero no hay datos oficiales.
- Opciones de despliegue: `tensix-runner` (ce67aea o posterior) sobre `ttnn` 0.83.0 y `tt-metal`; desempaquetado a BF16 con `tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6.981,06 tok/s en pp512, 225,63 tok/s en tg128 con d=0, 185,49 tok/s con d=4096 y 252,74 tok/s de decodificación sostenida en un único chip Blackhole `p300c`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix | 0,8B | no disponible | KL 0,0864; top-1 83,04 %; 252,74 tok/s en Blackhole | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-0.8B | 0,8B | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

La comparativa se limita al modelo base y a la propia cuantización, ya que no se dispone de datos de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a `bfloat4_b` introduce una degradación medible: KL media de 0,0864 y top-1 del 83,04 % frente a BF16, lo que puede afectar a tareas sensibles a la precisión numérica.
- La evaluación de la cuantización solo cubre inglés y coreano (16.312 posiciones); no hay datos sobre el rendimiento en otros idiomas, incluido el español.
- El modelo está diseñado para hardware Tenstorrent; ejecutarlo en GPU requiere desempaquetar los tiles a BF16, lo que elimina la ventaja de compresión y no está validado oficialmente en esa ruta.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Las métricas de rendimiento se midieron con configuraciones específicas (batch 1, MTP desactivado, relojes de fábrica) y pueden no reproducirse en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
