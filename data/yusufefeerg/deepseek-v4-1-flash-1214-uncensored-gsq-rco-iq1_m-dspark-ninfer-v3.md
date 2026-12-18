# yusufefeerg/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-DSpark-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-DSpark-NInfer-v3 es una build experimental de solo texto derivada de DeepSeek-V4.1-Flash-1214 en su variante sin censura, publicada por el usuario yusufefeerg. El modelo está empaquetado específicamente para el runtime NInfer y se distribuye en cuantización mixta IQ1_M con un drafter DSpark de la serie 1214 y una tabla Engram IQ4_NL separada. Su arquitectura es de tipo MoE (mixture of experts), según las etiquetas del repositorio, con pesos preparados para descargar los expertos a memoria host.

La relevancia de esta ficha está en el formato de despliegue: no es un checkpoint estándar de Hugging Face, sino un paquete optimizado para ejecutarse en una única GPU RTX PRO 6000 Blackwell de 96 GB con offload de memoria RAM (probado sobre un host con 256 GiB de RAM y NVMe local). El autor reporta mediciones de throughput con decodificación especulativa (DSpark) y con búsqueda en contexto (lookup) para edición de código, con medianas de decodificación entre 80 y 155 tokens/s según el modo. El repositorio ocupa 240,2 GB y requiere al menos 260 GB de almacenamiento libre.

Se trata de un artefacto de investigación y despliegue, no de un modelo base documentado con detalle arquitectónico completo: la model card se centra en instrucciones de ejecución, scripts de benchmark y resultados de rendimiento, y no incluye información sobre datos de entrenamiento, número de parámetros o composición del dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiquetas del repositorio; detalles de capas y atención no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 4.096 tokens en la configuración del launcher (`serve.sh`); el runtime permite un contexto mayor pero el autor limita a 4.096 en la configuración probada |
| Tipos de cuantización | IQ1_M (cuantización mixta principal), IQ4_NL (tabla Engram separada), pesos del drafter DSpark 1214 |
| Idiomas soportados | inglés (en) y turco (tr) |
| Licencia | MIT |
| Formato de pesos | archivos `.ninfer*` propios del runtime NInfer (no safetensors ni GGUF estándar); checksums en `SHA256SUMS` |
| Librería | ninfer |
| Tamaño del repositorio | 240,2 GB |
| Modelo base | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored y AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF |
| Pipeline | text-generation |
| Creado / actualizado | 2026-12-14 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es de tipo MoE y que los pesos se han preparado para un esquema de offload: el launcher selecciona una GPU, mantiene los pesos de expertos en la RAM del host y lee la tabla Engram desde disco. La cuantización es mixta (IQ1_M) con una tabla Engram IQ4_NL independiente, lo que sugiere un diseño de memoria jerárquica pensado para encajar un modelo grande en una GPU de 96 GB con apoyo de RAM del sistema.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre innovaciones de atención. La model card únicamente documenta el proceso de destilación/derivación desde los modelos base y los mecanismos de aceleración en inferencia: decodificación especulativa con el drafter DSpark 1214 y búsqueda en contexto (context lookup) para tareas de edición que copian gran parte del prompt. El autor indica que el modelo objetivo verifica las sugerencias en ambos modos y que, en pruebas finitas a temperatura cero, las respuestas híbridas coincidieron con la referencia no especulativa en contenido, bytes de token y log-probabilities.

## Capacidades

- Generación de texto en inglés y turco, con énfasis en prompts cortos y medianos (35-72 tokens en los benchmarks publicados).
- Decodificación especulativa mediante el drafter DSpark 1214, que acelera la generación de forma verificada por el modelo objetivo.
- Búsqueda en contexto (context lookup) para tareas de edición de código y renombrado de funciones, con hasta siete tokens de borrador y sin usar DSpark.
- Edición de código: el autor reporta tres ediciones de archivo exactas con el modo híbrido, incluyendo un renombrado de función en Python reproducido de forma completa.
- Recuperación en contexto largo: una prueba con 2.229 tokens de prompt encontró una clave exacta entre 112 registros y generó 512 tokens de explicación.
- Razonamiento con modo de pensamiento desactivable (`enable_thinking` en los parámetros del chat template).
- Endpoint compatible con OpenAI (`/v1/chat/completions`) con model ID `ds1214`.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes multi-paso.

