# nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-B-Line es un repositorio de cuantizaciones para GPUs Intel Arc del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un transformer híbrido de tipo `nemotron_h` que combina capas Mamba-2 SSM con capas de mezcla de expertos (MoE) dispersas. Lo publica el usuario `nxtlvltech` (Mark Abass) junto al motor B-Line `v1.5.2` (Apache-2.0), y reúne en un único repositorio cinco paquetes de pesos cuantizados adaptados a distintos perfiles de VRAM de la familia Intel Arc: B70/B60 (32/24 GB), B50 (16 GB) y B580 (12 GB).

El modelo base tiene 31,58B parámetros totales con aproximadamente 3B activos por token, 52 capas (23 Mamba-2 SSM, 23 MoE ReLU² dispersas con 128 expertos y top-6, y 6 capas GQA globales Pure-NoPE con 32 cabezas de consulta y 2 de clave/valor). Las cuantizaciones emplean imatrix y formatos como NVFP4, Q8_0, IQ3_S, IQ2_S e IQ2_XS, con métricas explícitas de divergencia KL frente a BF16, lo que permite elegir el compromiso calidad/tamaño según la GPU.

Es relevante porque demuestra que un modelo híbrido SSM+MoE de 30B puede desplegarse en GPUs de consumo de 12-32 GB mediante cuantización agresiva, con soporte nativo en el motor B-Line para decodificación especulativa, injerto de capas tipo DeepSeek Engram y visión multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `nemotron_h`: 23 capas Mamba-2 SSM + 23 capas MoE ReLU² dispersas + 6 capas GQA globales Pure-NoPE (32Q/2KV); 52 capas en total |
| Parametros totales | 31,58B |
| Parametros activos | ~3B (MoE con 128 expertos, top-6) |
| Longitud de contexto | Hasta 1M en configuraciones de 32 GB (NVFP4-Q8); 256K en B50-IQ3_S; 1M alloc en B50-1M-Mix; 64K en B580-IQ2_S; 128K en B580-IQ2_XS |
| Tipos de cuantizacion | NVFP4, Q8_0, IQ3_S, IQ2_S, IQ2_XS (con imatrix); KV cache int4 o int8 según configuración |
| Idiomas soportados | En (solo inglés) |
| Licencia | OpenMDW-1.1 (modelo base y pesos derivados); motor B-Line Apache-2.0 |
| Formato de pesos | Safetensors (subcarpetas por GPU); tags adicionales indican compatibilidad SYCL y formatos GGUF-like tipo IQ/Q8 |

## Arquitectura y entrenamiento

El modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` presenta una arquitectura híbrida `nemotron_h` en la que se intercalan capas Mamba-2 SSM (state space models) con capas MoE ReLU² dispersas y un pequeño conjunto de capas GQA globales Pure-NoPE. Esta combinación busca reducir el coste de atención en secuencias largas (Mamba-2) manteniendo capacidad de recuperación global (GQA en 6 capas), mientras que el MoE con 128 expertos y top-6 permite escalar la capacidad hasta 31,58B parámetros con solo ~3B activos por token, lo que explica que un modelo de esta talla pueda ejecutarse en GPUs de 12-32 GB.

El repositorio B-Line no contiene entrenamiento propio: es una colección de pesos cuantizados del modelo base NVIDIA, generada con técnicas de cuantización con matriz de importancia (imatrix) y evaluada mediante divergencia KL media frente a los pesos BF16 originales. Se documentan valores de KL de 0,0321 (NVFP4-Q8) hasta 0,1919 (IQ2_XS) según la agresividad de la cuantización. El motor B-Line `v1.5.2` implementa soporte nativo `src/arch/nemotron_h/` con decodificación especulativa (`--drafter 1`), injerto de capas DeepSeek Engram (`--engram-graft`) y visión multimodal (`--vision 1` / `--vision-cpu 1`). No se ha proporcionado información sobre datos de entrenamiento, número de tokens ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y uso de contexto largo, con soporte declarado de hasta 1M tokens en configuraciones de 32 GB.
- Soporte de decodificación especulativa mediante el drafter opcional DBlaze-V2 (232,39M parámetros, Apache-2.0, 81/81 tensores).
- Injerto opcional de capas tipo DeepSeek Engram (`--engram-graft`) para memoria/recuperación adicional.
- Visión multimodal opcional integrada en el motor B-Line (`--vision 1` / `--vision-cpu 1`).
- Ejecución optimizada en GPUs Intel Arc (B70, B60, B50, B580) mediante SYCL y el motor B-Line.
- Capacidades multilingües: solo inglés según la model card y los tags.
- No se mencionan tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con Intel Arc Pro B70/B60: el paquete NVFP4-Q8 (17,58 GiB, KL 0,0321) permite ejecutar el modelo en una sola tarjeta de 24-32 GB con hasta 1M de contexto, adecuado para asistentes de código y documentación con ventanas muy largas.
- Despliegue en GPUs de consumo Arc B580 (12 GB): los paquetes IQ2_S (11,26 GiB) e IQ2_XS (10,35 GiB) permiten ejecutar el modelo con 64K-128K de contexto y margen para el drafter especulativo DBlaze-V2, útil para prototipado de asistentes conversacionales en local.
- Servidores de bajo coste con Arc Pro B50 (16 GB): el paquete IQ3_S (14,48 GiB, KL 0,0625) ofrece el mejor compromiso calidad/tamaño en 16 GB con 256K de contexto, apto para servicios de resumen y análisis de documentos extensos.
- Análisis de documentos largos y tareas de recuperación: gracias a las capas Mamba-2 y a la ventana de hasta 1M tokens, el modelo es adecuado para resumir y consultar corpus extensos en una sola pasada, con menor coste de memoria que un transformer denso equivalente.
- Prototipado de flujos multimodales: con la bandera `--vision 1` del motor B-Line, el modelo puede recibir entrada de imagen para descripción o pregunta-respuesta visual en local, aunque esta capacidad depende del sidecar de visión (no descrito en detalle).
- Aceleración de inferencia mediante decodificación especulativa: para reducir latencia en producción, puede combinarse el modelo con DBlaze-V2 (232M parámetros, +0,240 GiB en INT4 en una B70), lo que reduce el coste por token en entornos con margen de VRAM como B70/B60 o B50-1M-Mix.
- Experimentación en clústeres pequeños de 2 GPUs (TP2): las configuraciones TP2 documentadas (9,33 GiB/tarjeta a 128K; 10,74 GiB/tarjeta a 1M int8) permiten servir 1M de contexto repartido entre dos Arc B70/B60.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de calidad reportado por el autor es la divergencia KL media frente a los pesos BF16 del modelo base para cada paquete de cuantización:

| Paquete | Tamaño en disco | KL medio vs BF16 | Contexto objetivo |
|---|---:|---:|---|
| B70-B60-NVFP4-Q8 | 17,58 GiB | 0,0321 | Hasta 1M (1M int8 en TP2) |
| B50-16GB-IQ3_S | 14,83 GiB | 0,0625 | 256K |
| B50-16GB-1M-Mix | 13,29 GiB | 0,0879 | 1M alloc o 256K + DBlaze |
| B580-12GB-IQ2_S | 11,61 GiB | 0,1186 | 64K |
| B580-12GB-IQ2_XS | 10,69 GiB | 0,1919 | 128K + DBlaze-int4 |

El autor menciona además una evaluación en `bline-server` con 60 prompts held-out para el drafter DBlaze-V2, pero los números concretos no están disponibles en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada según paquete: 17,68 GiB residentes a 32K y 19,80 GiB a 1M en NVFP4-Q8; 15,02 GiB residentes en IQ3_S; 14,89 GiB a 1M alloc en 1M-Mix; 11,46 GiB en IQ2_S; 11,01 GiB con DBlaze en IQ2_XS.
- GPUs objetivo: Intel Arc Pro B70 (32 GB), Arc Pro B60 (24 GB), Arc Pro B50 (16 GB) y Arc B580 (12 GB). También se contemplan despliegues 2× TP2 y Panther Lake (Arc B390) con 32-64 GB.
- Cabe en GPU de consumo: sí, en Arc B580 de 12 GB con los paquetes IQ2_S e IQ2_XS, y en B50 de 16 GB con IQ3_S o 1M-Mix.
- Opciones de despliegue: motor B-Line `v1.5.2` (`bline-server`), backend SYCL; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El drafter DBlaze-V2 está pensado para reducir latencia mediante decodificación especulativa, pero no se reportan cifras concretas en el extracto.
- Repo completo: 52,3 GB; conviene descargar solo la subcarpeta correspondiente a la GPU mediante `--include`.

## Comparativa con modelos similares

No hay información proporcionada sobre modelos comparables de la misma categoría (híbridos SSM+MoE de ~30B) en el extracto disponible. Los únicos dos modelos referenciados son el propio base NVIDIA `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (BF16, misma arquitectura, licencia OpenMDW-1.1) y el drafter DBlaze-V2 (sidecar de 232,39M parámetros, Apache-2.0), que no son alternativas comparables sino componentes del mismo stack.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---:|---|
| Nemotron-Labs-Cascade-3-30B-A3B-B-Line (este repo) | 31,58B totales / ~3B activos | Hasta 1M según paquete | OpenMDW-1.1 | Público en HF | Cuantizaciones para Intel Arc, motor B-Line |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (base) | 31,58B / ~3B | No disponible en el extracto | OpenMDW-1.1 | Público en HF | Pesos BF16 originales |
| Otros híbridos SSM+MoE ~30B | No disponible | No disponible | No disponible | No disponible | No hay datos en la búsqueda |

