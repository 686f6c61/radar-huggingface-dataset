# turion-ai/turion-jev-2b

## Resumen

Turion Jev 2B es un modelo de decisión desarrollado por Turion AI, obtenido mediante fine-tuning de Qwen/Qwen3.5-2B. A diferencia de un modelo generativo convencional, no produce texto: recibe un estado (por ejemplo, el mensaje de un usuario) y un conjunto de preguntas tipadas (elección múltiple, sí/no o puntuación de 0 a 5), y devuelve una distribución de probabilidad sobre cada opción en un único forward pass. Está pensado para tareas de enrutamiento y clasificación donde se necesita una respuesta probabilística calibrada y de baja latencia.

El modelo es el hermano pequeño de Turion Jev 31B: comparte los mismos datos de entrenamiento, el mismo formato de prompt y el mismo mecanismo de lectura, pero sobre una base de 1.880 millones de parámetros que puede ejecutarse en un portátil. Esta orientación "system-one" lo hace adecuado como componente de decisión dentro de pipelines de agentes, sistemas de atención al cliente o routers de modelos.

La relevancia actual radica en su enfoque: en lugar de generar texto libre y parsearlo, lee directamente las log-probabilidades del siguiente token correspondiente a cada código de opción, lo que reduce la latencia (mediana de 74 ms por petición en un H200) y permite hasta 255 opciones por pregunta en una sola pasada. La licencia Apache-2.0 facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B, sin torre de visión) |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (peticiones superiores se rechazan); entrenamiento con secuencias de hasta 16.384 tokens |
| Tipos de cuantización | BF16 (pesos principales), GGUF Q4_K_M, MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte del language model de Qwen3.5-2B, un transformer decoder-only, y descarta la torre de visión del modelo base. El fine-tuning se realizó con LoRA de rango 128 (alpha 256) sobre todas las capas lineales, con learning rate 5e-05, 1500 pasos de aproximadamente 65.000 tokens cada uno, secuencias de hasta 16.384 tokens, opciones barajadas e inputs de hasta 12.000 caracteres repetidos una vez en el prompt. La función de pérdida es entropía cruzada contra objetivos suaves (distribuciones de probabilidad) sobre los códigos de opción.

Tras el entrenamiento se aplicó un "uniform soup" de tres checkpoints (pasos 1400, 1450 y el último), fusionado en la base a escala 0.85 y guardado en BF16. La calibración se ajustó por tipo de pregunta sobre datos de validación (temperaturas: choice 1.16, sí/no 1.20, score 1.10). El conjunto de entrenamiento es el mismo que el de Turion Jev 31B: 157.106 filas, verificadas contra la suite Decision Index 0.3 mediante coincidencia de línea, solapamiento de 13-gramas y coincidencia exacta. El cómputo total fue de unas 3,5 horas en una NVIDIA H200.

El mecanismo de lectura es la innovación principal: cada opción recibe un código de un token (A–Z y luego códigos de dos letras que son tokens únicos), y se leen las log-probabilidades del siguiente token tras el prompt, normalizadas sobre las opciones mostradas. Las preguntas se listan antes del estado, y los inputs de hasta 12.000 caracteres se repiten una vez.

## Capacidades

