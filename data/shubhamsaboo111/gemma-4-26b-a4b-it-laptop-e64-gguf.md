# shubhamsaboo111/gemma-4-26B-A4B-it-laptop-E64-GGUF

## Resumen

Gemma 4 26B-A4B-it-laptop-E64-GGUF es una cuantización GGUF Q4_K_M de un derivado podado del modelo google/gemma-4-26B-A4B-it de Google. El autor, shubhamsaboo111, ha aplicado una técnica de poda de mezcla de expertos (MoE) sin entrenamiento (REAP) combinada con fusión TIES para reducir el número de expertos enrutados de 128 a 64, recortando los parámetros totales en un 44,3 % (de 25,81B a 14,38B) manteniendo intactos los 3,82B de parámetros activos por token y el MLP denso compartido de 535M.

El objetivo declarado es el uso local en portátiles para programación y flujos de agentes MCP (Model Context Protocol), no para preguntas generales de conocimiento. La calibración se ponderó al 85 % para código y tool calling y al 15 % para prosa general, lo que preserva la fluidez del modelo base pero elimina expertos de conocimiento factual de cola larga. El resultado es un modelo que cabe en 9,21 GB de disco y se ejecuta a 30,4 tok/s de decodificación con 32K de contexto en un Apple M1 Pro de 16 GB.

La relevancia actual radica en que demuestra que es posible obtener un especialista en código y herramientas para hardware de consumo con un coste de cómputo de aproximadamente 6 dólares (61,56 unidades Colab), usando técnicas de poda y fusión sin reentrenamiento. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MLP denso compartido, poda REAP + fusión TIES |
| Parametros totales | 14,38B (13,81B en texto, GGUF) |
| Parametros activos | 3,82B por token |
| Longitud de contexto | 32.768 tokens (probado en la build GGUF) |
| Tipos de cuantizacion | Q4_K_M (9,21 GB / 8,58 GiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Expertos enrutados | 64 (frente a 128 del base) |
| top_k_experts | 8 (sin cambios respecto al base) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Tamaño del repo | 9,2 GB |
| Descargas | 1.027 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer MoE con 128 expertos enrutados y un MLP denso compartido de 535M de parámetros. La modificación consiste en una poda de expertos sin entrenamiento basada en la métrica de saliencia REAP (Router-weighted Expert Activation Pruning) sobre 98.948 tokens de calibración disjuntos, seguida de una fusión TIES (Trim, Elect Sign, Merge) de los expertos eliminados hacia los supervivientes. Se redujo de 128 a 64 expertos por capa en las 30 capas, con 1.920 donantes fusionados en total y 64/64 expertos conservados dentro de la configuración E=72 del experimento 22.

La calibración se ponderó al 85 % para código y tool calling MCP y al 15 % para prosa general. Según el análisis de saliencia, el 91,8 % de la saliencia REAP se concentra en el 50 % superior de los expertos, con una diversidad efectiva media de 55,8 sobre 128 y 18 expertos muertos. La fusión TIES con consenso de signo (experimento 15) superó a la poda REAP pura (45,8 %-62,5 % en coding) y a la fusión coseno ingenua (54,2 %-66,7 %). No se aplicó reentrenamiento ni LoRA en esta build; el autor indica que existe una exportación BF16 con coseno de activaciones y un `--recovery_lora` disponibles en el repositorio para cerrar la brecha de calidad.

## Capacidades

- Generación de texto y código en inglés, con especial énfasis en tareas de programación Python.
- Tool calling y function calling nativo mediante plantillas Jinja (`--jinja` en llama.cpp), con el 100 % de esquemas válidos y abstención correcta en las pruebas MCP/BFCL.
- Flujos de agentes MCP (Model Context Protocol) de múltiples pasos, con un 93,75 % de acierto en 32 casos de herramientas.
- Razonamiento multi-paso orientado a herramientas y código.
- Modo thinking desactivable (`enable_thinking=False` en la evaluación).
- Fluidez de prosa heredada del MLP denso compartido intacto, aunque sin garantías de exactitud factual.
- Capacidades multilingües limitadas: la model card solo declara inglés.

## Casos de uso

- Asistente de programación local en portátil: el modelo se ejecuta en un M1 Pro de 16 GB con 32K de contexto y 30,4 tok/s, lo que permite autocompletado, generación de funciones y refactorización sin conexión a la nube. Es adecuado por su especialización en código y su huella de 9,39 GB de memoria Metal.
- Agente MCP para herramientas locales: con tool calling nativo y un 93,75 % de acierto en BFCL, puede orquestar llamadas a APIs, sistemas de ficheros o bases de datos en flujos de múltiples pasos desde un servidor llama.cpp compatible con OpenAI.
- Integración en pipelines de CI/CD para revisión de código: el servidor `llama-server` con endpoint compatible con OpenAI permite conectar el modelo a herramientas de análisis estático o generación de tests en entornos con GPU modesta.
- Prototipado de agentes en investigación: al ser un derivado podado con licencia Apache 2.0, sirve para experimentar con arquitecturas MoE reducidas y comparar el impacto de la poda en tareas de herramientas sin coste de entrenamiento.
- Generación de código en entornos con restricciones de privacidad: al ejecutarse íntegramente en local con Ollama o llama.cpp, evita enviar código propietario a servicios externos.
- Docencia y demostraciones de MoE: el modelo ilustra de forma práctica el compromiso entre número de expertos, calidad y huella de memoria, con curvas Pareto publicadas de E=96 a E=48.
- Automatización de tareas de scripting con contexto largo: los 32K tokens permiten procesar ficheros de código o logs extensos en una sola pasada en hardware de consumo.

## Benchmarks y rendimiento

| Métrica | Base 26B-A4B BF16 (E=128) | TIESMerge BF16 (E=64) | Q4_K_M en M1 Pro 16 GB (32K) |
|---|---:|---:|---:|
| Parámetros totales | 25,81B (25,23B texto) | 14,38B (-44,3 %) | 14,38B (13,81B texto GGUF) |
| Parámetros activos por token | 3,82B | 3,82B | 3,82B |
| Memoria | 51,79 GB VRAM | 28,94 GB VRAM (-44,1 %) | 9,21 GB disco / 9,39 GB Metal |
| Velocidad | 38,84 tok/s (RTX PRO 6000) | 38,79 tok/s (RTX PRO 6000) | 30,43 tok/s decodificación / 279,87 tok/s prefill |
| MCP / BFCL Tools (32 casos) | 96,88 % (31/32) | 100,00 % (32/32) | 93,75 % (30/32) |
| Python Coding pass@1 (24 tareas) | 70,83 % (17/24) | 75,00 % (18/24) | 58,33 % (14/24) |

En la evaluación de coding en dispositivo, de los 10 fallos, 8 correspondieron a límite de `max_new_tokens=512` y 2 a errores de runtime por Python 3.9 local rechazando anotaciones PEP 604. El autor reporta el 14/24 en bruto. La perplejidad en WikiText-2 subió de 13,61 a 24,93 tras la poda, lo que cuantifica la pérdida de conocimiento factual.

## Requisitos de hardware

- VRAM estimada: 9,21 GB en disco para Q4_K_M; 9,39 GB de pico en memoria Metal en Apple M1 Pro de 16 GB; 10,31 GB de RSS en CLI.
- GPU recomendadas: RTX PRO 6000 (96 GB) para las evaluaciones BF16; cualquier GPU consumer con 12 GB o más para Q4_K_M.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) y en Apple Silicon con 16 GB unificados.
- Opciones de despliegue: Ollama (`ollama run hf.co/shubhamsaboo111/...:Q4_K_M`), llama.cpp (`llama-cli` y `llama-server` con `--jinja`), LM Studio.
- Latencia y throughput: 30,43 tok/s de decodificación y 279,87 tok/s de prefill en M1 Pro 16 GB a 32K de contexto; 38,79-38,84 tok/s en RTX PRO 6000 para las variantes BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Coding pass@1 | Herramientas | Licencia |
|---|---|---:|---:|---:|---:|---|
| Este modelo (Q4_K_M) | 14,38B | 3,82B | 32K | 58,33 % | 93,75 % | Apache 2.0 |
| Base gemma-4-26B-A4B-it (BF16) | 25,81B | 3,82B | no disponible | 70,83 % | 96,88 % | Apache 2.0 |
| Derivado TIESMerge E=64 (BF16) | 14,38B | 3,82B | no disponible | 75,00 % | 100,00 % | Apache 2.0 |

