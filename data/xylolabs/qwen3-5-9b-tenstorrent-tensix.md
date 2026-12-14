# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix es una cuantización del modelo multimodal Qwen/Qwen3.5-9B, publicada por Xylolabs, específicamente empaquetada para su ejecución sobre NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversión de pesos a formatos block-floating-point (bfloat4_b y bfloat8_b) almacenados como tiles nativos de Tensix, de modo que puedan cargarse directamente en hardware Tenstorrent mediante el runtime tensix-runner.

El modelo base, Qwen3.5-9B, pertenece a la familia Qwen3.5 del equipo Qwen (Alibaba), orientada a agentes multimodales nativos, con 9.000 millones de parámetros y pipeline image-text-to-text. Esta versión cuantizada conserva la licencia Apache 2.0 del original y reduce el peso en disco a 9,37 GB (BFP4) o 12,83 GB (BFP8), frente a los aproximadamente 18 GB de un checkpoint bf16.

Su relevancia es doble: por un lado, demuestra que modelos multimodales de 9B pueden servirse en aceleradores no-GPU con un coste energético bajo (52-61 W en decodificación sobre Blackhole); por otro, ofrece métricas de fidelidad medibles (KL divergence respecto a bf16) que permiten evaluar el compromiso entre compresión y calidad. La torre de visión, sin embargo, todavía no se ejecuta en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B); pesos cuantizados a block-floating-point sobre tiles Tensix |
| Parametros totales | 9.000 millones (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8); resto de capas en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación KL usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); se pueden desempaquetar a bf16 para Transformers |
| Tamano del repo | 16,7 GB (BFP4: 9,374 GB; BFP8: 12,833 GB) |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Runtime | tensix-runner e4361257 o superior; TT-NN 0.83.0 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal de 9.000 millones de parámetros con capacidad image-text-to-text, según el pipeline declarado. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí. La innovación técnica de esta ficha no está en el entrenamiento sino en la cuantización: Xylolabs aplica block-floating-point (BFP) con GPTQ sobre las capas de atención, DeltaNet y MLP, manteniendo el resto en bf16/float32 y almacenando el resultado como tiles nativos de Tensix.

La fidelidad se mide con divergencia KL frente al checkpoint bf16 sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat. BFP4 alcanza una KL media de 0,03473 y BFP8 de 0,00074, con un límite de referencia fijado en 1,5 veces el Q4_K_M. En el dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 16 y 31 presentan un PCC de al menos 0,99999, lo que valida la precisión de la conversión sobre Blackhole.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-9B.
- Procesamiento image-text-to-text según el pipeline declarado, aunque la torre de visión no se ejecuta todavía en el dispositivo Tensix (solo se admiten prompts de texto en la práctica).
- Capacidades multilingües del modelo base; la evaluación de cuantización cubre inglés y coreano, pero no se detalla la lista completa de idiomas.
- Ejecución en decodificación greedy verificada bit a bit contra transformers en el dispositivo.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta modo thinking ni otras capacidades especiales en la model card de esta conversión.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: desplegar un modelo de 9B en Wormhole o Blackhole con tensix-runner permite servir generación de texto sin GPU, con un consumo de 52-61 W en decodificación.
- Evaluación de cuantización block-floating-point: investigadores pueden comparar BFP4 y BFP8 frente a bf16 usando la KL publicada y reproducir la metodología con tensix-bfp-gptq.
- Prototipado en hardware no-NVIDIA: equipos con TT-QuietBox 2 pueden integrar este modelo en pipelines de prueba para validar flujos de inferencia antes de migrar a producción.
- Generación de texto en entornos con restricciones energéticas: el bajo consumo por token en Blackhole lo hace adecuado para despliegues donde la eficiencia energética es crítica.
- Conversión y desempaquetado a bf16: usar `tensix_bfp.packed` para obtener un checkpoint compatible con Transformers y reutilizar los pesos en otros entornos.
- Investigación en compresión de modelos multimodales: analizar cómo afecta la cuantización a capas de atención y DeltaNet por separado, dado que la KL se mide sobre texto real.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificación eager sin MTP, relojes de fábrica, media de 3 ejecuciones):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 `bfp4-packed/` | 3.267 | 156,7 | 20,3 | 18,8 | 52,0 |
| BFP8 `bfp8-packed/` | 3.282 | 156,0 | 22,7 | 22,6 | 60,9 |

Fidelidad frente a bf16 (KL media sobre 16.312 posiciones de inglés y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 `bfp4-packed/` | 9,374 | 0,03473 |
| BFP8 `bfp8-packed/` | 12,833 | 0,00074 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- NPU Tenstorrent Tensix: Wormhole o Blackhole; las pruebas se ejecutan en un chip Blackhole de una placa p300c (TT-QuietBox 2).
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU. Tamaño en disco: 9,374 GB (BFP4) y 12,833 GB (BFP8).
- GPU: no es el hardware objetivo; no se documenta ejecución en A100, H100 ni RTX 4090.
- Consumo medido en decodificación: 52,0 W (BFP4) y 60,9 W (BFP8).
- Despliegue: tensix-runner (versión e4361257 o superior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Throughput: prefill de 3.267-3.282 tok/s en pp512; decode de 20,3-22,7 tok/s a tg128 y 18,8-22,6 tok/s a profundidad 4096.
- Latencia al primer token: 156,0-156,7 ms con prompt de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Tenstorrent-Tensix (BFP4/BFP8) | 9B | no disponible | Tiles Tensix BFP | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | safetensors bf16 | Apache 2.0 | GPU/CPU |
| Cuantizaciones GGUF del mismo base (Q4_K_M como referencia de KL) | 9B | no disponible | GGUF | Apache 2.0 | CPU/GPU |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo: aunque el pipeline es image-text-to-text, en la práctica solo se admiten prompts de texto en Tensix.
- La cuantización BFP4 introduce una KL media de 0,03473 frente a bf16, muy superior a la de BFP8 (0,00074); para tareas sensibles a la precisión conviene BFP8 o el checkpoint bf16.
- El modelo solo funciona con tensix-runner e4361257 o superior y TT-NN 0.83.0; versiones anteriores no cargan los tiles empaquetados.
- Las carpetas desempaquetadas (`bfp4/`, `bfp8/`) se eliminaron el 2026-12-12; solo quedan las empaquetadas como tiles.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas en la model card; deben evaluarse sobre el modelo base Qwen3.5-9B.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE.
- El rendimiento medido corresponde a un único chip Blackhole con batch 1 y relojes de fábrica; no se extrapolan cifras a configuraciones multi-chip.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
