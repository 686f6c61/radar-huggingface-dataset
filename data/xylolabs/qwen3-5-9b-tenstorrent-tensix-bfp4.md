# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Qwen/Qwen3.5-9B de Alibaba Qwen Team, adaptada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original resuelve tareas de generación de texto, razonamiento y comprensión de imagen y texto, y esta versión empaqueta los pesos en formato block-floating-point de 4 bits (bfloat4_b) para reducir el espacio y acelerar la inferencia en hardware no-GPU.

La relevancia de esta ficha es doble: por un lado documenta una alternativa de despliegue en aceleradores dedicados de bajo consumo (52 W en decodificación sobre un chip Blackhole), y por otro ilustra el ecosistema emergente de cuantización específica por hardware (TT-NN, tt-metal, tt-forge) que hasta ahora estaba dominado por GPUs. El repositorio ocupa 16,7 GB e incluye dos variantes empaquetadas, BFP4 y BFP8, con distintos compromisos de precisión y velocidad.

El modelo base es un transformer multimodal de 9B parámetros con licencia Apache 2.0, y esta variante conserva esa licencia. La cuantización BFP4 reporta una divergencia media de KL de 0,03473 frente a BF16 sobre 16.312 posiciones de texto en inglés y coreano, lo que la sitúa dentro del límite declarado de 1,5 veces la referencia Q4_K_M. No se dispone de información sobre idiomas oficialmente soportados ni sobre el número exacto de parámetros activos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B); pesos empaquetados como Tensix tiles para TT-NN |
| Parámetros totales | 9B (según denominación del modelo base; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponibles (evaluación KL sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); safetensors en el repo; conversión a bf16 vía `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal con torre de visión y capacidades de razonamiento, según la referencia del Qwen Team ("Towards Native Multimodal Agents", febrero de 2026). La model card de esta variante menciona módulos de atención, DeltaNet y MLP como las capas cuantizadas, lo que sugiere una arquitectura híbrida con componentes de atención lineal tipo DeltaNet junto a atención estándar. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta ficha no está en el entrenamiento sino en el empaquetado: los pesos se almacenan como bloques flotantes de 4 y 8 bits en el formato nativo de las NPU Tensix (bfloat4_b y bfloat8_b), con el resto de tensores en bf16 o float32. El proceso de cuantización se documenta en el repositorio tensix-bfp-gptq, y la ejecución requiere tensix-runner en versión e4361257 o posterior. La carpeta BFP4 ocupa 9,374 GB empaquetada y la BFP8 12,833 GB, con divergencias KL de 0,03473 y 0,00074 respectivamente.

## Capacidades

- Generación de texto y razonamiento multi-step, heredadas del modelo base Qwen3.5-9B.
- Comprensión de imagen y texto (pipeline image-text-to-text), aunque la torre de visión no se ejecuta todavía en el dispositivo Tenstorrent según la model card.
- Conversación multi-turno con plantilla de chat, evaluada en la comparación KL.
- Capacidades multilingües parcialmente evidenciadas por la evaluación sobre inglés y coreano; el resto de idiomas no está documentado.
- No se confirma en la información disponible soporte de tool calling, function calling ni modo thinking explícito para esta variante cuantizada.
- Ejecución en NPU Tensix (Wormhole y Blackhole) mediante tensix-runner, con decodificación eager y sin MTP (multi-token prediction) en las pruebas publicadas.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está pensado para ejecutarse en NPU Wormhole o Blackhole con tensix-runner, lo que permite servir inferencia de un modelo de 9B sin depender de GPUs NVIDIA.
- Inferencia de bajo consumo energético: la decodificación BFP4 consume 52 W en un chip Blackhole, adecuado para entornos con restricciones de potencia o refrigeración.
- Prototipado de pipelines multimodales en hardware dedicado: aunque la torre de visión no corre aún en el dispositivo, el modelo puede usarse para validar flujos image-text-to-text en CPU/GPU y migrar progresivamente.
- Evaluación de cuantizaciones de 4 bits: la métrica de KL frente a BF16 permite a investigadores comparar el impacto de bfloat4_b en tareas de texto antes de adoptarlo en producción.
- Servicio de chat de texto en inglés o coreano: la evaluación KL cubre ambas lenguas con y sin plantilla de chat, lo que respalda su uso en asistentes conversacionales en esos idiomas.
- Investigación en aceleradores alternativos: útil para estudiar el rendimiento de transformers multimodales en NPU Tensix frente a GPUs, con métricas de prefill (3.267 tok/s) y decode (20,3 tok/s) publicadas.
- Integración en flujos de conversión: el comando de desempaquetado a bf16 permite reutilizar los pesos cuantizados en Transformers para tareas de análisis o ajuste fino posterior.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificación eager sin MTP, relojes de fábrica, media de 3 ejecuciones):

| Métrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 3.267 | 3.282 |
| Primer token, prompt de 512 tokens (ms) | 156,7 | 156,0 |
| Decode tg128 (tok/s) | 20,3 | 22,7 |
| Decode a profundidad 4096 (tok/s) | 18,8 | 22,6 |
| Potencia en decodificación (W) | 52,0 | 60,9 |
| Divergencia KL media vs BF16 | 0,03473 | 0,00074 |
| Tamaño empaquetado (GB) | 9,374 | 12,833 |

La comparación KL cubre 16.312 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat. La model card indica que 32 tokens greedy en dispositivo coinciden con transformers sobre los mismos pesos, y que las capas 0, 16 y 31 alcanzan PCC de al menos 0,99999. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, concretamente Wormhole y Blackhole. Las pruebas se realizaron en un chip Blackhole de una placa p300c.
- No está diseñado para ejecutarse directamente en GPU consumer; los pesos empaquetados requieren tensix-runner.
- Para usar en Transformers es necesario desempaquetar a bf16 (carpeta de salida de mayor tamaño, no cuantificada), lo que implica VRAM de GPU convencional según el checkpoint resultante; no se especifica la cifra exacta.
- Software: tensix-runner e4361257 o posterior, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0.
- Despliegue alternativo: desempaquetado con `tensix_bfp.packed` de tensix-bfp-gptq para usar con transformers, vLLM u otros runners que acepten bf16.
- Throughput y latencia medidos: prefill de 3.267 tok/s y decode de 20,3 tok/s en BFP4; primer token en 156,7 ms con prompt de 512 tokens.
- Consumo: 52 W en decodificación con BFP4 y 60,9 W con BFP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Tenstorrent-Tensix-BFP4 | 9B | no disponible | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) | Cuantización bfloat4_b, 9,374 GB empaquetados |
| Xylolabs Qwen3.5-9B-Tenstorrent-Tensix-BFP8 | 9B | no disponible | Apache 2.0 | NPU Tensix | Cuantización bfloat8_b, 12,833 GB, menor KL |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache 2.0 | GPU/CPU | Pesos originales en bf16, referencia de precisión |
| Cuantizaciones GGUF Q4_K_M del mismo base | 9B | no disponible | Apache 2.0 | CPU/GPU consumer | Referencia de KL usada por el autor (límite 1,5x) |

No se dispone de datos de benchmarks estándar para comparar rendimiento de tareas con modelos de la misma categoría; la comparación disponible se limita a precisión (KL) y rendimiento en hardware Tensix.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo Tenstorrent; el pipeline image-text-to-text solo es funcional fuera de la NPU o en el modelo base.
- La cuantización BFP4 introduce una divergencia KL de 0,03473 frente a BF16, mayor que la de BFP8 (0,00074); para tareas sensibles a la precisión conviene usar BFP8 o desempaquetar a bf16.
- El modelo está atado al ecosistema Tenstorrent: requiere tensix-runner y versiones concretas de TT-NN, KMD y firmware, lo que limita su portabilidad.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas más allá de la evaluación en inglés y coreano.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo NOTICE según indica la model card.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Las métricas de rendimiento publicadas corresponden a un único chip Blackhole en condiciones concretas (batch 1, sin MTP, relojes de fábrica); el rendimiento en otros despliegues puede diferir.
- El repositorio ha cambiado de estructura varias veces (eliminación de carpetas desempaquetadas en diciembre de 2026), por lo que conviene fijar una revisión concreta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
