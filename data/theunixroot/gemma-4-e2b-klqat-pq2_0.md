# Theunixroot/Gemma-4-E2B-KLQAT-PQ2_0

## Resumen

Gemma 4 E2B KLQAT PQ2_0 es un artefacto de investigación experimental publicado por el usuario Theunixroot: una cuantización ternaria (`PQ2_0`, 2,125 bits por peso) del checkpoint `google/gemma-4-E2B-it-qat-q4_0-unquantized`, obtenida mediante entrenamiento consciente de la cuantización con divergencia KL (KL-QAT) contra un profesor F16 congelado. El objetivo es explorar hasta dónde se puede comprimir un modelo Gemma 4 de 4.628 millones de parámetros manteniendo una calidad aceptable en el extremo de los 2 bits por peso, un régimen donde la cuantización post-entrenamiento convencional degrada gravemente la salida.

La receta combina tres piezas: una rotación de Hadamard por bloques de 512 con signos explícitos plegada en los pesos, una inicialización GPTQ ternaria como arranque en caliente y 300 pasos de entrenamiento por divergencia KL con estimador straight-through exacto sobre la rejilla `PQ2_0`. De los tensores del decodificador, 205 se cuantizan a ternario mientras que el embedding de tokens, el embedding por capa (PLE) y proyecciones asociadas se conservan en `Q6_K`, lo que explica que el fichero final pese 2,62 GiB pese a la agresividad del esquema.

