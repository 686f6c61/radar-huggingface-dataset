# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD

## Resumen
DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD es un contenedor cuantizado del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, empaquetado por el usuario Pearcenator en formato `.rad` (251,94 GiB; 270,5 GB en el repositorio) para su uso con el motor de inferencia Radiance, una implementación en C++/HIP orientada a GPU AMD RDNA4 (gfx1201). El modelo subyacente tiene 763B parámetros totales y aproximadamente 32B activos por token, con una arquitectura MoE de 384 expertos, atención MLA dispersa YOCO-RCO en 40 capas, dos capas Engram PLE, un borrador de bloques DSpark de tres etapas y una torre de visión ViT nativa de 32 capas.

El propósito del artefacto no es entrenar un modelo nuevo, sino hacer viable en tarjetas AMD de 32 GB el despliegue de un modelo de clase 763B con ventana de contexto declarada de 400.000 tokens. Lo hace mediante cuantización GPTQ en varios ritmos (`u4`, `u3`, `u2`), MLA en INT8 rotado y decodificación especulativa "couplet" con DSpark. En cuatro Radeon AI PRO R9700 (128 GiB totales), el autor reporta 115,7 tok/s de decodificación ponderada, 122 ms de p50 de tiempo al primer token y prefill en frío de 3.558, 4.151 y 3.894 tok/s a 16K, 32K y 64K respectivamente.

Es relevante ahora porque los factores de cuantización llegan a 2,08 bits por peso y porque el propio autor marca este contenedor como "Legacy" frente a una versión V2 de 1,83 bpw (236,09 GiB) con throughput superior. Además, es un modelo multimodal (pipeline `image-text-to-text`), licenciado bajo MIT, lo que lo convierte en una alternativa de bajo coste en hardware para contextos de cientos de miles de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención MLA (YOCO-RCO, 40 capas), 2 capas Engram PLE, borrador de bloques DSpark de 3 etapas y torre ViT de 32 capas |
| Parametros totales | 763B |
| Parametros activos | Aproximadamente 32B por token (384 expertos) |
| Longitud de contexto | 400.000 tokens en el preset de publicación (TP4, 256 GiB de RAM); 262.144 tokens con TP3; 131.072 y 65.536 tokens en presets con menos RAM |
| Tipos de cuantizacion | IQR-V4 multirritmo con `u4`/`u3`/`u2`, incluido `tp-wire: exact` con `coded_u4`; cuantizacion GPTQ; MLA en INT8 rotado; factor global de 2,08 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor Radiance C++/HIP), 251,94 GiB |

