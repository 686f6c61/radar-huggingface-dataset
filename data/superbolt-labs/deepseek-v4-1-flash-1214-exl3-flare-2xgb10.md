# superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10

## Resumen
DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10 es un paquete de inferencia precompilado de terceros publicado por superbolt-labs sobre el modelo base DeepSeek-V4.1-Flash-1214. Incluye una cuantización EXL3 de 3.05 bits por peso (bpw) para los expertos enrutados, atención, capas compartidas y torre de visión en FP8 nativo, cabezales de borrador DSpark MXFP4 y los Engrams (PLE) sin cuantizar almacenados en NVMe, por lo que no consumen VRAM.

Está empaquetado como núcleo de ejecución listo para servir en el formato `flare` (versión v0.7.5) y orientado específicamente a un nodo de dos NVIDIA GB10 (DGX Spark, SM121, 256 GB de memoria unificada con RoCE ConnectX-7) en paralelización tensorial TP=2. El payload completo suma aproximadamente 402,41 GiB, con unos 213,6 GiB de pesos y grafos para TP=2 y unos 188,8 GiB de Engrams en SSD. Ofrece un máximo de 1.048.576 tokens de contexto por petición, concurrencia C=8 y una caché KV nativa FP4 de 3.655.424 tokens repartidos en 3,1 GiB.

