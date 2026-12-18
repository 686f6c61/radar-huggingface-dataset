# Patriot-OSS/Patriot-Inkling2-Mini-GGUF

## Resumen

Patriot-Inkling2-Mini-GGUF es una cuantización GGUF del modelo Inkling 2 Mini de Thinking Machines, publicada por Patriot-OSS. El modelo base es un transformer con arquitectura MoE de tipo "looped" (26,4B parámetros totales, 3,5B activos) con capacidades de visión y tool calling, orientado a cargas agénticas. Esta versión GGUF está optimizada para ejecutarse en GPUs de consumo con poca VRAM (6–8 GB) mediante una estrategia de offload selectivo de las capas exteriores del MoE a RAM del sistema.

El interés de esta ficha radica en que demuestra que un modelo MoE de 26B con visión y herramientas puede correr en una RTX 4060 de 8 GB con contexto de 64K, sin spill WDDM en Windows, usando llama.cpp estándar. El repositorio incluye un proyector de visión Q8_0 y un drafter especulativo DFlash2 opcional que, según el autor, mejora la decodificación de código un 59% (de 34,5 a 55,0 tok/s).

La cuantización principal es IQ2_XXS (9,10 GB) y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas internas (looped transformer) |
| Parametros totales | 26.070.386.048 (~26,4B) |
| Parametros activos | ~3,5B |
| Longitud de contexto | Hasta 64K verificado en 8 GB; 32K en 6 GB; 64K–128K en 12–16 GB+ |
| Tipos de cuantizacion | IQ2_XXS (principal); Q8_0 (proyector de visión); Q4_K_M (drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (711 tensores estándar) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE con un diseño de bucle: 12 capas internas (`blk.6–17`) se ejecutan 3 veces por token, mientras que las 12 capas exteriores (`blk.0–5` y `blk.18–23`) se ejecutan una sola vez. Esta estructura permite que la cuantización de Patriot-OSS mantenga en VRAM las capas del bucle caliente y el KV cache, y descargue a RAM las capas exteriores de expertos 1×, logrando 64K de contexto en 8 GB.

La cuantización aplica tres modificaciones respecto a GGUF estándar: (1) empalme de tensores sensibles (`token_embd.weight` y `output.weight`) desde GSQ-RCO de ISTA-DASLab sobre la base Ora-GGUF; (2) fusión de un adaptador LoRA de atención orientado a agentes de código (rango 32, alpha 64, escala 1,0) dequantizando 96 tensores de atención a F32, fusionando y recuantizando sin sobrecoste en runtime; y (3) recuantización de 168 tensores F32 de router y controlador de bucle a Q8_0 para ahorrar ~100 MB de VRAM. Se incluye además un drafter especulativo DFlash2 opcional y un proyector de visión Q8_0.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 64K en 8 GB).
- Capacidades de visión (image-text-to-text) mediante el proyector `mmproj-Inkling-2-Mini-Q8_0.gguf`.
- Tool calling estilo OpenAI, incluyendo edición de código con múltiples argumentos, abstención de herramientas y JSON estricto.
- Razonamiento agéntico multi-paso (el autor reporta 10/10 en su "Patriot Agentic Quality Gate", incluyendo tests unitarios de Python ejecutados y recall de aguja en 4K).
- Decodificación especulativa opcional con DFlash2 (+59% en decodificación de código).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card no detalla etiquetas específicas más allá de mencionar el modelo base como "thinking".

## Casos de uso

