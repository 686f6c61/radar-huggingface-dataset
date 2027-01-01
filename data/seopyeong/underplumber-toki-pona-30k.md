# SeoPyeong/underPlumber-toki-pona-30k

## Resumen
`underPlumber-toki-pona-30k` es un modelo de lenguaje causal de escala extrema (29.344 parámetros totales) especializado en toki pona, desarrollado por SeoPyeong como la "cartucho 01" de la serie underPlumber. Su objetivo es demostrar que un transformer tipo Llama puede mantener coherencia en diálogos multi-turno y en verso poético dentro de un presupuesto de parámetros inferior a 100.000, ocupando menos de 40 KiB por fichero GGUF cuantizado.

La arquitectura emplea un vocabulario de nivel palabra de solo 140 tokens que reduce el peso de la tabla de embeddings al 15,3%, liberando el 84,7% de los parámetros para atención y capas SwiGLU. Esta combinación permite ejecutarlo sin código de modelado personalizado en `llama.cpp`, `transformers` y WebAssembly (`wllama`).

Su relevancia actual radica en explorar los límites prácticos de los micro-modelos para IA de borde: un modelo entrenado que cabe en la caché L1 de un núcleo de CPU y que conserva capacidades conversacionales y de recuperación de referencias deícticas durante decenas de turnos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (causal transformer, 4 capas, d=32, d_ff=32, GQA 4:2) |
| Parámetros totales | 29.344 (modelo 4L insignia) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; ventana deslizante de ~14 turnos según la model card |
| Tipos de cuantización | GGUF Q4_0, GGUF Q8_0 y BF16 |
| Idiomas soportados | toki pona (`tok`), inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
Se trata de una arquitectura `LlamaForCausalLM` estándar con 4 capas, dimensión oculta `d=32` y dimensión de la FFN `d_ff=32` (bloques SwiGLU), con atención agrupada GQA 4:2 y 16 dimensiones de KV por token. Todas las matrices 2D tienen dimensión interna 32, coincidiendo con el bloque de cuantización de gmml, de modo que no hay tensores en fallback F16 ni relleno de alineación de 32 bytes en el GGUF (salvo lo mínimo). El vocabulario es de nivel palabra con 140 entradas que incluyen raíces `pu` y `ku suli`, partículas, puntuación y marcadores `<PROPN>` y `<NUM>`. La matriz de embeddings está atada con la de salida y suma 4.480 parámetros.

La model card no detalla el corpus ni el número de tokens de entrenamiento, pero indica que el resultado se evaluó en una suite de 1.000 cláusulas y 125 episodios de QA deíctica, y que el modelo logra alineación nativa para sintaxis interrogativa `wh`-in-situ del toki pona, reversión de pronombres (`mi` ↔ `sina`) en turnos terminados con `<EOS>`, y recuperación de referencias de objeto en alrededor de 14 turnos. No se menciona RLHF ni DPO en la información disponible. El autor declara una precisión de validez sintáctica de cláusula del 99,5% en la suite de evaluación.

## Capacidades
- Generación de texto causal en toki pona con coherencia de diálogo multi-turno (~20 turnos sin ventana deslizante).
- Diálogo conversacional con manejo de deícticos y recuperación de referencia de objeto en ~14 turnos.
- Síntaxis interrogativa nativa de toki pona (`e seme?`, `lon seme?`, `seme li ...?`, `anu seme?`).
- Generación de verso poético enlazado en toki pona.
- Manejo de marcadores de nombre propio y número (`<PROPN>`, `<NUM>`).
- Compatible con `llama.cpp`, `transformers` (sin `trust_remote_code`) y `wllama` (WebAssembly).
- Uso de inglés limitado a etiquetas y prompts de sistema (idioma inglés declarado en la model card).
- No declara soporte de tool calling, agentes, visión, audio ni modo think.

## Casos de uso
- **Asistente conversacional embebido en navegador**: usando `wllama`, el modelo puede atender diálogos cortos en toki pona directamente en WebAssembly sobre una única CPU, con un presupuesto de ~23 KiB en Q4_0 que cabe en caché L1.
- **Generador de poemas enlazados en toki pona**: la alineación de sintaxis y el entrenamiento para verso enlazado permiten generar respuestas poéticas contextualizadas en pocos turnos, útil para sistemas de escritura creativa de bajo consumo.
- **Pruebas de instrumentación y depuración de `llama.cpp`**: por su tamaño mínimo y su dependencia de bloques de 32, sirve para validar cuantización Q4_0/Q8_0 y comportamiento de memoria de KV-cache sin consumir recursos.
- **Investigación sobre el límite inferior de coherencia en transformers**: útil para estudiar hasta qué punto emergen capacidades de razonamiento, diálogo y referencia con menos de 30.000 parámetros.
- **Microrrouter o filtro de intención en toki pona**: como clasificador o generador de respuestas breves dentro de pipelines de juguete o pedagógicos sobre la lengua, sin coste de inferencia apreciable.
- **Simuladores educativos o juegos con texto**: integrado en juegos y aplicaciones de aula para practicar toki pona, ejecutándose localmente sin GPU ni conexión.
- **Cartucho de demostración para hardware retro**: el fichero GGUF Q4_0 de 23.936 bytes permite incrustar un modelo generativo en una ROM de 40 KiB de referencia, como demostración de IA de borde.

