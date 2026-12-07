# Renesas/Qwen3-0.6B-GGUF

## Resumen

Qwen3-0.6B-GGUF es una distribucion del modelo Qwen3-0.6B de Alibaba Qwen, empaquetada por Renesas para su plataforma de hardware X5H (familia R-Car, orientada a automocion y sistemas embebidos). El modelo original es un transformer causal autorregresivo de 0,6 mil millones de parametros (751.632.384 parametros reales en safetensors), con atencion de consultas agrupadas (GQA), QK-norm y embeddings de entrada/salida atados. Esta publicacion concreta no es un modelo nuevo: es una adaptacion de despliegue con pesos GGUF y binarios precompilados que ejecutan el modelo en la NPU del chip mediante cuantizacion W4A16.

La relevancia de esta ficha es practica: demuestra como un LLM pequeno de proposito general puede ejecutarse en un SoC embebido con aceleracion NPU, con un rendimiento medido de 1668,2 tokens/s en prefill (batch 480) y 56 tokens/s en generacion sobre un dispositivo NPX6. Para desarrolladores de sistemas empotrados, automatizacion industrial o automocion, este repositorio ofrece una via reproducible para llevar inferencia de lenguaje natural al borde sin GPU dedicada.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 5,2 GB e incluye tanto el GGUF en fp16 como los binarios del runner, firmware y modulos de kernel necesarios para el despliegue en la placa X5H con SDK v4.32.0 o v4.38.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autorregresivo con GQA, QK-norm y embeddings atados |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 posiciones (max_position_embeddings) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) para NPU; GGUF fp16 incluido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fp16) y binarios precompilados W4A16 para X5H |
| Capas | 28 |
| Dimensión oculta | 1024 |
| Dimensión FFN | 3072 |
| Cabezas de atencion | 16 (8 KV, group size 2) |
| Dimensión de cabeza | 128 |
| Vocabulario | 151.936 |
| RMS norm epsilon | 1e-6 |
| RoPE theta | 1.000.000,0 |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder-only con atencion de consultas agrupadas (16 cabezas de consulta frente a 8 de clave/valor), normalizacion QK, RMSNorm con epsilon 1e-6 y embeddings de entrada y salida compartidos (tie_word_embeddings), lo que reduce el recuento de parametros efectivos. Usa RoPE con theta de 1.000.000,0 y admite hasta 40.960 posiciones de contexto. La model card de esta distribucion no detalla el corpus de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original Qwen3-0.6B y no se reproduce aqui.

La innovacion de esta publicacion no esta en el entrenamiento sino en el despliegue: Renesas proporciona un runner precompilado que ejecuta el modelo con cuantizacion W4A16 sobre la NPU del X5H, con variantes de tamano de secuencia (s256, s512, s1024, s1536) y una version "fin8" adicional. El paquete incluye firmware, modulos de kernel y un script de configuracion de la NPU, de modo que el flujo de instalacion es reproducible en la placa.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, segun el runner.
- Razonamiento basico y respuesta a instrucciones, heredado del modelo base Qwen3-0.6B.
- Generacion de codigo y resolucion de problemas matematicos sencillos, limitada por el tamano del modelo.
- Soporte de contexto largo de hasta 40.960 tokens a nivel de arquitectura, aunque el rendimiento efectivo dependera de la variante de secuencia del runner (256 a 1536 tokens en las builds incluidas).
- Compatibilidad con endpoints (tag "endpoints_compatible") para integracion en servicios de inferencia.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada para esta distribucion.

## Casos de uso

- Asistente de voz o texto en cabina de automocion: el modelo cabe en la NPU del X5H y permite comandos en lenguaje natural y dialogos cortos sin conexion a la nube, con 56 tokens/s de generacion suficientes para respuestas habladas.
- Clasificacion y extraccion de informacion en el borde: procesar textos de sensores, registros o mensajes de diagnostico en el propio dispositivo, evitando enviar datos a servidores externos.
- Automatizacion industrial embebida: integrar un asistente de operador en paneles HMI o PLC con capacidad de lenguaje natural, aprovechando el prefill de 1668 tokens/s para prompts largos.
- Prototipado rapido de aplicaciones LLM en hardware Renesas: usar el runner precompilado y el GGUF fp16 para validar flujos de inferencia antes de optimizar.
- Generacion de resumenes y respuestas cortas en dispositivos IoT con recursos limitados, donde un modelo de 0,6 B es adecuado frente a alternativas mayores.
- Educacion y demostraciones: servir como ejemplo reproducible de despliegue de un LLM en NPU para cursos de sistemas empotrados o IA en el borde.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del runner en la placa X5H:

| Modelo | Precision | Dispositivo | Prefill (tokens/s, batch 480) | Generacion (tokens/s) |
|---|---|---|---|---|
| Qwen3-0.6B | W4A16 | NPX6 (X5H) | 1668,2 | 56 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Placa Renesas X5H con SDK v4.32.0 o v4.38.0, imprescindible para ejecutar los binarios incluidos.
- Memoria: el repositorio ocupa 5,2 GB; el GGUF fp16 y los binarios deben copiarse a la placa. La VRAM/NPU estimada para W4A16 no se detalla en la informacion disponible.
- GPU dedicada: no necesaria; el modelo esta pensado para la NPU integrada del X5H.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no documentada para esta distribucion; el GGUF fp16 podria cargarse en herramientas genericas, pero el rendimiento no esta medido.
- Opciones de despliegue: runner propietario `qwen3-0p6b-w4a16-batched-runner` sobre la placa; llama.cpp, vLLM, Ollama o TGI no estan documentados para esta publicacion.
- Latencia y throughput: 1668,2 tokens/s en prefill y 56 tokens/s en generacion segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Renesas/Qwen3-0.6B-GGUF | 751,6 M | 40.960 | Apache 2.0 | NPU X5H (W4A16) | Optimizado para hardware Renesas |
| Qwen/Qwen3-0.6B | 0,6 B | 40.960 | Apache 2.0 | GPU/CPU generico | Modelo base original |
| Llama 3.2 1B | 1,2 B | 128.000 | Llama 3.2 Community | GPU/CPU | Mayor contexto, licencia mas restrictiva |
| Gemma 2 2B | 2,6 B | 8.192 | Gemma Terms | GPU/CPU | Mayor calidad, contexto menor |

Los datos de rendimiento comparativo de calidad no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 0,6 B: capacidad de razonamiento y conocimiento limitada; propenso a errores en tareas complejas y a alucinaciones en dominios especializados.
- La distribucion esta atada al hardware X5H y al SDK de Renesas; no es portable a otras plataformas sin recompilar o usar el GGUF generico.
- Las variantes de secuencia del runner (256 a 1536 tokens) limitan el contexto efectivo en la practica, muy por debajo de los 40.960 teoricos.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- No se documentan sesgos especificos ni evaluaciones de seguridad para esta distribucion.
- Aunque la licencia es Apache 2.0, el uso comercial del runner y del firmware de Renesas puede estar sujeto a terminos adicionales no detallados.
- La fecha de creacion del repositorio (2026) y la ausencia de likes y descargas bajas (263) sugieren una publicacion reciente y con poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
