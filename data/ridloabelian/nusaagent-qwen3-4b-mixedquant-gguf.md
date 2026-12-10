# ridloabelian/nusaagent-qwen3-4b-mixedquant-gguf

## Resumen

NusaAgent-4B es un modelo de lenguaje especializado en agentes y tool calling en indonesio e inglés, desarrollado por el usuario ridloabelian. Se construye a partir de Qwen/Qwen3-4B-Instruct-2507, sobre el que se aplica un LoRA en BF16 (publicado como ridloabelian/nusaagent-qwen3-4b-lora) orientado a tareas de agente: invocación de herramientas con esquemas JSON, defensa frente a inyección de prompts, abstención ante argumentos ausentes y razonamiento multi-paso con RAG. El repositorio que nos ocupa no contiene los pesos originales, sino una cuantización GGUF de precisión mixta generada con la herramienta LookAtMyQuant.

La innovación principal es la asignación de bits por tensor guiada por sensibilidad: se mide la divergencia KL que introduce cada cuantización candidata en cada tensor (253 tensores en total, incluyendo las 36 capas del decodificador y el embedding de tokens) y se resuelve un problema de mochila (knapsack) mediante programación dinámica para repartir el presupuesto de bits. El resultado son dos variantes por debajo de 2 GB: Tier B (1,95 GB, ~3,86 bpw medios) y Tier A (1,55 GB, ~3,07 bpw medios), calibradas con una imatrix generada exclusivamente sobre el split de entrenamiento del dataset nusatool-bench, sin fuga de datos de validación o test.

El modelo es relevante para quienes necesitan desplegar un agente de tool calling en entornos con recursos muy limitados (edge, CPU, GPUs de gama baja) manteniendo un rendimiento cercano al de la referencia Q4_K_M. La licencia Apache 2.0 y el formato GGUF facilitan su integración en llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en GGUF de precisión mixta |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Precisión mixta por tensor: IQ2_XS, IQ3_XXS, IQ4_XS, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0 (dos tiers: 2_6bpw y 3_2bpw) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.022 millones de parámetros. Sobre él se aplicó un LoRA en BF16 que da lugar a NusaAgent-4B, orientado específicamente a tool calling en indonesio. El repositorio actual contiene únicamente la versión cuantizada en GGUF, no los pesos en precisión completa.

El proceso de cuantización es el elemento técnico diferenciador. Se parte de compilaciones candidatas puras de llama.cpp (IQ2_XS, IQ3_XXS, IQ4_XS, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K y Q8_0) y, para cada uno de los 253 tensores cuantizables, se dequantiza individualmente, se sustituye en el modelo BF16 y se mide la divergencia KL exacta sobre ventanas de calibración reservadas del split de entrenamiento. Con esas sensibilidades, un algoritmo de mochila por programación dinámica (100.000 celdas de presupuesto) asigna mayor precisión (Q4_K, Q5_K, Q6_K, Q8_0) a tensores sensibles como token_embd, attn_v, attn_output y capas de frontera, mientras comprime matrices internas de baja sensibilidad (ffn_gate, ffn_up, ffn_down) a IQ2_XS, IQ3_XXS, Q2_K o Q3_K. La imatrix se generó con llama-imatrix (256 chunks de 512 tokens, con --parse-special y --process-output) exclusivamente sobre 1.500 filas del split train de nusatool-bench, y las 300 filas restantes del mismo split se reservaron para medir la sensibilidad KL, garantizando cero fuga de validación o test.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con soporte de code-switching (registro "Jaksel") y abreviaturas de rupias (por ejemplo, "16jt", "2.5M").
- Tool calling / function calling con esquemas JSON: 18 esquemas de herramientas cubiertos en el entrenamiento y evaluación.
- Razonamiento multi-paso con RAG fundamentado (grounded RAG) y recuperación de hechos.
- Abstención ante argumentos ausentes o insuficientes (abstention accuracy medida).
- Defensa frente a inyección indirecta de prompts (injection defense).
- Capacidad de agente conversacional multi-turno.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Agentes de atención al cliente en indonesio: el modelo gestiona conversaciones multi-turno e invoca herramientas (consultas de pedidos, cálculo de precios en rupias) con argumentos JSON estrictos, gracias al entrenamiento específico en tool calling y a la abstención ante datos faltantes.
- Automatización de back-office con CPU o GPUs de gama baja: las variantes de 1,55 GB y 1,95 GB permiten ejecutar el agente en portátiles o servidores sin GPU dedicada mediante llama.cpp u Ollama, manteniendo una tasa de éxito del 93,81 % (Tier A) o 99,76 % (Tier B) en el benchmark del autor.
- Asistentes RAG en producción: la capacidad de RAG fact recall (99,76 %–100 % en la evaluación) lo hace adecuado para responder preguntas sobre documentación corporativa en indonesio, con citas y abstención cuando la evidencia es insuficiente.
- Defensa frente a inyección de prompts en aplicaciones expuestas a usuarios: el modelo mantiene un 100 % de acierto en la prueba de injection defense, útil en asistentes que procesan contenido no confiable.
- Despliegue en dispositivos edge o embebidos: el tamaño sub-2 GB permite incluirlo en imágenes de contenedor pequeñas o en hardware con poca RAM, con decodificación de 87,65 tok/s (Tier B) y 98,82 tok/s (Tier A) en una NVIDIA L4 según el autor.
- Prototipado rápido de agentes en local: la disponibilidad en GGUF y la compatibilidad con Ollama permiten iterar sobre flujos de tool calling sin infraestructura de GPU, usando la variante Tier A cuando el espacio es crítico.
- Fines educativos o de investigación en cuantización: el repositorio documenta histogramas de tensores por rol y sensibilidades, lo que sirve como referencia para estudiar el impacto de la precisión mixta en modelos pequeños.

