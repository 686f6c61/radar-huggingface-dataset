# nepalgetonline/ngo-nepali-edge-1.7b

## Resumen

`ngo-nepali-edge-1.7b` es un ajuste fino mediante LoRA del modelo base Qwen3-1.7B, desarrollado por nepalgetonline, orientado a tareas de escritura empresarial en nepalí (devanagari) con registro de cortesía. No es un chatbot generalista: es un especialista acotado a cuatro tareas concretas (transliteración de romanizado a devanagari formal, reescritura de nepalí informal o traducido automáticamente a nepalí comercial respetuoso, traducción EN↔NE con glosario fijado y pulido de mensajes cortos de tienda, WhatsApp o web). El objetivo declarado es ejecutarse en un teléfono Android de gama baja, y el autor aporta mediciones reales sobre un Redmi con MediaTek Helio G85 y 3,59 GiB de RAM.

El modelo tiene 1.720.574.976 parámetros y se distribuye en varios formatos: safetensors en bf16 (3,2 GB), un adaptador LoRA (r=32, α=64, 133 MB), GGUF Q4_K_M con calibración imatrix en nepalí (1,03 GiB), GGUF Q8_0 (1,7 GB) y variantes MLX de 4 y 8 bits para Apple Silicon. La licencia es Apache 2.0 y los idiomas soportados son nepalí e inglés.

Su relevancia radica en dos factores: por un lado, demuestra que un modelo de 1,7B puede superar a alternativas de mayor tamaño en métricas específicas de dominio (glosario, pureza de escritura) cuando se entrena con datos y objetivos bien delimitados; por otro, cuantifica el rendimiento real en hardware de consumo muy limitado, con cifras de throughput y RAM pico que permiten decidir si es viable en producción móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA sobre Qwen/Qwen3-1.7B |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, GGUF Q4_K_M (con imatrix nepalí), GGUF Q8_0, MLX 4-bit, MLX 8-bit, LoRA adapter |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged bf16), safetensors LoRA, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y se entrena como ajuste fino LoRA con rango 32 y alpha 64, cuyo mejor checkpoint se publica como adaptador separado además de la versión fusionada en bf16. Los datos de entrenamiento provienen de los conjuntos CohereLabs/aya_dataset y Saugatkafley/Nepali-Roman-Transliteration, según los metadatos del repositorio. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura sino en el proceso de cuantización y evaluación: el GGUF Q4_K_M se calibra con una matriz de importancia (imatrix) específica para nepalí, lo que según el autor mantiene el rendimiento del 4 bits a la altura del bf16 en glosario, cortesía y limpieza de salida, mientras que la variante MLX 4-bit sin calibrar pierde 11,01 puntos porcentuales en glosario. El formato de prompt es fijo: sin system prompt, instrucción y texto en un único turno de usuario separados por una línea en blanco, con el modo de razonamiento desactivado (etiquetas think desactivadas).

## Capacidades

- Transliteración de nepalí romanizado a devanagari formal con registro de cortesía (तपाईं).
- Reescritura de nepalí informal o traducido automáticamente a nepalí comercial respetuoso, eliminando palabras de origen hindi y aplicando grafías estándar.
- Traducción inglés-nepalí y nepalí-inglés con glosario fijado (por ejemplo, फाराम en lugar de फर्म, भुक्तानी en lugar de पेमेन्ट).
- Pulido de mensajes cortos de tienda, WhatsApp y web manteniendo el significado y el tono cálido y respetuoso.
- Conservación de nombres de marca (eSewa, Khalti, WhatsApp) en escritura latina.
- Generación de texto en nepalí e inglés; no se documentan capacidades de código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni de razonamiento multi-paso; el modelo se describe explícitamente como especialista acotado, no como chatbot general.

## Casos de uso

