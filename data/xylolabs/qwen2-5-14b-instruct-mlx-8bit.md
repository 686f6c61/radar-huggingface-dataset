# Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit

## Resumen

Qwen2.5-14B-Instruct-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct, publicada por Xylolabs. El modelo base, desarrollado por Alibaba Qwen, es un transformer decoder-only de 14.770.033.664 parámetros (aproximadamente 14,77 mil millones) entrenado para instrucciones y conversación. Esta versión concreta no modifica el comportamiento del modelo original: su aportación es empaquetar los pesos en un formato nativo de MLX que permite ejecutar inferencia eficiente en Apple Silicon con una pérdida de calidad mínima respecto a la referencia BF16.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que trabajan en Mac con memoria unificada y quieren ejecutar un modelo de 14B sin depender de GPUs dedicadas. El autor reporta una divergencia KL media de 0,001753 y un acuerdo top-1 del 97,45% frente a la referencia BF16 en WikiText-2, lo que sitúa la cuantización de 8 bits muy cerca del modelo original en términos de distribución de probabilidad.

El repositorio ocupa 15,7 GB y está pensado para su uso con la librería `mlx_lm`. La licencia es Apache 2.0, heredada del modelo base, y el pipeline declarado es text-generation. No se especifican idiomas soportados en los metadatos, aunque el modelo base Qwen2.5 tiene cobertura multilingüe conocida; esta ficha solo afirma lo que consta en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantización afín de 8 bits con grupo de tamaño 64 |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información del repositorio; el autor reporta ventanas de 8K a 32K según memoria unificada |
| Tipos de cuantizacion | 8 bits afín (g=64) con normas, escalas y sesgos en BF16; existe una variante 4 bits OBS del mismo autor |
| Idiomas soportados | no disponible en los metadatos del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-14B-Instruct, un transformer decoder-only con atención causal estándar, normalización RMSNorm y capas de feed-forward con activación SwiGLU. Esta publicación no entrena el modelo desde cero: aplica una cuantización afín de 8 bits con tamaño de grupo 64 sobre los pesos originales, manteniendo normas, escalas y sesgos en BF16 para preservar precisión numérica. El autor menciona que la variante de 4 bits utiliza calibración Hessian OBS, pero para la versión de 8 bits no se detalla el método de calibración más allá del esquema afín.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La contribución del repositorio es exclusivamente de cuantización y empaquetado para MLX, no de arquitectura ni de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo Instruct original.
- Razonamiento y matemáticas de nivel medio-alto propio de un modelo de 14B, aunque no se aportan benchmarks en esta publicación.
- Generación de código: el modelo base Qwen2.5-14B-Instruct está orientado a instrucciones y cubre tareas de programación, si bien esta ficha no incluye evaluaciones específicas.
- Soporte de tool calling y function calling: no confirmado en la información del repositorio; depende de las capacidades del modelo base y del template de chat empleado.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta publicación.
- Capacidades multilingües: no declaradas en los metadatos; el modelo base Qwen2.5 es multilingüe, pero no se aporta lista de idiomas.
- Modo thinking explícito, visión o audio: no disponibles en esta variante.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: un desarrollador puede cargar el modelo con `mlx_lm.generate` en un MacBook Pro de 36 GB o más y usarlo para autocompletar, revisar código o explicar fragmentos sin enviar datos a la nube, aprovechando que el modelo corre íntegramente en memoria unificada.
- Prototipado de chatbots en Apple Silicon: con 15,7 GB de pesos y ventanas de 8K a 32K según el equipo, es adecuado para construir prototipos de atención al cliente o asistentes conversacionales en un Mac mini de 24 GB con contexto de 8K.
- Procesamiento de documentos largos en local: la ventana de 32K en equipos de 36 GB o más permite resumir informes, extraer entidades o responder preguntas sobre contratos y artículos sin salir del portátil.
- Evaluación de calidad de cuantizaciones: el repositorio incluye métricas de divergencia KL y acuerdo top-1 frente a BF16, lo que lo convierte en una referencia útil para comparar esquemas de cuantización en MLX dentro de un pipeline de investigación.
- Generación de código en entornos con requisitos de privacidad: equipos de ingeniería que no pueden usar APIs externas pueden desplegar esta variante para tareas de generación y revisión de código, siempre que validen el comportamiento del modelo base en su dominio.
- Educación e investigación en NLP: sirve como modelo de referencia de 14B ejecutable en hardware de consumo Apple para experimentos de prompting, evaluación de sesgos o estudios de alineación sin infraestructura GPU.
- Inferencia por lotes en Mac Studio: con 64 GB o más de memoria unificada se puede mantener el modelo residente y procesar colas de peticiones con contexto de 32K, útil para tareas de anotación o generación masiva de texto.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afín g=64, BF16 en normas/escalas/sesgos) | 15,69 GB | 0,001753 | 97,45% | 0,000887 | 98,16% |
| MLX 4-bit OBS (mixta 4/6/8 bits, g=64, BF16) | 8,54 GB | 0,070046 | 90,07% | 0,020581 | 94,17% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 15,69 GB solo para los pesos; hay que añadir la caché KV y el overhead del runtime MLX.
- Equipos Apple Silicon soportados según el autor: MacBook Pro o Mac mini con 24 GB (contexto 8K), MacBook Pro con 36 GB (32K), MacBook Pro o Mac mini con 48 GB (32K), MacBook Pro o Mac Studio con 64 GB (32K), Mac Studio con 128 GB (32K) y Mac Studio Ultra con 256 GB (32K).
- GPU dedicadas: no aplica; el formato MLX está diseñado para Apple Silicon y no se documenta soporte en CUDA.
- Cabe en GPU de consumo: no en el sentido habitual de VRAM dedicada; sí en equipos Apple con memoria unificada de 24 GB o más.
- Opciones de despliegue: `mlx_lm.generate` según el ejemplo del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14,77B | 8K–32K según equipo (no confirmado en metadatos) | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 4 descargas |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | 14,77B (cuantizado 4-bit mixto) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14,77B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparación con otras familias (Llama 3.1 8B, Mistral 7B) no se incluye porque la información proporcionada no aporta datos de rendimiento comparables. No disponible.

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible frente a BF16 (KL de 0,001753 en WikiText-2), pequeña pero no nula; para tareas sensibles a la precisión conviene validar contra el modelo original.
- No se han publicado evaluaciones de sesgos, toxicidad o alucinación para esta variante; los riesgos del modelo base se heredan sin mitigación adicional documentada.
- El modelo base Qwen2.5-14B-Instruct puede alucinar en dominios especializados y en preguntas factuales; no hay datos específicos de esta cuantización.
- La lista de idiomas soportados no está declarada en el repositorio; no se debe asumir cobertura multilingüe sin verificación empírica.
- El soporte de tool calling y de modo agente no está confirmado para esta variante; depende del template de chat y del runtime MLX empleado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de las dependencias de MLX.
- El repositorio tiene muy poca tracción (4 descargas, 0 likes) y una única actualización fechada en 2026-12-03; no hay garantía de mantenimiento ni de soporte.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a servidores x86 con GPU dedicada sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
