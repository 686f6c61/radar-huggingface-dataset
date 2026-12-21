# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD es un contenedor cuantizado de forma agresiva del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek), publicado por el usuario Pearcenator. El modelo base es un transformer MoE disperso de 763.000 millones de parámetros totales con unos 32.000 millones activos, 40 capas con atención MLA dispersa YOCO-RCO, 384 expertos, un bloque Engram PLE de 2 capas, un drafter especulativo DSpark de 3 etapas y una torre de visión ViT nativa de 32 capas. El contenedor está empaquetado en el formato IQR-V4 multi-tasa (u4/u3/u2) con MLA en INT8 rotado, con un tamaño de repositorio de 270,5 GB (251,94 GiB).

Su relevancia radica en que demuestra inferencia de un modelo de escala frontera (763B) sobre hardware AMD RDNA4 de consumo profesional: cuatro AMD Radeon AI PRO R9700 de 32 GB (128 GiB de VRAM total) ejecutan el modelo con una ventana de contexto de hasta 400.000 tokens a 115,7 tok/s de decodificación ponderada y 122 ms de tiempo hasta el primer token. La licencia es MIT y el motor de inferencia asociado es Radiance, un runtime C++/HIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención MLA (YOCO-RCO), 40 capas, más torre de visión ViT de 32 capas |
| Parametros totales | 763B (modelo base) |
| Parametros activos | ~32B |
| Longitud de contexto | Hasta 400.000 tokens (preset TP4/256 GiB); 131.072 en presets TP4/192 y TP4/128; 65.536 en TP4/96 y TP4/64; 262.144 en TP3/256 |
| Tipos de cuantizacion | IQR-V4 multi-tasa (u4/u3/u2) con MLA en INT8 rotado; 2,08 bits por peso (bpw) en el nombre del contenedor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `.rad` (Radiance); librería `trellis`; tags GPTQ, dspark, yoco-rco |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 763B parámetros totales y ~32B activos, con 40 capas que emplean atención MLA dispersa bajo el esquema YOCO-RCO (You Only Cache Once, con reducción de coste de caché), 384 expertos en la capa MoE y un bloque Engram PLE de 2 capas. Incorpora además un drafter especulativo DSpark de 3 etapas acoplado (5 tokens candidatos por paso) y una torre de visión ViT nativa de 32 capas, lo que habilita el pipeline `image-text-to-text`.

El contenedor IQR-V4 aplica cuantización multi-tasa (u4/u3/u2) con MLA en INT8 rotado y una puerta KLD medida contra el contenedor IQR-V4 de las olas 0-2 en lugar del modelo nativo. El autor reporta 44 casos de exactitud en cuatro formas con 6.852 tokens generados, todos idénticos con el salto de prefill activado y desactivado. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en el material proporcionado.

## Capacidades

- Generación de texto y razonamiento multi-paso (el preset TP4/256 reporta 101,1 tok/s en tareas de razonamiento en la build de diciembre de 2026).
- Generación de código y edición de ficheros (139,3 tok/s en JSON, 130,7 tok/s en edición de ficheros, 100,7 tok/s en código en la build de diciembre de 2026).
- Matemáticas (101,5 tok/s en tareas de matemáticas).
- Resumen de documentos largos (109,9 tok/s en summarization).
- Capacidad de visión: pipeline `image-text-to-text` con torre ViT nativa de 32 capas.
- Decodificación especulativa acoplada mediante DSpark de 3 etapas (2,29 tok/step aceptados con 5 tokens candidatos).
- Ventana de contexto de hasta 400.000 tokens en el preset de referencia.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente con contexto largo: el preset TP4/256 GiB mantiene 400.000 tokens de ventana con 16 secuencias concurrentes, lo que permite conversaciones multi-turno con historiales extensos y 122 ms de tiempo hasta el primer token.
- Edición de código en pipelines de CI/CD: el modelo alcanza 130,7 tok/s en edición de ficheros y 100,7 tok/s en código, adecuado para tareas de refactorización y parcheo automatizado sobre repositorios.
- Generación estructurada de JSON: 139,3 tok/s en salida JSON, útil para extracción de datos y alimentación de APIs con esquemas estrictos.
- Análisis de documentos largos con visión: la torre ViT de 32 capas y el pipeline image-text-to-text permiten procesar documentos escaneados o capturas junto con texto en una misma ventana de contexto.
- Razonamiento matemático asistido: 101,5 tok/s en tareas de matemáticas, aplicable a tutores o verificación de derivaciones.
- Resumen de informes extensos: 109,9 tok/s en summarization con ventanas de hasta 400.000 tokens, apto para informes técnicos o legales de gran longitud.
- Despliegue en hardware AMD de consumo profesional: el contenedor está optimizado para RDNA4 (gfx1201) y permite ejecutar un modelo de 763B en 4 tarjetas de 32 GB, alternativa a clústeres NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas de rendimiento de inferencia del contenedor en el release gate del 16 de diciembre de 2026 sobre 4× AMD Radeon AI PRO R9700 32 GB (128 GiB VRAM, 210 W):