## Benchmarks y rendimiento

| Benchmark / Métrica | Valor | Notas |
|---|---|---|
| Clause Syntax Validity (BF16 / Q8_0 / Q4_0) | 99,5 % | Suite Toki Pona Held-Out Evaluation (1.000 cláusulas, 125 episodios QA deíctica); sin verificar por terceros |
| Parameter Count (4L Flagship) | 29.344 | Datos declarados por el autor; sin verificar |
| Standalone GGUF Q4_0 Footprint | 23.936 bytes | Datos declarados por el autor; sin verificar |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ínfima; el GGUF Q4_0 ocupa 23.936 bytes y el Q8_0 37.600 bytes, y cabe íntegramente en la caché L1 de un solo núcleo de CPU (el autor indica que "cabe dentro de la caché de datos L1 de un único núcleo").
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Funciona en aceleradores integrados sin requisitos específicos.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en dispositivos sin GPU (Raspberry Pi, microcontroladores con soporte GGUF, WASM).
- Opciones de despliegue: `llama.cpp`, `transformers` (sin `trust_remote_code`), `wllama` (WebAssembly), y cualquier runtime compatible con GGUF. No se menciona soporte específico de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible; por el tamaño, en producción debería ser del orden de miles de tokens por segundo en un solo hilo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura / dominio | Parámetros totales | Contexto / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **underPlumber-toki-pona-30k** | Llama CausalLM (4L, d=32), toki pona | 29.344 | ~14 turnos de recall, GGUF Q4_0 23,9 KB | Apache 2.0 | Hugging Face (repos GGUF y safetensors) |
| TinyStories-1M | GPTNeo (8L, d=64), inglés | 3.745.984 | ~3,35M en tabla BPE de 50K | Desconocido en la información | Hugging Face |
| pona-nanogpt-1 | nanoGPT (6L, d=192), toki pona | ~2.730.000 | V=370 palabra; solo ONNX INT8 | no disponible | Hugging Face |
| toki-pona-llama-v0 | Llama CausalLM (3L, d=64), toki pona | 186.560 | V=556; sin GGUF; FP32 749 KB | no disponible | Hugging Face |
| Climb-1-Toki | Micro-LLaMA (6L, d=192), toki pona | 2.853.312 | BPE de 1.024 bytes; GGUF F32 ~11,7 MiB | no disponible | Hugging Face |

En comparación, `underPlumber-toki-pona-30k` es uno a dos órdenes de magnitud menor en parámetros que las alternativas de toki pona listadas (186.560 a 2,85M), con un fichero GGUF de cuantización Q4_0 de ~24 KB frente a 749 KB en `toki-pona-llama-v0` (FP32) y 11,7 MiB en `Climb-1-Toki`. La contrapartida es un contexto declarado limitado a turnos, sin datos de perplejidad ni benchmarks comparables.

## Limitaciones y advertencias
- Especialización muy estrecha: el vocabulario de 140 tokens cubre solo toki pona y marcadores; el inglés declarado es marginal y no debe usarse como modelo bilingüe real.
- Con 29.344 parámetros y d=32, la capacidad de razonamiento complejo y de mundo es mínima; las alucinaciones en contenido factual son probables fuera del dominio poético y deíctico.
- Los benchmarks son declarados por el autor y figuran como no verificados; no hay validación independiente.
- La ventana de contexto no está cuantificada en tokens: el recall se señala en ~14 turnos de deícticos o ~20 turnos brutos, y el autor recomienda una ventana deslizante de 14 turnos para conversación ilimitada.
- La tokenización de nivel palabra con slots `<PROPN>` y `<NUM>` implica que los nombres propios y números no los genera el modelo, sino que dependen de los marcadores; no se garantiza coherencia con inputs que contengan caracteres fuera del léxico.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribución y aviso.
- En producción, el modelo requiere que el prompt use el formato esperado (turns terminados en `<EOS>`); sin él, la calidad del diálogo se degrada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SeoPyeong/underPlumber-toki-pona-30k
- Repositorio del proyecto: https://github.com/SeoPyeong/underplumber-project
- TinyStories-3M: https://huggingface.co/roneneldan/TinyStories-3M
- TinyStories-1M: https://huggingface.co/roneneldan/TinyStories-1M
- Climb-1-Toki: https://huggingface.co/Climb-Ai/Climb-1-Toki
- pona-nanogpt-1: https://huggingface.co/sup-computer/pona-nanogpt-1
- TinyStories-656K-GGUF: https://huggingface.co/RichardErkhov/raincandy-u_-_TinyStories-656K-gguf
- toki-pona-llama-v0: https://huggingface.co/rbellec/toki-pona-llama-v0
- MicroT-test1-100K: https://huggingface.co/llaa33219/MicroT-test1-100K-TinyStories
- Paper de referencia sobre TinyStories (Eldan y Li, 2023): no disponible en la información proporcionada.
