# Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF

## Resumen

`Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF` es una cuantización GGUF de tercera parte del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por Qtensor (proyecto ZeroFold) dentro de su colección QTensor — Gemma 4 Edge Series. El modelo base es un transformer de mezcla de expertos (MoE) con 26B parámetros totales y 4B activos, orientado a tareas image-text-to-text, y esta versión lo empaqueta en un único archivo GGUF de 12,54 GiB más un proyector de visión `mmproj-Q8_0.gguf` de 0,75 GiB.

La relevancia de esta ficha radica en que demuestra una cuantización mixta sensible a la precisión (`MXFP4 + IQ3_S + Q8_0`) sin reentrenamiento, diseñada específicamente para caber al 100 % en GPU de consumo de 16 GB (RTX 5080 en Windows con WDDM) manteniendo visión activada. El autor reporta 150,28 tok/s a 8K de contexto con todos los layers en GPU, y una precisión de 88/100 en MATH-500 (SymPy) y 48/50 en HumanEval bajo decodificación greedy determinista.

Se distribuye bajo licencia Apache 2.0 según los metadatos del repositorio, aunque el enlace de licencia apunta a la licencia propia de Gemma 4 de Google, lo que conviene verificar antes de uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) del modelo base `google/gemma-4-26B-A4B-it`; 31 capas según la configuración de offload citada |
| Parametros totales | 26B (según el nombre del modelo base; recuento no verificado por el autor de la ficha) |
| Parametros activos | 4B (según el nombre del modelo base, sufijo A4B) |
| Longitud de contexto | 8K verificado en los benchmarks del autor (8192 tokens); el modelo base podría soportar más, no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF con mezcla sensible `MXFP4 + IQ3_S + Q8_0`; proyector de visión `mmproj-Q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 en metadatos del repo; enlace de licencia apunta a la licencia de Gemma 4 de Google |
| Formato de pesos | GGUF (para llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de Google con 26B parámetros totales y 4B activos por token, capaz de procesar entradas de imagen y texto. Esta variante GGUF no ha sido reentrenada: es una cuantización *training-free* y *zero-retraining* que aplica una asignación mixta de precisión (`MXFP4`, `IQ3_S`, `Q8_0`) según la sensibilidad de cada tensor, más un proyector de visión cuantizado a `Q8_0`. El autor reporta que la cuantización mantiene paridad de IDs de entrada 1:1 con el tokenizador (`216/216`, sin doble token BOS).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de atención (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) desactivado en los benchmarks del autor (`enable_thinking=False`).
- Razonamiento matemático: 88/100 en MATH-500 con verificación SymPy y 82 % estricto en el cohorte determinista del autor.
- Generación de código: 48/50 en HumanEval con sandbox de Python.
- Capacidad multimodal image-text-to-text mediante el proyector `mmproj-Q8_0.gguf` (visión activada en los benchmarks).
- Estabilidad en cadenas de razonamiento largas: 4/5 en prompts CoT de 4K, con 0 bucles de repetición y 0 NaN reportados.
- Compatibilidad con llama.cpp, LM Studio y Ollama; en Ollama la entrada de imagen requiere usar llama.cpp o LM Studio directamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente multimodal en estación de trabajo con GPU de 16 GB: el modelo cabe al 100 % en VRAM con visión activada (`14,42 GiB` pico a 8K con `-ngl 99 --fit off`), lo que permite desplegar un asistente que responde sobre capturas de pantalla, diagramas o documentos escaneados sin depender de la nube.
- Generación de código en pipelines locales de desarrollo: con 96 % en HumanEval y soporte GGUF en llama.cpp, puede integrarse como servidor OpenAI-compatible local (`llama-server`) para autocompletado y generación de tests en entornos con requisitos de privacidad.
- Resolución de problemas matemáticos con verificación simbólica: el 88/100 en MATH-500 con SymPy lo hace adecuado para tutores o validadores de ejercicios donde se comprueba la respuesta final de forma programática.
- Razonamiento de cadena larga en análisis técnico: los 8K de contexto verificados y la estabilidad CoT (0 bucles en 4K) permiten resumir informes extensos o extraer conclusiones de documentación técnica multi-sección.
- Despliegue edge en Windows con LM Studio: el autor documenta el flujo de carga con `mmproj-Q8_0.gguf` y offload máximo (31/31 capas), pensado para usuarios que quieren un modelo multimodal sin infraestructura de servidor.
- Evaluación comparativa de cuantizaciones: al publicar trazas por problema en `Qtensor/gemma-4-edge-benchmarks`, sirve como referencia reproducible para medir el impacto de `MXFP4 + IQ3_S` frente a `UD-IQ4_NL` u otras variantes.
- Prototipado de agentes con visión en Ollama: aunque la imagen requiere llama.cpp o LM Studio, el modelo se puede servir vía `ollama run hf.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF` para tareas de texto y razonamiento con API compatible con OpenAI en `localhost:11434`.

## Benchmarks y rendimiento

Datos reportados por el autor en RTX 5080 de 16 GB (Windows, WDDM), cohorte determinista (greedy, `seed=42`, `enable_thinking=False`, KV en bf16/f16):

| Variante | Runtime y visión | Disco (GiB) | GPU pico 8K (GiB) | 512 / 8K (tok/s) | MATH-500 estricto / SymPy | HumanEval (50) | CoT 4K |
|---|---|---|---|---|---|---|---|
| QTensor-16G-MXFP4 (`-ngl 99 --fit off`) | llama.cpp CUDA 13.5, `mmproj-Q8_0`, 100 % GPU | 12,54 + 0,75 | 14,418 | 163,57 / 150,28 | 82 % / 88 % | 96 % (48/50) | 4/5 (0 bucles/NaN) |
| QTensor-16G-MXFP4 (`--fit on`, por defecto) | llama.cpp CUDA 13.5, `mmproj-Q8_0`, 3 capas MoE parciales en CPU | 12,54 + 0,75 | 13,912 (14,011 CoT) | 121,87 / 117,93 | 82 % / 88 % | 96 % (48/50) | 4/5 (0 bucles/NaN) |
| QTensor-16G-MXFP4 (solo texto, `--fit on`) | llama.cpp CUDA 13.5, 100 % GPU | 12,54 | 13,494 | no disponible | no disponible | no disponible | no disponible |

El autor indica que la variante `MXFP4` supera en +5 % estricto a `Unsloth UD-IQ4_NL` en MATH-500 y empata con la versión nativa PyTorch `v0.04` del mismo proyecto. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,42 GiB pico a 8K con visión y todos los layers en GPU (`-ngl 99 --fit off`); 13,91 GiB pico con `--fit on` (3 capas MoE parciales en CPU); 13,49 GiB en modo solo texto con `--fit on`.
- GPU recomendada por el autor: RTX 5080 de 16 GB en Windows; el diseño apunta a GPU de consumo y escritorio de 16 GB.
- Cabe en GPU de consumo de 16 GB (RTX 5080, RTX 4080/4090 con margen variable); en 12 GB no cabe con visión a 8K según los picos reportados.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio y Ollama (texto vía `hf.co`; visión requiere llama.cpp o LM Studio).
- Latencia y throughput: 150,28 tok/s a 8K y 163,57 tok/s a 512 en RTX 5080 con `-ngl 99 --fit off`; 117,93 tok/s a 8K con `--fit on`. No se reportan latencias de primer token.
- Ajuste de memoria: el autor sugiere `--fit-target 512` o KV cache cuantizada (`-ctk q8_0 -ctv q8_0`) para contextos de 16K o para liberar VRAM compartida con navegador e IDE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor-16G-MXFP4 (esta ficha) | 26B totales / 4B activos (MoE) | 8K verificado | MATH-500 88 % SymPy, HumanEval 96 %, 150,28 tok/s @ 8K en RTX 5080 | Apache 2.0 en metadatos (enlace a licencia Gemma 4) | GGUF en Hugging Face |
| Unsloth UD-IQ4_NL (variante del mismo base) | 26B / 4B activos | no disponible | MATH-500 5 puntos porcentuales por debajo en estricto según el autor | no disponible | GGUF |
| `Qtensor/gemma-4-26b-a4b-it-qtensor` (v0.04 nativo PyTorch/Triton) | 26B / 4B activos | no disponible | Empata con esta variante en MATH-500 según el autor | no disponible | Pesos PyTorch |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26B / 4B activos | no disponible | No disponible en la información proporcionada | Licencia Gemma 4 de Google | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros ajenos a la serie Gemma 4 en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor en una única GPU (RTX 5080, Windows WDDM) y un cohorte reducido (100 problemas MATH-500, 50 HumanEval, 5 prompts CoT); no hay validación independiente.
- La licencia presenta ambigüedad: los metadatos declaran Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia comunitaria sobre estabilidad y calidad.
- El contexto verificado es de 8K; el comportamiento más allá de 8K no está documentado en la información disponible.
- En Ollama no se soporta entrada de imagen con el proyector `mmproj-Q8_0.gguf`; la visión requiere llama.cpp o LM Studio.
- En Windows con GPU de 16 GB, el ajuste por defecto `--fit on` desborda 3 capas MoE parciales a RAM de host y reduce el throughput de 150,28 a 117,93 tok/s; requiere `-ngl 99 --fit off` para el modo 100 % GPU.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación.
- Al ser una cuantización mixta agresiva (`MXFP4 + IQ3_S`), puede degradar tareas distintas de las evaluadas (matemáticas y código Python) respecto al modelo base en bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia enlazada por el autor: https://ai.google.dev/gemma/docs/gemma_4_license
- Colección QTensor — Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Variante nativa PyTorch/Triton v0.04: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Dataset de trazas de benchmarks: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
