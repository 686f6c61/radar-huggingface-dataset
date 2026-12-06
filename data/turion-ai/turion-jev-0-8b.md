# turion-ai/turion-jev-0.8b

## Resumen

Turion Jev 0.8B es un modelo de decisión desarrollado por Turion AI mediante fine-tuning de Qwen/Qwen3.5-0.8B. No es un modelo generativo al uso: dada una situación (state) y un conjunto de preguntas tipadas (elección múltiple, sí/no o puntuación de 0 a 5), devuelve una probabilidad para cada opción leída en un único forward pass. No genera texto libre; su salida es una distribución de probabilidad sobre códigos de un token asignados a cada opción.

El modelo resuelve el problema del enrutamiento y la clasificación estructurada con latencia muy baja: mediana de 67 ms y media de 60 ms por petición en un NVIDIA H200, procesando una petición cada vez. Es el hermano pequeño de Turion Jev 31B, con los mismos datos de entrenamiento, prompt y mecanismo de lectura, pero sobre una base que cabe en un portátil. La arquitectura subyacente es la del transformer de Qwen3.5-0.8B, con 752.393.024 parámetros reales en safetensors.

Su relevancia actual radica en que ofrece una alternativa determinista y barata a usar un LLM generativo para tareas de decisión: en lugar de pedir al modelo que escriba una respuesta y parsearla, se leen directamente las log-probabilidades del siguiente token sobre las opciones. Está publicado bajo licencia Apache-2.0 y con pesos en safetensors, GGUF y MLX de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B, solo la torre de lenguaje, sin visión) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 65.536 tokens de prompt; rechaza prompts superiores |
| Tipos de cuantización | BF16 (pesos originales), GGUF Q4_K_M, MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX (4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y conserva únicamente la torre de lenguaje: el checkpoint no incluye la torre de visión. Sobre esa base se aplicó un LoRA de rango 128 (alpha 256) en todas las capas lineales del modelo de lenguaje, con learning rate 5e-05, 1500 pasos de aproximadamente 65k tokens cada uno y secuencias de hasta 16.384 tokens. Las opciones se barajan durante el entrenamiento y las entradas de hasta 12.000 caracteres se repiten una vez en el prompt. La función de pérdida es entropía cruzada contra objetivos suaves (distribuciones de probabilidad) sobre los códigos de las opciones.

Tras el entrenamiento se aplicó un "uniform soup" de 3 checkpoints (pasos 1400, 1450 y el último), fusionado en la base a escala completa y guardado en BF16. La calibración se realiza con una temperatura por tipo de pregunta ajustada sobre datos de retención (choice 1.15, yes/no 1.26, score 1.18, en `calibration.json`). El cómputo total fue de unas 2,0 horas en un NVIDIA H200. Los datos de entrenamiento son los mismos que los de Turion Jev 31B: 157.106 filas, con verificación contra la suite 0.3 del Decision Index mediante coincidencia de línea, solapamiento de 13-gramas y coincidencia exacta.

El mecanismo de lectura es la innovación principal: cada opción recibe un código de un token (A–Z y luego códigos de dos letras que son un único token), hasta 255 opciones por pregunta en un solo paso. Se leen las log-probabilidades del siguiente token de esos códigos tras el prompt, normalizadas sobre las opciones mostradas. La atención es la del modelo base, sin lectura bidireccional del prompt.

## Capacidades

- Clasificación estructurada con probabilidades calibradas por opción, en un único forward pass.
- Preguntas de elección múltiple con hasta 255 opciones por pregunta.
- Preguntas de sí/no (tipo `noul` en la API) con probabilidad asociada.
- Preguntas de puntuación de 0 a 5.
- Enrutamiento a equipos o categorías (por ejemplo, billing, tech, sales, other).
- Detección de urgencia y priorización sobre texto de entrada.
- Procesamiento de estados de hasta 12.000 caracteres con repetición del input en el prompt para mejorar la lectura.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo ni de agentes.
- No soporta visión (la torre visual no está incluida en el checkpoint).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: dada la descripción del cliente, el modelo devuelve la probabilidad de cada equipo (billing, tech, sales, other) y la urgencia en una sola petición, con latencia de decenas de milisegundos, lo que permite clasificar en tiempo real dentro del flujo de atención.
- Triaje de correos y mensajes entrantes: clasificar si un mensaje requiere respuesta el mismo día (sí/no) y a qué categoría pertenece, usando la probabilidad calibrada para fijar umbrales de escalado.
- Moderación y etiquetado de contenido: asignar puntuaciones de 0 a 5 a textos según criterios definidos, aprovechando la salida probabilística para ordenar por riesgo en lugar de aplicar un umbral binario.
- Encuestas y formularios estructurados: convertir respuestas de texto libre en categorías cerradas con una distribución de probabilidad, útil para análisis agregado y para detectar casos ambiguos que requieran revisión humana.
- Decisión en pipelines de agentes: usar el modelo como componente de enrutamiento barato que decide qué herramienta o subagente debe activarse, sustituyendo una llamada a un LLM generativo por un forward pass de 0,8B.
- Despliegue en local o en el borde: con los pesos GGUF Q4_K_M o MLX 4-bit, ejecutar clasificación sobre CPU, Apple silicon o una GPU pequeña mediante llama.cpp o mlx-lm, sin depender de la nube.
- Evaluación con el Decision Index: ejecutar la suite 0.3 mediante el pipeline de `decision-index` para medir el rendimiento del modelo en tareas de decisión estandarizadas.

## Benchmarks y rendimiento

| Métrica | Turion Jev 0.8B |
|---|---|
| Decision Index, índice público, suite 0.3 (estimado sobre muestra estratificada de 4.214 peticiones) | 26,0 |
| Proxy Full en conjuntos de retención (0,6 × dominios vistos + 0,4 × dominios nuevos) | 68,28 |
| Tiempo de petición en conjuntos de retención, una petición a la vez | mediana 67 ms · media 60 ms |
| Hardware de las mediciones | un NVIDIA H200 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y no se evalúa con esas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,5 GB de pesos más overhead de activaciones y caché KV; con contexto largo la memoria crece de forma proporcional.
- Cuantización GGUF Q4_K_M: alrededor de 0,5 GB, ejecutable en CPU, Apple silicon o GPU pequeña mediante llama.cpp.
- MLX 4-bit: pensado para Apple silicon a través de mlx-lm.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer (RTX 3060 en adelante); para las cifras publicadas se usó un NVIDIA H200, pero no es necesario para el uso práctico.
- Opciones de despliegue: llama.cpp (backend GGUF), vLLM (backend vllm), transformers (backend hf) y mlx-lm. El servidor se lanza con `python -m turion_jev.serve --model ... --backend ...`.
- Latencia y throughput: mediana de 67 ms y media de 60 ms por petición en H200, una petición a la vez. No se han publicado cifras de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turion Jev 0.8B | 752.393.024 | 65.536 tokens de prompt | Modelo de decisión (no generativo) | Apache-2.0 | Hugging Face (safetensors, GGUF, MLX) |
| Turion Jev 31B | no disponible | no disponible | Modelo de decisión (no generativo) | no disponible | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | LLM generativo | no disponible | Hugging Face |

Turion Jev 31B es el hermano mayor con los mismos datos, prompt y lectura; según la model card, supera al 0.8B en razonamiento difícil y en dominios alejados de los datos de entrenamiento. Qwen3.5-0.8B es la base generativa sobre la que se fine-tuneó el modelo; no ofrece el mecanismo de lectura probabilística por opciones. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño: queda por detrás de Turion Jev 31B en razonamiento difícil y en dominios alejados de sus datos de entrenamiento; se recomienda el 31B cuando la precisión importa más que el coste.
- Rechaza prompts de más de 65.536 tokens.
- La atención es la del modelo base; no lee el prompt de forma bidireccional.
- Las probabilidades están calibradas sobre los datos de retención del autor; es necesario verificar la calibración sobre datos propios antes de confiar en los números.
- No genera texto ni soporta tool calling, agentes o razonamiento multi-paso; usarlo fuera de tareas de decisión estructurada no es su propósito.
- No incluye visión.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un dataset con fuentes y licencias propias, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden ser poco fiables en entradas fuera de distribución.
- Licencia Apache-2.0, igual que el modelo base; las fuentes de datos de entrenamiento conservan sus propias licencias (ver `LICENSE` y `NOTICE`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turion-ai/turion-jev-0.8b
- Pesos GGUF: https://huggingface.co/turion-ai/turion-jev-0.8b-GGUF
- Pesos MLX 4-bit: https://huggingface.co/turion-ai/turion-jev-0.8b-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Hermano mayor: https://huggingface.co/turion-ai/turion-jev-31b
- Web de Turion AI: https://turion.ai
- Precios y límites: https://turion.ai/models/
- Guía de modelos de decisión: https://turion.ai/docs/guides/decision-models/
- Repositorio Decision Index: https://github.com/apolinario/decision-index
