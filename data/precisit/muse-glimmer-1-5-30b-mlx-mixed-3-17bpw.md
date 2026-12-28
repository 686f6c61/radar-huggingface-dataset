# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw es una cuantización de precisión mixta, publicada por el usuario precisit, del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B, pensada para ejecutarse en Apple Silicon mediante la librería MLX. El checkpoint ocupa 11,8 GB en disco (11,00 GiB según la model card) con una tasa media de 3,17 bits por peso en el total del modelo y 3,08 bpw en la parte de lenguaje, lo que permite cargarlo en un MacBook Air con 16 GB de memoria unificada.

El modelo base combina comprensión de imagen y texto con conversación, razonamiento, tool calling y una ventana de contexto declarada de 1 millón de tokens, e incluye un codificador visual ViT-G/14 de 50 capas. Para reducir el tamaño sin degradar en exceso la calidad, el autor aplica SegKGB v2.5, una combinación de escalado de canales AWQ, calibración Winsorized-VJP en cuatro ejes y cuantización adaptativa con mezcla de niveles afines y MXFP4 según la sensibilidad de cada tensor.

Es relevante ahora porque demuestra que un modelo de casi 30.000 millones de parámetros puede servir sesiones agénticas de programación con contexto de 64K en hardware de consumo de 16 GB, con una receta documentada y verificada (modo sin visión, caché de prompt en SSD y decodificación especulativa opcional con un borrador DFlash-2).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso con codificador de visión ViT-G/14 de 50 capas; modelo base: meta-models/Muse-Glimmer-1.5-30B |
| Parámetros totales | 29,78B (modelo base, BF16); parámetros activos no disponibles (modelo denso) |
| Longitud de contexto | 1M tokens declarados en el modelo base; receta verificada del cuantizador a 64K en 16 GB (configuración OpenCode con 16.384 tokens de salida) |
| Tipos de cuantización | Mezcla de precisión mixta SegKGB v2.5: niveles afines y MXFP4 guiados por sensibilidad, AWQ absorbido, calibración Winsorized-VJP; media 3,17 bpw (3,08 bpw en LM); KV cache a Q8 con grupo 64 en la configuración recomendada |
| Idiomas soportados | Inglés y multilingüe (cabecera del modelo: en, multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx, pipeline image-text-to-text) |
| Tamaño en disco | 11,00 GiB (repo de 11,8 GB) |
| Descargas / likes | 281 descargas, 1 like en Hugging Face |
| Fecha de creación / actualización | 2026-12-21 / 2026-12-27 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal denso de 29,78B parámetros en BF16 que empareja un decodificador de lenguaje con un codificador de visión ViT-G/14 de 50 capas y un proyector, orientado a tareas image-text-to-text. La ficha del cuantizador no detalla el número de tokens de entrenamiento, la composición del dataset ni si el modelo base se entrenó con RLHF o DPO: **no disponible**.

La innovación destacable está en la cuantización. SegKGB v2.5 combina el escalado absorbido de canales AWQ, que no añade coste en inferencia, con calibración Winsorized-VJP en cuatro ejes por token, y decide el número de bits de cada tensor mediante análisis de sensibilidad, alternando formatos afines y MXFP4. El autor documenta además dos mecanismos de aceleración: la omisión total del torre de visión con la opción `--no-vision` (que recupera 1.043,3 MiB de RAM cableada de Metal con paridad exacta de token-ID en texto) y un borrador DFlash-2 de 1,59 GiB para decodificación especulativa.

## Capacidades

- Generación de texto, razonamiento y conversación multi-turno.
- Comprensión de imágenes y texto (image-text-to-text) cuando se carga la torre de visión.
- Tool calling y function calling.
- Uso en agentes autónomos con razonamiento en varios pasos; el autor verificó 76 turnos consecutivos de agente con hasta 51,1K tokens de prompt y 53.630 tokens generados.
- Contexto muy largo (hasta 1M tokens en el modelo base; 64K verificados en 16 GB).
- Capacidad multilingüe (el modelo declara inglés y multilingüe; no se detalla la lista de idiomas).
- Decodificación especulativa opcional con el borrador DFlash-2.

## Casos de uso