- Clasificación y enrutamiento probabilístico: devuelve una probabilidad por opción en lugar de una etiqueta única.
- Preguntas de elección múltiple con hasta 255 opciones por pregunta en una sola pasada.
- Preguntas de sí/no (tipo "noul") y puntuaciones de 0 a 5.
- Lectura de un único forward pass, sin generación autoregresiva de texto.
- Soporte de múltiples preguntas por petición, cada una con su propio tipo y criterios.
- Calibración por tipo de pregunta ajustada sobre datos de validación.
- Ejecución en CPU, Apple silicon o GPU pequeña mediante GGUF y llama.cpp.
- Compatible con vLLM, transformers y mlx-lm.
- No incluye capacidades de visión (la torre del modelo base no se conserva).
- No dispone de tool calling ni de razonamiento multi-paso generativo; su función es emitir decisiones.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una reclamación, el modelo devuelve la probabilidad de que corresponda a facturación, soporte técnico, ventas u otra categoría, y la probabilidad de que sea urgente. La latencia de decenas de milisegundos permite integrarlo en la primera línea de atención.
- Triaje de correos y mensajes: clasificar si un mensaje requiere respuesta el mismo día mediante una pregunta sí/no calibrada, usando el umbral de probabilidad que defina el equipo.
- Moderación de contenido: evaluar con una puntuación de 0 a 5 la gravedad de un mensaje según criterios definidos, aprovechando la distribución sobre las opciones para fijar umbrales.
- Router de modelos en pipelines de agentes: decidir qué modelo o herramienta debe atender una petición (por ejemplo, modelo pequeño frente a modelo grande) a partir del estado y una pregunta de elección múltiple, con coste mínimo por decisión.
- Clasificación de intención en asistentes conversacionales: mapear el turno del usuario a una de las intenciones soportadas antes de invocar la lógica de negocio, con hasta 255 opciones por pregunta.
- Etiquetado a gran escala de datasets: procesar lotes de textos para asignar categorías probabilísticas, útil para curar datos de entrenamiento o para análisis exploratorio.
- Decisión en el borde (edge): ejecutar el modelo cuantizado en GGUF Q4_K_M o MLX 4-bit en un portátil o Apple silicon para clasificar localmente sin depender de la nube.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Decision Index (índice público, suite 0.3) | 39,3 | Estimado sobre una muestra estratificada de 4.214 peticiones |
| Proxy Full (conjuntos held-out propios) | 74,58 | 0,6 × dominios vistos + 0,4 × dominios nuevos |
| Tiempo por petición (held-out, una a una) | mediana 74 ms · media 65 ms | Una NVIDIA H200 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 3,8 GB solo para pesos, más overhead de activaciones y caché KV; con contexto largo la demanda crece de forma notable.
- Cuantización GGUF Q4_K_M: aproximadamente 1,2–1,5 GB, ejecutable en CPU.
- MLX 4-bit: apto para Apple silicon con memoria unificada.
- GPU recomendadas: NVIDIA H200 (usada para las cifras publicadas), A100, H100; también funciona en GPUs consumer con suficiente VRAM para BF16 (por ejemplo, RTX 4090 de 24 GB) o en cualquier GPU con la versión cuantizada.
- Cabe en GPU consumer: sí, especialmente con GGUF Q4_K_M o MLX 4-bit; en BF16 requiere al menos ~6–8 GB de VRAM en la práctica.
- Opciones de despliegue: llama.cpp (backend gguf), vLLM (backend vllm), transformers (backend hf), mlx-lm, y el servidor propio `turion_jev.serve` con endpoint `/v1/systemone`.
- Latencia: mediana de 74 ms y media de 65 ms por petición en H200, con una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turion Jev 2B | 1,88 B | 65.536 tokens | Modelo de decisión (probabilidades por opción) | Apache-2.0 | Hugging Face, GGUF, MLX, API Turion |
| Turion Jev 31B | no disponible en la información | no disponible | Modelo de decisión, misma familia y datos | no disponible | Hugging Face |
| Qwen3.5-2B (base) | ~2 B | no disponible | Generación de texto | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de clasificación alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño: queda por detrás de Turion Jev 31B en razonamiento difícil y en dominios alejados de sus datos de entrenamiento; para mayor precisión se recomienda el 31B.
- Rechaza peticiones de más de 65.536 tokens.
- La atención es la del modelo base; no lee el prompt de forma bidireccional, lo que puede afectar a tareas que requieran comprensión global del texto.
- Las probabilidades están calibradas sobre los datos held-out del autor; es necesario verificar la calibración sobre datos propios antes de confiar en los valores.
- No genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- No incluye visión, pese a provenir de un modelo base multimodal.
- Los idiomas soportados no están documentados; el rendimiento fuera del inglés no está garantizado.
- La licencia Apache-2.0 permite uso comercial, pero las fuentes de los datos de entrenamiento conservan sus propias licencias (ver LICENSE y NOTICE).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración errónea en dominios no vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turion-ai/turion-jev-2b
- Pesos GGUF: https://huggingface.co/turion-ai/turion-jev-2b-GGUF
- Pesos MLX 4-bit: https://huggingface.co/turion-ai/turion-jev-2b-MLX-4bit
- Modelo hermano 31B: https://huggingface.co/turion-ai/turion-jev-31b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio de Turion AI: https://turion.ai
- Precios y límites: https://turion.ai/models/
- Guía de modelos de decisión: https://turion.ai/docs/guides/decision-models/
- Repositorio Decision Index: https://github.com/apolinario/decision-index
