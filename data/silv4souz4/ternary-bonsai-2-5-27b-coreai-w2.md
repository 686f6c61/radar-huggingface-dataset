# silv4souz4/ternary-bonsai-2.5-27b-coreai-w2

## Resumen

Ternary Bonsai 2.5 27B Core AI es una conversión de formato del modelo `prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit` al contenedor `.aimodel` de Apple Core AI, realizada por el usuario independiente silv4souz4. El modelo original, desarrollado por Prism ML a partir de Qwen3.8-27B de Alibaba Cloud, es un modelo de visión-lenguaje de 27 000 millones de parámetros cuyas matrices de pesos grandes son ternarias con valores en {-s, 0, +s}, lo que permite almacenarlo en 8,8 GB y ejecutarlo en un Mac de 24 GB de memoria unificada.

La arquitectura es híbrida Qwen3.5: 64 capas con el patrón `[Gated DeltaNet x3, attention] x16`, tamaño oculto de 5120, vocabulario de 248 320 tokens, una torre de visión ViT de 27 capas y una cabeza MTP (multi-token prediction) para decodificación especulativa. La conversión preserva los pesos ternarios exactamente como int2 con sus escalas originales, de modo que no introduce pérdida de cuantización adicional; según el autor, la generación greedy coincide token a token con el runtime oficial MLX en 12 de 13 pruebas.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de 27B con capacidades de visión y razonamiento en hardware de consumo Apple Silicon (probado en un M5 con 24 GB bajo macOS 27), sin depender de servidores. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 64 capas `[Gated DeltaNet x3, attention] x16`, hidden size 5120, ViT de 27 capas, cabeza MTP |
| Parámetros totales | 27 000 millones (aproximado, según denominación del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (tamaño de la caché de atención exportada) |
| Tipos de cuantización | Pesos ternarios {-s, 0, +s} almacenados como int2 con escalas originales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI), 20 assets; embeddings en `.npz`; tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención estándar en una proporción 3:1, repetida 16 veces hasta completar 64 capas. Incorpora una torre de visión ViT de 27 capas exportada para resolución 448x448 (los hosts recortan y redimensionan la imagen de entrada) y una cabeza MTP para decodificación especulativa en modo greedy. Los pesos ternarios se almacenan como int2 sin recuantización adicional, preservando las escalas del modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card indica que el modelo se construyó a partir de Qwen3.8-27B de Alibaba Cloud, por lo que hereda las características de entrenamiento de esa familia, pero no se detallan en la documentación disponible. La innovación técnica destacable es la representación ternaria de las matrices de pesos grandes, que reduce el peso del modelo a 8,8 GB manteniendo la fidelidad matemática del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Razonamiento en texto, con modo de pensamiento (`--thinking`) y niveles de esfuerzo configurables (`low`, `medium`, `xhigh`).
- Generación y razonamiento sobre código.
- Respuesta a preguntas sobre una única imagen (pipeline image-text-to-text), con entrada de imagen a 448x448.
- Decodificación especulativa mediante cabeza MTP, únicamente en modo greedy.
- Muestreo configurable (`--amostrar`) además de la generación greedy.
- Soporte de prompt de sistema (`--sistema`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking y los niveles de esfuerzo sugieren razonamiento extendido, pero no se documenta orquestación de agentes.

## Casos de uso

- Asistente de chat local en Mac: el modelo permite mantener conversaciones multi-turno completamente en local en un Mac de 24 GB, sin conexión a servicios externos, gracias a su peso de 8,8 GB y su ventana de 8192 tokens.
- Preguntas sobre imágenes en dispositivo: con la torre de visión de 448x448, se puede consultar el contenido de una fotografía (por ejemplo, leer un cartel o describir un objeto) desde la línea de comandos, adecuado para escenarios de privacidad donde la imagen no debe salir del equipo.
- Generación de código en local: el modelo puede escribir funciones (por ejemplo, distancia de edición entre cadenas) desde el host Swift con decodificación especulativa, útil para prototipado rápido sin depender de la nube.
- Razonamiento con esfuerzo configurable: los niveles `low`, `medium` y `xhigh` permiten ajustar el coste computacional al tipo de tarea, desde respuestas rápidas hasta problemas que requieren cadenas de razonamiento largas.
- Evaluación de modelos ternarios en Apple Silicon: investigadores pueden usar esta conversión para medir la fidelidad de la cuantización ternaria frente al runtime MLX oficial, ya que el autor reporta coincidencia token a token en 12 de 13 pruebas.
- Procesamiento por lotes de prompts cortos: el host Python divide el trabajo en procesos hijos de hasta 100 tokens que transfieren el estado en disco, lo que permite ejecutar lotes de consultas cortas de forma automatizada (con la limitación del crash del runtime Python tras unas 16 000 asignaciones de salida).
- Integración en aplicaciones Swift nativas: el host Swift, sin el límite del runtime Python, sirve como base para incrustar el modelo en aplicaciones de escritorio macOS que requieran inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta que, en 12 casos difíciles de prueba, el modelo acertó 11, el mismo resultado que el runtime oficial, y que la generación greedy coincide token a token con MLX en 12 de 13 ejecuciones. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Memoria: 8,8 GB de pesos; el autor indica que funciona en un Mac de 24 GB de memoria unificada. No se especifica el margen exacto necesario para la caché KV y el estado de inferencia.
- GPU: probado en Apple M5 con 24 GB. No se documenta compatibilidad con otras GPU (NVIDIA, AMD) porque el formato `.aimodel` es específico de Apple Core AI.
- GPU de consumo: sí cabe en Apple Silicon de gama consumer con al menos 24 GB de memoria unificada; no aplica a GPU discretas convencionales.
- Despliegue: runtimes Apple Core AI (Python `coreai-core` 1.0.0b3 y Swift con Xcode 27 y CoreAI SDK). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato `.aimodel`.
- Latencia y throughput: el autor advierte que las cifras de velocidad provienen de un único portátil sin ventilador en una sesión y que caen bajo carga sostenida por limitación térmica; deben tratarse como orden de magnitud. Con MTP el prompt tarda 3-4 segundos más. No se dan tokens por segundo concretos.
- Aceleración: todo se ejecuta en la GPU; el compilador no coloca nada en la Neural Engine para estos grafos.
- No probado en iOS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Core AI (esta ficha) | ~27B (ternario int2) | 8192 | `.aimodel` / Core AI | Apache 2.0 | Hugging Face, 86 descargas |
| Ternary-Bonsai-2.5-27B-mlx-2bit (modelo base) | ~27B (ternario int2) | no disponible | MLX 2-bit / runtime MLX | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (modelo origen de la familia) | ~27B | no disponible | safetensors y múltiples | según Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre el modelo base y esta conversión es el contenedor y el runtime (MLX frente a Core AI), no la arquitectura ni los pesos.

## Limitaciones y advertencias

- Hereda los sesgos y limitaciones de Ternary Bonsai 2.5 y Qwen3.8, así como de sus datos de entrenamiento; no se detallan sesgos específicos.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor recomienda validar con prompts propios antes de confiar en el modelo.
- Ventana de contexto limitada a 8192 tokens (prompt más respuesta); los prompts o respuestas más largos quedan fuera de alcance.
- Solo admite una imagen por prompt y a resolución 448x448; otras resoluciones requieren recorte y redimensionado por parte del host.
- El runtime Python de Core AI se bloquea tras unas 16 000 asignaciones de salida por proceso, por lo que el script de referencia usa procesos hijos de hasta 100 tokens con transferencia de estado en disco; el host Swift no tiene esta limitación.
- La aceleración MTP solo está implementada para decodificación greedy y añade 3-4 segundos al procesamiento del prompt.
- Todo el cómputo va a la GPU; no se usa la Neural Engine.
- Las mediciones de velocidad son preliminares (un portátil, una sesión) y sufren throttling térmico bajo carga sostenida.
- No probado en iOS; solo macOS 27 en Apple M5.
- Uso fuera de alcance declarado: decisiones sobre personas (contratación, crédito, aplicación de la ley) basadas únicamente en la salida del modelo, vigilancia o perfilado, y cualquier uso contrario a la ley.
- Los comentarios, ayudas de opciones e identificadores de los hosts están en portugués.
- La información de depuración incrustada en los assets contiene rutas de archivo de la máquina de conversión; no afecta a la inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no está afiliado ni respaldado por Prism ML, Alibaba/Qwen ni Apple.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/silv4souz4/ternary-bonsai-2.5-27b-coreai-w2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