- Programación agéntica local en un Mac de 16 GB: servir el modelo con MLX (modo `--no-vision`, KV en Q8, caché de prompt en SSD) para sesiones de OpenCode o Claude Code de 64K de contexto sin OOM ni swap.
- Asistente de código con tool calling: integrado mediante API compatible con OpenAI en `mlx_vlm.server`, el modelo llama a herramientas y archivos en pipelines de desarrollo locales.
- Análisis de documentos y capturas en Apple Silicon: con la torre de visión activa, responde sobre imágenes y texto en flujos de soporte o revisión documental (requiere más de 16 GB, o 13,53 GiB en 1K con borrador).
- Automatización de tareas administrativas multilingües: conversaciones multi-turno con contexto largo para resumir hilos, extraer datos y redactar respuestas.
- Prototipado de razonamiento en investigación: ejecutar experimentos de razonamiento de varios pasos en portátiles sin GPU de datacenter ni servicios externos.
- Agentes de búsqueda y análisis con historial extenso: la ventana de 1M del modelo base y la caché APC permiten reutilizar prompts largos entre turnos (prefill de hasta 19.820 tok/s con 99,4 % de acierto de caché según el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor solo aporta mediciones de inferencia, no de calidad: RAM cableada de 11.272 MiB al cargar con visión y 10.229 MiB sin ella; prefill de hasta 19.820 tok/s con caché en SSD (99,4 % de acierto); 76 turnos agénticos consecutivos con 0 OOM y 0,0 MiB de swap en un Mac de 16 GB con `iogpu.wired_limit_mb=14336`.

## Requisitos de hardware

- Memoria al cargar: 11,01 GiB (11.272 MiB) con la torre de visión; 10.229 MiB con `--no-vision`. Pesa 11,00 GiB en disco.
- Mac mínimo: 16 GB de memoria unificada (MacBook Air), ajustando `iogpu.wired_limit_mb=14336` (el límite por defecto es 12.083 MiB) para contextos de 64K.
- GPUs de datacenter y RTX (A100, H100, RTX 4090): no aplica; los pesos son MLX y la librería es solo para Apple Silicon.
- Despliegue: `mlx-vlm` (servidor FastAPI compatible con OpenAI en el puerto 18080), con MLX 0.33.0 o superior; no hay GGUF ni soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Configuración verificada: `--no-vision`, `--kv-bits 8 --kv-group-size 64`, `--prefill-step-size 256`, `--max-num-seqs 1`, caché de prompt APC en disco (`APC_ENABLED=1`, `APC_DISK_ENABLED=1`, `APC_MEMORY_MAX_GB=1.0`, `APC_DISK_MAX_GB=15`).
- Memoria con borrador DFlash-2 (1,59 GiB): 13,53 GiB con 1K de contexto y 14,17 GiB con 8K, sin pasar de 16 GB.
- Throughput y latencia de generación: no disponibles más allá del prefill con caché citado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw | 29,78B denso (base) | 1M declarado; 64K verificado en 16 GB | Apache 2.0 | MLX safetensors; Apple Silicon | Cuantización 3,17 bpw; 11,00 GiB; sin benchmarks de calidad publicados |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,78B denso | 1M | No disponible en la ficha (el derivado es Apache 2.0) | BF16; requiere hardware con mucha más memoria que 16 GB | Es el modelo de referencia; el cuantizador no publica métricas de degradación frente a él |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No hay datos de alternativas en la información proporcionada |

## Limitaciones y advertencias

- No hay benchmarks de calidad del modelo cuantizado: no se puede verificar la degradación frente al base en BF16 a 3,17 bpw, más allá de la paridad de token-ID declarada al cargar sin visión.
- La cuantización es específica de Apple Silicon y de `mlx-vlm`; no es portable a vLLM, llama.cpp ni GPUs NVIDIA.
- El uso prolongado a 64K y con agentes exige la configuración exacta documentada (sin visión, límite de wired memory elevado, caché APC en disco); fuera de ella, el autor reporta riesgo de OOM en 16 GB.
- Con visión activada el modelo no cabe en un Mac de 16 GB con margen para prompts largos.
- Riesgo de alucinación habitual en modelos de lenguaje: no hay tasas de error publicadas.
- Sesgos conocidos, idiomas exactamente cubiertos y restricciones del modelo base: no disponibles.
- El identificador de parámetros no está verificado por Hugging Face, según la propia ficha.
- Licencia Apache 2.0 en el derivado: uso comercial permitido en principio, pero conviene comprobar las condiciones del modelo base, que no se detallan en la información disponible.
- La receta depende de un PR no fusionado de `mlx-vlm` (Neywa-Labs/mlx-vlm#3045) o de un fork del autor, lo que añade una dependencia frágil para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Mapa de bits interactivo (TensorLens): https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Colección en TensorLens: https://tensorlens.dev/collections/precisit/muse-glimmer-15-30b-mlx-segkgb
- Fact sheet (PDF): ./assets/muse-glimmer-1.5-fact-sheet.pdf (relativo al repositorio)
- PR de mlx-vlm con modo sin visión: https://github.com/Neywa-Labs/mlx-vlm/pull/3045
- Fork de mlx-vlm del autor: https://github.com/precisit/mlx-vlm
- Referencias arXiv citadas en los tags: arxiv:2504.13181 y arxiv:2609.19969 (sin título ni URL directa en la información proporcionada)
- Configuración de OpenCode: https://opencode.ai/config.json
