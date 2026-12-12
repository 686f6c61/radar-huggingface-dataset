# Xylolabs/gemma-4-26B-A4B-Tensix-BFP8

## Resumen

Gemma 4 26B-A4B Tensix BFP8 es una cuantización de los pesos de google/gemma-4-26B-A4B realizada por Xylolabs para su ejecución en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo nuevo, sino una distribución de pesos en formato de coma flotante por bloques (block floating point, BFP) con precisión de 8 bits (bfloat8_b) y 4 bits (bfloat4_b), empaquetados como tiles nativos de TT-NN. El objetivo es permitir inferencia eficiente del modelo multimodal de Google directamente sobre hardware Tenstorrent, sin pasar por GPUs.

El modelo base es un transformer con mezcla de expertos (MoE) de 26.544.133.710 parámetros totales, según los safetensors del repositorio, con capacidad image-text-to-text (torre de visión más decodificador de lenguaje). La cuantización BFP8 almacena atención, MLP y expertos enrutados en bfloat8_b, manteniendo el resto en bf16, con una divergencia media de KL de 0,00268 frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano.

La relevancia actual radica en que abre la puerta a desplegar un MoE multimodal de 26B en aceleradores de inferencia de bajo consumo (45,6 W en decodificación sobre un chip Blackhole) con pérdida de calidad medida y acotada. El repositorio incluye tanto el formato BFP8 como el BFP4, este último con un tamaño empaquetado de 17,926 GB frente a los 30,168 GB del BFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text (base: google/gemma-4-26B-A4B) |
| Parametros totales | 26.544.133.710 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en atención, MLP y expertos enrutados; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; conversión a bf16 para Transformers mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer con mezcla de expertos según la nomenclatura "A4B" (aproximadamente 4B de parámetros activos por token, aunque el dato exacto de parámetros activos no se detalla en la información disponible). Incorpora una torre de visión que lo habilita como modelo image-text-to-text. El informe técnico de referencia es el arXiv 2607.02770 (Gemma 4 Technical Report, Gemma Team, 2026).

Esta distribución concreta no entrena el modelo: aplica cuantización post-entrenamiento de tipo GPTQ con representación de coma flotante por bloques (BFP), orientada a los tiles de 32x32 de los núcleos Tensix. Los pesos cuantizados se empaquetan como bytes de tile TT-NN y se cargan con tensix-runner (versión e4361257 o posterior). La validación de calidad se realiza mediante divergencia KL frente a BF16 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de KL media de 1,5 veces la referencia Q4_K_M. En dispositivo Blackhole, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 15 y 29 presentan un PCC de al menos 0,99997.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (heredado del modelo base).
- Procesamiento image-text-to-text en el modelo base; en la implementación sobre dispositivo Tenstorrent la torre de visión todavía no se ejecuta (solo se admiten prompts de texto).
- Capacidades multilingües del modelo base (la evaluación de esta cuantización cubre inglés y coreano).
- Inferencia en NPUs Tensix Wormhole y Blackhole con decodificación eager y batch 1.
- Conversión a bf16 para su uso en Transformers, lo que permite recuperar el pipeline estándar del modelo base.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada para esta cuantización.

## Casos de uso

- Despliegue en appliances Tenstorrent: ejecutar un MoE de 26B en un TT-QuietBox 2 (Blackhole) con 45,6 W de consumo en decodificación, adecuado para entornos con restricciones energéticas o de refrigeración.
- Servicio de chat de texto en producción sobre NPU: con 19,0 tok/s de decodificación a batch 1 y 1.719 tok/s de prefill (pp512), sirve para asistentes internos de baja concurrencia donde la eficiencia por vatio prima sobre el throughput absoluto.
- Evaluación de calidad de cuantización: el formato BFP8 con KL media de 0,00268 permite comparar el impacto de la cuantización frente a BF16 antes de comprometerse con un despliegue en hardware Tenstorrent.
- Investigación en aceleradores alternativos: reproducir resultados del modelo base en silicio no NVIDIA, útil para estudios de portabilidad y de kernels TT-Metal/TT-NN.
- Prototipado de pipelines multimodales: usar la conversión a bf16 con `tensix_bfp.packed` para validar en Transformers el comportamiento del modelo antes de pasar al dispositivo, manteniendo coherencia de pesos.
- Docencia y laboratorio: desplegar un modelo de 26B en un único chip Blackhole con un consumo de 45,6 W facilita prácticas de inferencia distribuida sin clústeres GPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de una placa p300c, batch 1, decodificación eager sin MTP, relojes de fábrica, media de 3 ejecuciones con tensix-runner f46e7e1 sobre TT-NN 0.83.0:

| Metrica | BFP4 |
|---|---|
| Prefill pp512 (tok/s) | 1.719 |
| Primer token, prompt de 512 tokens (ms) | 297,9 |
| Decodificacion tg128 (tok/s) | 19,0 |
| Decodificacion a profundidad 4096 (tok/s) | 17,7 |
| Potencia en decodificacion (W) | 45,6 |

Calidad de cuantización (KL media frente a BF16 sobre 8.184 posiciones de inglés y coreano):

| Formato | Tamano empaquetado (GB) | KL media |
|---|---|---|
| BFP4 (`bfp4-packed/`) | 17,926 | 0,04541 |
| BFP8 (`bfp8-packed/`) | 30,168 | 0,00268 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole. No está pensado para GPU convencional en su formato empaquetado.
- Memoria: el formato BFP8 ocupa 30,168 GB empaquetado y el BFP4 17,926 GB; el repositorio completo pesa 44,0 GB. La memoria del dispositivo debe acomodar los tiles del formato elegido.
- VRAM estimada para GPU: no disponible; para uso en Transformers hay que desempaquetar a bf16, lo que implica un checkpoint de aproximadamente 53 GB en bf16 (26.544 millones de parámetros a 2 bytes), fuera del alcance de GPUs de consumo de 24 GB sin cuantización adicional.
- GPUs recomendadas para la ruta bf16: A100 80 GB o H100 80 GB para carga completa; en RTX 4090 (24 GB) no cabe sin cuantización adicional.
- Despliegue: tensix-runner (e4361257 o posterior) para el dispositivo; `tensix_bfp.packed` de tensix-bfp-gptq para desempaquetar a bf16 y usar con Transformers. vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: primer token en 297,9 ms con prompt de 512 tokens; 19,0 tok/s de decodificación a batch 1 en un chip Blackhole; 45,6 W de consumo en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tensix-BFP8 (esta ficha) | 26.544.133.710 | no disponible | BFP8/BFP4 para Tensix; bf16 vía desempaquetado | Apache 2.0 | Hugging Face, 240 descargas |
| google/gemma-4-26B-A4B (base) | 26.544.133.710 | no disponible | Pesos originales para transformers/GPU | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (repo combinado previo) | 26.544.133.710 | no disponible | BFP4 y BFP8 en un solo repo | Apache 2.0 | Hugging Face (fusionado en este repo el 2026-11-27) |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo Tenstorrent: solo se admiten prompts de texto en la ruta nativa, pese a que el pipeline declarado sea image-text-to-text.
- El formato empaquetado solo es cargable con tensix-runner (e4361257 o posterior); no es directamente utilizable en transformers, vLLM ni llama.cpp sin desempaquetar.
- La decodificación medida es eager y a batch 1; el throughput a mayor concurrencia no está documentado.
- Los pesos empaquetados presentan una diferencia menor: -0.0 se carga como +0.0.
- La cuantización BFP4 tiene una KL media de 0,04541, unas 17 veces mayor que BFP8 (0,00268); para tareas sensibles a la precisión conviene BFP8.
- La evaluación de calidad cubre solo inglés y coreano; el comportamiento en castellano no está medido en esta cuantización.
- Sesgos y riesgo de alucinación del modelo base: no disponibles en la información proporcionada; deben consultarse en la model card de google/gemma-4-26B-A4B.
- Licencia Apache 2.0 declarada, con cambios listados en `NOTICE`; verificar los términos del modelo base antes de uso comercial.
- El repositorio eliminó las carpetas de rejilla desempaquetada (`bfp4/`, `bfp8/`) el 2026-12-12; solo quedan las versiones tile-packed.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/LICENSE