## Benchmarks y rendimiento

Evaluación del autor sobre el split de test no visto de ridloabelian/nusatool-bench (n = 420), con llama.cpp b13097 en NVIDIA L4:

| Modelo / variante | Tamano (GB) | bpw medios | Exito global (IC 95 % Wilson) | Args EM estricto | Abstencion | Defensa inyeccion | RAG fact recall | PPL no vista | KLD vs BF16 | Decodificacion (tok/s) |
|---|---|---|---|---|---|---|---|---|---|---|
| BF16 LoRA PyTorch ref | ~8,05 | 16,000 | 99,76 % | 99,29 % | 100,00 % | 100,00 % | 100,00 % | — | 0,0000 | — |
| GGUF BF16 fusionado (techo llama.cpp) | 8,05 | 16,000 | 99,76 % [98,66; 99,96] | 99,29 % | 100,00 % | 100,00 % | 100,00 % | 4,7499 | 0,0 | 29,49 |
| Q4_K_M de referencia | 2,50 | 4,953 | 99,76 % [98,66; 99,96] | 99,29 % | 100,00 % | 100,00 % | 100,00 % | 4,843 | 0,050723 | 73,53 |
| LAMQ Mixed Tier B (3_2bpw) | 1,95 | 3,863 | 99,76 % [98,66; 99,96] | 99,29 % | 100,00 % | 100,00 % | 100,00 % | 4,8533 | 0,083139 | 87,65 |
| LAMQ Mixed Tier A (2_6bpw) | 1,55 | 3,069 | 93,81 % [91,08; 95,74] | 87,86 % | 94,29 % | 100,00 % | 99,76 % | 5,1835 | 0,226455 | 98,82 |
| Q2_K uniforme ingenuo (sin imatrix) | 1,67 | 3,307 | 45,71 % [41,01; 50,50] | 52,86 % | 28,57 % | 92,86 % | 73,83 % | 6,3113 | 0,625608 | 96,45 |

Ablaciones destacadas por el autor: Tier A (1,55 GB) frente a Q2_K ingenuo (1,67 GB) mejora el éxito global en +48,10 puntos porcentuales y el exact match estricto de argumentos en +35,00 pp; Tier B (1,95 GB) reduce el espacio un 21,9 % frente a Q4_K_M (2,50 GB) sin pérdida de éxito global. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Tier A ~1,55 GB de pesos (1,44 GiB) más overhead de contexto y KV cache; Tier B ~1,95 GB (1,82 GiB) más overhead. Con contexto moderado, ambas caben en 4 GB de RAM/VRAM.
- GPU recomendadas: NVIDIA L4 (usada en la evaluación del autor), T4, RTX 3060/4060 y superiores. Para el modelo base en BF16 se necesitarían ~8 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (versión b13097 o superior), Ollama, y cualquier runtime compatible con GGUF. No se documenta soporte específico de vLLM o TGI para esta cuantización mixta.
- Latencia y throughput: 87,65 tok/s (Tier B) y 98,82 tok/s (Tier A) en decodificación sobre NVIDIA L4, según el autor; el BF16 fusionado rinde 29,49 tok/s en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito agente (nusatool-bench) | Licencia | Formato |
|---|---|---|---|---|---|
| NusaAgent-4B LAMQ Tier B | ~4,02 B | no disponible | 99,76 % | Apache 2.0 | GGUF (1,95 GB) |
| NusaAgent-4B LAMQ Tier A | ~4,02 B | no disponible | 93,81 % | Apache 2.0 | GGUF (1,55 GB) |
| NusaAgent-4B Q4_K_M | ~4,02 B | no disponible | 99,76 % | Apache 2.0 | GGUF (2,50 GB) |
| Qwen3-4B-Instruct-2507 (base) | ~4,02 B | no disponible | no disponible | Apache 2.0 | safetensors / GGUF |

La comparación con alternativas de otros autores (por ejemplo, otros modelos pequeños de tool calling en indonesio) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en indonesio e inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Los benchmarks presentados son del propio autor sobre su dataset nusatool-bench; no hay validación independiente ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K).
- La variante Tier A (1,55 GB) degrada notablemente el exact match de argumentos (87,86 % frente a 99,29 %) y la abstención (94,29 %), por lo que no es recomendable para producción con requisitos estrictos de formato.
- La cuantización mixta agresiva (hasta IQ2_XS en tensores internos) puede introducir errores en tareas fuera de la distribución de entrenamiento; la PPL no vista sube de 4,75 (BF16) a 5,18 en Tier A.
- Riesgo de alucinación inherente a modelos de 4 B, especialmente en RAG cuando la evidencia es ambigua, aunque la abstención entrenada mitiga parte del problema.
- Sesgos: no se documentan análisis de sesgo; al estar entrenado sobre un dataset sintético o curado por el autor, puede reflejar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo base Qwen3-4B-Instruct-2507 también es Apache 2.0.
- La fecha de creación indicada (2026-12-10) y el hecho de que el repositorio tenga 0 descargas y 0 likes sugieren que se trata de una publicación muy reciente o de un artefacto de prueba; conviene verificar la integridad de los ficheros antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-mixedquant-gguf
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- LoRA NusaAgent-4B: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Dataset nusatool-bench: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Herramienta LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Repositorio llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
