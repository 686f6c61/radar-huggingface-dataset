# Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF

## Resumen

`Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF` es una cuantización GGUF de tipo mixto por sensibilidad (`MXFP4 + IQ3_S + Q8_0`) del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por QTensor (Trent Ian Parsons, Launceston, Australia). La variante se denomina `QTensor-16G-MXFP4` y ocupa 12,5412 GiB en disco, más un proyector de visión `mmproj-Q8_0.gguf` de 0,7510 GiB, con el objetivo declarado de ejecutar el modelo MoE de 25.233.142.046 parámetros totales al 100 % en GPU en tarjetas de consumo con 16 GB de VRAM (llama.cpp, LM Studio, Ollama).

El modelo resuelve un problema concreto: servir un MoE multimodal de ~25 B en un presupuesto de 16 GB sin recurrir a offload de capas MoE a CPU, manteniendo visión activada y contextos de 8K con KV cache en precisión por defecto. El autor reporta en una RTX 5080 (16 GB, Windows WDDM) 150,28 tok/s a 8K con `-ngl 99 --fit off` (14,418 GiB pico) y 117,93 tok/s a 8K con `--fit on` (13,912 GiB pico, con 3 capas MoE parciales en CPU).

Es relevante ahora por su enfoque *training-free* (sin reentrenamiento) de asignar precisión por capa/tensor en lugar de aplicar un único tipo de cuantización global, y por incluir trazas de benchmark por problema en un dataset público separado. La cuantización mantiene el pipeline `image-text-to-text` del modelo base y declara licencia Apache 2.0 en los metadatos del Hub, enlazando además al documento de licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) multimodal con vision; 31 capas y proyectores de imagen (según el autor: 31/31 capas en GPU) |
| Parametros totales | 25.233.142.046 (25,23 B) |
| Parametros activos | no disponible (el nombre indica A4B: ~4 B activos, no confirmado numéricamente en la información) |
| Longitud de contexto | No especificada en la model card; benchmarks y pruebas realizadas a 8K y 4K CoT |
| Tipos de cuantizacion | GGUF mixto por sensibilidad: MXFP4 + IQ3_S + Q8_0 (`QTensor-16G-MXFP4`); proyector de visión en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 en el Hub; enlace a la licencia oficial de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`) |
| Formato de pesos | GGUF (`gemma-4-26B-A4B-it-QTensor-16G-MXFP4.gguf`, 12,5412 GiB) + `mmproj-Q8_0.gguf` (0,7510 GiB) |

Datos adicionales del repo: tamaño del repositorio 14,3 GB, 4.017 descargas, 3 likes, creado el 15 de diciembre de 2026, actualizado el 28 de diciembre de 2026. Modelo base fijado al SHA `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`.

## Arquitectura y entrenamiento

La ficha se refiere a una cuantización, no a un entrenamiento nuevo. El modelo subyacente `google/gemma-4-26B-A4B-it` es un Mixto de Expertos (MoE) con módulo de visión, indicado por el tag `vision`, el pipeline `image-text-to-text` y la necesidad de un `mmproj-Q8_0.gguf` para procesar imágenes. La cuantización se construye sin reentrenamiento (*training-free* y *zero-retraining*) mediante asignación de precisión por sensibilidad: MXFP4, IQ3_S y Q8_0 aplicados de forma mixta a distintos tensores del mismo fichero GGUF, con el proyector de visión cuantizado aparte a Q8_0.

No hay información disponible en la model card sobre número de tokens de entrenamiento del modelo base, composición del dataset, procesos de RLHF/DPO, ni innovaciones de arquitectura internas (atención lineal, decodificación especulativa, etc.). Lo único verificable en el entrenamiento de la cuantización es la evaluación determinista usada para validarla: `do_sample=False`, `temperature=0.0`, `top_k=1`, `seed=42`, `enable_thinking=False` y verificación de paridad 1:1 en los IDs de entrada tras `/tokenize` (216/216 problemas, sin `<bos>` duplicado).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (el autor reporta 4/5 en pruebas de cadena de pensamiento de 4K, sin bucles de repetición ni NaNs).
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con entrada visual mediante `mmproj-Q8_0.gguf`.
- Generación de código: 48/50 (96 %) en HumanEval en la cohorte determinista del autor.
- Matemáticas: 82 % estricto y 88 % con verificación SimPy en MATH-500 (niveles 3-5, 100 problemas, `max_new_tokens=2048`).
- Razonamiento en cadena de pensamiento con la opción `enable_thinking` del modelo base (las pruebas publicadas la desactivan).
- Integración en llama.cpp (`llama-server`), LM Studio y Ollama; compatibilidad con servidores OpenAI-compatible (tag `endpoints_compatible`).
- Soporte multilingüe: no disponible (idiomas no declarados en la card).
- Tool calling / function calling y capacidad de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente en escritorio local con 16 GB de VRAM: usando llama.cpp o LM Studio con el GGUF de 12,54 GiB y el `mmproj-Q8_0`, se obtiene un MoE de 25 B al 100 % en GPU, útil para entornos donde no se puede enviar datos a la nube.
- Análisis de capturas y diagramas junto a consultas en texto: las peticiones `image-text-to-text` permiten describir o razonar sobre imágenes con el proyector de visión Q8_0; el autor reporta 100 % GPU-resident con visión activada.
- Programación asistida en Python: el 48/50 en HumanEval indica utilidad para autocompletado y resolución de problemas de código mediante `llama-server` con API compatible OpenAI, integrándolo en IDEs o scripts locales.
- Resolución de problemas matemáticos de competición: la puntuación 82 % estricta / 88 % SymPy en MATH-500 (niveles 3-5) lo hace apto para asistencia en tutoría y comprobación de cálculos en local.
- Procesos con contexto medio (8K): los prompts largos de 8K están medidos con KV cache `f16`/`bf16` por defecto, aptos para documentos extensos o conversaciones multi-turno dentro de ese límite.
- Despliegue en estaciones de trabajo sin servidor de inferencia dedicado: la ejecución vía Ollama (`ollama run hf.co/Qtensor/...`) permite levantar la inferencia en `localhost:11434` con un único comando, aunque para multimodal hay que usar llama.cpp o LM Studio.
- Evaluación y reproducción de resultados: el dataset `Qtensor/gemma-4-edge-benchmarks` contiene trazas Parquet por problema de las cohortes de MATH-500, HumanEval y CoT de 4K, útil para auditar las cifras antes de adoptar el modelo en producción.

## Benchmarks y rendimiento

Resultados reportados por el autor en RTX 5080 (16 GB, Windows WDDM, llama.cpp CUDA 13.5), cohorte determinista (100 problemas MATH-500 niveles 3-5, 50 HumanEval, 5 prompts CoT de 4K, decodificación greedy, sin *thinking*):

| Variante | Runtime y visión | Disco (GiB) | GPU estática (GiB) | Pico 8K GPU (GiB) | RAM host (GiB) | 512 / 8K (tok/s) | MATH-500 estricto / SymPy | HumanEval (50) | CoT 4K |
|---|---|---|---|---|---|---|---|---|---|
| `QTensor-16G-MXFP4` (`-ngl 99 --fit off`) | llama.cpp CUDA 13.5, `mmproj-Q8_0`, 100 % GPU | 12,54 + 0,75 | 14,308 | 14,418 | 0,596 (0 capas MoE en CPU) | 163,57 / 150,28 | 82 % / 88 % | 96 % (48/50) | 4/5 (0 bucles/NaN) |
| `QTensor-16G-MXFP4` (`--fit on`, defecto) | llama.cpp CUDA 13.5, `mmproj-Q8_0`, 3 capas MoE parciales en CPU | 12,54 + 0,75 | 13,791 | 13,912 (14,011 CoT) | 1,165 | 121,87 / 117,93 | 82 % / 88 % | 96 % (48/50) | 4/5 (0 bucles/NaN) |

El autor señala que la precisión SymPy de 88 % supone +5 % respecto a Unsloth `UD-IQ4_NL` y empata con el build nativo de PyTorch `v0.04` de QTensor. La model card proporcionada está truncada antes de la fila de la variante solo texto, por lo que no hay datos adicionales disponibles. No se reportan MMLU, GSM8K ni comparaciones con cuantizaciones oficiales de Google.

## Requisitos de hardware

- VRAM para 8K con visión y KV cache por defecto: 14,418 GiB pico en configuración 100 % GPU (`-ngl 99 --fit off`) u 13,912 GiB con `--fit on` (15,0 GiB aproximados reservando headroom WDDM).
- VRAM en disco/carga: pesos de 12,5412 GiB (LLM) + 0,7510 GiB (`mmproj`), 14,308 GiB estáticos en GPU con la configuración `-ngl 99 --fit off`.
- GPU de referencia del autor: RTX 5080 de 16 GB; no se han medido otras tarjetas en la información disponible.
- Cabe en GPU de consumo de 16 GB (potencialmente en modelos equivalentes de 16 GB); para contextos de 16K o más el autor recomienda `--fit-target 512` o KV cache cuantizada `-ctk q8_0 -ctv q8_0`.
- Despliegue: llama.cpp (`llama-server -m ... --mmproj mmproj-Q8_0.gguf -c 8192 --jinja`), LM Studio (offload máximo 31/31 capas, `flash_attn` recomendado) y Ollama (texto; para visión hay que usar llama.cpp o LM Studio).
- Throughput medido: 163,57 tok/s a 512 y 150,28 tok/s a 8K en RTX 5080 con 100 % GPU; 121,87 / 117,93 tok/s con `--fit on`.
- No se han publicado estimaciones para A100, H100 u otras GPUs de datacenter (no disponible).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado en la info | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF` (`QTensor-16G-MXFP4`) | 25,23 B totales, MoE (~4 B activos según nombre) | no especificado (pruebas a 8K) | MATH-500 82 % estricto / 88 % SymPy; HumanEval 48/50; 150,28 tok/s @ 8K en RTX 5080 | Apache 2.0 (Hub, con enlace a licencia Gemma 4) | GGUF + mmproj Q8_0 |
| `Qtensor/gemma-4-26b-a4b-it-qtensor` (v0.04) | 25,23 B (mismo base) | no disponible | Empata en MATH-500 (88 % SymPy) según el autor | no disponible en la info | PyTorch/Triton |
| `google/gemma-4-26B-A4B-it` (base) | 25,23 B (mismo) | no disponible | No se reportan cifras en la info | Licencia de Gemma 4 | Pesos originales |
| Unsloth `UD-IQ4_NL` (cuantización del mismo base) | 25,23 B | no disponible | 5 puntos porcentuales por debajo en MATH-500 SymPy según el autor | no disponible en la info | GGUF |