| Metrica | Valor |
|---|---|
| Decodificación ponderada single-stream | 115,7 tok/s |
| Time to first token (p50) | 122 ms |
| Prefill en frío a 16K / 32K / 64K | 3.558 / 4.151 / 3.894 tok/s |
| Contexto máximo (preset TP4/256) | 400.000 tokens |
| Secuencias concurrentes (TP4/256) | 16 |
| Casos de exactitud | 44 casos, 6.852 tokens generados, idénticos con y sin skip de prefill |

Build del 15 de diciembre de 2026: 101,1 tok/s ponderado (139,3 JSON, 130,7 edición de ficheros, 109,9 summarization, 101,5 matemáticas, 100,7 código, 81,1 razonamiento), 23,80 ms por paso de decode+verify, 2,29 tok/step aceptados con DSpark de 5 tokens.

## Requisitos de hardware

- VRAM: el contenedor ocupa 251,94 GiB; el preset mínimo medido usa 4× 32 GiB (128 GiB VRAM) con 64 GiB de RAM de host y contexto de 32.768 tokens.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 32 GB (RDNA4, gfx1201) para el preset completo de 400.000 tokens; 3× o 2× 32 GiB para presets reducidos (106,4 tok/s con 3 tarjetas y 262.144 de contexto; 70,5 tok/s con 2 tarjetas y 131.072 de contexto).
- Consumer GPU: no cabe en una GPU de consumo individual; requiere al menos 2 tarjetas de 32 GB con RAM de host adicional (64-256 GiB según preset).
- Opciones de despliegue: motor Radiance C++/HIP (configuraciones `configs/ds41-tp{2,3,4}-{64,96,128,192,256}gib.yaml` en el repositorio GitHub del autor); variables `RADIANCE_DS41_CHAIN=1`, `RADIANCE_DS41_CED_SKIP=1`; `vision-tower-placement: ram`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 122 ms p50 TTFT; 115,7 tok/s ponderado en TP4/256; 141,2 tok/s en TP4/192; 106,4 tok/s en TP3/256; 70,5 tok/s en TP2/256. Follow-up turn de 3K/6K/12K/26K entre 2,06 s y 3,09 s en TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD | 763B totales, ~32B activos | Hasta 400.000 | MIT | Hugging Face (Pearcenator) |
| DeepSeek-V4.1-Flash-1214 (base) | 763B totales, ~32B activos | No disponible | No disponible | Hugging Face (deepseek-ai) |
| Contenedor IQR-V4 Wave 0-2 | No disponible | No disponible | No disponible | Referenciado por el autor |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El contenedor está diseñado específicamente para el motor Radiance sobre AMD RDNA4 (gfx1201); no es portable a otros runtimes sin reconversión.
- El modelo base tiene 763B parámetros y el contenedor ocupa 251,94 GiB, lo que exige hardware de gama profesional (mínimo 2× 32 GiB VRAM más 64 GiB de RAM de host).
- La cuantización a 2,08 bpw y multi-tasa u4/u3/u2 puede degradar la calidad frente al modelo nativo; la puerta KLD se mide contra el contenedor IQR-V4 Wave 0-2, no contra el modelo original.
- Las métricas de rendimiento provienen de una única ejecución del autor en su configuración; el propio autor indica diferencias no medidas en el pool de host entre su configuración y la publicada.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT.
- La torre de visión se coloca en RAM (`vision-tower-placement: ram`), lo que condiciona el rendimiento multimodal.
- Repositorio con 0 descargas y 11 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio de configuraciones: https://github.com/Pearcenator/RadianceDeepSeek41