Es relevante ahora porque documenta de forma reproducible el coste real de bajar a ternario en un modelo pequeño de la familia Gemma 4: mejora claramente la receta sin entrenar, pero queda lejos del `Q4_0` oficial de Google. El propio autor lo etiqueta como artefacto de investigación y desaconseja su uso en producción conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E2B), con embedding por capa (PLE); cuantizacion ternaria PQ2_0 sobre 205 tensores del decodificador |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 2048`) |
| Tipos de cuantizacion | Ternaria `PQ2_0` (2,125 bits/peso) en 205 lineales del decodificador; `Q6_K` en 73 tensores protegidos (embedding de tokens, PLE y proyecciones asociadas); safetensors de entrenamiento con niveles int8 y escalas de grupo fp16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`gemma-4-E2B-it-KLQAT-PQ2_0.gguf`, 2,62 GiB) y safetensors (`training_state/gemma-4-E2B-it-KLQAT-pack.safetensors`, 1,74 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un transformer decoder-only con embedding por capa (PLE), del que se conservan intactos los tensores de embedding y las proyecciones asociadas en `Q6_K`. Sobre los 205 lineales del decodificador se aplica un pipeline de compresión en tres fases: primero una rotación de Hadamard por bloques de 512 con signos explícitos, plegada en los pesos y anotada en los metadatos `prism.hadamard`; después una inicialización GPTQ ternaria (receta N3A) que sirve de arranque en caliente; y finalmente entrenamiento consciente de la cuantización por divergencia KL contra el profesor F16 sin rotar congelado.

El entrenamiento consistió en 300 pasos de optimizador (de un máximo de 400), con 32 secuencias de 2048 tokens por paso, temperatura 2, pérdida `0,85·T²·KL + 0,15·CE`, AdamW y estimador straight-through exacto sobre la rejilla `PQ2_0`. Se ejecutó en una H100 80 GB durante 1,88 horas. La regla de parada fue de meseta: menos de un 1 % de mejora en KL en 75 pasos (mejor valor 0,9536). Los datos de entrenamiento suman 27,98 millones de tokens (13.659 filas de 2049 tokens) compuestos por FineWeb-Edu, código con licencia permisiva (github-code-clean), chat SmolTalk y OpenMathReasoning, renderizados con la plantilla de chat oficial de Gemma 4; los splits de validación y out-of-distribution se verificaron disjuntos por solapamiento de 32-gramas.

## Capacidades

- Generación de texto conversacional en inglés con la plantilla de chat oficial de Gemma 4.
- Razonamiento básico y respuesta a instrucciones, con calidad degradada respecto al checkpoint original.
- Generación de código y matemáticas, presentes en el corpus de entrenamiento (github-code-clean, OpenMathReasoning), aunque con deriva observable en pruebas cualitativas.
- No conserva los codificadores multimodal ni de audio del Gemma 4 E2B original: el GGUF es solo texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación reproducible en cuantización ternaria: sirve como punto de referencia público para medir el efecto de KL-QAT frente a PTQ pura sobre un mismo modelo base, con scripts y mediciones en el repositorio del autor.
- Despliegue en hardware de gama muy baja: con 2,62 GiB de fichero y 1499 MiB de VRAM pico, cabe en GPUs de 2 GB como la GTX 1050, lo que permite experimentar con LLMs en equipos que no admiten cuantizaciones de 4 bits.
- Pruebas de decodificación especulativa y pipelines de compresión: el par GGUF ternario más safetensors de entrenamiento permite reanudar el QAT y comparar recetas sobre los mismos tensores.
- Evaluación de robustez de cuantizaciones extremas: útil para estudiar la relación entre acuerdo top-1, KLD y deriva temática en tareas concretas, como muestra el fallo documentado de quicksort respondido con búsqueda binaria.
- Docencia y divulgación sobre QAT: el repositorio incluye los fallos y las mediciones en bruto, lo que lo convierte en material didáctico sobre rotaciones de Hadamard, GPTQ y estimadores straight-through.
- No recomendado para atención al cliente, generación de código en producción ni asistentes conversacionales reales: el propio autor advierte de deriva fuera de tema y recomienda el `Q4_0` oficial para uso general.

## Benchmarks y rendimiento

Mediciones sobre WikiText-2 test, 32 fragmentos de 512 tokens. Referencia F16 (`prithivMLmods/gemma-4-E2B-it-qat-GGUF`): PPL 38,28.

| Modelo | Fichero | PPL | KLD (media) | Same top-1 |
|---|---:|---:|---:|---:|
| Google oficial `Q4_0` | 3,12 GiB | 40,84 | 0,059 | 88,0 % |
| Ternario sin entrenar (misma receta, solo PTQ) | 2,62 GiB | 71,09 | 1,106 | 56,7 % |
| KL-QAT, 300 pasos (este modelo) | 2,62 GiB | 46,21 | 0,807 | 61,3 % |

Frente a la misma receta sin entrenamiento, la KLD baja de 1,106 a 0,807 (27 % menos) y el acuerdo top-1 sube de 56,7 % a 61,3 %. No alcanza el `Q4_0` oficial (KLD 0,807 frente a 0,059; top-1 61,3 % frente a 88,0 %). El fichero es un 16 % más pequeño (2,62 frente a 3,12 GiB). El error estándar de la PPL con 32 fragmentos es de aproximadamente ±1 punto; KLD y top-1 son más estables. Solo se midieron PPL y KLD sobre WikiText-2: no hay resultados de GSM8K, IFEval ni MMLU.

Rendimiento de inferencia medido en una GeForce GTX 1050 (2 GB, Pascal sm_61): 31,3 tokens/s en decodificación (`llama-bench` tg128, `-ngl 99`), 448 tokens/s en procesamiento de prompt (pp512) y 1499 MiB de VRAM pico.

## Requisitos de hardware

- VRAM estimada: 1499 MiB pico medidos en GTX 1050 con `-ngl 99`; el fichero GGUF ocupa 2,62 GiB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el modelo completo en GPU; H100 80 GB fue la unidad usada para el entrenamiento (1,88 h).
- Cabe en GPU de consumo: sí, verificado en GTX 1050 de 2 GB. En tarjetas con más VRAM el cuello de botella es el ancho de banda, no la capacidad.
- Opciones de despliegue: exclusivamente `llama.cpp`, y solo con un fork que implemente `PQ2_0` y los metadatos `prism.hadamard.*`: el fork de referencia `PrismML-Eng/llama.cpp` (rama `prism`, commit `43f31f4`) o el fork del autor `TheUnixRoot/llama.cpp` (rama `prism`, con kernels CUDA Pascal sm_61). No funciona en `llama.cpp` upstream, ni en vLLM, TGI, Ollama ni otros motores sin adaptación.
- Latencia y throughput: 31,3 tokens/s de decodificación y 448 tokens/s de prompt en GTX 1050; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (KL-QAT PQ2_0) | 4.628 M | no disponible | 46,21 | 0,807 | apache-2.0 | GGUF + safetensors, requiere fork de llama.cpp |
| Google oficial `Q4_0` (`gemma-4-E2B-it-qat-q4_0-gguf`) | 4.628 M | no disponible | 40,84 | 0,059 | licencia Gemma (no indicada en la informacion) | GGUF estándar, llama.cpp upstream |
| Ternario sin entrenar (misma receta, PTQ) | 4.628 M | no disponible | 71,09 | 1,106 | apache-2.0 | GGUF, requiere fork |
| Referencia F16 (`prithivMLmods/gemma-4-E2B-it-qat-GGUF`) | 4.628 M | no disponible | 38,28 | 0 (referencia) | no disponible | GGUF estándar |

## Limitaciones y advertencias

- Artefacto de investigación experimental: el autor desaconseja explícitamente su uso en producción conversacional y recomienda el `Q4_0` oficial de Google para uso general.
- Deriva temática documentada: en una prueba cualitativa de 10 prompts con decodificación greedy, algunas respuestas se desvían del tema (una petición de quicksort fue respondida con búsqueda binaria), coherente con el acuerdo top-1 del 61,3 %.
- Calidad muy por debajo del `Q4_0` oficial: KLD 0,807 frente a 0,059 y top-1 61,3 % frente a 88,0 %, con un fichero solo un 16 % más pequeño.
- Evaluación limitada: solo PPL y KLD sobre WikiText-2; no hay GSM8K, IFEval ni MMLU, ni comparación con preferencia humana.
- Entrenamiento con una sola semilla y una sola ejecución, sin búsqueda de hiperparámetros (se reutilizaron las tasas de aprendizaje del run Qwen3.5-2B); los resultados pueden no ser estables entre ejecuciones.
- Solo inglés: la model card declara únicamente `en`, y el corpus de entrenamiento está mayoritariamente en inglés.
- Sin capacidades multimodales ni de audio: los codificadores del Gemma 4 E2B original quedan fuera del GGUF.
- Dependencia de un fork: `PQ2_0` y los metadatos `prism.hadamard.*` no están en `llama.cpp` upstream, lo que limita el despliegue a los dos forks indicados.
- El tamaño del fichero está dominado por el PLE en `Q6_K` (unos 1,79 GiB de los 2,62 GiB); los 205 lineales ternarios ocupan solo unos 0,45 GiB, por lo que el fichero no puede reducirse mucho más mientras el PLE siga en `Q6_K`.
- Licencia apache-2.0 declarada por el autor, pero el modelo base es de Google; conviene verificar las condiciones de la licencia Gemma para uso comercial antes de cualquier explotación.
- Riesgo de alucinación: no cuantificado en la información disponible, pero la degradación de KLD y top-1 respecto a la referencia sugiere un aumento esperable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Gemma-4-E2B-KLQAT-PQ2_0
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Referencia F16 de la comunidad: https://huggingface.co/prithivMLmods/gemma-4-E2B-it-qat-GGUF
- Colección Edge & MoE Compression Lab: https://huggingface.co/collections/Theunixroot/edge-and-moe-compression-lab-gtx-1050-and-low-budget-h100-6b17ede5715c776528152679
- Repositorio del autor (código, scripts y mediciones): https://github.com/TheUnixRoot/AI-infra-study
- Fork de referencia de llama.cpp (PrismML, rama `prism`): https://github.com/PrismML-Eng/llama.cpp/tree/prism
- Fork del autor de llama.cpp (rama `prism`, kernels CUDA Pascal sm_61): https://github.com/TheUnixRoot/llama.cpp/tree/prism
