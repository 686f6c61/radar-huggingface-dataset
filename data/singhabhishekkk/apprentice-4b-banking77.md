# singhabhishekkk/apprentice-4b-banking77

## Resumen

Apprentice 4B Banking77 es un adaptador LoRA para el modelo base Qwen3.5-4B (en cuantización 4-bit para MLX) afinado sobre el split de entrenamiento del conjunto de datos Banking77, un benchmark de clasificación de intenciones en el dominio bancario con 77 clases. Lo desarrolla el equipo de Apprentice (runapprentice.com) y se publica bajo licencia Apache 2.0. El adaptador se complementa con una cabeza logística que lee la intención directamente del estado oculto del modelo en la posición del último token del prompt, en la capa 32, sin necesidad de decodificación autoregresiva.

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo pequeño (4B parámetros en el base) con un adaptador ligero puede igualar o superar a modelos frontera en una tarea de clasificación cerrada: la cabeza alcanza un 93,6 % de exactitud en el split de test completo de 3.080 filas, frente al 89,9 % de Claude Opus 5.5 con ejemplos en el prompt y el 84,5 % de Claude Opus 5. Por otro, introduce un mecanismo de clasificación sin decodificación que reduce la latencia a 63 ms p50 en un Apple M3 Pro y a 337 ms p50 en CPU con llama.cpp.

El modelo está pensado para despliegue en entornos con recursos limitados: el adaptador ocupa 32 MB y la cabeza 0,8 MB, aunque requiere descargar el modelo base (3,3 GB en MLX 4-bit o 2,7 GB en GGUF Q4_K_M). La ventana de contexto, el número de tokens de entrenamiento y otros detalles del base Qwen3.5-4B no se detallan en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B, más cabeza logística sobre estado oculto de la capa 32 |
| Parámetros totales | 8.116.224 (solo adaptador y cabeza; el base Qwen3.5-4B no se cuenta) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Base en 4-bit (MLX OptiQ-4bit) y Q4_K_M (GGUF); adaptador en safetensors f16 y GGUF f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador MLX), GGUF (adaptador llama.cpp), NPZ (cabeza logística) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-4B con LoRA en 16 capas, dos épocas, batch de tamaño 1, tasa de aprendizaje 1e-5 y semilla 42, usando el trainer MLX en un Mac con Apple Silicon. El adaptador MLX se publica en `adapters.safetensors` (32 MB) con su `adapter_config.json`. Para llama.cpp se ofrece `adapter_llamacpp_f16.gguf` (16 MB). La cabeza logística (`head_L32.npz`) tiene coeficientes de 77 x 2560, intercepto de 77, media y escala del escalador, y las etiquetas en orden; se aplica al estado oculto del flujo residual final tras la capa 32 en el último token del prompt, se estandariza y se pasa por softmax.

El entrenamiento se realizó sobre el split de entrenamiento de Banking77 (PolyAI), un conjunto de 77 intenciones bancarias. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá del nombre. No se menciona RLHF ni DPO; es un ajuste supervisado de clasificación. La innovación técnica principal es la clasificación sin decodificación: en lugar de generar la etiqueta como texto, se lee la intención directamente del estado oculto, lo que elimina la latencia de generación y permite un control de riesgo selectivo mediante un umbral de confianza con cota de riesgo selectivo (Geifman y El-Yaniv 2017) a un objetivo del 5 %. El archivo de la cabeza incluye `adapter_sha256`, un hash SHA-256 sobre los dos archivos del adaptador, para que el proceso de serving pueda rechazar una cabeza que no coincida con su adaptador.

## Capacidades

