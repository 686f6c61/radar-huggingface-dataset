# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD es una cuantización comunitaria del modelo multimodal DeepSeek-V4.1-Flash-1214 (publicado originalmente por deepseek-ai), redistribuida por el usuario Pearcenator en formato Radiance (`.rad`) para su uso con el motor de inferencia C++/HIP Radiance sobre GPU AMD RDNA4 (`gfx1201`). El modelo base es un transformer MoE de 763.000 millones de parámetros totales con unos 32.000 millones activos, arquitectura YOCO-RCO con MLA dispersa de 40 capas, 384 expertos, 2 capas Engram PLE, un drafter DSpark de 3 etapas y una torre de visión ViT nativa de 32 capas.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un contenedor de cuantización de precisión reducida (2,08 bits por peso, con mezcla de `u4`/`u3`/`u2`, MLA en INT8 rotado y cuantización GPTQ) que reduce el peso del repositorio a 251,94 GiB para hacer viable la inferencia de un modelo de 763B en 4 GPU de consumo/prosumer de 32 GB (Radeon AI PRO R9700). La licencia del contenedor es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con YOCO-RCO, MLA dispersa (40 capas), 384 expertos, 2 capas Engram PLE, drafter DSpark de 3 etapas y torre ViT de 32 capas |
| Parametros totales | 763.000 millones |
| Parametros activos | ~32.000 millones |
| Longitud de contexto | Hasta 400.000 tokens (configuración TP4/256 GiB); 131.072–32.768 según preset y RAM de host |
| Tipos de cuantizacion | IQR-V4 multi-tasa `u4`/`u3`/`u2` (~2,08 bpw), MLA en INT8 rotado, GPTQ, `coded_u4` (tp-wire exact) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Radiance (`.rad`, 251,94 GiB; 270,5 GB de repo) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE dispersa con atención MLA (multi-head latent attention) en 40 capas y esquema YOCO-RCO (reutilización de capas de contexto), con 384 expertos enrutados y unos 32B de parámetros activos sobre 763B totales. Incluye dos capas Engram PLE (probablemente de memoria/embeddings episódicos), un drafter DSpark de tres etapas acoplado para decodificación especulativa con 5 tokens candidatos por paso, y una torre de visión ViT nativa de 32 capas que habilita el pipeline `image-text-to-text`.

Esta distribución concreta aplica cuantización IQR-V4 multi-tasa con niveles mixtos `u4`/`u3`/`u2`, MLA en INT8 rotado, GPTQ y codificación de pesos de extremo a extremo (`coded_u4` en el transporte Tensor Parallel). El autor indica que la puerta KLD del contenedor se mide contra el contenedor IQR-V4 de precedente y no contra el modelo nativo. No se dispone de información detallada sobre composición del dataset de entrenamiento original, número de tokens vistos, ni si hubo RLHF/DPO en el modelo base, más allá de las referencias al `reasoning_effort` con valores `max`/`xhigh` en la plantilla de chat que sugiere etapas de ajuste con razonamiento.

## Capacidades

- Generación de texto, razonamiento y matemáticas en modo extendido (`reasoning_effort` con niveles hasta `max`/`xhigh`).
- Generación y edición de código con soporte de flujo tipo agente («file editing» en las métricas del autor).
- Sumarización de documentos largos (hasta 400.000 tokens en la configuración máxima).
- Comprensión de imagen y texto (`image-text-to-text`) mediante la torre ViT de 32 capas.
- Decodificación especulativa integrada mediante el drafter DSpark (hasta 5 tokens por paso).
- Soporte multilingüe: no disponible (no se especifican idiomas en la metadata).
- Modo «thinking» mediante etiquetas think y control de esfuerzo de razonamiento.
- Ejecución en inferencia distribuida tipo Tensor Parallel 1–4 GPU sobre AMD RDNA4/HIP.

## Casos de uso