Solo se dispone de comparaciones con variantes del mismo modelo base; no hay datos de modelos de otras familias equivalentes.

## Limitaciones y advertencias

- Las cifras de benchmark son del propio autor, en una única GPU (RTX 5080, Windows WDDM), con cohortes pequeñas (100 problemas MATH-500, 50 HumanEval, 5 prompts CoT de 4K), por lo que su representatividad estadística es limitada.
- La model card enlaza la licencia de Gemma 4 de Google mientras el campo de licencia del Hub declara Apache 2.0: conviene verificar las condiciones reales del modelo base antes de uso comercial.
- La información de la card está truncada; faltan detalles de la variante solo texto y de la arquitectura interna del modelo base.
- No se declaran idiomas soportados ni sesgos conocidos.
- La ventana de contexto no se publica: los requisitos de VRAM están medidos a 8K y no se garantiza estabilidad a 16K o más sin ajustes de KV cache o de `--fit-target`.
- En Windows, la configuración por defecto `--fit on` provoca descarga parcial de 3 capas MoE a CPU (0,5825 GiB) y reduce el rendimiento; es necesario `-ngl 99 --fit off` para el máximo rendimiento a costa de mayor consumo de VRAM.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan mediciones específicas de tasas de alucinación.
- Ollama no procesa la entrada visual con `mmproj`; para multimodal se requiere llama.cpp o LM Studio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Colección QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Variante PyTorch/Triton v0.04: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor
- Dataset de benchmarks por problema: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Fichero GGUF principal: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF/blob/main/gemma-4-26B-A4B-it-QTensor-16G-MXFP4.gguf
- Proyector de visión: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF/resolve/main/mmproj-Q8_0.gguf