- Asistente de código local en equipos con GPU de 6–8 GB: usando el drafter DFlash2 y el adaptador de código fusionado, el modelo alcanza 55 tok/s en decodificación de código en una RTX 4060, suficiente para autocompletado y edición interactiva sin depender de la nube.
- Agente de automatización de tareas con tool calling: el modelo soporta tool calling estilo OpenAI, abstención de herramientas y JSON estricto, lo que permite integrarlo en pipelines que invocan funciones externas (shell, APIs, editores) con verificación de esquema.
- Análisis de imágenes en local: con el proyector Q8_0 cargado (o descargado a CPU con `--no-mmproj-offload` para 0 MiB de VRAM), el modelo puede describir capturas de pantalla, diagramas o documentos escaneados en un portátil con 8 GB.
- Atención al cliente multi-turno con contexto largo: los 64K de contexto verificados en 8 GB permiten mantener historiales extensos de conversación y documentos de referencia sin truncar.
- Evaluación de modelos y benchmarking en investigación: la build incluye manifiesto SHA-256 y trazas `-lv 4` reproducibles, útil para comparar configuraciones de offload y cuantización en hardware de consumo.
- Prototipado agéntico en Windows sin spill WDDM: la verificación de cero spill de memoria compartida en Windows 11 permite desplegar agentes locales en estaciones de trabajo con 16–32 GB de RAM y GPU de 8 GB sin degradación por paginación.
- Inferencia en servidor con llama.cpp o endpoints compatibles: el formato GGUF v3 estándar (711 tensores) es compatible con llama.cpp, LM Studio, Ollama y endpoints compatibles, lo que facilita despliegues reproducibles.

## Benchmarks y rendimiento

Datos medidos por el autor en Windows 11, RTX 4060 8 GB, 32 GB RAM (no son benchmarks académicos estándar):

| Configuración | Contexto | KV Cache | VRAM pico | Headroom | Prefill (~4K) | Decode código | Agentic Gate |
|---|---|---:|---:|---:|---:|---:|---:|
| llama.cpp stock (8 GB) | 64K | Q4_0 | 6.467 / 8.188 MiB | 1.490 MiB | 562,8 tok/s | 34,5 tok/s | — |
| Tier 6 GB (`k=6`) | 32K | Q4_0 | 5.877 / 8.188 MiB | 2.080 MiB | 454,3 tok/s | 39,2 tok/s | — |
| Full stack + DFlash2 + Vision (8 GB) | 64K | Q4_0 | 7.077 / 8.188 MiB | 880 MiB | 612,6 tok/s | 55,0 tok/s | 10/10 (100%) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,29 GB por encima del escritorio en tier de 6 GB (32K); 6.467 MiB en 8 GB con llama.cpp stock (64K); 7.077 MiB con DFlash2 + visión (64K); 100% GPU en 12–16 GB+.
- GPU recomendadas: RTX 4060 8 GB (verificada), GPUs de 6 GB (tier `k=6`), GPUs de 12–16 GB+ para contexto 128K y visión en GPU.
- Cabe en GPU de consumo: sí, en 6 GB y 8 GB con offload de capas exteriores a RAM; requiere 16–32 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp (verificado), LM Studio, Ollama, endpoints compatibles OpenAI.
- Latencia y throughput: 55,0 tok/s de decodificación de código y 612,6 tok/s de prefill con DFlash2 + visión en RTX 4060 8 GB; 34,5 tok/s sin drafter.
- Archivos: modelo principal 9,10 GB; proyector de visión 0,35 GB; drafter DFlash2 0,30 GB; manifiesto SHA256SUMS.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada. Como referencia estructural, el modelo base Inkling 2 Mini (26,4B MoE / 3,5B activos) se sitúa en la categoría de MoE pequeños con visión y tool calling, pero no hay resultados publicados aquí para comparar con alternativas como Qwen2.5-VL, Gemma 3 o Mixtral.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar del modelo base, los sesgos del base aplican.
- Riesgo de alucinación: no cuantificado; el autor reporta 10/10 en su gate agéntico propio, pero no hay evaluación independiente.
- Limitaciones de contexto: 32K en GPUs de 6 GB; 64K verificado en 8 GB; contextos mayores requieren 12–16 GB+.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y avisos; verificar compatibilidad con el modelo base.
- Caveats para producción: los datos de rendimiento son mediciones del autor en un único hardware (RTX 4060 8 GB, Windows 11); el offload a RAM introduce dependencia de la velocidad de memoria del sistema; el drafter DFlash2 es opcional y añade 0,30 GB; la cuantización IQ2_XXS es agresiva y puede degradar calidad frente a cuantizaciones mayores (el autor indica que añadirá tiers de 12–16 GB y 4–6 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Patriot-OSS/Patriot-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base GGUF citada: `oracomputing/Inkling-2-Mini-Ora-GGUF`
- Overrides de tensores citados: `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF`
- Adaptador LoRA fusionado citado: `harness-hub/Inkling-2-Mini-pi-adapted`