- Clasificación de intenciones bancarias en 77 clases cerradas (Banking77) con exactitud del 93,6 % en test completo.
- Clasificación sin decodificación: lectura directa del estado oculto en la capa 32, con latencia muy inferior a la generación autoregresiva.
- Generación de la etiqueta como texto: el adaptador también puede generar la respuesta; alcanza un 91,2 % de exactitud en el mismo test.
- Control de riesgo selectivo: umbral de confianza con cota de riesgo selectivo al 5 %, que retiene entre el 88,8 % y el 90,6 % de las peticiones con un error realizado del 2,3 % al 2,6 % en datos no vistos por el umbral.
- Verificación de integridad: hash SHA-256 del adaptador embebido en la cabeza para evitar desajustes en producción.
- Reproducibilidad: receta y scripts públicos en el repositorio de benchmark del autor.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un clasificador especializado, no un modelo de propósito general.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: clasificar cada consulta entrante en una de las 77 intenciones (por ejemplo, "card_arrival", "transfer_not_received") para dirigirla al equipo o flujo adecuado; la cabeza ofrece 63 ms p50 en Apple Silicon, lo que permite clasificar en tiempo real dentro de un pipeline de atención.
- Moderación y triaje previo a un LLM generativo: usar la cabeza como primer filtro de bajo coste y derivar solo los casos de baja confianza a un modelo mayor, reduciendo el coste por petición; el umbral selectivo al 5 % retiene cerca del 90 % de las peticiones con un error realizado por debajo del 3 %.
- Clasificación por lotes en CPU sin GPU: con llama.cpp y el adaptador GGUF, el sistema funciona en 4 núcleos de CPU en Docker con 337 ms p50 por decisión, adecuado para procesos nocturnos de etiquetado de históricos de conversaciones.
- Despliegue en dispositivos con poca memoria: el adaptador y la cabeza suman menos de 33 MB y el base MLX 4-bit ocupa 3,3 GB, con un pico de 4,7 GB, por lo que cabe en un Mac de 8 GB o más; útil para demos locales o entornos de desarrollo sin GPU dedicada.
- Auditoría de calidad de un clasificador existente: la receta reproducible y los cinco seeds en RTX 5090 (media 93,7 %, rango 92,9-94,2 %) permiten replicar el experimento y comparar contra el clasificador en producción.
- Investigación en clasificación de intenciones: el par adaptador + cabeza sobre un modelo de 4B sirve como línea base ligera frente a encoders como BERT-Large (93,66 % en el paper original) o enfoques como DeepOpen (94,1 %), con la ventaja de un único modelo base reutilizable para otras tareas.
- Verificación de integridad en serving: el hash SHA-256 del adaptador en la cabeza permite que el proceso de serving rechace cabezas desajustadas, útil en despliegues con múltiples versiones de adaptador.

## Benchmarks y rendimiento

Resultados en el split de test público completo de Banking77 (3.080 filas, 77 intenciones, exact match):

| Sistema | Exactitud | Quién lo ejecutó |
|---|---|---|
| Cabeza sobre este adaptador, sin decodificación | 93,6 | Apprentice |
| Respuesta generada por este adaptador | 91,2 | Apprentice |
| Claude Opus 5.5, etiquetas y un ejemplo por etiqueta en el prompt | 89,9 | Apprentice, 26 nov 2026 |
| Claude Opus 5.5, etiquetas en el prompt | 89,1 | Apprentice, 26 nov 2026 |
| Claude Opus 5, etiquetas en el prompt | 84,5 | Apprentice, 26 nov 2026 |
| Claude Opus 5, etiquetas en el prompt, temperatura 0 | 84,4 | OpenRouter |
| Claude Haiku 5.5, etiquetas en el prompt | 80,9 | Apprentice, 26 nov 2026 |
| Jev 1.13, Decisions API | 81,0 | OpenRouter |
| BERT-Large afinado (Casanueva et al. 2020) | 93,66 | Paper original |
| USE+ConveRT (Casanueva et al. 2020) | 93,36 | Paper original |
| ConveRT (Casanueva et al. 2020) | 93,01 | Paper original |
| USE (Casanueva et al. 2020) | 92,81 | Paper original |
| DeepOpen (arXiv 2610.31104, oct 2026) | 94,1 | Paper |

Notas: 460 filas de test (14,9 %) comparten un 80 % o más de tokens con una fila de entrenamiento; sin ellas, la cabeza obtiene 93,1 y la respuesta generada 90,6. En cinco seeds adicionales entrenados con PyTorch y PEFT en una RTX 5090, la cabeza promedia 93,7 (rango 92,9-94,2) y la respuesta generada 90,6 (rango 89,2-91,5); el seed 1 en CUDA dio 93,7, lo que confirma la concordancia entre entrenadores. En la auditoría del límite del 5 %, 0 de 5.000 particiones superaron el 5 % de error, frente a 446-467 de 1.000 en el control sin garantía.

## Requisitos de hardware

