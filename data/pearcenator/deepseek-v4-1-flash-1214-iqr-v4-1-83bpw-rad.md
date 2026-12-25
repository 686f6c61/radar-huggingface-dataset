# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-IQR-V4 es una cuantización de bajo rango de bits (1,83 bits por peso) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, realizada y distribuida por el usuario Pearcenator. El paquete emplea el formato propietario `.rad` (Radiance) e incluye el tronco del modelo en IQR-V4 de tasa mixta ponderada por tráfico, junto con un borrador especulativo DSpark nativo en MXFP4 y la torre de visión en BF16. El objetivo es ejecutar un modelo de gran tamaño en hardware consumer/prosumer de AMD RDNA4 (tarjetas R9700 de 32 GiB) sin recurrir a VRAM de NVIDIA ni a paginación a NVMe.

El contenedor ocupa 236,09 GiB (tamaño de repo de 253,6 GB) y está verificado en configuraciones de 4x R9700 (128 GiB de VRAM, 256 GiB de RAM, contexto de hasta 400K) y 2x R9700 (64 GiB de VRAM, 128 GiB de RAM, contexto de 128K), con la pila de software RadianceTP4-Lab. La cuantización mantiene una fidelidad cercana al original en E4M3 (KLD medio de 0,0116 y 94,71 % de acuerdo en top-1 sobre 16K tokens de contexto largo), lo que resulta relevante para quien quiera desplegar modelos tipo DeepSeek en clústeres AMD locales con cuantizaciones extremas pero medidas empíricamente.