- Atención al cliente automatizada: con hasta 400.000 tokens de contexto en TP4, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin resumir agresivamente; el TTFT medido de 122 ms p50 lo hace apto para respuesta cuasi-interactiva.
- Edición de código en pipelines de CI/CD: el autor reporta 130,7 tok/s en tareas de edición de archivos y 100,7 tok/s en código; con 126–141 tok/s por preset resulta viable integrar un paso de refactorización o autopatch en un pipeline controlado.
- Análisis de documentos largos (contractos, informes técnicos): el prefill de 3.558–4.869 tok/s a 16K/32K/64K permite procesar prompts extensos en pocos segundos, útil para resúmenes y extracción estructurada.
- Asistentes con visión para revisión de capturas, diagramas o PDFs renderizados: el pipeline `image-text-to-text` con ViT candidata a preguntas sobre imágenes técnicas y soporte de conversación e razonamiento.
- Investigación matemática y pruebas formales asistidas: con `reasoning_effort` hasta `xhigh` y modo think, el modelo sirve para derivaciones paso a paso donde interesa trazabilidad (el autor reporta 101,5 tok/s en matemáticas).
- Evaluación de cuantizaciones y motores de inferencia en AMD: por ser un contenedor IQR-V4 con KLD contra una referencia, es útil como banco de pruebas para validar cuantizaciones `u4`/`u3`/`u2`, MLA INT8 rotado y decodificación especulativa DSpark en RDNA4.
- Despliegue en clúster pequeño on-premise con AMD: con 4×Radeon AI PRO R9700 32 GB y 256 GiB de RAM se obtiene servicio multi-flujo (hasta 16 secuencias en el preset TP4/256) sin hardware de datacenter, relevante para soberanía de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval ni GSM8K). El autor sí publica métricas de inferencia del motor Radiance sobre 4×Radeon AI PRO R9700 32 GB (capped 210 W) para el preset TP4/256 GiB (16 de diciembre de 2026, 44 casos de exactitud, 6.852 tokens generados):

| Metrica | Valor |
|---|---|
| Decode ponderado single-stream | 115,7 tok/s |
| TTFT p50 | 122 ms |
| Prefill frío 16K / 32K / 64K | 3.558 / 4.151 / 3.894 tok/s |
| Build 15-dic: decode ponderado | 101,1 tok/s (JSON 139,3; file editing 130,7; summarization 109,9; math 101,5; code 100,7; reasoning 81,1) |
| Paso decode+verify | 23,80 ms (2,29 tok/step aceptados, drafter DSpark 5-token) |
| KV por tarjeta | 9,51 GiB/card (V2 1.83bpw, prefill-staging off) |

Sweep de presets (extracto del autor):

| Cards / RAM | Contexto | Secuencias | Code tok/s | Prose tok/s | Reasoning tok/s | Prefill 16K tok/s |
|---|---:|---:|---:|---:|---:|---:|
| 4×32 GiB / 256 GiB | 400.000 | 16 | 115,7 (pond.) | — | — | 3.926 |
| 4×32 GiB / 192 GiB | 131.072 | 8 | 141,2 | 65,6 | 135,4 | 4.869 |
| 4×32 GiB / 128 GiB | 131.072 | 6 | 139,5 | 65,6 | 135,9 | 4.571 |
| 4×32 GiB / 96 GiB | 65.536 | 4 | 138,0 | 65,3 | 135,3 | 4.677 |
| 4×32 GiB / 64 GiB | 32.768 | 4 | 139,7 | 65,5 | 135,6 | 4.682 |
| 3×32 GiB / 256 GiB | 262.144 | 6 | 106,4 | 49,8 | 101,8 | 2.972 |

Comparativa de rendimiento frente a modelos similares: no disponible.

## Requisitos de hardware

