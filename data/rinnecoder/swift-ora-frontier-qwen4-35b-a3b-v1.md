# RinneCODER/Swift-Ora-Frontier-Qwen4-35B-A3B-v1

## Resumen

Swift-Ora-Frontier-Qwen4-35B-A3B-v1 es un paquete de inferencia de generación de texto optimizado para Apple Silicon, publicado por el usuario RinneCODER. Combina un modelo objetivo Qwen4 35B A3B en cuantización mixta (denominado Swift Qwen4), un modelo borrador DFlash2 ajustado localmente para decodificación especulativa, un adaptador Thinkingless y una versión modificada del motor de inferencia Splash con rutas de ejecución en Metal y Neural Engine (ANE).

El modelo objetivo deriva de Qwen4-35B-A3B a través de Swift-Qwen4-35B-A3B y sigue el diseño de tablas compartidas de Ora Computing. Los pesos completos declarados en los metadatos del Hub ascienden a 56.376.690.560 parámetros y el repositorio ocupa 24,8 GB.

Su relevancia reside en que ofrece un flujo completo y reproducible para ejecutar un modelo de 35B con activaciones dispersas (A3B) en un Mac con memoria unificada, con decodificación especulativa adaptativa y un benchmark propio que reporta 94,76 tokens/s en decodificación y 70,42 tokens/s de extremo a extremo en un M5 Pro de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE, nomenclatura A3B); el paquete incluye decodificación especulativa con modelo borrador DFlash2 y adaptador Thinkingless |
| Parametros totales | 56.376.690.560 (pesos completos según metadatos del Hub) |
| Parametros activos | No disponible explícitamente; la nomenclatura A3B sugiere aproximadamente 3B activos, sin cifra confirmada en la información proporcionada |
| Longitud de contexto | 262.144 tokens (límite impuesto por el lanzador) |
| Tipos de cuantizacion | Cuantización mixta (mixed-bit) con tabla de búsqueda compartida e imatrix; pesos en GGUF en dos fragmentos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF (dos shards; el segundo contiene la tabla de búsqueda compartida) |

## Arquitectura y entrenamiento

El componente objetivo es una cuantización mixta local de Swift Qwen4, derivada de Qwen4-35B-A3B y con un diseño de capas y tabla compartida basado en Qwen4-35B-A3B-Ora-GGUF (con crédito a Unsloth). El paquete añade un modelo borrador DFlash2 adaptado a partir de Swift-Qwen4-35B-A3B-Dflash2-Agent: la versión v1 ajustó la proyección descendente y el núcleo de convolución de la última capa del borrador, así como la norma de salida, usando capturas locales de verificación del objetivo. Los metadatos de entrenamiento del borrador incluyen el hash inicial, la época seleccionada y métricas de validación.

El adaptador Thinkingless se carga por separado y permite desactivar el modo de razonamiento. El motor es un fork de Splash que añade rutas de ejecución Frontier para Metal y ANE, ajustes de verificación adaptativa y programas ANE compilados para cinco capas del borrador y cuarenta bloques de expertos compartidos. GMP se instala de forma independiente. No se proporcionan datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con la API de OpenAI (`/v1/chat/completions`).
- Razonamiento desactivable mediante `enable_thinking: false` y `reasoning_effort: "off"`, gracias al adaptador Thinkingless.
- Decodificación especulativa con borrador DFlash2 y verificación adaptativa, con variación entre ejecuciones.
- Ejecución local en Apple Silicon con rutas Metal y Neural Engine; se puede forzar solo Metal con `--metal`.
- Contexto configurable hasta 262.144 tokens mediante el lanzador.
- Servidor local en loopback (puerto 8196) con API compatible con endpoints.
- Capacidad de cálculo aritmético verificada en la prueba de humo del autor (37 × 19 + 11 = 714).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso más allá de la referencia al borrador Agent.

## Casos de uso