La licencia es MIT y el modelo está orientado a desarrolladores e investigadores que trabajan en inferencia local a baja latencia, con soporte de razonamiento, visión, tool calling y modo especulativo DSpark. El repo se creó el 21 de diciembre de 2026 y acumula más de 11.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DeepSeek (MoE) con MLA y expertos compartidos; torre de visión BF16; drafter especulativo DSpark (capas blk.40..42) |
| Parametros totales | no disponible (el modelo base es DeepSeek-V4.1-Flash-1214; la model card no explicita el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 400K en 4x R9700 (256 GiB RAM) y 128K en 2x R9700 (128 GiB RAM); 14,2 contextos completos de 400K caben en KV cache de 4x R9700 |
| Tipos de cuantizacion | IQR-V4 mixto a 1,83 bpw (tronco), MXFP4 nativo (drafter DSpark), INT8 rotado i8a8h (MLA y expertos compartidos), IQ8R (cabeza LM), BF16 (torre de visión), IQ4_NL (tabla Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `.rad` (Radiance); archivos auxiliares `dspark-conf.bin`, plantilla Jinja y receta `.recipe` |

## Arquitectura y entrenamiento

El modelo es una cuantización del DeepSeek-V4.1-Flash-1214 original (autor deepseek-ai). La estructura preserva el esquema DeepSeek con Multi-head Latent Attention (MLA) y modelo de mezcla de expertos (MoE) con expertos compartidos, más una torre de visión completa en BF16. La cuantización se realiza con IQR-V4 de tasa mixta ponderada por tráfico: cada bloque del tronco (blk.0..39) recibe una tasa de bits ajustada según la frecuencia de activación observada en un perfil de enrutamiento de 43 capas (archivo `ds41-1214-live-expert-profile-43l.json`). Las capas MLA y los expertos compartidos se cuantizan en INT8 rotado (`i8a8h`), la cabeza del modelo en `IQ8R`, la tabla Engram en `IQ4_NL` y el drafter especulativo DSpark en MXFP4 nativo (sin pérdida).

El paquete incorpora un drafter especulativo DSpark en las capas blk.40..42, junto con una cabeza estática de confianza (`dspark-conf.bin`, 526 KB) que ajusta dinámicamente la profundidad de verificación por token. La cuantización se verificó mediante KLD sobre 16.812 posiciones de 13 documentos largos (media 0,011615; mediana 0,005215; p99 0,089795; acuerdo top-1 del 94,71 %; perplejidad 6,0148, 0,99789x respecto al original E4M3). No constan detalles sobre el dataset de entrenamiento del modelo base, RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto, razonamiento y matemáticas (evaluado con cargas de tipo `reasoning`, `math` y `prose` en BetterBench).
- Generación y edición de código (`code`, `file_edit` en los benchmarks reportados).
- Capacidades de visión: la torre de visión se mantiene íntegra en BF16, por lo que el modelo conserva la capacidad multimodal del DeepSeek-V4.1-Flash base.
- Decodificación especulativa nativa con DSpark y cabeza de confianza adaptativa (`dspark-conf.bin`), lo que permite acelerar generación en configuraciones multi-GPU.
- Modo de razonamiento configurable mediante `reasoning_effort` (correcciones incluidas en `v2.13.0 + TP4-Lab`).
- Plantilla de chat minja embebida (DeepSeek-V4.1-Flash minja chat template), lista para servidores compatibles con Radiance.
- Soporte de stepping GLP v3 mediante vectores de control (requiere `num-speculative-tokens: 0`, incompatible con DSpark simultáneamente).
- Soporte multi-GPU con paralelismo de tensor TP2 y TP4 verificado.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada; heredado del modelo base si este lo soporta.

## Casos de uso

- Inferencia local en clústeres AMD RDNA4: el paquete está optimizado para 2x o 4x R9700, lo que permite servir DeepSeek-V4.1-Flash en estaciones de trabajo con 64-128 GiB de VRAM y sin VRAM NVIDIA. Es el escenario principal documentado por el autor.
- Agentes de programación con contexto largo: con hasta 400K de contexto en 4x R9700 y decodificación especulativa DSpark, el modelo puede mantener conversaciones de edición de código de varias iteraciones sin truncar el historial, útil para asistentes tipo `file_edit` y `code` medidos en BetterBench.
- Atención al cliente multi-turno de larga duración: la combinación de KV cache de 9,51 GiB por tarjeta y 14,2 contextos completos de 400K permite atender muchas sesiones simultáneas sin eviction; útil en contact centers con historial extenso.
- Procesamiento de documentos largos y resúmenes: el prefill medido a 64K (7.444 t/s en 4x R9700) y la calidad KLD cercana al original (0,0116) permiten clasificar, resumir y extraer información de documentos técnicos o legales de decenas de miles de tokens.
- Razonamiento matemático y análisis estructurado: la carga `math` (148,2 t/s en 4x R9700, 70,6 t/s en 2x R9700) lo hace adecuado para pipelines de resolución de problemas paso a paso con salida JSON (163,5 t/s en `json`).
- Investigación en cuantización extrema: el paquete incluye la receta completa (`ds41-phaseb-tp4-mxfp4-draft.recipe`), la matriz de 20 configuraciones y los JSON crudos de BetterBench y KLD, por lo que sirve como banco de pruebas reproducible para técnicas IQR-V4, MXFP4 y decodificación especulativa.
- Sistemas multimodales con torre de visión en BF16: útil para tareas de inspección visual, OCR y descripción de imágenes manteniendo la calidad original de la visión mientras el tronco text se comprime a 1,83 bpw.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). En su lugar, reporta métricas de fidelidad de cuantización y de rendimiento de inferencia en BetterBench 26.12.2.2.

### Fidelidad de cuantización (KLD 16K frente a E4M3 nativo; 16.812 posiciones, 13 documentos)

| Metrica | Valor |
|---|---|
| Mean KLD | 0,011615 |
| Median KLD | 0,005215 |
| p99 KLD | 0,089795 |
| Top-1 Token Agreement | 94,71 % |
| Perplexity | 6,0148 (0,99789x vs E4M3 nativo) |

### Rendimiento en 4x AMD Radeon AI PRO R9700 (v2.12.1 + TP4-Lab, 20 pasadas)

| Metrica | Resultado | Notas |
|---|---|---|
| Combined Decode | 121,2 t/s | 123,4 t/s en 5 pasadas (json 163,5; file_edit 150,7; math 148,2; summarization 132,6; code 121,6; chat 98,8; reasoning 97,0; prose 83,2) |
| Update p99 | 26,6 ms | decodificación de baja latencia |
| TTFT p50 | 97,3 ms | mejora frente a 114 ms de v2.12.0 |
| Cold Prefill | 3.686 / 5.311 / 6.467 / 7.070 / 7.441 t/s | a 2K/8K/16K/32K/64K; +16,2 % a 64K vs staging on |
| KV Cache | 9,51 GiB/card | +1,0 GiB/card; 14,2 contextos de 400K completos |
| Concurrencia (c=1/2/4/8) | 106,8 / 154,8 / 203,8 / 225,6 t/s | 48/48 ok, staging on |
| Verificación v2.13.0 | 118,9 t/s decode; 26,7 ms p99; 96 ms TTFT; 6.517/7.059/7.444 t/s a 16K/32K/64K | 5 pasadas |
| Baseline v2.12.0 | 125,4 t/s decode; 25,3 ms p99; 114 ms TTFT | staging on, 20 pasadas; 277,8 t/s a 16 concurrentes |

### Rendimiento en 2x AMD Radeon AI PRO R9700 (64 GiB VRAM, 128 GiB RAM, 5 pasadas, 120/120 ok, cero spill a NVMe)

| Metrica | Resultado | Notas |
|---|---|---|
| Combined Decode | 58,3 t/s | 59,4 t/s con page cache v2.12.1; math 70,6; file_edit 69,4; json 69,2; summarization 63,1; code 60,8; reasoning 48,0; chat 46,3; prose 45,7 |
| Cold Prefill | 3.127 / 3.569 / 3.629 t/s | a 16K/32K/64K; O_DIRECT off gana a odirect (-31 % PF) |
| Concurrencia (c=1/2/4) | 56,7 / 64,6 / 60,4 t/s | 16/16 ok en cada nivel |

## Requisitos de hardware

- VRAM mínima verificada: 64 GiB (2x R9700 de 32 GiB) con 128 GiB de RAM; 128 GiB (4x R9700) con 256 GiB de RAM para contexto de 400K.
- RAM mínima verificada: 128 GiB (2x R9700, 128K de contexto) o 256 GiB (4x R9700, 400K).
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4). No se reportan configuraciones verificadas para NVIDIA A100, H100 ni RTX 4090.
- No cabe en una única GPU consumer de 24 GiB (el contenedor `.rad` ocupa 236,09 GiB).
- Almacenamiento: 253,6 GB de repo; el modelo exige al menos 256 GiB de RAM para la configuración top con Engram residente en RAM.
- Despliegue: pila Radiance y RadianceTP4-Lab (versión recomendada `v2.13.0 + TP4-Lab`, ABI 53). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Paralelismo: TP2 y TP4 verificados.
- Latencia y throughput estimados: 121,2 t/s de decode en 4x R9700; 58,3 t/s en 2x R9700; TTFT p50 de 97,3 ms en 4x R9700. Consumo de referencia en el bench: 210 W y -70 mV con MCLK a stock (1258/1259 MHz) y PCIe 4.0 x16.
- Configuraciones detalladas en `configs/tp4-4x32gb-256gib-400k.yaml`, `configs/tp2-2x32gb-128gib-128k.yaml` y la matriz de 20 celdas en `configs/matrix/` (tp1..tp4 × 64/96/128/192/256 GiB RAM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQR-V4 (este repo) | no disponible (base DeepSeek-V4.1-Flash-1214) | 400K en 4x R9700 / 128K en 2x R9700 | 121,2 t/s decode 4x R9700; KLD 0,0116 (16K) frente a E4M3 | MIT | Hugging Face, 11.289 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base sin cuantizar) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face (referenciado como base) |
| DeepSeek-V4.1-Flash-1214 V1 (cuantización IQR-V4 RAD previa) | no disponible | no disponible | no disponible | MIT (según tags del repo) | No referenciado en la información proporcionada |

