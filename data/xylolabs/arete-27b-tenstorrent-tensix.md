# Xylolabs/Arete-27B-Tenstorrent-Tensix

## Resumen

Arete-27B-Tenstorrent-Tensix es una cuantización de los pesos de NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs para aceleradores Tenstorrent Tensix, tanto Wormhole como Blackhole. El modelo se distribuye como tiles Tensix empaquetados, con una precisión por carpeta, y está pensado para ejecutarse con el stack tt-metal/ttnn/tt-forge mediante el runner tensix-runner.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue especializado: ofrece dos variantes de cuantización en bloque (block floating point) con formatos bfloat4_b y bfloat8_b, junto con métricas de divergencia KL frente a BF16 y datos de rendimiento medidas sobre TT-QuietBox 2 con chips Blackhole p300c. Para desarrolladores e investigadores que trabajan con hardware Tenstorrent, esto permite ejecutar un modelo de 27B en NPUs de bajo consumo (84,9 W en un solo chip para la variante BFP4) con decodificación de 21,09 tok/s y prefill de 1.019 tok/s.

El repositorio ocupa 47,0 GB en total, aunque cada variante empaquetada es mucho más pequeña: 18,572 GB para BFP4 y 31,927 GB para BFP8. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (según menciona la model card al describir qué se cuantiza), derivada de Qwen/Qwen3.8-27B |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b (atención, DeltaNet y MLP) y bfloat8_b (atención, DeltaNet y MLP), con LM head en bfloat8_b en BFP4 y resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors), con carpetas bfp4-packed/ y bfp8-packed/; conversión a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, descrito en la model card como un ajuste supervisado de Qwen/Qwen3.8-27B. La cuantización de Xylolabs aplica block floating point a los módulos de atención, DeltaNet y MLP, dejando el resto de pesos en bf16 (y el LM head en bfloat8_b en la variante BFP4). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica principal de este artefacto es el empaquetado en tiles Tensix con una precisión por carpeta, junto con la cuantización en bloque bfloat4_b/bfloat8_b. La model card reporta la divergencia KL media frente a BF16 medida sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat: 0,02909 para BFP4 y 0,00071 para BFP8. Además, se verifica que la decodificación greedy-32 coincide con transformers (32/32) y que la PCC por capa es >= 0,999975 en todas las filas.

## Capacidades

- Generación de texto en modo texto plano y con plantilla de chat (la evaluación KL cubre ambos).
- Razonamiento y generación de código heredados del modelo base Qwen3.8-27B ajustado por NousResearch (no se detallan capacidades específicas en la model card).
- Decodificación greedy verificada contra transformers (32/32 coincidencias).
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y tensix-kernels sobre TT-NN 0.83.0.
- Desempaquetado a BF16 para inspección o conversión mediante tensix-bfp-gptq.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Inferencia en NPUs Tenstorrent Blackhole: ejecutar un modelo de 27B en TT-QuietBox 2 con 1, 2 o 4 chips, aprovechando la variante BFP4 para obtener 21,09 tok/s en decodificación con solo 84,9 W en un chip.
- Despliegue con restricciones energéticas: la variante BFP4 consume 3,877 J/tok en un chip, lo que la hace adecuada para entornos donde el presupuesto de energía es el factor limitante.
- Evaluación de cuantización en bloque: usar las métricas KL publicadas (0,02909 para BFP4 y 0,00071 para BFP8) como referencia para comparar técnicas de cuantización sobre modelos de 27B.
- Servicio de generación de texto con plantilla de chat: la evaluación KL cubre el modo chat-templated, por lo que el modelo es apto para asistentes conversacionales desplegados en hardware Tensix.
- Investigación en hardware abierto: reproducir los resultados de rendimiento con tensix-runner y tensix-kernels sobre TT-NN 0.83.0 para estudiar el escalado de 1 a 4 chips (prefill de 1.019 a 2.176 tok/s en BFP4).
- Conversión y auditoría de pesos: desempaquetar a BF16 con tensix-bfp-gptq para inspeccionar los pesos o transferirlos a otros formatos de despliegue.
- Benchmarking de precisión mixta: comparar BFP4 (18,572 GB) y BFP8 (31,927 GB) en términos de tamaño, KL y throughput para elegir el compromiso adecuado en producción.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| bfp4-packed/ | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| bfp4-packed/ | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| bfp8-packed/ | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| bfp8-packed/ | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Métricas de calidad de cuantización (KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, plano y chat-templated):

| Carpeta | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---:|---:|
| bfp4-packed/ | 18,572 | 0,02909 |
| bfp8-packed/ | 31,927 | 0,00071 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 18,572 GB para bfp4-packed/ y 31,927 GB para bfp8-packed/ (tamaño total del repo: 47,0 GB).
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones se realizaron en TT-QuietBox 2 con chips Blackhole p300c (límite de placa de 180 W).
- Escalado: la variante BFP4 funciona con 1, 2 o 4 chips; la BFP8 solo se reporta con 2 y 4 chips.
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.) ni con CUDA; el formato es específico de Tensix.
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descarga con hf download y desempaquetado a BF16 con tensix-bfp-gptq.
- Latencia y throughput: ver tabla de benchmarks (por ejemplo, 21,09 tok/s en decodificación tg128 con 1 chip BFP4 y 49,41 tok/s con 4 chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tenstorrent-Tensix (BFP4) | 27B | no disponible | Tiles Tensix, 18,572 GB, NPU Tenstorrent | apache-2.0 | Hugging Face |
| Arete-27B-Tenstorrent-Tensix (BFP8) | 27B | no disponible | Tiles Tensix, 31,927 GB, NPU Tenstorrent | apache-2.0 | Hugging Face |
| NousResearch/Arete-27B | 27B | no disponible | BF16 (modelo base) | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | BF16 (modelo original) | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de los modelos base en esta información, por lo que la comparación se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- El artefacto está especializado en NPUs Tenstorrent Tensix; no es directamente ejecutable en GPU NVIDIA/AMD ni en CPU sin pasar por el desempaquetado a BF16 con tensix-bfp-gptq.
- La variante BFP4 introduce una divergencia KL media de 0,02909 frente a BF16, mayor que la de BFP8 (0,00071); en aplicaciones sensibles a la fidelidad conviene evaluar BFP8.
- No se documentan idiomas soportados ni longitud de contexto en la información disponible.
- No se especifican sesgos conocidos ni tasas de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo NOTICE, según indica la model card.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a versiones concretas del código (tensix-runner de 2026-12-15 y 2026-12-17, TT-NN 0.83.0) y a un límite de placa de 180 W; los resultados pueden variar con otras configuraciones.
- El repositorio tiene pocas descargas (38) y 0 likes en el momento de la consulta, lo que refleja una adopción limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/arete-27b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (referenciado en la model card)
