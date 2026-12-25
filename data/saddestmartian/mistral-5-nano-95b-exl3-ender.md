# saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER

## Resumen

Mistral-5-Nano-95B-EXL3-ENDER es un paquete de ejecución `.jane` para el runtime Phylotic, publicado por el usuario saddestmartian, que empaqueta los pesos cuantizados en EXL3 a 2,12 bits por peso (bpw) de un modelo Latent-MoE de 95.000 millones de parámetros totales y 7.000 millones activos (ratio A7B), derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` a través de dos fine-tunes intermedios de la comunidad. El bundle incluye además un borrador especulativo Tree-DFlash2 de 5 capas en NVFP4 y el tokenizador, todo orientado a ejecutarse de forma íntegra en la VRAM de una única GPU Blackwell (sm_120a).

El objetivo del paquete no es ofrecer los pesos en formato convencional, sino un artefacto listo para el servidor Phylotic con decodificación especulativa exacta (TVD=0), aceleración de edición de código mediante SAM K=63, puntos de control de prefijo en VRAM con coste O(1) y contextos residentes en GPU de 512K (K8V8) y 1M (K4V4) tokens. El autor reporta métricas verificadas sobre una RTX 5090 de 32 GB: decodificación media de 550,1 t/s (pico de 725,7 t/s) y 3.036 t/s en batching continuo con concurrencia 16.

Es relevante ahora porque demuestra una vía práctica para servir un MoE de 95B con ventana de 1M en hardware de consumo de gama alta, combinando cuantización extrema EXL3 con decodificación especulativa y gestión de caché KV en formatos K8V8/K4V4. El repositorio ocupa 28,0 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de un artefacto reciente (creado el 21 de diciembre de 2026) y de nicho.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Latent-MoE (transformer disperso) con 512 expertos, 32 GDP y 8 Sparse MQA |
| Parámetros totales | 95.000 millones (95B) |
| Parámetros activos | 7.000 millones (A7B) |
| Longitud de contexto | Hasta 1M tokens (512K en K8V8; 1M en K4V4, ambos residentes en GPU) |
| Tipos de cuantización | EXL3 mul1 a 2,12 bpw (pesos objetivo); NVFP4 en el borrador especulativo; caché KV en K8V8 (512K) y K4V4 (1M) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, cláusulas de Model-as-a-Service y de ingresos comerciales) |
| Formato de pesos | `.jane` (JANEv001, alineado a 256 bytes); tokenizador en `tokenizer.json` de Hugging Face |

Tamaño de los ficheros incluidos: `mistral5-nano-95b-exl3.jane` (25,259 GiB / 27.121.318.400 bytes), `mistral5-nano-95b-dflash2.jane` (0,807 GiB / 866.007.808 bytes), `tokenizer.json` (0,021 GiB / 22.176.222 bytes) y `LICENSE.md` (3,0 KB).

## Arquitectura y entrenamiento

El modelo base es un Latent-MoE con 512 expertos, 32 GDP y atención Sparse MQA con 8 cabezas, presentado en el configurado como 95B/A7B. Sobre ese sustrato, la cadena de derivación declarada es: `mistralai/NemoChonk-Nano-95B-A7B-Preview` → `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` → `Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw` (cuantización EXL3 mul1) → este bundle `.jane`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica del paquete no está en el entrenamiento sino en la pila de inferencia: pesos EXL3 a 2,12 bpw que caben íntegramente en VRAM, un borrador especulativo Tree-DFlash2 B=8 de 5 capas en NVFP4 con verificación exacta (TVD=0, es decir, distribución idéntica a la decodificación no especulativa), aceleración de ediciones de código con SAM K=63, checkpoints de prefijo en memoria O(1) para turnos multi-ronda sobre contextos de 256K–1M y batching continuo. El empaquetado va dirigido explícitamente al objetivo arquitectónico Blackwell `sm_120a` y no requiere reempaquetado («zero-repack»).

## Capacidades

- Generación de texto autoregresiva con ventana de hasta 1M tokens y coherencia verificada con 9/9 «needles» desde 1K hasta 1M.
- Razonamiento y conocimiento general (MMLU-Pro 32/42, GPQA 34/40 en la evaluación del autor).
- Seguimiento de instrucciones (IFEval 58/60) y edición/generación de código (LiveCodeBench v6 11/12).
- Decodificación especulativa exacta mediante el borrador incluido, sin degradación de distribución (TVD=0).
- Aceleración específica de ediciones de código (SAM K=63), no aplicable a prosa general.
- Prefijos calientes con reutilización O(1) en VRAM: adecuado para conversaciones multi-turno y agentes con contexto persistente.
- Batching continuo para servir a múltiples clientes concurrentes.
- No se documentan capacidades multimodales (visión, audio), tool calling/function calling ni modo de razonamiento con etiquetas think. Idiomas aparte del inglés: no disponibles.

## Casos de uso

- Edición de código asistida en repositorios grandes: con 512K–1M tokens de contexto residentes en GPU se puede cargar un repositorio o un diff extenso completo, y el modo SAM K=63 acelera las ediciones iterativas (1.994–2.565 t/s reportados).
- Agentes de programación multi-paso: el batching continuo (c=16) y la reutilización de prefijo caliente permiten mantener el estado de una sesión agéntica entre pasos con TTFT de 51,9–74,2 ms en contextos de 1K–64K.
- Análisis de documentos extensos (contratos, informes, normativa): la ventana de 1M K4V4 permite cargar documentos completos sin chunking ni RAG complejo, con 9/9 needles correctos hasta esa longitud.
- Servidor de desarrollo local en una única GPU de consumo: el bundle está pensado para una RTX 5090 de 32 GB con despliegue en 4,42–5,02 s y 29,39 GiB de VRAM ocupados al 100% con c=16, sin necesidad de nodos multi-GPU.
- Atención al cliente multi-turno con historial largo: los checkpoints de prefijo O(1) evitan recomputar el contexto en cada ronda (TTFT de 134,3 ms a 512K y 210,9 ms a 1M), reduciendo coste de prefill en sesiones persistentes.
- Evaluación de modelos cuantizados en investigación: al ser un artefacto reproducible y con un libro de calidad de 154 ítems, sirve para comparar el efecto de EXL3 2,12 bpw frente a pesos de mayor precisión en las mismas tareas.
- Procesamiento por lotes de alto rendimiento: 3.036 t/s en estado estacionario con concurrencia 16 permite generar grandes volúmenes de texto estructurado o código en pipelines offline.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 1× RTX 5090 32 GB, EXL3 2,12 bpw, caché K8V8, contexto de 68K y T=0,6, medidos con un libro de 154 ítems:

| Tarea | Resultado |
|---|---|
| Libro de calidad (154 ítems) | 135/154 (87,7%), 0 ítems con recorte |
| MMLU-Pro | 32/42 (76,2%) |
| GPQA | 34/40 (85,0%) |
| IFEval | 58/60 (96,7%) |
| LiveCodeBench v6 | 11/12 (91,7%) |
| Subconjunto adicional | 101/114 (88,6%) |
| Decodificación efectiva | 417,8 eff / 419,3 t/s |

Rendimiento de inferencia reportado:

| Métrica | Valor |
|---|---|
| Decodificación especulativa exacta (c=1, TVD=0) | 550,1 t/s media, 725,7 t/s pico (Tree-DFlash2 B=8) |
| Decodificación agéntica 1K–512K | 404–539 t/s media, 704,9 t/s máximo (5,31–6,28 ms/token) |
| Decodificación en 1M K4V4 | 383,3 t/s media, 493,1 t/s máximo (7,91 ms/token) |
| Decodificación con SAM K=63 | 1.994–2.565 t/s |
| Decodificación sin especulación (T=1) | 424,6 t/s |
| Prefill en frío (4K / 8K / 64K / 256K / 512K / 1M) | 17,2K / 15,3K / 14,7–16,2K / 12,1K / 9,15K / 5,45K pp/s |
| TTFT en frío (contexto corto) | 11,1 ms |
| TTFT caliente multi-turno (1K–64K) | 51,9–74,2 ms |
| TTFT caliente (256K / 512K / 1M) | 101,6 ms (201×) / 134,3 ms (386×) / 210,9 ms (821×) |
| Concurrencia 16 | 2.808,2 t/s E2E, 3.036,3 t/s estado estacionario |
| Arranque en frío | 4,42–5,02 s |

No se aportan comparaciones directas frente al modelo base sin cuantizar ni frente a modelos de terceros; las cifras son autoinformadas y no verificadas de forma independiente.

## Requisitos de hardware

- GPU objetivo: 1× RTX 5090 de 32 GB (Blackwell, sm_120a). El bundle declara que no requiere reempaquetado en esta arquitectura.
- VRAM ocupada: 25,26 GiB por los pesos objetivo y 0,807 GiB por el borrador especulativo; 29,39 GiB en total al 100% en VRAM con concurrencia 16. La configuración de 1M con K4V4 ocupa 31,84 GiB, muy cerca del límite de la tarjeta.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB. No hay datos sobre RTX 4090 (24 GB), tarjetas profesionales o configuraciones multi-GPU; el tamaño del bundle sugiere que las tarjetas de 24 GB no podrían albergar la configuración de 1M declarada.
- Despliegue: runtime Phylotic único (`phylotic pull mistral5-nano`, `phylotic run --model-preset mistral5-nano [--preset 1m] --open-ui`), con servidor y UI en `http://127.0.0.1:8099/`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ninguna otra pila; el formato `.jane` es propietario de Phylotic.
- Latencia y throughput: los indicados en la sección de benchmarks (hasta 3.036 t/s con c=16 y TTFT caliente de 101,6–210,9 ms en contextos de 256K–1M).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-EXL3-ENDER (este) | 95B totales / 7B activos (MoE, 512 expertos) | 512K (K8V8) y 1M (K4V4) | 550,1 t/s media en c=1; 3.036 t/s en c=16; libro de calidad 87,7% | Mistral 5 Ecosystem Open-Weight License | Hugging Face + runtime Phylotic |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B (MoE) | No disponible | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` | 95B / 7B (MoE) | No disponible | No disponible | No disponible en esta ficha | Hugging Face (fine-tune intermedio) |
| `Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw` | 95B / 7B (MoE) | No disponible | No disponible | No disponible en esta ficha | Hugging Face (pesos EXL3 de origen) |

No se dispone de datos de rendimiento de los tres modelos de la cadena de derivación ni de alternativas de terceros, por lo que cualquier comparación de latencia o precisión queda pendiente de medición independiente.

## Limitaciones y advertencias

- Formato y dependencia de plataforma: los pesos están en `.jane` (JANEv001) y solo son cargables con el runtime Phylotic; el paquete está pensado para Blackwell `sm_120a`, con lo que otras arquitecturas (Ampere, Ada, Hopper) quedan sin soporte documentado.
- Cuantización agresiva: 2,12 bpw de 2,12 a 3 bits efectivos implica degradación frente a pesos de mayor precisión. Las cifras de calidad (MMLU-Pro 76,2%, GPQA 85,0%) son autoinformadas y no verificadas de forma independiente.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License incluye cláusulas sobre Model-as-a-Service y sobre ingresos comerciales; el uso comercial y el despliegue como servicio pueden requerir condiciones adicionales. Hay que revisar `LICENSE.md` antes de producción.
- Sesgos y alucinaciones: el origen comunitario incluye un paso de «Uncensored», lo que reduce las salvaguardas de contenido por defecto y aumenta el riesgo de respuestas sesgadas o inapropiadas en producción sin moderación adicional.
- Idiomas: el soporte multilingüe no está documentado; la evaluación reportada es en inglés. No asumir calidad equivalente en castellano.
- Capacidades no documentadas: no hay evidencia de tool calling, function calling, visión, audio ni modo de razonamiento explícito. No debe asumirse su funcionamiento en pipelines agénticos que dependan de ellos.
- Reputación del artefacto: 0 descargas y 0 likes, publicación reciente (diciembre de 2026) y sin revisión equivalente por pares; conviene validar el bundle antes de usarlo en sistemas en producción.
- Riesgo de memoria: la configuración de 1M en K4V4 ocupa 31,84 GiB sobre una GPU de 32 GB, lo que deja poco margen para picos y otras asignaciones.
- Riesgo de cuantización de caché KV: K4V4 en 1M reduce la precisión de la caché respecto a K8V8 y puede afectar a tareas de recuperación fina, pese al 9/9 en needles.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER
- Repositorio del runtime Phylotic: https://github.com/saddestmartian/phylotic
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md incluido en el repositorio): https://huggingface.co/saddestmartian/Mistral-5-Nano-95B-EXL3-ENDER/blob/main/LICENSE.md
- Interfaz local del servidor Phylotic: http://127.0.0.1:8099/
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