No se dispone de datos comparativos de otros modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio solo aporta la cuantización; no documenta sesgos conocidos, alucinación ni restricciones de idioma. Las limitaciones heredadas del DeepSeek-V4.1-Flash base no están descritas.
- Solo se han verificado configuraciones AMD RDNA4 con RadianceTP4-Lab; ejecutarlo fuera de esa pila (vLLM, llama.cpp, Ollama, TGI) no está soportado en la documentación y exigiría conversiones no triviales.
- Requiere versiones específicas del software (ABI 53, `v2.13.0 + TP4-Lab`) y recompilar plugins; versiones anteriores del frontend pueden funcionar con métricas distintas a las publicadas.
- El modo GLP v3 (steering `hc_fold_pre_engram`) no puede ejecutarse simultáneamente con DSpark: requiere `num-speculative-tokens: 0`.
- La cuantización a 1,83 bpw reduce la fidelidad frente al modelo base (acuerdo top-1 del 94,71 % en la ventana medida); en tareas sensibles a errores de token raro conviene validar localmente.
- El tamaño del repo (253,6 GB) y los requisitos de RAM (128-256 GiB) hacen inviable el despliegue en estaciones sin memoria masiva, aunque haya GPU.
- La model card no detalla idiomas soportados ni el modelo base, por lo que no se puede garantizar comportamiento en castellano sin pruebas.
- Licencia MIT: permite uso comercial, redistribución y modificación sin restricciones, siempre que se conserve el aviso de copyright.
- Uso productivo: se recomienda fijar la configuración exacta de la matriz (4x/2x R9700, 128-256 GiB RAM) y evitar ajustes no documentados que cambien el perfil de pinning de expertos, ya que los valores de KLD y throughput solo están verificados en las configuraciones publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-1.83bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pila Radiance y RadianceTP4-Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Configuración rápida TP4 (referenciada en la model card): https://github.com/Pearcenator/RadianceTP4-Lab/blob/main/configs/tp4-ds41-256gib.yaml