## Limitaciones y advertencias

- Idioma: soporte declarado solo en inglés (`en` en tags y model card); el rendimiento en castellano no está verificado.
- Alucinación: no hay benchmarks de fidelidad ni tasas de alucinación publicados; el riesgo es el habitual en modelos de 30B sin evaluación específica.
- Sesgos: no se documenta análisis de sesgos en la información disponible.
- Licencia: el modelo base y los pesos derivados usan OpenMDW-1.1, no una licencia OSI clásica; conviene revisar sus términos antes de uso comercial. El motor B-Line y el drafter DBlaze-V2 son Apache-2.0.
- Cuantizaciones agresivas: IQ2_S (KL 0,1186) e IQ2_XS (KL 0,1919) degradan más la calidad que NVFP4-Q8 (KL 0,0321); en tareas sensibles a precisión (matemáticas, código) el impacto puede ser notable.
- Dependencia de hardware: los paquetes están optimizados para GPUs Intel Arc con SYCL; no se documenta su uso en CUDA, ROCm ni CPU pura.
- El repositorio incluye código personalizado (`custom_code` en tags); requiere confiar en el motor B-Line para cargar el modelo.
- Los repositorios de cuantización de terceros pueden quedar desactualizados respecto al modelo base; verificar revisiones y fechas de actualización.
- Tamaño del repo: 52,3 GB; descargar la subcarpeta correcta es imprescindible para no desperdiciar ancho de banda y disco.
- Sin métricas de throughput/latencia ni benchmarks estándar publicados, la evaluación comparativa frente a alternativas queda pendiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line
- Árbol de archivos: https://huggingface.co/nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line/tree/main
- Subcarpeta B70-B60-NVFP4-Q8: https://huggingface.co/nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line/tree/main/B70-B60-NVFP4-Q8
- Subcarpeta B50-16GB-IQ3_S: https://huggingface.co/nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line/tree/main/B50-16GB-IQ3_S
- Subcarpeta B50-16GB-1M-Mix: https://huggingface.co/nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line/tree/main/B50-16GB-1M-Mix
- Subcarpeta B580-12GB-IQ2_S: https://huggingface.co/nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line/tree/main/B580-12GB-IQ2_S
- Subcarpeta B580-12GB-IQ2_XS: https://huggingface.co/nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line/tree/main/B580-12GB-IQ2_XS
- Subcarpeta DBlaze-V2: https://huggingface.co/nxtlvltech/Nemotron-Labs-Cascade-3-30B-A3B-B-Line/tree/main/DBlaze-V2
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Motor B-Line (GitHub): https://github.com/nxtlvlyt/b-line
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