- Atención al cliente por WhatsApp en nepalí: el modelo convierte mensajes romanizados o informales de clientes en respuestas comerciales pulidas con registro de cortesía, adecuado porque su entrenamiento se centra exactamente en ese par de transformaciones y funciona en un móvil de gama baja con 1,61 GiB de RAM pico.
- Traducción de materiales comerciales EN→NE con terminología consistente: útil para fichas de producto, correos y páginas web donde el glosario fijado evita inconsistencias terminológicas entre documentos.
- Normalización de catálogos de tienda: pulido de descripciones cortas y mensajes promocionales manteniendo el significado, con salida en devanagari correcto y pureza de escritura del 98,72 % en la variante Q4_K_M.
- Asistencia sin conexión en dispositivos Android: al caber en 1,03 GiB y ejecutarse en llama.cpp sobre arm64-v8a a 8,11 tok/s con 6 hilos, sirve para apps de comercio o mensajería que operan en redes intermitentes.
- Preprocesado de datos para pipelines NLP en nepalí: la transliteración romanizado→devanagari y la limpieza de texto traducido automáticamente pueden usarse como paso previo a otros modelos o índices de búsqueda.
- Despliegue en Apple Silicon para edición de textos: la variante MLX 8-bit (1,7 GB, 234,9 tok/s en un M5 Max) permite integrar el pulido de mensajes en herramientas de escritorio sin depender de la nube.
- Generación de respuestas plantilla para pequeños comercios: mensajes breves de confirmación de pedido, agradecimiento o aviso, donde la latencia de aproximadamente 1,30 palabras nepalíes por segundo en móvil es suficiente para textos cortos.

## Benchmarks y rendimiento

Resultados sobre un benchmark interno de 250 prompts de negocio en nepalí, decodificación greedy, sin modo de razonamiento y con el mismo scorer determinista para todos los modelos:

| Modelo | Tamano | Glosario (%) | Cortesia (%) | Limpieza (%) | Pureza de escritura (%) | chrF++ | BLEU | Exact match (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen/Qwen3-1.7B (bf16) | 3,2 GB | 19,27 | 68,54 | 88,80 | 92,34 | 24,50 | 4,63 | 1,20 |
| himalaya-ai/himalayagpt-0.5b-it | 0,3 GB | 30,28 | 33,33 | 74,80 | 74,04 | 21,37 | 3,80 | 2,40 |
| himalaya-ai/himalaya-gemma-4-e2b-it (Q4_K_M) | 3,43 GB | 55,05 | 91,55 | 99,60 | 97,45 | 54,25 | 25,21 | 6,40 |
| ngo-nepali-edge-1.7b (bf16) | 3,2 GB | 81,65 | 89,20 | 95,20 | 98,30 | 53,05 | 28,70 | 5,60 |
| ngo-nepali-edge-1.7b (GGUF Q4_K_M) | 1,03 GiB | 81,65 | 89,20 | 95,20 | 98,72 | 52,87 | 27,73 | 5,20 |
| ngo-nepali-edge-1.7b (MLX 8-bit) | 1,7 GB | 81,65 | 87,79 | 95,20 | 98,30 | 53,02 | 28,80 | 5,60 |
| ngo-nepali-edge-1.7b (MLX 4-bit) | 948 MB | 70,64 | 88,73 | 94,80 | 97,02 | 49,58 | 25,48 | 5,20 |

Rendimiento medido en un Redmi 2606FRN72Y (MediaTek Helio G85, 8 núcleos ARM, 3,59 GiB de RAM, Android 17) con llama-bench para arm64-v8a, solo CPU, modelo Q4_K_M:

| Hilos | Prompt pp64 (tok/s) | Prompt pp128 (tok/s) | Generacion tg64 (tok/s) | RAM pico |
|---:|---:|---:|---:|---:|
| 2 | 11,14 ± 1,39 | 12,86 ± 0,23 | 5,66 ± 0,27 | no disponible |
| 4 | 20,37 ± 0,17 | 21,15 ± 0,04 | 7,23 ± 0,08 | 1,61 GiB |
| 6 | 28,06 ± 0,56 | 28,81 ± 0,70 | 8,11 ± 0,09 | aprox. 1,61 GiB |

Una generación en vivo en el teléfono con 4 hilos alcanzó 6,30 tok/s sin errores de memoria. El tokenizador de Qwen3 consume aproximadamente un token por carácter devanagari (6,262 tokens por palabra nepalí en el benchmark del autor, frente a 2,327 de Gemma 4), lo que a 8,11 tok/s equivale a unas 1,30 palabras nepalíes por segundo. En Apple M5 Max, las pruebas de humo registran 278,0 tok/s para GGUF Q4_K_M, 212,3 tok/s para GGUF Q8_0, 375,3 tok/s para MLX 4-bit (1,135 GB de RAM pico) y 234,9 tok/s para MLX 8-bit.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 3,2 GB de pesos, más overhead de activaciones y caché KV; requiere GPU con al menos 6-8 GB de VRAM para contexto moderado (estimación, no publicada por el autor).
- GGUF Q4_K_M: 1,03 GiB de pesos; medido en un dispositivo con 3,59 GiB de RAM total y 1,61 GiB de pico durante la generación.
- GGUF Q8_0: 1,7 GB; MLX 4-bit: 948 MB; MLX 8-bit: 1,7 GB.
- Cabe en GPU de consumo: una RTX 4090 o RTX 3060 de 12 GB ejecuta sin problema las variantes cuantizadas; en GPUs de 8 GB también es viable en Q4_K_M o Q8_0.
- Despliegue: llama.cpp (probado con la build b8680), mlx-lm en Apple Silicon, Transformers con safetensors, y text-generation-inference según los tags del repositorio. Ollama y vLLM no se mencionan explícitamente en la información disponible, aunque el formato GGUF es compatible con el primero.
- Latencia y throughput: en móvil ARM de gama baja, 8,11 tok/s de generación y 28,81 tok/s de prompt con 6 hilos; en Apple M5 Max, entre 212 y 375 tok/s según formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Glosario (%) | chrF++ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| ngo-nepali-edge-1.7b | 1,72B | no disponible | 81,65 | 53,05 | Apache 2.0 | Hugging Face, GGUF, MLX, LoRA |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible | 19,27 | 24,50 | Apache 2.0 | Hugging Face |
| himalaya-ai/himalayagpt-0.5b-it | 0,5B | no disponible | 30,28 | 21,37 | no disponible | Hugging Face; su GGUF no carga en llama.cpp b8680 |
| himalaya-ai/himalaya-gemma-4-e2b-it | no disponible | no disponible | 55,05 | 54,25 | no disponible | Hugging Face, GGUF Q4_K_M |

Frente a su base, el ajuste aporta +62,38 puntos en glosario, +20,66 en cortesía, +28,55 en chrF++ y +24,07 en BLEU. Frente a himalayagpt-0.5b-it, la variante Q4_K_M lidera en todas las métricas (+51,37 en glosario, +55,87 en cortesía, +31,50 en chrF++). Frente a himalaya-gemma-4-e2b-it, con un archivo 3,4 veces mayor, el resultado es mixto: gana en glosario (+26,60), pureza de escritura y BLEU, pero pierde en cortesía, limpieza, chrF++ y exact match.

## Limitaciones y advertencias

- Es un especialista acotado a cuatro tareas; no debe usarse como chatbot general ni para dominios fuera del nepalí comercial.
- El tokenizador de Qwen3 gasta aproximadamente un token por carácter devanagari, lo que reduce el throughput efectivo en nepalí a unas 1,30 palabras por segundo en móvil; inadecuado para textos largos en ese hardware.
- Riesgo de alucinación y de deriva de glosario fuera de las instrucciones exactas documentadas; el formato de prompt es fijo y no admite system prompt.
- La variante MLX 4-bit sin calibrar pierde 11,01 puntos de glosario respecto a bf16; en Apple se recomienda MLX 8-bit.
- No se documentan sesgos específicos, pero al entrenar sobre aya_dataset y un corpus de transliteración, puede heredar sesgos de esas fuentes.
- No hay datos publicados sobre longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud lingüística en producción; se recomienda validación humana en textos sensibles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-edge-1.7b
- Modelo hermano de 4B: https://huggingface.co/nepalgetonline/ngo-nepali-llm-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo comparado himalayagpt-0.5b-it: https://huggingface.co/himalaya-ai/himalayagpt-0.5b-it
- Dataset aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset de transliteración: https://huggingface.co/datasets/Saugatkafley/Nepali-Roman-Transliteration
