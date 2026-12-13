# patrickbdevaney/LLaDA2.2-mini-orin-nano

## Resumen

LLaDA2.2-mini-orin-nano es una compilación cuantizada y empaquetada del modelo base `inclusionAI/LLaDA2.2-mini`, un LLM de difusión con arquitectura MoE de 16.000 millones de parámetros totales y 1.400 millones activos. La prepara el desarrollador patrickbdevaney para su motor de inferencia propio `llada2-orin-cuda`, un runtime CUDA puro con servidor compatible con la API de OpenAI. El objetivo es claro: servir el modelo con 32K de contexto dentro de los 8 GB de memoria unificada de un NVIDIA Jetson Orin Nano Super.

El modelo base emplea difusión discreta (dLLM) en lugar de decodificación autorregresiva token a token, lo que permite denoising paralelo de bloques de 32 tokens. Esta versión aplica GPTQ con rotación de Hadamard a los expertos enrutados con anchos de bits mixtos (2, 3 y 4 bits por experto, grupo 128), mientras que atención, expertos compartidos, MLP densa de la capa 0 y `lm_head` se preservan a 8 bits. Los embeddings van en FP16 mapeados en host.

La relevancia es doble: por un lado demuestra que un MoE de difusión de 16B puede caber en hardware de borde de 8 GB sin perder demasiada calidad (113-116 sobre 116 en la suite de tareas del motor); por otro, valida un formato de pesos propietario del motor que no es compatible con `transformers`, lo que limita su uso a ese ecosistema concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con difusión discreta (dLLM), decodificación paralela por bloques |
| Parametros totales | 16B |
| Parametros activos | 1.4B |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GPTQ grupo 128 con rotación de Hadamard; expertos mixtos 2/3/4 bits; ruta no-experta 8 bits; KV cache int4 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bin` propietario del motor (`experts_L*.bin`, `nonexpert_L*.bin`, `lm_head.bin`, `lm_head_split.bin`, `embed.bin`, `small.bin`), índice `engine.idx` |

## Arquitectura y entrenamiento

El modelo base es un MoE de difusión: en lugar de generar tokens secuencialmente, parte de una secuencia enmascarada y aplica pasos de denoising paralelos sobre bloques de 32 tokens. La arquitectura combina atención estándar, expertos enrutados (sparse) y un experto compartido, con una MLP densa en la capa 0. Los 16B totales se activan parcialmente por token (1.4B activos), lo que reduce el coste computacional por paso.

Esta compilación concreta no reentrena el modelo: cuantiza los pesos del base. Los expertos enrutados se cuantizan con GPTQ en grupo de 128 sobre una base rotada con Hadamard, con anchos de bits asignados por experto según un presupuesto de memoria para 32K de contexto (mayoría a 2 bits, algunos a 3 y 4 bits, detallados en `experts.json`). La ruta no-experta (atención, experto compartido, MLP densa de capa 0) se mantiene a 8 bits. El `lm_head` se almacena en 8 bits con un desdoblamiento en planos de nibble alto/bajo para la lectura cribada del motor. Los embeddings van en FP16 y se mapean en memoria del host. El KV cache en runtime es int4 (claves por canal por bloque de 32 tokens, valores por token). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento matemático: la suite de evaluación del motor incluye 96 problemas de matemáticas.
- Generación de código: 12 tareas de código con tests unitarios en la suite de evaluación.
- Tool calling / function calling: 8 llamadas a herramientas evaluadas, con declaración de herramientas en `tool_declaration_ts.py`.
- Decodificación paralela por difusión: bloques de 32 tokens por paso de denoising, lo que permite throughput alto en hardware limitado.
- Multilingüe limitado a inglés y chino.
- Servidor compatible con la API de OpenAI a través del motor `llada2-orin-cuda`.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo cabe en 8 GB de memoria unificada de un Jetson Orin Nano Super con 32K de contexto, lo que permite desplegar un chatbot multi-turno local sin conexión a la nube en robótica o kioscos.
- Razonamiento matemático embebido: la suite de 96 problemas matemáticos con resultados de 113-116 sobre 116 indica que el modelo mantiene capacidad aritmética tras la cuantización agresiva, útil para asistentes de cálculo en entornos sin red.
- Generación de código en pipelines locales: con tool calling y tareas de código con tests unitarios superadas, puede integrarse en flujos de CI/CD en el borde para autocompletar o generar parches en repositorios pequeños.
- Agentes con llamadas a herramientas: las 8 llamadas a herramientas evaluadas y la plantilla de tool declaration permiten construir agentes multi-paso que consulten APIs locales o sensores en un robot.
- Prototipado de investigación en LLMs de difusión: al ser un formato empaquetado del base con métricas de calidad frente a BF16, sirve para estudiar el impacto de la cuantización mixta 2/3/4 bits en modelos de difusión.
- Servicio de inferencia compatible con OpenAI en el borde: el servidor del motor expone la API, lo que permite sustituir un endpoint remoto por uno local en aplicaciones que ya usan el SDK de OpenAI, con ~150-180 tok/s.
- Evaluación de hardware de borde: útil para medir latencia y throughput de un MoE de difusión en Jetson con relojes fijados (~25 ms por paso de 32 tokens a 1K de contexto).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Suite de tareas del motor (96 matemáticas + 12 código con tests + 8 tool calls) | 113-116 / 116 |
| Throughput a 1K de contexto (ajustes por defecto del servidor) | ~180 tok/s |
| Throughput a 1K de contexto (ajustes de la model card) | ~150 tok/s |
| Latencia por paso de denoising de 32 tokens a 1K de contexto | ~25 ms |
| Contexto servido | 32K tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación de calidad frente a BF16 se menciona en `QUANT_PLAN.md` del repositorio del motor, pero no se aportan cifras concretas en la model card.

## Requisitos de hardware

- VRAM/memoria: 8 GB de memoria unificada en Jetson Orin Nano Super, incluyendo KV cache int4 para 32K de contexto.
- GPU objetivo: NVIDIA Jetson Orin Nano Super 8GB con relojes fijados. No se documenta soporte para otras GPU en la información disponible.
- No está pensado para GPU de consumo de escritorio (RTX 4090, etc.) en este formato: los pesos son del motor `llada2-orin-cuda`, no un checkpoint de `transformers`.
- Despliegue: motor `patrickbdevaney/llada2-orin-cuda` (CUDA puro) con servidor compatible con OpenAI. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Throughput medido: ~150-180 tok/s a 1K de contexto; ~25 ms por paso de denoising de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| LLaDA2.2-mini-orin-nano (esta ficha) | 16B | 1.4B | 32K | Apache-2.0 | Motor propietario CUDA | Jetson Orin Nano Super 8GB |
| inclusionAI/LLaDA2.2-mini (base) | 16B | 1.4B | no disponible | Apache-2.0 | safetensors (presumiblemente) | Hugging Face, requiere GPU mayor |
| Modelos densos de ~1-3B en GGUF | 1-3B | densos | variable | variable | GGUF | llama.cpp, Ollama, amplia gama de hardware |

No se dispone de datos de benchmarks comparativos con otros modelos de difusión o MoE en la información proporcionada. La comparación con el base se limita a la mención cualitativa de que la cuantización penaliza principalmente a los expertos enrutados.

## Limitaciones y advertencias

- Los pesos no son un checkpoint de `transformers`: requieren el motor `llada2-orin-cuda` y su formato de tiles. No funcionan con vLLM, llama.cpp, Ollama ni TGI.
- Cuantización muy agresiva en expertos enrutados (mayoría a 2 bits): la model card reconoce que la pérdida de calidad se concentra en esa ruta, aunque no cuantifica la degradación frente a BF16.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano.
- Riesgo de alucinación inherente a los LLM, agravado por la cuantización de baja precisión en los expertos.
- No se han publicado evaluaciones de sesgo en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del motor por separado.
- El rendimiento reportado depende de relojes fijados en el Jetson; en condiciones térmicas variables puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickbdevaney/LLaDA2.2-mini-orin-nano
- Modelo base: https://huggingface.co/inclusionAI/LLaDA2.2-mini
- Motor de inferencia: https://github.com/patrickbdevaney/llada2-orin-cuda
- Plan de cuantización: https://github.com/patrickbdevaney/llada2-orin-cuda/blob/main/QUANT_PLAN.md
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