No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada, por lo que la comparativa se limita a las variantes del propio linaje.

## Limitaciones y advertencias

- Alucinaciones fluidas en conocimiento factual: la poda eliminó expertos de cola larga y la perplejidad en WikiText-2 pasó de 13,61 a 24,93. El autor recomienda usar herramientas MCP o RAG para consultas de hechos.
- Brecha de coding entre BF16 (75,0 %) y Q4_K_M en dispositivo (58,3 %): parte de los fallos se deben al límite de tokens de generación y a diferencias de entorno Python, pero la cuantización de 4 bits y la fusión en espacio de pesos contribuyen.
- Idiomas: solo se declara inglés; no hay evidencia de calidad en castellano u otros idiomas.
- Contexto limitado a 32K en esta build, frente a ventanas potencialmente mayores del modelo base (no confirmado en la información disponible).
- Uso previsto restringido a código y herramientas; no es un modelo de propósito general.
- Licencia Apache 2.0 heredada del base, que permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento del derivado podado en producción.
- El modelo base google/gemma-4-26B-A4B-it no está verificado en la información proporcionada más allá de lo que declara la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/shubhamsaboo111/gemma-4-26B-A4B-it-laptop-E64-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del autor (referenciado en la model card): scripts `src/calibration.py` y opción `--recovery_lora` (no se proporciona URL directa en la información disponible)
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
