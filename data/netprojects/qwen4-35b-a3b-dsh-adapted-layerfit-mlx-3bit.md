# netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-3bit

## Resumen

Este repositorio contiene una compresión en 3 bits, generada con la receta LayerFit de NetProjects, del modelo Qwen4-35B-A3B con el adaptador dsh de Harness Hub ya fusionado en los pesos. El modelo original es un trasformer MoE de Qwen (familia Qwen4) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas de razonamiento, código y agentes. La variante dsh adapta el modelo para funcionar como motor de DeepSeek Harness (dsh) en los niveles de esfuerzo de razonamiento low, high y xhigh.

La relevancia de esta build concreta es que permite ejecutar el modelo en Apple Silicon mediante MLX, sin necesidad de cargar el adaptador por separado, manteniendo entrada de imagen, tool calling y la cabeza MTP. El repositorio pesa 30,9 GB y se publicó el 29 de diciembre de 2026, con muy poca tracción por ahora (62 descargas y 1 like), por lo que debe considerarse una build experimental de la comunidad más que una referencia estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Qwen4 MoE), con attention y linear attention, gated deltas y hyper-connections |
| Parametros totales | 35B (según el nombre del ID del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens (valor configurado en el ejemplo de perfil dsh) |
| Tipos de cuantizacion | 3 bits en expertos enrutados; 4-8 bits en atención y linear attention; 8 bits en expertos compartidos y hyper-connections; 4 bits en la tabla n-gram de 12,8 GB (mapeable en memoria) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato nativo de Apple MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos, que combina capas de atención estándar con capas de linear attention, gated deltas y hyper-connections. La cabeza MTP (multi-token prediction) está incluida. El pipeline declarado es image-text-to-text, por lo que la entrada multimodal de imagen sí está soportada.

El adaptador dsh (Harness Hub, revisión `fba17da0`) se fusionó sobre los pesos BF16 de Qwen4 (revisión `e45bb952`) y después se cuantizó con LayerFit, una receta de cuantización de MLX que asigna más bits a las capas con mayor sensibilidad medida y menos a las que la toleran. Según el autor del adaptador, este reduce los tokens de salida por intento resuelto entre un 33 % y un 41 % en los niveles low y high sobre Terminal-Bench 2.1 y SWE-bench Pro (las 51 tareas más difíciles), y alrededor de un 10 % en xhigh, además de 11-24 % menos llamadas a herramientas por intento. Sin embargo, en dos de los seis ajustes empeora la precisión: -7,3 puntos en SWE-bench Pro en low y -6,1 puntos en Terminal-Bench 2.1 en xhigh. No se han publicado datos del entrenamiento (tokens, composición de dataset, si hubo RLHF o DPO) ni del proceso de cuantización completo.

## Capacidades

- Generación de texto conversacional y de código, con soporte de razonamiento en modo thinking activado mediante el parámetro `reasoning_effort` (low, high, xhigh).
- Entrada de imágenes (pipeline image-text-to-text), comprobada por el autor con una pregunta sobre imagen.
- Tool calling estructurado (salida con `xgrammar`) y uso de resultados de herramientas, verificado con una llamada y su resultado en el servidor oMLX.
- Soporte de agentes y razonamiento multi-paso: el adaptador dsh está entrenado con búsqueda y fetch web desactivados por defecto.
- Multilingüe: no se indican los idiomas soportados en la información disponible.
- Cabeza MTP incluida para decodificación especulativa.

## Casos de uso

- Agente de código local en Mac: usar `dsh headless` con el perfil qwen4-dsh.yml para lanzar tareas de programación desde línea de comandos, aprovechando el tool calling y el contexto de 262.144 tokens en una máquina Apple Silicon con suficiente memoria unificada.
- Revisión de código con contexto largo: procesar repositorios completos o ficheros extensos gracias a la ventana de 262K tokens y la linear attention, que reduce el coste computacional frente a atención cuadrática.
- Atención al cliente con imagen adjunta: el modelo acepta texto e imagen en el mismo prompt, por lo que puede gestionar conversaciones multi-turno donde el usuario envía capturas o fotos.
- Generación de código asistida con tool calling: integrar el modelo en un pipeline que llame a herramientas (por ejemplo, ejecutar tests o consultar APIs) y valide resultados antes de producir la respuesta final.
- Prototipado de agentes de razonamiento con distintos niveles de esfuerzo: ajustar `reasoning_effort` entre low, high y xhigh según el presupuesto de latencia y la calidad requerida, ya que el adaptador dsh fue entrenado específicamente para esos tres niveles.
- Evaluación de cuantización en Apple Silicon: comparar la fidelidad de esta build 3-bit frente al modelo BF16 con las mismas token ids, usando los tests de KL y coincidencia de token siguiente que publica el autor como referencia.
- Inferencia offline en entornos sin internet: el autor incluye un runner `run_qwen4.py` con `HF_HUB_OFFLINE=1` que permite ejecutar el modelo sin conexión una vez descargados los pesos.

## Benchmarks y rendimiento

El autor mide la fidelidad de esta build frente a los pesos BF16 fusionados con el adaptador dsh:

| Test | Tamaño | Resultado | Mean KL (top-64) |
|---|---|---|---|
| Texto plano y código (24 ventanas) | 7.488 posiciones | 85,3 % mismo token siguiente | 0,105 |
| Respuestas de chat (12 prompts) | 451 posiciones | 89,1 % mismo token siguiente | 0,135 |
| Matemáticas (GSM8K, thinking off) | 50 preguntas | 48 correctas | no disponible |

Según el propio autor, la prueba de matemáticas es pequeña (50 preguntas), por lo que diferencias de uno o dos aciertos no son significativas, y el KL se mide sobre los 64 tokens más probables del modelo de referencia, por lo que no es comparable con el KL publicado en la página GGUF.

Del adaptador dsh, sobre el modelo sin cuantizar y con dsh 0.2.2-rc.1, Harness Hub reporta la reducción de tokens de salida (33-41 % en low/high, ~10 % en xhigh) y de llamadas a herramientas (11-24 %), con las dos pérdidas de precisión mencionadas en la sección de arquitectura. No hay tabla completa de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Pensado para Apple Silicon con framework MLX. El repositorio ocupa 30,9 GB, por lo que se necesita al menos esa capacidad de disco y, en la práctica, más memoria unificada para cargar el modelo y el contexto (el autor advierte que un contexto largo requiere más memoria y recomienda reducir `contextWindow` en Macs pequeñas).
- No está orientado a GPU NVIDIA: el formato es MLX safetensors, no GGUF ni safetensors estándar, por lo que no se ejecuta con vLLM, llama.cpp, Ollama ni TGI de forma directa.
- Opciones de despliegue documentadas: servidor oMLX (probado con la versión 0.8.7, instalada vía Homebrew) y el runner offline `run_qwen4.py` incluido en el repositorio, con dependencias `transformers`, `xgrammar`, `torch` y `torchvision` en las versiones indicadas.
- Ajustes de memoria para Macs pequeñas: `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` en el servidor oMLX, documentados en la guía de Qwen4 del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento / disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-3bit | 35B totales / 3B activos | 262.144 tokens | Apache 2.0 | MLX safetensors | 85,3 % / 89,1 % mismo token siguiente frente a BF16; 62 descargas |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Misma configuración LayerFit pero sin adaptador dsh; no disponible el resto |
| harness-hub/Qwen4-35B-A3B-dsh-adapted | 35B totales / 3B activos | no disponible | no disponible | BF16 (safetensors) | Versión completa del adaptador; referencia de los tests KL y de dsh |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo base sin adaptador |

Los datos de contexto, licencia y disponibilidad de las filas comparadas no están en la información proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: 85,3 % de coincidencia de token siguiente en texto y código, y 89,1 % en chat, lo que implica que entre un 10 % y un 15 % de tokens difieren del modelo BF16.
- El adaptador dsh reduce la precisión en dos ajustes concretos: -7,3 puntos en SWE-bench Pro con esfuerzo low y -6,1 puntos en Terminal-Bench 2.1 con esfuerzo xhigh.
- No es un formato portable: solo funciona en Apple Silicon con MLX; no hay conversión a GGUF ni a safetensors estándar publicada en este repositorio.
- El autor indica que los benchmarks del adaptador son mediciones del modelo completo sin cuantizar, no de esta build.
- Búsqueda y fetch web vienen desactivados en el perfil dsh de ejemplo, tal como fue entrenado el adaptador; activarlos puede cambiar el comportamiento.
- Las pruebas de matemáticas son de solo 50 preguntas, insuficientes para extraer conclusiones fiables.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen4 y del adaptador de Harness Hub conviene revisar las condiciones de los modelos base.
- Exposición comunitaria muy baja (62 descargas, 1 like) y publicación reciente: no hay evidencia de uso en producción.
- Una ventana de contexto de 262.144 tokens exige mucha memoria unificada; el autor recomienda reducirla en Macs pequeñas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-3bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paxquete dsh en npm: https://www.npmjs.com/package/@deepseek-ai/dsh
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Servidor oMLX: https://github.com/jundot/omlx
- Build gemela sin adaptador dsh: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Web del autor: https://netprojects.com
