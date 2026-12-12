# tesseract-rat/RAT_100M_tessa-sft-v2_111k_1k_prerelease

## Resumen

RAT 100M Tessa SFT v2 es un checkpoint experimental de chat publicado por el usuario tesseract-rat dentro del proyecto Tesseract-1 / WereRAT. Se trata de un modelo estudiante de aproximadamente 104,7 millones de parametros que parte de un entrenamiento base de 111.000 pasos (unos 393 millones de tokens) y anade 1.000 pasos de ajuste supervisado (SFT) sobre el corpus v2 con una mezcla de instrucciones del 2,34% (everyday, Compassion, UltraChat y OpenOrca). El resultado es un modelo conversacional de investigacion, no un producto listo para produccion.

La arquitectura es poco convencional: no es un transformer clasico, sino un tronco RAT (recurrente con atencion) de nivel 1 con estado complejo, 9 capas, dimension 768 compleja, 48 cabezas y bloque de 2.048 tokens. Reutiliza el embedding y la cabeza de salida de SmolLM2-135M (tokenizer BPE de 49.152 tokens) unidos mediante un "bridge" real. Mantiene un estado recurrente fijo de aproximadamente 0,84 MiB y no usa cache KV, lo que lo hace singular frente a los transformers habituales.

Es relevante ahora por dos motivos: primero, porque explora una via alternativa a la atencion cuadratica con estado recurrente fijo, y segundo, porque publica pesos en GGUF (Q4_0, Q8_0, F16) con plantilla de chat embebida, lo que permite probarlo en hardware modesto. Aun asi, el propio autor lo etiqueta como research preview subentrenado, propenso a alucinaciones y sin filtro de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tesseract (WereRAT): tronco RAT complejo de nivel 1, 9 capas, 768 complejo, 48 cabezas, bloque 2048 |
| Parametros totales | 104.732.928 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenado); contextos mayores no validados |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 (GGUF); export PyTorch en .pt |
| Idiomas soportados | en (ingles) |
| Licencia | tessa-research-preview (license: other) |
| Formato de pesos | safetensors, GGUF, PyTorch .pt |

## Arquitectura y entrenamiento

El modelo sigue la familia `tesseract`, una implementacion WereRAT con un tronco RAT (recurrent attention) de nivel 1 que opera sobre estado complejo: 9 capas, dimension 768 compleja, 48 cabezas y bloque de 2.048 tokens. Sobre ese tronco se monta un embedding prestado de SmolLM2-135M y una cabeza de salida atada, conectados mediante un "bridge" real. El estado recurrente es fijo (~0,84 MiB) y no hay cache KV, por lo que el coste de memoria no crece con la longitud de la secuencia. Las matrices del bridge se mantienen en F16 y `attn_gamma` en F32 por ser las partes sensibles a la precision.

