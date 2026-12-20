# VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed

## Resumen

Matilda-Quokka-1-40B-MLX-3bit-Mixed es una cuantización en 3 bits mixtos del modelo Matilda-Quokka-1-40B de Maincode, realizada por VisualInference para su ejecución en Apple Silicon mediante la librería MLX. El modelo original tiene del orden de 40.000 millones de parámetros y combina capas de atención completa con capas DeltaNet (una arquitectura híbrida de atención lineal), lo que reduce el coste de memoria del estado recurrente frente a un transformer puramente atencional. La versión cuantizada ocupa 17,11 GiB de pesos y está pensada para Macs de 36 GiB o superiores.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo de 40B en hardware de consumo de Apple con cuantización agresiva (3,76 bits por peso de media) manteniendo una fidelidad alta frente al modelo en BF16: 99,5 % de acuerdo top-1 en tool calling y una divergencia KL de 0,007247 nats/token en una sesión de herramientas simulada de 16.522 tokens. Incluye soporte de tool calling, modo de razonamiento configurable y una plantilla de chat propia.

El modelo requiere un cargador MLX personalizado (`quokka.py`) por un Relay en FP32 tras la capa 43, por lo que hay que revisar el código antes de habilitar la ejecución remota.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención completa + DeltaNet (atención lineal), con Relay FP32 tras la capa 43 |
| Parametros totales | 40B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card reporta pruebas con 19.343 tokens de contexto final) |
| Tipos de cuantizacion | MLX affine, grupos de 64; 3 bits mixtos (embeddings, cabeza de salida, atención completa y QKV de DeltaNet a 4 bits; Relay, proyecciones a/b pequeñas de DeltaNet, convoluciones y normas sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 17,11 GiB de pesos, 3,76 bits por peso |

## Arquitectura y entrenamiento

El modelo base Matilda-Quokka-1-40B emplea una arquitectura híbrida que alterna 24 capas de atención completa con 72 estados DeltaNet, una variante de atención lineal con estado recurrente. Esta combinación permite un coste de memoria de contexto menor que un transformer denso equivalente: según la model card, a batch 1 el KV cache en BF16 añade 1,5 GiB por cada 16.384 tokens en las 24 capas de atención, mientras que los 72 estados DeltaNet suman unos 216 MiB más buffers de convolución. La cuantización de VisualInference mantiene en 4 bits los embeddings, la cabeza de salida, la atención completa y las proyecciones QKV de DeltaNet, y deja sin cuantizar el Relay, las proyecciones a/b pequeñas de DeltaNet, las convoluciones y las normas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta cuantización documenta el proceso de conversión (grupos affine de 64 en MLX) y las comprobaciones de fidelidad frente a BF16, pero no el entrenamiento. Se conservan el tokenizador, la plantilla de chat, la licencia y los avisos originales.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia y modo de razonamiento configurable (`reasoning_effort`, por defecto `xhigh`; también `low` y desactivado).
- Tool calling estructurado con argumentos en forma de diccionario y retorno de resultados con rol `tool`; ambos stop IDs habilitados.
- Razonamiento multi-paso y uso en agentes: la model card reporta una prueba real con Hermes Agent 0.19.0 de 22 peticiones y 18 llamadas a herramientas.
- Capacidad de seguir instrucciones complejas y tareas de programación: en la prueba de agente generó y probó una CLI de Python offline y un README.
- Capacidades multilingües: no disponibles (la model card menciona una prueba de traducción superada, sin detallar idiomas).
- Aritmética y resolución de intervalos verificadas en pruebas de humo.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Agentes autónomos en local sobre Apple Silicon: el modelo completó una tarea de 22 peticiones con 18 llamadas a herramientas en 13 minutos 32 segundos en un M5 Max de 36 GiB, con un pico de 25,33 GiB de MLX. Es adecuado para flujos de agente que requieran privacidad y no dependan de la nube.
- Asistentes de programación con tool calling: la fidelidad de 99,5 % en acuerdo top-1 de tool calling frente a BF16 permite integrarlo en pipelines que generan código, ejecutan pruebas y editan archivos, siempre que se acepte la latencia de 15,6 tokens/s de decodificación.
- Automatización de tareas de desarrollo offline: generación de CLIs, scripts y documentación (README) a partir de especificaciones, como demuestra la prueba con Hermes Agent.
- Procesamiento de contextos largos en local: con 19.343 tokens de contexto final y un pico de 22,11 GiB de MLX usando KV en BF16, es viable para análisis de documentos extensos o sesiones de agente con historial largo.
- Atención al cliente o conversación multi-turno con herramientas: el soporte de rol `tool` y de razonamiento configurable permite construir asistentes que consultan APIs locales o registros internos.
- Evaluación e investigación de cuantización: el modelo sirve como caso de estudio de cuantización mixta de 3 bits con métricas KL y acuerdo top-1 publicadas frente a BF16, útil para investigar el impacto de la cuantización en modelos híbridos.
- Despliegue en estaciones de trabajo Mac con requisitos de soberanía de datos: al ejecutarse íntegramente en local con MLX, encaja en entornos donde no se permite enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente a BF16 y resultados de una prueba de agente:

| Build MLX | Pesos (GiB) | Bits por peso | KL corto ↓ | KL tool ↓ | Acuerdo top-1 tool |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5 % |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0 % |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0 % |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7 % |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0 % |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0 % |

Las métricas KL se calcularon sobre 136 posiciones en respuestas cortas y 384 posiciones de asistente en una sesión de herramientas de 16.522 tokens. El acuerdo top-1 cuenta tokens siguientes coincidentes, no tareas completadas. En la prueba de agente en un M5 Max de 36 GiB, el build 3-bit Mixed terminó 4/4 archivos en 13m 32s con 18 llamadas a herramientas y 15,6 tokens/s de decodificación, con un pico de 25,33 GiB de MLX.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 17,11 GiB de pesos; la model card recomienda un Mac de 36 GiB o más para dejar margen a contexto, buffers temporales y otras aplicaciones. Con KV en BF16 a batch 1 se añaden 1,5 GiB por cada 16.384 tokens en las 24 capas de atención, más unos 216 MiB de estados DeltaNet y buffers de convolución.
- GPU recomendadas: Apple Silicon (M5 Max de 36 GiB probado en la model card). No está pensado para GPU NVIDIA; la model card menciona pruebas de humo en H200 con MLX, pero el formato es específico de MLX.
- ¿Cabe en GPU de consumo? En Mac de 36 GiB sí, con avisos de memoria de macOS en aproximadamente el 66 % de las muestras cuando hay otras aplicaciones abiertas. En Macs de 16 o 24 GiB no cabe con holgura.
- Opciones de despliegue: `mlx-lm==0.32.2`, `mlx==0.32.5` y `transformers==5.27.1`, con `--trust-remote-code` por el cargador personalizado `quokka.py`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 15,6 tokens/s de decodificación en el build 3-bit Mixed y 14,4 tokens/s en Agent Mixed sobre M5 Max de 36 GiB, excluyendo el procesamiento del prompt. En una simulación de agente con KV en 8 bits se midieron 13,7 tokens/s frente a 15,8 tokens/s con KV en BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-3bit-Mixed | 40B (no verificado) | no disponible | KL tool 0,007247; 99,5 % acuerdo top-1 tool; 15,6 tok/s en M5 Max | Apache 2.0 | Hugging Face, MLX |
| Matilda-Quokka-1-40B-MLX-4bit | 40B (no verificado) | no disponible | KL tool 0,001755; 100 % acuerdo top-1 tool; 20,62 GiB | Apache 2.0 | Hugging Face, MLX |
| Matilda-Quokka-1-40B-MLX-Agent-Mixed | 40B (no verificado) | no disponible | KL tool 0,001857; 100 % acuerdo top-1 tool; 19,00 GiB | Apache 2.0 | Hugging Face, MLX |
| Maincode/Matilda-Quokka-1-40B (BF16) | 40B (no verificado) | no disponible | Referencia de fidelidad | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otras familias o de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce divergencia frente a BF16: KL corto de 0,054597 nats/token, notablemente mayor que en los builds de 4 bits o superiores. En la prueba de agente, el build 3-bit Mixed omitió el nombre del código HTTP 104 en el mensaje final y recortó espacios en un caso sintético extra.
- Requiere ejecución de código remoto (`trust-remote-code`) por el cargador personalizado `quokka.py`; la model card recomienda revisarlo antes de habilitarlo.
- En Macs de 36 GiB con otras aplicaciones abiertas, macOS emitió avisos de memoria en aproximadamente el 66 % de las muestras durante la prueba de agente.
- La prueba de agente es una única tarea y no permite establecer la calidad global del modelo como agente, según la propia model card.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se dispone de información sobre sesgos, idiomas soportados, riesgos de alucinación específicos ni restricciones adicionales de la licencia Apache 2.0 más allá de las estándar.
- El modelo está orientado exclusivamente a MLX y Apple Silicon; no hay builds para CUDA, GGUF ni otros runtimes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Colección de builds MLX: https://huggingface.co/collections/VisualInference/matilda-quokka-1-40b-apple-silicon-mlx
- Cargador personalizado: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed/blob/main/quokka.py
- Build Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Build 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Build 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Build 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Build 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
- Registro HTTP de IANA citado en la prueba de agente: https://www.iana.org/assignments/http-status-codes/
