# Poindexter-Labs/Qwen4-35B-A3B-Lite

## Resumen

Qwen4-35B-A3B-Lite es una cuantización GGUF del modelo Qwen4-35B-A3B, publicada por Poindexter Labs. Se trata de una variante MoE (mixture of experts) del modelo base de Qwen, reducida mediante la técnica REAP a 224 de los 256 expertos enrutados por capa, manteniendo la selección de ocho expertos por token. El resultado es un archivo principal de 51.490 millones de parámetros que ocupa 15,98 GB en disco, un 31,7% menos que la cuantización UD-IQ2_XXS de Unsloth (23,40 GB), lo que la hace viable en hardware de consumo con llama.cpp.

La publicación incluye un adaptador AntiLoop de 6 MB para reducir la repetición durante el razonamiento y un archivo MTP opcional para decodificación especulativa (hasta dos tokens borrador por paso). La arquitectura subyacente es un transformer MoE con capacidad multimodal image-text-to-text, lo que permite entrada de imagen y texto. El modelo se distribuye bajo licencia Apache 2.0 y está pensado para inferencia local con llama.cpp, con un runtime parcheado que incorpora un kernel CUDA fusionado para el enrutamiento de 224 expertos.

La relevancia de esta ficha radica en que demuestra una estrategia de compresión agresiva (cuantización 2-bit con Engram escalado) que preserva buena parte del rendimiento del modelo original en tareas de razonamiento y tool calling, a costa de una ligera pérdida en algunos benchmarks y de un ecosistema de despliegue más restringido (requiere compilación parcheada o la revisión upstream concreta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 51.488.912.512 |
| Parametros activos | 8 expertos enrutados por token sobre 224 expertos por capa (modelo base: 256 expertos) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo del autor (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS con Engram Q2_0 (2-bit); adaptador AntiLoop en GGUF; archivo MTP draft en GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B original, un transformer MoE multimodal. La variante Lite aplica REAP (reducción de expertos) para conservar 224 de los 256 expertos enrutados por capa, manteniendo la activación de ocho expertos por token. El archivo principal integra un Engram de 2 bits (Q2_0) escalado, que reduce su tamaño de 11,52 GB a 5,76 GB respecto a la versión IQ4_NL de Unsloth. Se añade un adaptador AntiLoop de 6 MB que actúa como LoRA escalado para mitigar la repetición en cadenas de razonamiento largas, y un archivo MTP opcional de 1,13 GB para decodificación especulativa con hasta dos tokens borrador por paso.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La innovación técnica destacable es la combinación de reducción de expertos (REAP), cuantización 2-bit con Engram y un runtime llama.cpp parcheado con un kernel CUDA fusionado para el enrutamiento de 224 expertos, que según el autor incrementa el throughput de decodificación mediano un 9,1% sin MTP y un 7,2% con MTP-2 frente a la misma build upstream.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activable (`--reasoning on` en llama.cpp).
- Capacidad multimodal image-text-to-text (entrada de imagen y texto) heredada del modelo base.
- Tool calling y function calling: evaluado en BFCL v4 single-turn con razonamiento desactivado.
- Razonamiento matemático y científico: evaluado en AIME 2025 y GPQA Diamond.
- Decodificación especulativa mediante archivo MTP opcional (hasta dos tokens borrador por paso).
- Adaptador AntiLoop para reducir repetición y bucles en razonamiento prolongado.
- Soporte multilingüe limitado: la model card declara únicamente inglés (`en`).
- Compatible con endpoints OpenAI (`/v1/chat/completions`) a través de llama-server.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: el archivo principal de 15,98 GB permite cargar el modelo en GPUs con 16-24 GB de VRAM usando llama.cpp con mmap y manteniendo el Engram en memoria de sistema (`-ot per_layer_token_embd=CPU`), lo que facilita prototipado sin infraestructura cloud.
- Razonamiento matemático asistido: con modo de razonamiento activado y hasta 32.768 tokens generados, el modelo puede resolver problemas de competición tipo AIME (73,33% sin MTP, 80,00% con MTP-2 en la evaluación del autor), útil en herramientas educativas o de verificación de cálculos.
- Tool calling en agentes: la puntuación de 74,98-75,45% en BFCL v4 single-turn con razonamiento desactivado y salida limitada a 1.536 tokens lo hace adecuado para pipelines de agentes que invocan funciones con respuestas cortas y estructuradas.
- Asistente conversacional con contexto largo: la ventana de 32.768 tokens configurada permite gestionar conversaciones multi-turno o documentos extensos en un servidor llama-server local con endpoint compatible con OpenAI.
- Análisis de imágenes en local: la pipeline image-text-to-text permite describir, resumir o extraer información de imágenes en entornos sin conexión, siempre que se use el runtime y los archivos GGUF correctos.
- Evaluación comparativa de cuantizaciones: investigadores pueden reproducir los benchmarks AIME, GPQA y BFCL con el adaptador AntiLoop y el archivo MTP para estudiar el impacto de la reducción de expertos y la cuantización 2-bit en el rendimiento.
- Despliegue en LM Studio: mediante el plugin LAN Inference Endpoint, el servidor llama.cpp carga Lite con el adaptador AntiLoop y sirve como backend de chat para interfaces locales.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La baseline Unsloth usa UD-IQ2_XXS con Engram IQ4_NL; Lite incluye el adaptador AntiLoop. AIME usa dos intentos por problema; AIME y GPQA permitieron hasta 32.768 tokens generados por intento; BFCL usó razonamiento desactivado y techo de 1.536 tokens de salida.

| Modelo | MTP | AIME 2025 | GPQA Diamond | BFCL v4 single-turn |
|---|---|---:|---:|---:|
| Unsloth UD-IQ2_XXS | Off | 80,00% (48/60) | 79,29% (157/198) | 74,62% (2.717/3.641) |
| Unsloth UD-IQ2_XXS | MTP-2 | 80,00% (48/60) | 78,28% (155/198) | 74,54% (2.714/3.641) |
| Lite (Ours) | Off | 73,33% (44/60) | 77,78% (154/198) | 74,98% (2.730/3.641) |
| Lite (Ours) | MTP-2 | 80,00% (48/60) | 75,76% (150/198) | 75,45% (2.747/3.641) |

Impacto del adaptador AntiLoop en AIME 2025 (mismo GGUF REAP-224, MTP desactivado):

| Métrica AIME 2025 | Sin adaptador | Lite (Ours) |
|---|---:|---:|
| Intentos correctos | 43/60 | 44/60 |
| Tokens totales generados | 751.964 | 623.004 (−17,1%) |
| Intentos que alcanzaron el techo de salida | 13/60 | 8/60 |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal ocupa 15,98 GB en disco; con el adaptador AntiLoop y el archivo MTP-2 opcional el paquete completo suma 17,11 GB. A ello hay que añadir memoria para la caché KV y buffers de runtime, por lo que se recomienda al menos 20-24 GB de VRAM para contexto de 32K, o bien usar mmap y descargar el Engram a RAM de sistema con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: el autor proporciona un kernel CUDA fusionado para 224 expertos y una build de llama.cpp con CUDA; funciona en GPUs NVIDIA con toolchain CUDA. Para contexto completo y MTP se recomiendan GPUs de 24 GB o superiores (RTX 4090, RTX 3090, A100, H100); en GPUs de 16 GB puede requerir descarga parcial a RAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con mmap y Engram en CPU, aunque con menor throughput.
- Opciones de despliegue: llama.cpp (build parcheada del autor o revisión upstream `72a780e6a6b5e64aee96379f67765760003d7948`), llama-server con endpoint compatible OpenAI, LM Studio mediante el plugin LAN Inference Endpoint. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: el autor reporta un incremento del 9,1% (MTP off) y 7,2% (MTP-2) en throughput de decodificación mediano con su kernel fusionado frente a la build upstream. No se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Tamaño en disco |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Lite (Poindexter Labs) | 51,49 B totales, 8 expertos activos de 224 | 32.768 (config. de ejemplo) | apache-2.0 | GGUF | 15,98 GB (+1,13 GB MTP opcional) |
| Unsloth UD-IQ2_XXS (Qwen4-35B-A3B) | Modelo base completo (256 expertos) | no disponible | apache-2.0 (heredada) | GGUF | 23,40 GB |
| Qwen4-35B-A3B (modelo base) | 35 B nominales (A3B), MoE | no disponible | apache-2.0 | safetensors y otras | no disponible |

La comparativa directa se limita a la baseline Unsloth publicada por el propio autor. No se dispone de datos de otros modelos de la misma categoría (por ejemplo, otros MoE cuantizados de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de rendimiento frente a la baseline: en AIME 2025 sin MTP, Lite obtiene 73,33% frente al 80,00% de Unsloth UD-IQ2_XXS; en GPQA Diamond baja a 77,78% sin MTP y 75,76% con MTP-2. La reducción de expertos y la cuantización 2-bit tienen coste medible.
- Idiomas: la model card declara únicamente inglés (`en`); no hay evidencia de soporte multilingüe y el rendimiento en castellano no está documentado.
- Contexto: la configuración de ejemplo usa 32.768 tokens; no se confirma el contexto nativo máximo del modelo base ni el comportamiento más allá de esa ventana.
- Riesgo de alucinación: inherente a los modelos generativos; el adaptador AntiLoop reduce repetición pero no elimina errores factuales. Los benchmarks se recogieron en el runtime sin parchear, según el autor.
- Dependencia de runtime: el rendimiento reportado requiere una build específica de llama.cpp (revisión `72a780e6a6b5e64aee96379f67765760003d7948`) o la build parcheada del autor con el kernel CUDA fusionado; otras builds pueden no reproducir los resultados.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y el cumplimiento de sus términos.
- El adaptador AntiLoop es necesario para la configuración Lite reportada; su omisión altera los resultados de benchmarks y el comportamiento de razonamiento.
- No se dispone de información sobre sesgos conocidos, datos de entrenamiento ni evaluación de seguridad del modelo base en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Poindexter-Labs/Qwen4-35B-A3B-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Poindexter Labs: https://www.poindexterlabs.ai/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Plugin LAN Inference Endpoint para LM Studio: https://lmstudio.ai/cyberjack/lan-inference-endpoint
- Paper referenciado (arXiv:2510.13999): https://arxiv.org/abs/2510.13999