Su relevancia es operativa: permite ejecutar un modelo de gran tamaño con contexto de un millón de tokens y torre de visión activada en hardware de dos estaciones compactas, con datos medidos de velocidad de prefill (3.570 a 3.969 tok/s) y decodificación (42,1 tok/s con C=1 y 131,6 tok/s agregados con C=8 en contexto 8k). No es un modelo entrenado desde cero, sino un artefacto de despliegue con licencia MIT derivado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214, con atención nativa FP8, expertos compartidos, decodificación especulativa MTP (DSpark) y PLE/Engrams |
| Parametros totales | no disponible (el recuento del repositorio no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por petición; caché KV agregada de 3.655.424 tokens en FP4 (3,1 GiB) |
| Tipos de cuantizacion | EXL3 3.05 bpw en expertos enrutados (EXL3-SC); FP8 nativo en atención, capas compartidas y visión; MXFP4 en cabezales de borrador MTP (mtp.0..2); Engrams en FP8 sin cuantizar en SSD; KV en FP4 nativo; etiqueta "8-bit" en metadatos |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (precompilado en formato de runtime `flare` v2: 99 archivos, 402,41 GiB totales) |

## Arquitectura y entrenamiento
El artefacto es una redistribución cuantizada y optimizada del modelo base DeepSeek-V4.1-Flash-1214. La arquitectura subyacente es de mezcla de expertos con atención nativa en FP8, expertos compartidos y una torre de visión (entrada texto+imagen, salida texto, concurrencia de imagen 1 y hasta 67 millones de píxeles). La cuantización aplica EXL3-SC 3.05 bpw a los expertos enrutados, mientras que las capas de atención, las compartidas y la visión se mantienen en FP8 nativo para preservar fidelidad. La decodificación especulativa usa cabezales de borrador MTP `mtp.0..2` en MXFP4 con DSpark (`draft_tokens=7`) y verificación adaptativa con anchura 1–8.

Los Engrams (PLE, módulos de memoria/lookup periférica) se almacenan sin cuantizar en SSD NVMe con 0,0 GiB de VRAM, una caché de filas de 128 MiB y prefetch con lookahead; en la carga inicial se leen 106,8 GiB por rank en 22,1 s (4,83 GiB/s) y se suben 103 grafos CUDA con 1.728 kernels autotunelados para SM121. La procedencia de calidad se documenta en el repositorio base EXL3 mediante auditorías KLD de vocabulario completo: KLD medio de 0,0406 en 6 dominios, 0,0487 en WikiText-2 y suelo de ruido de 0,0061. No se aportan datos del entrenamiento original (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades
- Generación de texto en contexto de hasta 1.048.576 tokens por petición, con prefill por bloques (`prefill_chunk = 2048`).
- Capacidades de visión: entrada texto+imagen con hasta 67 millones de píxeles y concurrencia de imagen 1 configurada.
- Servicio concurrente: hasta 8 peticiones simultáneas (C=8) con caché KV nativa FP4 autogestionada (límite de memoria).
- Decodificación especulativa de baja latencia mediante DSpark con cabezales MTP y verificación adaptativa.
- Razonamiento y generación de código: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214 (no detalladas en la información proporcionada).
- Memoria externa escalable mediante Engrams en NVMe con caché y prefetch dirigido a SSD.
- Soporte de tool calling y modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Idiomas: no disponibles en la información proporcionada.

## Casos de uso
- Servicio de asistencia con contexto extenso: el modelo admite hasta 1.048.576 tokens por petición y una caché KV agregada de 3,66 M tokens, adecuado para mantener hilos largos de conversación, documentación de usuario y escucha acumulada por sesión con hasta 8 usuarios concurrentes.
- Análisis de repositorios y documentos en bloque: el prefill de 128k tokens completa 3.969 tok/s (TTFT de 32,38 s), lo que permite procesar grandes volúmenes textuales o código de forma interactiva sin truncamientos severos.
- Tareas multimodales con imágenes: la torre de visión activada (hasta 67 M de píxeles) sirve para extraer información de capturas, planos o documentos escaneados junto a texto, con imagen de una en una concurrencia.
- Almacenamiento y recuperación de memoria a largo plazo: los Engrams en SSD evitan ocupar VRAM y mantienen datos persistentes de contexto o conocimiento estructurado junto a la generación, útil para agentes con memoria acumulada.
- Despliegue privado en dos estaciones compactas (DGX Spark con GB10 emparejadas): el paquete está optimizado para TP=2 sobre ConnectX-7 RoCE con kernels SM121 autotunelados, lo que reduce la dependencia de centros de datos con GPUs A100/H100.
- Generación asistida por lotes o servicios pequeños: con C=8 se alcanzan 125,8 tok/s agregados en contexto corto (15,7 tok/s por usuario) y 131,6 tok/s en 8k, suficiente para un piloto departamental o backend de pruebas.
- Pruebas de razonamiento sobre el modelo base: al derivar de DeepSeek-V4.1-Flash-1214, sirve para evaluar calidad EXL3 3.05 bpw con las auditorías KLD proporcionadas antes de pasar a producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas en la información disponible. Se incluyen las mediciones de rendimiento de servicio (prefill y decodificación) reportadas por el autor para 2× NVIDIA GB10 con `flare v0.7.5`, C=8 SM121 autotunelado, DSpark `draft_tokens=7`, visión activada y Engrams en SSD.

Prefill:

| Contexto | Tokens de prompt | TTFT | Velocidad prefill (C=8) | Mejora frente a C=16 sin autotunelar |
|---|---:|---:|---:|---:|
| 8k | 8.191 | 2,29 s | 3.570 tok/s | +4,8% |
| 32k | 32.254 | 8,40 s | 3.839 tok/s | +2,2% |
| 64k | 64.355 | 16,72 s | 3.849 tok/s | +7,7% |
| 128k | 128.520 | 32,38 s | 3.969 tok/s | +0,7% |

Decodificación agregada sostenida:

| Contexto | C=1 | C=2 | C=4 | C=8 |
|---|---:|---:|---:|---:|
| 0 (corto) | 42,1 tok/s | 66,3 tok/s | 89,2 tok/s | 125,8 tok/s |
| 8k | 41,7 tok/s | 62,1 tok/s | 85,1 tok/s | 131,6 tok/s |
| 32k | 39,6 tok/s | 63,8 tok/s | 93,8 tok/s | 118,3 tok/s |

Otras medias documentadas: carga de pesos desde NVMe de 106,8 GiB por rank en 22,1 s (4,83 GiB/s), subida de 103 grafos CUDA con 1.728 kernels SM121 en 1,5 s y dos enlaces RoCE directos por par (`rocep1s0f0`, `roceP2p1s0f0`). Auditorías KLD del repositorio base EXL3: 0,0406 de media en 6 dominios, 0,0487 en WikiText-2 y ruido de 0,0061.

## Requisitos de hardware
- Objetivo principal: 2× NVIDIA GB10 (DGX Spark, SM121) con 256 GB de memoria unificada y ConnectX-7 RoCE en configuración TP=2; el payload completo suma 402,41 GiB (213,6 GiB de pesos y grafos para TP=2 más 188,8 GiB de Engrams en SSD).
- VRAM efectiva de pesos: 106,8 GiB por rank según la medición de carga, complementada por almacenamiento SSD obligatorio para Engrams (0,0 GiB de VRAM).
- Memoria de trabajo: caché KV nativa FP4 de 3,1 GiB para 3.655.424 tokens; caché de filas de Engrams de 128 MiB y prefetch.
- GPU de consumo (RTX 4090 y similares): no soportado en la configuración documentada; se requiere el conjunto dual GB10 con SM121 y RoCE.
- Opciones de despliegue: runtime `flare v0.7.5` (`gb10-tp2-cluster`, SM121) con grafos CUDA precompilados y autotune; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: TTFT de 2,29 s a 32,38 s según contexto (8k–128k); throughput de prefill de 3.570 a 3.969 tok/s; decodificación de 42,1 tok/s (C=1, corto) hasta 131,6 tok/s agregados (C=8, 8k).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10 (este) | no disponible (base DeepSeek-V4.1-Flash-1214) | 1.048.576 tokens/petición | Prefill 3.570–3.969 tok/s; decodificación 42,1–131,6 tok/s en 2×GB10 | MIT | Repositorio HF, solo 1 like y 0 descargas a la fecha; requiere `flare` y dual GB10 |
| superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3 | no disponible | no disponible | KLD medio 0,0406 (6 dominios), 0,0487 (WikiText-2) | MIT | Repositorio HF citado como base |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Modelo base citado en metadatos |

No hay en la información proporcionada datos comparables de terceros (por ejemplo, variantes GGUF o cuantizaciones alternativas del mismo modelo) que permitan una comparación de rendimiento homogénea.

## Limitaciones y advertencias
- Es un paquete de terceros, no oficial de DeepSeek: la cuantización EXL3 de 3.05 bpw introduce pérdida de precisión frente al modelo base; el autor publica auditorías KLD pero no evaluaciones de tareas que cuantifiquen el impacto en razonamiento, código o matemáticas.
- Idoneidad de hardware muy estrecha: está compilado y autotunelado para SM121 (GB10), TP=2 y RoCE ConnectX-7; no se documenta compatibilidad con A100, H100, RTX ni con despliegues estándar en vLLM o llama.cpp.
- Dependencia de SSD NVMe para los Engrams: el rendimiento y la corrección dependen de la caché de filas (128 MiB) y del prefetch; discos lentos o saturados pueden degradar la latencia.
- El tamaño del repositorio (432,1 GB) y la necesidad de dos nodos GB10 limitan su uso a infraestructura específica; no cabe en GPU de consumo.
- Sesgos, riesgos de alucinación y comportamiento multilingüe del modelo base no están documentados en la información disponible; no se puede evaluar su calidad fuera de las pruebas KLD y de velocidad.
- Contexto y concurrencia están limitados por la caché KV configurada (3,66 M tokens en 3,1 GiB); con 1.048.576 tokens por petición, una sola solicitud de contexto máximo consume más de un cuarto de la caché agregada.
- Licencia MIT declarada por el autor en el paquete y en el modelo base de su propiedad, pero la licencia del modelo DeepSeek-V4.1-Flash-1214 original no figura en la información disponible; conviene verificar condiciones de uso comercial y redistribución del base antes de producción.
- Repositorio con escasa tracción (0 descargas, 1 like, creado en diciembre de 2026): no hay histórico de mantenimiento ni soporte comunitario documentado.
- No se documentan soporte de tool calling, modo de razonamiento explícito (etiquetas think), cuantizaciones alternativas ni idiomas soportados.

## Enlaces
- Repositorio HF (paquete dual GB10): https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10
- Repositorio base cuantizado EXL3: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Recursos gráficos referenciados en la model card (activados por el autor):
  - https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10/resolve/main/assets/precision_architecture.png
  - https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10/resolve/main/assets/kld_verification.png
  - https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10/resolve/main/assets/per_domain_kld.png
  - https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10/resolve/main/assets/hardware_kv_fit.png
  - https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10/resolve/main/assets/DeepSeek-V4.1-Flash-1214-flare_speed_2xgb10_light.png