## Casos de uso

- **Edición de código asistida en local**: el modo `edit` del launcher usa búsqueda en contexto para tareas donde se copia gran parte del prompt, como renombrado de funciones o refactorizaciones locales. El autor midió una mediana de 273,12 tokens/s en la métrica de edición exacta con tres repeticiones, lo que lo hace adecuado para bucles de edición repetitiva sobre un mismo archivo.
- **Generación de código en un flujo de trabajo con GPU única**: con un endpoint compatible con OpenAI en `http://127.0.0.1:18314/v1`, el modelo se puede integrar en herramientas locales de autocompletado o scripts de generación por lotes que no requieran salida a Internet.
- **Procesamiento de documentos en turco e inglés**: el modelo soporta ambos idiomas y el autor incluye un benchmark específico en turco (147,57 tokens/s en modo DSpark), por lo que es utilizable para resúmenes, extracción y generación en esos dos idiomas.
- **Recuperación sobre contexto medio (hasta 4.096 tokens)**: la prueba de `long.py` con 2.229 tokens de prompt y 112 registros demuestra que el modelo puede localizar una clave exacta y explicarla, lo que sirve para tareas de QA sobre documentos que quepan en la ventana configurada.
- **Investigación en decodificación especulativa**: el repositorio incluye `bench.py`, `holdout.py` y `edit.py`, además de los JSON de resultados (`benchmark.json`, `tuning.json`), lo que permite reproducir y comparar modos de decodificación (baseline, DSpark, fast35, edit) sobre el mismo conjunto de pesos.
- **Despliegue en entornos con RAM abundante y GPU Blackwell**: el caso de uso natural es un servidor con una RTX PRO 6000 de 96 GB y 256 GiB de RAM (el autor probó sobre AWS g7e.8xlarge con 32 vCPU), donde el offload de expertos a RAM permite servir el modelo sin clúster multi-GPU.
- **Evaluación de variantes sin censura**: al derivar de una versión "Uncensored", puede emplearse en estudios comparativos sobre comportamiento de modelos sin filtros de contenido, siempre con las advertencias de sesgo y riesgo que se indican más abajo.

## Benchmarks y rendimiento

El autor publica mediciones de throughput en una NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB (AWS g7e.8xlarge, 32 vCPU, NInfer build ac56427, driver 595.112.13, ECC activado, temperatura 0, thinking desactivado, límite de 256 tokens, prompts de 35-72 tokens). Todas las cifras son tokens por segundo:

| Modo de lanzamiento | Turco | Python | Inglés | Mediana decode | Mediana end-to-end |
|---|---:|---:|---:|---:|---:|
| baseline | 80,26 | 79,96 | 80,33 | 80,14 | 77,25 |
| dspark | 147,57 | 178,64 | 119,83 | 147,57 | 135,28 |

Ajustes adicionales medidos sobre los mismos pesos:

| Ajuste | Nueve ejecuciones cortas | End-to-end | Tres prompts adicionales | Edición de código exacta |
|---|---:|---:|---:|---:|
| DSpark por defecto, repetido | 149,92 | 137,43 | 153,92 | 241,95 |
| fast35, primera ejecución | 154,85 | 141,25 | 148,15 | — |
| fast35, repetido | 154,98 | 141,42 | 149,07 | 245,18 |
| DSpark confianza 0,65 | 136,98 | 126,62 | 138,38 | — |
| DSpark con DMA share 1 | 151,19 | 138,49 | 156,58 | — |
| edit | 80,19 | 77,74 | 79,05 | 273,12 |

Otras cifras reportadas en la model card:
- Prueba de recuperación en turco con 2.229 tokens de prompt: 135,46 tokens/s en decode y 95,92 tokens/s end-to-end, generando 512 tokens.
- En dos rondas de renombrado de función en Python: 286,22 tokens/s con decodificación híbrida frente a 238,90 con DSpark.
- En 12 prompts generales: medianas de 132,93 y 133,55 tokens/s respectivamente.
- En tres ediciones adicionales de archivo sin reporte de log-probabilities: mediana de 280,80 tokens/s con híbrido frente a 225,94 con DSpark; las tres ediciones fueron exactas.

