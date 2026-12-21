# VisualInference/Matilda-Quokka-1-40B-MLX-8bit

## Resumen

Matilda-Quokka-1-40B-MLX-8bit es una cuantización en 8 bits del modelo Matilda-Quokka-1-40B de Maincode, realizada por VisualInference para su ejecución en Apple Silicon mediante el framework MLX. El modelo base emplea una arquitectura híbrida que combina capas de atención clásica con capas DeltaNet (un mecanismo de atención lineal), e incorpora un módulo denominado Relay tras la capa 43 que se mantiene en FP32 en esta conversión. El resultado es un port independiente que requiere un loader personalizado de MLX (`quokka.py`) para cargar los pesos correctamente.

La relevancia de esta ficha radica en que se trata de una build orientada a Macs de gama alta: los pesos ocupan 38,80 GiB en 8 bits, lo que exige un equipo con al menos 48-64 GiB de memoria unificada para operar con contexto real. El autor publica seis builds con distintos niveles de cuantización (de 3 bits mixtos a 8 bits) y ofrece comparaciones de divergencia KL frente a BF16, lo que permite elegir el compromiso entre fidelidad y huella de memoria.

El modelo está etiquetado para generación de texto, conversación y tool calling, con licencia Apache 2.0 y soporte de plantilla de chat con niveles de esfuerzo de razonamiento (`low`, `xhigh`) y modo thinking desactivable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas de atención + 72 estados DeltaNet (atención lineal), con módulo Relay en FP32 tras la capa 43 |
| Parametros totales | 40B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explícita; el autor documenta 16.384 tokens de KV en BF16 y pruebas con sesiones de 19.343 tokens |
| Tipos de cuantizacion | MLX affine con grupos de 64; 8 bits en esta build (el autor publica además 3-bit Mixed, Agent Mixed, 4-bit, 5-bit y 6-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 41,7 GB; pesos de 38,80 GiB) |

## Arquitectura y entrenamiento

El modelo base Matilda-Quokka-1-40B de Maincode presenta una arquitectura híbrida poco convencional: combina 24 capas de atención estándar con 72 estados de DeltaNet, un mecanismo de atención lineal que reduce el coste de memoria del contexto largo. Además, incorpora un componente llamado Relay que, en esta conversión a MLX, se mantiene en precisión FP32 tras la capa 43 para preservar la fidelidad numérica. Las proyecciones a/b de DeltaNet, las convoluciones y las normas también permanecen sin cuantizar.

La cuantización aplicada por VisualInference usa cuantización afín de MLX con grupos de 64, lo que da un promedio de 8,52 bits por peso. El autor documenta que la conversión se validó reconstruyendo los pesos en BF16 y ejecutando el runtime de Transformers de Maincode, midiendo divergencia KL en 136 posiciones de respuestas cortas y 384 posiciones de asistente en una sesión de tool calling de 16.522 tokens. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat.
- Razonamiento configurable: la plantilla admite niveles de esfuerzo (`low`, `xhigh`) y permite desactivar el modo thinking.
- Tool calling estructurado con argumentos en forma de diccionario y retorno de resultados con rol `tool`.
- Capacidad de agente multi-paso: el autor documenta una prueba con Hermes Agent 0.19.0 de 22 peticiones que incluye consulta de una tabla HTTP, construcción de un CLI en Python y redacción de un README.
- Capacidades multilingües: no disponibles (el autor menciona pruebas de traducción en smoke tests, sin detallar idiomas).
- Razonamiento aritmético y resolución de intervalos verificados en smoke tests sobre H200 con MLX.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Agentes autónomos en local sobre Apple Silicon: el modelo puede ejecutar tareas de múltiples pasos con tool calling estructurado, como demuestra la prueba con Hermes Agent (18-22 llamadas a herramientas en una tarea de generación de CLI y documentación). Es adecuado porque combina razonamiento con invocación fiable de herramientas y cabe en un Mac de 64 GiB.
- Asistentes de programación con contexto largo: los 72 estados DeltaNet permiten manejar sesiones de más de 19.000 tokens con un coste de KV reducido (aproximadamente 216 MiB para los estados más buffers de convolución), lo que lo hace útil para revisar repositorios o mantener conversaciones largas sobre código.
- Automatización de tareas de oficina y scripting: la capacidad de generar código Python y validarlo contra pruebas (el autor reporta 16-17 tests superados en la prueba de agente) lo hace apto para pipelines locales de generación y verificación de scripts.
- Procesamiento de documentación técnica: la ventana de contexto efectiva y el modo thinking desactivable permiten resumir y reescribir documentación (README, referencias de API) con control del coste de razonamiento.
- Análisis y transformación de datos estructurados: el soporte de tool calling con argumentos en diccionario facilita integrar el modelo con funciones locales que consulten registros, tablas o APIs internas.
- Despliegue privado sin conexión: al ejecutarse íntegramente en local con MLX y licencia Apache 2.0, es adecuado para entornos con requisitos de confidencialidad donde no se puede enviar datos a APIs externas.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de KL y acuerdo top-1 frente a BF16 para seis builds, lo que permite usar esta familia como referencia para estudiar el impacto de la cuantización en modelos híbridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a BF16:

| Build MLX | Pesos (GiB) | Bits por peso | KL corto ↓ | KL tool ↓ | Acuerdo top-1 tool |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5% |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0% |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0% |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7% |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0% |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0% |

Resultados de la prueba con Hermes Agent 0.19.0 en un Mac de 36 GiB M5 Max (una ejecución por build mixto, thinking desactivado, KV en BF16):

| Build | Resultado | Tiempo | Llamadas a herramienta | Tokens/s decodificación | Pico MLX |
|---|---|---:|---:|---:|---:|
| 3-bit Mixed | Completado, 4/4 archivos | 13m 32s | 18 | 15,6 | 25,33 GiB |
| Agent Mixed | Límite alcanzado, 3/4 archivos | 10m 12s | 22 | 14,4 | 26,15 GiB |

La build de 8 bits no se probó en Hermes según el autor. En simulación de agente con Agent Mixed, el KV en BF16 alcanzó 22,11 GiB de pico y 15,8 tokens/s, frente a 21,31 GiB y 13,7 tokens/s con KV en 8 bits.

## Requisitos de hardware

- VRAM/memoria unificada para inferencia: los pesos de esta build ocupan 38,80 GiB. El autor recomienda dejar margen adicional para contexto, buffers temporales y otras aplicaciones. En un Mac de 36 GiB sugiere usar la build 3-bit Mixed en su lugar.
- Crecimiento por contexto: en batch 1, el KV en BF16 añade 1,5 GiB por cada 16.384 tokens en las 24 capas de atención; los 72 estados DeltaNet añaden unos 216 MiB más buffers de convolución.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 48-64 GiB para esta build de 8 bits (Mac Studio, MacBook Pro M-series de gama alta). El autor realizó smoke tests sobre H200 con MLX, pero el objetivo declarado es Apple Silicon.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo con 24 GiB; sí en Macs de gama alta con memoria unificada suficiente.
- Opciones de despliegue: `mlx-lm==0.32.2`, `mlx==0.32.5` y `transformers==5.27.1`, con `trust_remote_code=True` para cargar el loader personalizado `quokka.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el autor reporta 14,4-15,8 tokens/s de decodificación en un M5 Max de 36 GiB con builds mixtas; no hay cifras para esta build de 8 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-8bit (esta ficha) | 40B (no verificado) | No disponible (pruebas con ~19k tokens) | Apache 2.0 | Hugging Face, MLX | Cuantización 8 bits, requiere loader personalizado |
| Matilda-Quokka-1-40B-MLX-4bit | 40B (no verificado) | Igual que el base | Apache 2.0 | Hugging Face, MLX | 20,62 GiB, KL corto 0,015411 |
| Matilda-Quokka-1-40B-MLX-3bit-Mixed | 40B (no verificado) | Igual que el base | Apache 2.0 | Hugging Face, MLX | 17,11 GiB, pensado para Macs de 36 GiB |
| Maincode/Matilda-Quokka-1-40B (BF16) | 40B (no verificado) | Igual que el base | Apache 2.0 | Hugging Face, Transformers | Modelo original sin cuantizar |

No se dispone de información sobre modelos de otros autores comparables en la misma categoría (híbridos atención + DeltaNet de 40B en MLX).

## Limitaciones y advertencias

- El modelo requiere código remoto (`quokka.py`) para cargar el módulo Relay en FP32 tras la capa 43; el autor recomienda revisar ese archivo antes de habilitar `trust_remote_code`.
- Esta build de 8 bits no fue probada en Hermes Agent según el propio autor, por lo que su comportamiento como agente no está verificado empíricamente.
- Los pesos ocupan 38,80 GiB, lo que deja poco margen en equipos de 48 GiB y hace inviable su uso en Macs de 36 GiB con contexto amplio.
- En las pruebas con builds mixtas en un Mac de 36 GiB, macOS emitió avisos de memoria en aproximadamente el 66% de las muestras con otras aplicaciones abiertas.
- El autor advierte que una única tarea de agente no permite establecer la calidad general del modelo como agente.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación documentados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el código personalizado deben cumplir sus propios avisos, que se incluyen en el repositorio.
- El recuento de parámetros de 40B no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- No se documenta soporte para GPUs NVIDIA en producción, solo smoke tests sobre H200 con MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Colección de builds MLX: https://huggingface.co/collections/VisualInference/matilda-quokka-1-40b-apple-silicon-mlx
- Loader personalizado: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit/blob/main/quokka.py
- Build 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Build Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Build 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Build 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Build 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Registro HTTP de IANA citado en las pruebas: https://www.iana.org/assignments/http-status-codes/