El entrenamiento parte de un checkpoint base de 111.000 pasos (~393 millones de tokens) y aplica 1.000 pasos de SFT sobre el corpus v2 mas una mezcla de instrucciones del 2,34%. Se usaron learning rate 2e-5, warmup de 100 pasos y solo se entrenaron las partes E/H (embedding y cabeza). La perdida final de entrenamiento fue 4,175 y la cross-entropy de validacion 4,475. Segun el autor, el modelo esta subentrenado (aproximadamente el 2% del corpus de SFT), lo que explica sus deficiencias. La plantilla de chat es ChatML orientada a objetos: `other` para el usuario, `self` para Tessa y sin prompt de sistema.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat ChatML orientado a objetos.
- Razonamiento basico y respuesta a instrucciones sencillas, aunque sin garantias de seguimiento fiable.
- Soporte de plantilla de chat embebida en los GGUF (campo `tokenizer.chat_template`).
- Inferencia con estado recurrente fijo, sin cache KV, lo que simplifica el despliegue en secuencia unica.
- Capacidades multilingues: limitadas al ingles.
- No se documentan tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre arquitecturas recurrentes con atencion: sirve como banco de pruebas para comparar el tronco RAT frente a transformers de tamano similar en tareas de lenguaje controladas.
- Experimentos de destilacion: al reutilizar embedding y cabeza de SmolLM2-135M, permite estudiar transferencia entre arquitecturas con vocabulario compartido.
- Pruebas de despliegue en llama.cpp: los GGUF y la plantilla embebida facilitan validar el fork `tesseract` en entornos de desarrollo.
- Prototipado de chatbots de juguete: util para demos internas donde el objetivo es evaluar el comportamiento conversacional, no la precision.
- Evaluacion de cuantizacion: la politica Q4_0/Q8_0/F16 con bridge en F16 permite medir el impacto de la precision en un modelo pequeno.
- Docencia y divulgacion: ejemplo accesible (menos de 1 GB en Q4_0) para explicar estado recurrente, bridges y plantillas de chat.
- Pruebas de inferencia en hardware de gama baja: su tamano reducido permite ejecutarlo en CPU o GPUs modestas para experimentos de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida de entrenamiento (4,175) y cross-entropy de validacion (4,475), sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 80 MB en Q4_0, 116 MB en Q8_0 y 212 MB en F16 (tamanos de archivo GGUF); el export PyTorch .pt ocupa unos 419 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien cabe en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1060 en adelante, RTX 3060, RTX 4090, etc.), e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: llama.cpp mediante el fork `ml-lab/llama.cpp` (arquitectura `tesseract`), con `llama-cli` y `llama-server`; el servidor requiere `-np 1` por ser un RAT de secuencia unica. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAT 100M Tessa SFT v2 | 104,7 M | 2.048 | RAT complejo (tesseract) | tessa-research-preview | Hugging Face, GGUF + .pt |
| SmolLM2-135M | 135 M | 8.192 (segun model card publica) | Transformer | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 | Transformer | Apache 2.0 | Hugging Face |

La comparacion con SmolLM2-135M es la mas directa por el origen compartido del tokenizer y del embedding. RAT 100M ofrece un contexto mucho menor (2.048 frente a 8.192 tokens) y una licencia restrictiva, mientras que SmolLM2-135M es Apache 2.0. Frente a Qwen2.5-0.5B, el modelo de tesseract-rat es mas pequeno pero carece de garantias de instruccion y de soporte multilingue. Los datos de rendimiento de los tres modelos no son directamente comparables al no haber benchmarks publicados para el modelo RAT.

## Limitaciones y advertencias

- Subentrenado: segun el autor, solo se ha cubierto aproximadamente el 2% del corpus de SFT, lo que provoca fugas de tokens especiales, alucinaciones y repeticiones.
- Contexto limitado a 2.048 tokens; el comportamiento con contextos mayores no esta validado.
- Sin filtro de seguridad ni garantias de seguimiento de instrucciones; no debe usarse como oraculo ni en produccion.
- Solo soporta ingles.
- Licencia `tessa-research-preview` con terminos de redistribucion no definitivos; es necesario contactar con el propietario antes de replicar o usar comercialmente.
- Requiere un fork especifico de llama.cpp (arquitectura `tesseract`); no funciona con llama.cpp upstream estandar ni con otras herramientas habituales.
- Inferencia limitada a secuencia unica (`-np 1` en llama-server), lo que restringe el despliegue concurrente.
- Riesgo elevado de sesgos y alucinaciones por el tamano reducido y la falta de alineacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesseract-rat/RAT_100M_tessa-sft-v2_111k_1k_prerelease
- Checkpoint base: https://huggingface.co/tesseract-rat/RAT_100M_base_111k_prerelease
- Coleccion de previews: https://huggingface.co/collections/tesseract-rat/preview
- Fork de llama.cpp (motor): https://git.pvlb.dev/ml-lab/llama.cpp
- Pipeline Tesseract: https://git.pvlb.dev/ml-lab/tesseract
- App Android: https://git.pvlb.dev/android/tesseract