El autor advierte que estas pruebas son finitas, a decodificación greedy y temperatura cero, y que no garantizan el comportamiento con muestreo, otros prompts ni el checkpoint en precisión completa. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el paquete está diseñado para una única GPU de 96 GB (RTX PRO 6000 Blackwell). No se publica una estimación de VRAM para cuantizaciones alternativas.
- **GPU recomendadas**: NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB, probada por el autor. No se documentan pruebas en A100, H100 ni GPUs de consumo.
- **Memoria del sistema**: el host de referencia tiene 256 GiB de RAM; los pesos de expertos se mantienen en RAM del host mediante offload.
- **Almacenamiento**: al menos 260 GB libres para el modelo, más espacio para el runtime y las cachés; el repositorio ocupa 240,2 GB.
- **Cabe en GPU de consumo**: no hay información que lo confirme; el diseño asume 96 GB de VRAM más RAM host.
- **Opciones de despliegue**: runtime NInfer (repositorio `iamwavecut/ninfer-all`, build ac56427), lanzado mediante `serve.sh` con modos `dspark`, `baseline`, `fast35` y `edit`. El endpoint es compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ver la tabla de benchmarks; medianas de decode entre 80,14 y 154,98 tokens/s según modo, y end-to-end entre 77,25 y 141,42 tokens/s.
- **Software adicional**: Hugging Face CLI, Docker, driver NVIDIA compatible (probado con 595.112.13) y NVIDIA Container Toolkit.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni contexto, ni benchmarks de alternativas de la misma categoría). La comparativa se limita a los modos de ejecución del propio modelo:

| Alternativa interna | Throughput decode (mediana) | Edición exacta | Observaciones |
|---|---:|---:|---|
| baseline (sin especulación) | 80,14 tokens/s | no medida | Referencia de contenido y log-probabilities |
| DSpark por defecto | 147,57 tokens/s | 241,95 tokens/s | Modo recomendado por el autor |
| fast35 | 154,98 tokens/s | 245,18 tokens/s | Más candidatos del drafter, umbral más bajo |
| edit (context lookup) | 80,19 tokens/s | 273,12 tokens/s | Más lento en generación libre; mejor en edición |

## Limitaciones y advertencias

- **Naturaleza experimental**: el repositorio es una build de investigación; el autor no garantiza el comportamiento con muestreo, otros prompts ni el checkpoint en precisión completa.
- **Formato no estándar**: los pesos son archivos `.ninfer*` que requieren el runtime NInfer; no son cargables directamente en vLLM, llama.cpp, Ollama ni TGI.
- **Contexto limitado en la configuración probada**: el launcher fija 4.096 tokens y una sola petición concurrente.
- **Idiomas**: solo inglés y turco; no hay soporte documentado para español.
- **Sin datos de entrenamiento**: no se conoce la composición del dataset, el número de tokens ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos y calidad fuera de los prompts probados.
- **Variante "Uncensored"**: al derivar de una versión sin censura, el modelo puede producir contenido que otros modelos rechazarían; se recomienda revisión humana en producción.
- **Riesgo de alucinación**: no hay benchmarks de fidelidad ni de tasas de alucinación publicados.
- **Licencia MIT**: permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; los modelos base tienen sus propias condiciones que conviene revisar.
- **Dependencias de hardware**: requiere GPU Blackwell de 96 GB, host con ~256 GiB de RAM, Docker, driver NVIDIA y NVIDIA Container Toolkit; no hay ruta documentada para hardware de consumo.
- **Benchmarks limitados**: las cifras publicadas son de throughput y edición exacta sobre un conjunto pequeño de prompts; no sustituyen a una evaluación de calidad general.
- **Verificación de integridad**: el autor recomienda revisar los scripts antes de ejecutarlos y comprobar `SHA256SUMS` tras la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yusufefeerg/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-DSpark-NInfer-v3
- Modelo base (sin censura): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base GGUF: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Runtime NInfer: https://github.com/iamwavecut/ninfer-all/tree/ac56427dc3eea85d9e438581cfc471946e206515
- Parche fuente, instrucciones de compilación y benchmarks (ruta relativa en el repo): `experiments/hybrid/README.md`
- Scripts y resultados incluidos en el repo: `serve.sh`, `bench.py`, `holdout.py`, `edit.py`, `long.py`, `benchmark.json`, `tuning.json`, `SHA256SUMS`