- VRAM: el contenedor mide 251,94 GiB; con 4 GPU de 32 GiB (128 GiB VRAM) el autor indica que el modelo se despliega con TP4 y offload a RAM del host, con KV de 9,51 GiB por tarjeta en variantes más agresivas.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 32 GB (RDNA4, `gfx1201`). El autor mide presets también de 1, 2 y 3 tarjetas.
- GPU de consumo: no cabe en una GPU de consumo doméstica estándar (RTX 4090 24 GB, Radeon RX 7900 XTX 24 GB); incluso 2×32 GiB requiere, del sweep, configuraciones con host RAM significativa. Para 1 GPU no hay cifras concretas en el extracto.
- RAM del host: desde 64 GiB (32K contexto) hasta 256 GiB (400K contexto) según preset.
- Despliegue: motor Radiance (C++/HIP, ROCm) con `RadianceDeepSeek41` y `RadianceTP4-Lab`; la variante V2 (IQR-V4 1.83bpw, 236,09 GiB) con `v2.12.1 + TP4-Lab` es la recomendada por el autor.
- Variable relevante: `RADIANCE_DS41_CHAIN=1`; `expert-profile` activado para reproducir decode; plantilla de chat actualizada `deepseek41-1214-minja.jinja` (corrige `reasoning_effort` `max`/`xhigh`).
- Latencia/throughput: 115,7 tok/s ponderado TP4, 122 ms TTFT p50, 3.558–4.869 tok/s de prefill (16K) según preset.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD (este) | 763B total / ~32B activos | hasta 400.000 (TP4/256) | 115,7 tok/s TP4; 138–141 tok/s TP4 con menos RAM; ~106 tok/s TP3 | MIT | Hugging Face, formato `.rad` (Radiance) |
| DeepSeek-V4.1-Flash-1214 (base, deepseek-ai) | 763B total / ~32B activos | no disponible | no disponible | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD (V2, Pearcenator) | 763B total / ~32B activos (cuantizado ~1,83 bpw) | hasta 131.072 según preset | 121,2 tok/s (20-pass); 7.441 tok/s prefill 64K | MIT | Hugging Face, 236,09 GiB `.rad` |

## Limitaciones y advertencias

- No es el modelo original: es una cuantización lossy (2,08 bpw) y la propia model card reconoce que la KLD se mide contra otra cuantización, no contra los pesos nativos; la degradación frente al modelo base no está cuantificada en la documentación disponible.
- IDs de idiomas no declarados en la metadata; el soporte multilingüe real no está verificado en la información suministrada.
- Riesgo de alucinación inherente a un MoE de razonamiento extendido, no mitigado con datos publicados de benchmarks de calidad.
- La plantilla de chat original tiene un fallo que descarta `reasoning_effort` `max`/`xhigh` y comparaciones encadenadas en minja; es obligatorio reemplazarla por la versión actualizada del repo.
- Requiere `RADIANCE_DS41_CHAIN=1` y la línea `expert-profile` activada para reproducir las cifras de decode publicadas; sin esa configuración el autor indica rendimientos notablemente inferiores (~3.300 tok/s frío).
- La configuración mide con `vision-tower-placement: ram`, lo que implica que la torre de visión reside en RAM y puede penalizar la parte multimodal.
- No hay datos de latencia/throughput para GPU NVIDIA ni para motores estándar (vLLM, llama.cpp, TGI, Ollama); el formato `.rad` es específico del motor Radiance.
- Restricciones de licencia: MIT, por lo que el uso comercial del contenedor está permitido; sin embargo, los términos del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no aparecen en la información disponible y conviene verificarlos antes de producción.
- La infraestructura recomendada (4×32 GiB AMD R9700 + 256 GiB RAM) no es habitual en despliegues típicos; los presets reducen el contexto a 32K–65K con 64–96 GiB de RAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante V2 (1.83bpw, recomendada): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Configuraciones DeepSeek 4.1 (RadianceDeepSeek41): https://github.com/Pearcenator/RadianceDeepSeek41
- Laboratorio TP4 (RadianceTP4-Lab): https://github.com/Pearcenator/RadianceTP4-Lab
