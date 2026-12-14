# robrary/ace-music-v1-flash-u4a16-halo

## Resumen

ACE Music V1 Flash — Max-Speed Halo (`u4a16-halo`) es una redistribución de pesos pre-fusionados del modelo `ACE-Music/ACE-Music-V1-Flash`, publicada por el usuario `robrary`. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue optimizado para la generación de música a partir de texto sobre hardware AMD Strix Halo (iGPU Radeon 8060S, arquitectura `gfx1151`) mediante la herramienta `txt2music-halo`.

El paquete incluye tres componentes con precisiones distintas: un modelo de lenguaje "looped" basado en Qwen3.5-2B cuantizado a UINT4 asimétrico por grupos, un conjunto de codificadores de texto y un DiT bidireccional de flujo en BF16, y un decodificador de audio EAR_VAE2 en FP16. El objetivo es reducir la latencia de inferencia de música (RTF inferior a 1) y hacer viable la síntesis musical local en un sistema de memoria unificada en lugar de depender de GPUs discretas.

Es relevante ahora porque demuestra una vía práctica de cuantización híbrida (W4A16 para el LM, W8A16 para los codificadores, BF16/FP16 para el DiT y el decodificador) aplicada a un pipeline multimodal de audio, con benchmarks medidos de velocidad y calidad de audio frente a una referencia en `ggml/HIP`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline text-to-music: LM "looped" Qwen3.5-2B + codificadores de texto Qwen3.5 + DiT bidireccional de flujo (24 capas) + decodificador de audio EAR_VAE2 |
| Parametros totales | no disponible (el LM base es Qwen3.5-2B; el total del pipeline no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LM: UINT4 asimétrico por grupo (group_size=32), escalas/mins FP16, activaciones BF16; codificadores de texto: W8A16; DiT: BF16; decodificador: FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`ace_lm_u4a16.safetensors`, `ace_dit_hp.safetensors`, `ace_decoder_fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo no aporta información sobre su entrenamiento; es una redistribución de pesos del modelo base `ACE-Music/ACE-Music-V1-Flash` con precisiones pre-fusionadas. La arquitectura del pipeline consta de un LM autorregresivo "looped" derivado de Qwen3.5-2B, con proyecciones fusionadas (`in_proj_qkvzba`, `qkv_proj`, `gate_up_proj`) empaquetadas en bloques de 16 bytes alineados a wave32, y estados Gated DeltaNet en F32. Este LM genera la secuencia musical latente a una velocidad medida de entre 116 y 124 tokens por segundo.

La segunda etapa la forman codificadores de texto Qwen3.5 en W8A16 con embeddings BF16 mapeados desde host, y un DiT bidireccional de 24 capas en BF16 que aplica un solver AB3 con `steps = 8` (9 NFE), alcanzando un coseno latente de 0.9978 y una SNR de 23.4 dB. La tercera etapa es el decodificador de audio EAR_VAE2 en FP16 con convoluciones espectrales pre-plegadas y parámetros SnakeBeta en F32, con 56.32 dB de SNR frente a la referencia FP32. La innovación principal es la fusión previa de pesos y la disposición de memoria adaptada a la iGPU de Strix Halo para maximizar el ancho de banda efectivo.

## Capacidades

- Generación de música a partir de texto (text-to-music), tanto instrumental como con voz.
- Producción de clips de distinta duración: los benchmarks documentan 30 s instrumentales y 60 s y 180 s con voz.
- Inferencia local en hardware AMD con ROCm, sin dependencia de GPUs NVIDIA.
- Ejecución acelerada en iGPU Radeon 8060S (`gfx1151`) mediante `txt2music-halo`.
- Cuantización de precisión mixta que preserva calidad de audio medible (SNR y coseno latente documentados).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni multilingüismo textual.

## Casos de uso

- Producción musical asistida en estación de trabajo local: un compositor puede generar borradores instrumentales de 30 s en unos 15 s sobre un equipo con Ryzen AI MAX+ 395, lo que permite iterar sobre variaciones de prompt sin salir del portátil.
- Generación de bandas sonoras para vídeo corto: clips vocales de 60 s en aproximadamente 31 s encajan en flujos de edición donde se necesita música original sin licencias de terceros.
- Prototipado de jingles y sintonías: la licencia Apache 2.0 permite usar las salidas en proyectos comerciales, y la velocidad de generación (RTF ~0.5) facilita probar decenas de variantes en una sesión.
- Demostraciones y talleres sobre IA de audio en hardware AMD: el paquete está pensado para `txt2music-halo` y ROCm, por lo que sirve como ejemplo reproducible de cuantización W4A16 en iGPU.
- Investigación en cuantización de pipelines multimodales: los pesos pre-fusionados permiten comparar directamente UINT4 asimétrico con W8A16 y BF16 dentro del mismo modelo, con métricas de SNR y coseno latente ya publicadas.
- Generación de música de fondo para entornos interactivos (juegos, instalaciones): la latencia baja y el consumo contenido de memoria unificada permiten generar pistas bajo demanda en el mismo equipo que ejecuta la aplicación.
- Evaluación de calidad de audio en producción: la SNR de 56.32 dB del decodificador frente a FP32 permite usar el paquete como referencia para validar otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

Resultados medidos por el autor en AMD Ryzen AI MAX+ 395 / Radeon 8060S (`gfx1151`) con ROCm 10.2.0:

| Prompt | `audiocpp` Q8_0 (`ggml/HIP`) | `txt2music-halo` Max-Speed | Aceleración | Velocidad del LM |
|---|---:|---:|---:|---:|
| 30 s instrumental | 74.11 s (2.47× RTF) | 15.42 s (0.51× RTF) | 4.81× | 124.0 tok/s |
| 60 s con voz | 172.28 s (2.87× RTF) | 30.91 s (0.52× RTF) | 5.57× | 122.6 tok/s |
| 180 s con voz | 526.81 s (2.93× RTF) | 88.72 s (0.49× RTF) | 5.94× | 116.0 tok/s |

Métricas de calidad declaradas: coseno latente de 0.9978 y SNR de 23.4 dB en el DiT (solver AB3, 8 pasos, 9 NFE), y SNR de 56.32 dB en el decodificador EAR_VAE2 frente a la referencia FP32. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 7.4 GB en total; el LM cuantizado pesa 1.9 GB, el DiT con codificadores 4.6 GB y el decodificador 346 MB. Se recomienda al menos 8 GB de memoria unificada disponible para cargar el pipeline completo.
- GPU objetivo: AMD Strix Halo (`gfx1151`, Radeon 8060S) con ROCm 10.2.0. Los benchmarks se midieron en un Ryzen AI MAX+ 395.
- GPU discrete: no se documenta compatibilidad con A100, H100 ni RTX 4090; el paquete está optimizado específicamente para la iGPU de Strix Halo.
- Consumer GPU: no se documenta soporte para GPUs de consumo NVIDIA; el formato UINT4 empaquetado en bloques wave32 está orientado a la arquitectura AMD mencionada.
- Despliegue: herramienta `txt2music-halo` (https://github.com/therobrary/txt2music-halo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0.49 a 0.52 según duración, con velocidad del LM de 116 a 124 tok/s en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash — Max-Speed Halo (`u4a16-halo`) | LM Qwen3.5-2B + DiT + decodificador (total no disponible) | no disponible | RTF 0.49–0.52 en Strix Halo; 4.81–5.94× frente a `audiocpp` Q8_0 | Apache 2.0 | Hugging Face (repo de 7.4 GB) |
| `ACE-Music/ACE-Music-V1-Flash` (base) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| `audiocpp` Q8_0 (`ggml/HIP`) | no disponible | no disponible | RTF 2.47–2.93 en el mismo hardware | no disponible en esta ficha | Referencia usada por el autor |

No se dispone de datos de otros modelos text-to-music comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una redistribución de pesos, no un modelo nuevo: la calidad final depende del modelo base `ACE-Music/ACE-Music-V1-Flash` y de su model card original.
- Optimizado exclusivamente para AMD Strix Halo (`gfx1151`) y ROCm 10.2.0; el rendimiento en otro hardware no está documentado y podría degradarse o no funcionar.
- Los benchmarks son mediciones del propio autor en un único equipo; no hay validación independiente.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni limitaciones de contexto.
- Riesgo de alucinación en el sentido musical: el LM puede generar estructuras incoherentes o artefactos en pasajes largos; la SNR de 23.4 dB en el DiT indica cierta pérdida frente a la referencia de mayor precisión.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos originales antes de redistribuir derivados.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; la madurez y el mantenimiento del proyecto no están contrastados.
- El tamaño de 7.4 GB y la dependencia de memoria unificada limitan su despliegue en entornos con GPUs discretas de poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrary/ace-music-v1-flash-u4a16-halo
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Herramienta de inferencia `txt2music-halo`: https://github.com/therobrary/txt2music-halo
