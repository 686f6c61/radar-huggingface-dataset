# tesseract-rat/RAT_100M_tessa-sft-v2_111k_600_prerelease

## Resumen

RAT_100M_tessa-sft-v2_111k_600_prerelease es un checkpoint experimental de chat del estudiante WereRAT, parte del proyecto Tesseract-1 desarrollado por tesseract-rat. Se trata de un modelo de aproximadamente 104,7 millones de parametros construido sobre una arquitectura propietaria denominada `tesseract`, que combina un tronco RAT (Recurrent Attention Transformer) complejo de nivel 1 con 9 capas, dimension 768 en numeros complejos y 48 cabezas, junto con el embedding y la cabeza atada de SmolLM2-135M conectados mediante un puente real.

El modelo parte de un paso base de 111.000 (393.134.080 tokens de entrenamiento) al que se anadieron 600 pasos de SFT con una mezcla de instrucciones del 2,34% (everyday, Compassion, UltraChat y OpenOrca). Su relevancia es fundamentalmente de investigacion: explora una arquitectura recurrente con estado fijo y sin KV cache, lo que reduce el coste de memoria en contextos largos frente a transformers clasicos.

Es un preview de investigacion sin filtro de seguridad, infraentrenado y no apto para produccion. Requiere un fork especifico de llama.cpp (`ml-lab/llama.cpp`) porque la arquitectura `tesseract` no es compatible con llama.cpp estandar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `tesseract` (WereRAT): tronco RAT complejo de nivel 1 (9 capas, 768 complejo, 48 cabezas, bloque 2048), estado recurrente fijo, sin KV cache |
| Parametros totales | 104.732.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenado a esa longitud; contextos mayores sin validar) |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 (GGUF); exportacion PyTorch de inferencia (.pt) |
| Idiomas soportados | ingles (en) |
| Licencia | tessa-research-preview (license: other) |
| Formato de pesos | GGUF (Q4_0, Q8_0, F16), PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `tesseract`, una variante WereRAT con un tronco RAT (Recurrent Attention Transformer) de nivel 1 en numeros complejos: 9 capas, dimension 768 compleja, 48 cabezas y bloque de 2.048. Utiliza el embedding y la cabeza atada de SmolLM2-135M conectados mediante un puente real, con estado recurrente fijo y sin KV cache. El tokenizador es el BPE de SmolLM2 y la plantilla de chat es ChatML con roles `other`/`self`, sin prompt de sistema.

El entrenamiento consta de un paso base de 111.000 (393.134.080 tokens) seguido de 600 pasos de SFT con una mezcla de instrucciones del 2,34% (everyday, Compassion, UltraChat, OpenOrca). La loss de entrenamiento y la cross-entropy de validacion no estan registradas en el checkpoint. La politica de cuantizacion mantiene el tronco en Q4_0/Q8_0/F16, las matrices del puente en F16 y `attn_gamma` en F32; todos los GGUF incluyen la plantilla de chat y pasaron la comprobacion de paridad con PyTorch (`max_abs < 1e-4`, argmax identico).

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML (roles `other`/`self`).
- Capacidad de chat multi-turno dentro de la ventana de 2.048 tokens.
- Razonamiento y seguimiento de instrucciones limitados: es un preview infraentrenado sin garantias de instruction-following.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Ejecucion con estado recurrente fijo, lo que permite inferencia sin KV cache en el motor `ml-lab/llama.cpp`.

## Casos de uso

- Investigacion de arquitecturas recurrentes: el modelo sirve como banco de pruebas para estudiar el comportamiento de troncos RAT complejos con estado fijo y sin KV cache frente a transformers clasicos en tareas de chat.
- Experimentos academicos de SFT: al ser un checkpoint con 600 pasos de SFT sobre una base conocida, permite analizar el efecto de mezclas de instrucciones pequenas (2,34%) en modelos de ~100M.
- Desarrollo y validacion del motor `ml-lab/llama.cpp`: util para probar la implementacion de la arquitectura `tesseract`, la conversion `tardits2gguf` y la paridad numerica entre PyTorch y GGUF.
- Pruebas de cuantizacion en arquitecturas no estandar: los GGUF Q4_0/Q8_0/F16 con puente en F16 y `attn_gamma` en F32 permiten evaluar el impacto de la cuantizacion en un tronco complejo.
- Prototipado de aplicaciones Android: el proyecto incluye una app Android (`git.pvlb.dev/android/tesseract`) pensada para ejecutar el modelo en dispositivo.
- Evaluacion de riesgos y alucinacion en modelos pequenos: util como caso de estudio de fugas de tokens especiales, repeticion y bucles en modelos infraentrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_0 (78,7 MB de pesos), aproximadamente 116 MB en Q8_0 y 212 MB en F16, mas el estado recurrente fijo (sin KV cache).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU y en GPUs integradas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer (RTX 4090, RTX 3060, incluso GPUs integradas) y tambien en CPU.
- Opciones de despliegue: exclusivamente el fork `ml-lab/llama.cpp` (arquitectura `tesseract`), con `llama-cli` y `llama-server`. `llama-server` requiere `-np 1` (secuencia unica RAT). llama.cpp estandar, Ollama y LM Studio no cargan el modelo. Exportacion PyTorch `.pt` para inferencia con el pipeline `ml-lab/tesseract`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAT_100M_tessa-sft-v2_111k_600_prerelease | 104,7M | 2.048 | tesseract (RAT complejo, sin KV cache) | tessa-research-preview | Hugging Face (GGUF + .pt) |
| SmolLM2-135M | 135M | 2.048 | Transformer | Apache 2.0 | Hugging Face (ampliamente soportado) |
| Qwen2.5-0.5B | 0,5B | 32.768 | Transformer | Apache 2.0 | Hugging Face (ampliamente soportado) |

El modelo comparte tokenizador y embedding con SmolLM2-135M, pero su tronco RAT complejo y la ausencia de KV cache lo diferencian de los transformers convencionales. Frente a SmolLM2-135M y Qwen2.5-0.5B, el RAT_100M es un preview de investigacion sin benchmarks publicados y con soporte de runtime restringido al fork de llama.cpp.

## Limitaciones y advertencias

- Preview infraentrenado: se esperan fugas de tokens especiales, alucinaciones, repeticion y bucles.
- Bloque de entrenamiento de 2.048 tokens; el comportamiento en contextos mas largos no esta validado.
- Sin filtro de seguridad y sin garantias de seguimiento de instrucciones; no debe usarse como oraculo ni en produccion.
- Solo ingles; no hay soporte multilingue.
- Licencia `tessa-research-preview` con terminos de redistribucion no definitivos: contactar con el propietario antes de replicar o usar comercialmente.
- Incompatible con llama.cpp estandar, Ollama y LM Studio; requiere el fork `ml-lab/llama.cpp`.
- `llama-server` solo admite `-np 1` (secuencia unica RAT).
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tesseract-rat/RAT_100M_tessa-sft-v2_111k_600_prerelease
- Modelo base: https://huggingface.co/tesseract-rat/RAT_100M_base_111k_prerelease
- Motor (fork llama.cpp): https://git.pvlb.dev/ml-lab/llama.cpp
- Pipeline Tesseract: https://git.pvlb.dev/ml-lab/tesseract
- App Android: https://git.pvlb.dev/android/tesseract
- Coleccion de previews: https://huggingface.co/collections/tesseract-rat/preview