- VRAM estimada: no medida para GPU; en Apple Silicon el pico medido es de 4,7 GB con el base MLX 4-bit y prompts largos.
- GPU recomendadas: una RTX 5090 se usó para los cinco seeds de entrenamiento con PyTorch y PEFT; para inferencia no se especifican GPU concretas. El base GGUF Q4_K_M ocupa 2,7 GB y puede ejecutarse en CPU.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con al menos 4-6 GB de VRAM para el base 4-bit; no se detalla el rendimiento en RTX 4090, A100 o H100.
- Opciones de despliegue: MLX en Apple Silicon (base `mlx-community/Qwen3.5-4B-OptiQ-4bit`), llama.cpp en CPU (base `unsloth/Qwen3.5-4B-GGUF`, archivo `Qwen3.5-4B-Q4_K_M.gguf`). No se mencionan vLLM, TGI, Ollama ni SGLang.
- Latencia: 63 ms p50 por decisión en Apple M3 Pro (GPU) y 337 ms p50 en 4 núcleos de CPU en Docker sobre M3 Pro (arm64 Linux). Throughput no disponible.
- Almacenamiento: adaptador 32 MB (MLX) o 16 MB (GGUF), cabeza 0,8 MB, más el base de 2,7-3,3 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apprentice 4B Banking77 (cabeza) | 8,1 M (adaptador) sobre base 4B | no disponible | 93,6 | Apache 2.0 | Hugging Face |
| BERT-Large afinado (Casanueva et al. 2020) | 340 M | 512 tokens | 93,66 | no disponible en la información | Paper |
| Claude Opus 5.5 (prompt con etiquetas) | no disponible | no disponible | 89,1 | propietaria | API |
| DeepOpen (arXiv 2610.31104) | no disponible | no disponible | 94,1 | no disponible en la información | Paper |

La comparación directa más justa es contra BERT-Large afinado: misma tarea, misma métrica y prácticamente el mismo resultado (93,6 frente a 93,66), pero el enfoque de Apprentice reutiliza un modelo base de 4B que puede servir para otras tareas con distintos adaptadores, mientras que BERT-Large es un encoder específico. Frente a modelos frontera vía API, la cabeza supera a Claude Opus 5.5 en 3,7 puntos, aunque con la salvedad de que estos se evalúan con etiquetas en el prompt y sin ajuste específico.

## Limitaciones y advertencias

- Especialización cerrada: solo clasifica las 77 intenciones de Banking77; no es un modelo de propósito general ni admite instrucciones arbitrarias.
- Idioma: únicamente inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Solapamiento train/test: el 14,9 % de las filas de test comparten un 80 % o más de tokens con el entrenamiento; sin ellas la exactitud baja a 93,1 (cabeza) y 90,6 (generación), por lo que la cifra de 93,6 puede estar ligeramente inflada.
- No es estado del arte: DeepOpen reporta 94,1 con un clasificador encoder, superior a la cabeza.
- Sesgos: no se documentan análisis de sesgo por género, edad o tipo de cliente; el dataset Banking77 puede contener sesgos propios del dominio bancario.
- Alucinación: la generación de la etiqueta como texto puede producir etiquetas fuera del conjunto de 77 clases; la cabeza logística evita este problema al restringir la salida al espacio de clases.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El límite de riesgo selectivo se auditó con particiones aleatorias de un mismo pool de test, no con cambios en la mezcla de peticiones; en producción con distribución distinta la garantía puede no mantenerse.
- Los pesos de los cinco seeds adicionales no están en el repositorio; solo se publica la ejecución original.
- La caja de compatibilidad de hardware de Hugging Face solo lee el tamaño del adaptador, no el del base; hay que sumar 2,7-3,3 GB al planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/singhabhishekkk/apprentice-4b-banking77
- Repositorio de benchmark (tarea de clasificación de intenciones): https://github.com/singhabhishekkk/apprentice-benchmark/tree/main/tasks/intent-classification
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Apprentice: https://runapprentice.com
- Post de OpenRouter sobre clasificación: https://openrouter.ai/blog/insights/jev-vs-claude-opus-5-classification/
- Paper de Banking77 (Casanueva et al. 2020): no disponible en la información proporcionada
- Paper DeepOpen (arXiv 2610.31104): no disponible enlace directo en la información proporcionada
- Paper de riesgo selectivo (Geifman y El-Yaniv 2017): no disponible enlace directo en la información proporcionada