- Asistente conversacional local en Mac: el servidor expone una API compatible con OpenAI en loopback, lo que permite conectar clientes existentes sin adaptadores adicionales y mantener los datos en el equipo.
- Razonamiento con modo thinking desactivado: el adaptador Thinkingless reduce la latencia en tareas directas donde no se necesita cadena de razonamiento, útil en chat interactivo.
- Procesamiento de documentos largos: el lanzador admite hasta 262.144 tokens de contexto, adecuado para resumir o consultar repositorios y transcripciones extensas, aunque la calidad a esa longitud no está validada.
- Evaluación de decodificación especulativa: el repositorio incluye `benchmark.json` con métricas agregadas y por tarea, útil para investigadores que comparan borradores y configuraciones de verificación adaptativa.
- Prototipado de inferencia en Apple Silicon: el paquete incluye código fuente del motor, programas ANE compilados y requisitos reproducibles, lo que facilita experimentar con rutas Metal y ANE en un M5 Pro o similar.
- Generación de código y cálculo en entornos de desarrollo local: la prueba de humo valida aritmética básica; el autor advierte de revisar código y respuestas antes de confiar en ellos.

## Benchmarks y rendimiento

El autor publica resultados en `benchmark.json` obtenidos en un M5 Pro con 24 GB de memoria unificada, dos pasadas sobre seis cargas de un solo flujo y 2.688 tokens de salida:

| Metrica | Valor |
|---|---|
| Velocidad en decodificacion | 94,76 tokens/s |
| Velocidad de extremo a extremo | 70,42 tokens/s |
| Tokens propuestos por el borrador | 4.083 |
| Tokens aceptados por el verificador | 1.747 |
| Comprobaciones de respuesta superadas | 7 de 8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte de que estos datos son históricos, de un único Mac, y no establecen precisión ni velocidad generales en otro hardware.

## Requisitos de hardware

- Memoria: aproximadamente 25 GB para la descarga, más espacio para compilación, descompresión y estado local; la máquina de referencia es un M5 Pro con 24 GB de memoria unificada.
- Sistema: macOS 26.4 o posterior, Xcode completo con Metal Toolchain, Homebrew en `/opt/homebrew` y la CLI de Hugging Face.
- GPU: orientado a Apple Silicon con Metal y Neural Engine; no se documenta soporte para GPU NVIDIA ni CUDA.
- Cabida en GPU de consumo: no hay datos para GPU dedicadas; en Apple Silicon requiere al menos 24 GB de memoria unificada según la referencia.
- Despliegue: motor propio basado en Splash (Makefile y `adaptive.mk`), servidor local en `127.0.0.1:8196`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 94,76 tokens/s en decodificación y 70,42 tokens/s de extremo a extremo en el M5 Pro de referencia, con variación entre ejecuciones por la verificación adaptativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Ora-Frontier-Qwen4-35B-A3B-v1 | 56,4B (pesos completos) | 262.144 tokens | 94,76 tok/s decodificación en M5 Pro (benchmark propio) | Apache 2.0 | Hugging Face, ejecución local en Apple Silicon |
| Qwen4-35B-A3B | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face |
| Swift-Qwen4-35B-A3B | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B-Ora-GGUF | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face |

No hay datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de velocidad y precisión proceden de un único Mac (M5 Pro, 24 GB) y no garantizan el mismo comportamiento en otro hardware.
- La calidad a 262.144 tokens de contexto no está validada por el benchmark.
- El autor recomienda revisar respuestas y código generados antes de confiar en ellos; el riesgo de alucinación no está cuantificado.
- La verificación adaptativa puede producir variación entre ejecuciones.
- El tokenizador emitió una advertencia de regex en Transformers al arrancar; la tokenización fuera de la prueba de humo no está validada de forma independiente.
- Requiere macOS 26.4 o posterior, Xcode completo con Metal Toolchain y GMP instalado aparte; la compatibilidad de hardware y sistema puede variar.
- El uso comercial está permitido por la licencia Apache 2.0, pero deben revisarse `LICENSE` y `THIRD_PARTY_NOTICES` por componentes de terceros.
- No se documentan idiomas soportados, sesgos conocidos ni soporte de tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RinneCODER/Swift-Ora-Frontier-Qwen4-35B-A3B-v1
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Borrador DFlash2 Agent: https://huggingface.co/quant-mind/Swift-Qwen4-35B-A3B-Dflash2-Agent
- Adaptador Thinkingless: https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-Ora-GGUF: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Motor Splash: https://github.com/incoai/splash