Tags adicionales del repositorio: `radiance`, `rocm`, `amd`, `rdna4`, `gfx1201`, `deepseek`, `moe`, `yoco-rco`, `trellis`, `gptq`, `dspark`, `vision`, `image-text-to-text`. Modelo base: `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Descargas registradas: 2.008; likes: 13. Creado el 2026-12-15, actualizado el 2026-12-23.

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 763B parámetros totales y unos 32B activos por token repartidos entre 384 expertos. La atención usa MLA (Multi-head Latent Attention) dispersa en un esquema YOCO-RCO a lo largo de 40 capas, lo que reduce la huella de estado KV (el autor mide 9,51 GiB por tarjeta en el contenedor V2 con `prefill-staging: "off"`). Se añaden dos capas Engram PLE y una torre de visión ViT nativa de 32 capas que habilita la entrada image-text-to-text.

La decodificación se acelera con un borrador de bloques DSpark de tres etapas ("coupled 5-token DSpark"), que en el build del 15 de diciembre de 2026 aceptó 2,29 tokens por paso en un paso de decode+verify de 23,80 ms. El contenedor IQR-V4 no se evalúa contre el modelo nativo sino contra el contenedor IQR-V4 de las olas 0 a 2, según el autor. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Los detalles concretos del proceso de cuantización (calibración, selección de ritmos `u4`/`u3`/`u2` por bloque) solo se documentan parcialmente: no disponible.

## Capacidades
- Generación de texto y razonamiento en múltiples pasos, con modos de esfuerzo de razonamiento `max` y `xhigh` según la plantilla `deepseek41-1214-minja.jinja` incluida.
- Generación de código: el autor mide 115,7 tok/s ponderados en una mezcla de tareas que incluye JSON (139,3 tok/s), edición de ficheros (130,7), resumen (109,9), matemáticas (101,5), código (100,7) y razonamiento (81,1) en el build del 15 de diciembre.
- Visión: entrada image-text-to-text mediante torre ViT nativa de 32 capas, con ubicación configurable (`vision-tower-placement: ram`).
- Contexto largo: ventana declarada de hasta 400.000 tokens en la configuración de cuatro tarjetas con 256 GiB de RAM.
- Decodificación especulativa integrada mediante DSpark de tres etapas para acelerar la generación.
- No se documenta explícitamente tool calling, function calling ni capacidades de audio en la información disponible.

## Casos de uso
- Análisis de repositorios y edición de código asistida: el rendimiento medido en edición de ficheros (130,7 tok/s) y la ventana de 400K tokens permiten mantener conversaciones con varios ficheros completos en contexto.
- Procesamiento de documentos extensos: resúmenes y extracción estructurada sobre entradas de decenas o centenas de miles de tokens, con prefill en frío de entre 3.558 y 4.151 tok/s a 16K-64K.
- Asistente multimodal sobre capturas de pantalla y diagramas: la torre ViT habilita descripción de imágenes junto con preguntas de seguimiento en el mismo hilo.
- Servicio de chat en producción con múltiples secuencias: los presets de 4 tarjetas soportan entre 4 y 16 secuencias concurrentes según memoria RAM, con seguimientos de 3K/6K/12K/26K resueltos en 2,06-3,09 s.
- Evaluación de razonamiento matemático y lógico: el modo de esfuerzo de razonamiento elevado permite trazas más largas cuando la latencia no es crítica.
- Despliegue en hardware AMD de gama profesional: caso específico de centros con Radeon AI PRO R9700 o similares RDNA4 donde no hay opción de usar GPUs NVIDIA.
- Investigación en cuantización extrema: referencia reproducible para probar factores de 2,08 bpw con KLD frente a un contenedor de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas son de inferencia del propio contenedor:

| Escenario | Valor |
|---|---|
| 4 x 32 GiB, 256 GiB RAM, contexto 400K | 115,7 tok/s decodificación ponderada; 122 ms p50 primer token; 3.926 tok/s prefill 16K (3.558/4.151/3.894 tok/s frío a 16K/32K/64K) |
| 4 x 32 GiB, 192 GiB RAM, contexto 131K | 141,2 tok/s código; 65,6 tok/s prosa; 135,4 tok/s razonamiento; 4.869 tok/s prefill 16K |
| 4 x 32 GiB, 128 GiB RAM, contexto 131K | 139,5 tok/s código; 65,6 tok/s prosa; 135,9 tok/s razonamiento; 4.571 tok/s prefill 16K |
| 3 x 32 GiB, 256 GiB RAM, contexto 262K | 106,4 tok/s código; 49,8 tok/s prosa; 101,8 tok/s razonamiento; 2.972 tok/s prefill 16K |
| Contenedor V2 (1,83 bpw, 236,09 GiB) | 121,2 tok/s en 20 pasadas; 7.441,0 tok/s prefill 64K; 9,51 GiB/tarjeta de KV |

## Requisitos de hardware
- VRAM: el contenedor ocupa 251,94 GiB, por lo que needs al menos ~256 GiB entre GPUs y memoria de host según los presets. Con 4 tarjetas de 32 GiB (128 GiB de VRAM) se requiere también RAM de host (los presets cubren 64, 96, 128, 192 y 256 GiB).
- GPU recomendadas: 4 x AMD Radeon AI PRO R9700 32 GB (RDNA4, gfx1201); 3 x 32 GiB también está medido (contexto máximo 262.144 tokens con 256 GiB de RAM); configuraciones de 1 y 2 tarjetas existen como presets, aunque no se muestran sus cifras en la información disponible.
- No cabe en GPU de consumo estándar: el peso del contenedor supera los 251 GiB, muy por encima de una RTX 4090 (24 GiB). No hay datos de ViT ni de conteo de expertos que permitan reducirlo a un único dispositivo de consumo.
- Opciones de despliegue: Radiance C++/HIP (el único runtime soportado para este contenedor). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Notas de configuración: variable de entorno `RADIANCE_DS41_CHAIN=1`; fichero `configs/ds41-tp4-256gib.yaml` del repositorio RadianceDeepSeek41; plantilla `deepseek41-1214-minja.jinja` descargada del propio repositorio. El autor indica que la figura de decodificación requiere tener activada la línea `expert-profile`.
- Latencia: 122 ms de p50 al primer token en TP4/256 GiB; pasos de decode+verify de 23,80 ms con 2,29 tokens aceptados por paso en dies especulativos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD (este) | 763B | 400.000 | 115,7 tok/s ponderados (TP4, 256 GiB RAM) | MIT | Repo de 270,5 GB, 2.008 descargas |
| DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD | No disponible (parte del mismo modelo 763B) | No disponible | 121,2 tok/s 20 pasadas; 7.441 tok/s prefill 64K | MIT | Recomendado por el autor en lugar del V1 |
| DeepSeek-V4.1-Flash-1214 (modelo nativo, deepseek-ai) | 763B | No disponible | No disponible | No disponible | Hugging Face (enlazado como base) |

No se ha encontrado en la información disponible una comparativa directa con otros modelos de clase 700B ni contra alternativas multímodales cuantizadas.

## Limitaciones y advertencias
- El propio autor recomienda usar la versión V2 (1,83 bpw, 236,09 GiB) en lugar de este contenedor, al que llama "Legacy".
- La exactitud se valida frente a otro contenedor IQR-V4 (olas 0 a 2) y no frente al modelo nativo; los KLD reportados no equivalen a la pérdida de capacidad del modelo original.
- Requiere la rama `main` de RadianceTP4-Lab con el PR #52 o superior y la plantilla `deepseek41-1214-minja.jinja` actualizada; versiones anteriores descartaban los niveles de razonamiento `max` y `xhigh`.
- Las cifras publicadas de decodificación ponderada (115,7 tok/s) solo se reproducen con la línea `expert-profile` activada; con otras configuraciones el rendimiento baja.
- El uso con otras tarjetas de solo 3 ejemplares puede limitar el contexto a 262.144 tokens o menos.
- Riesgos habituales de un factor de 2,08 bpw: pérdida de precisión no cuantificada en tareas sensibles (código de seguridad, matemáticas estrictas, uso clínico o legal).
- Sesgos y riesgos de alucinación: no documentados específicamente por el autor; no disponible.
- Idioma: el repositorio no lista idiomas soportados; no hay garantía explícita de cobertura multilingüe. La plantilla y la documentación son en inglés.
- Licencia MIT en el contenedor, pero el modelo base pertenece a deepseek-ai; conviene verificar la licencia del base antes de uso comercial, pues no se detalla en la información disponible.
- 270,5 GB de descarga; la instalación con TP4 requiere también memoria de host igual o mayor que la VRAM disponible (hasta 256 GiB).
- No se documenta soporte de CUDA: los tags apuntan exclusivamente a `rocm` y `gfx1201`, de modo que en GPUs NVIDIA no hay evidencia de ejecución.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD
- Versión V2 recomendada: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V2-IQR-V4-1.83bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio de configuraciones: https://github.com/Pearcenator/RadianceDeepSeek41/blob/main/configs/ds41-tp4-256gib.yaml
- Laboratorio TP4: https://github.com/Pearcenator/RadianceTP4-Lab
