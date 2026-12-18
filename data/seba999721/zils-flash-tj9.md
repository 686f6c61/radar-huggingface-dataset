# seba999721/zils-flash-tj9

## Resumen

Zils Flash TJ9 es un re-upload del modelo de decisión Turion Jev 9B, desarrollado originalmente por Turion AI y fine-tuneado a partir de Qwen/Qwen3.5-9B. Se trata de un modelo especializado en clasificación y enrutamiento: dado un estado textual y un conjunto de preguntas tipadas (elección múltiple, sí/no o puntuación 0-5), devuelve una probabilidad calibrada para cada opción en un único forward pass, sin generar texto libre. El autor del re-upload (seba999721) lo publica para la subred Zils (SN127, pool d3-flash), manteniendo sin cambios los pesos del modelo de lenguaje de Turion AI y el tower de visión de Qwen3.5-9B.

La relevancia de este modelo radica en su enfoque: en lugar de usar un LLM generativo para tareas de decisión, emplea la lectura de log-probabilidades del siguiente token sobre códigos de opción de un solo token (A-Z y códigos de dos letras), lo que permite hasta 255 opciones por pregunta en una sola pasada. Con 9B parámetros y un contexto de hasta 65.536 tokens, está pensado para ejecutarse en hardware modesto (CPU, Apple Silicon o GPU pequeña vía GGUF) y para integrarse en pipelines de enrutamiento y clasificación de baja latencia.

El modelo reporta un Decision Index de 53,7 en la suite pública 0.3 y un Proxy Full de 80,62 en los conjuntos de validación de Turion AI, con una latencia mediana de 83 ms por petición en una NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B base), fine-tune con LoRA r64 sobre todas las capas lineales del modelo de lenguaje |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el repo ocupa 18,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens (las peticiones por encima se rechazan); entrenado con secuencias de hasta 16.384 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repo turion-ai/turion-jev-9b-GGUF; pesos en BF16 en el repo principal |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo principal), GGUF (repo turion-ai/turion-jev-9b-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica un fine-tune con LoRA r64 (alpha 128) sobre todas las capas lineales del modelo de lenguaje, con learning rate 5e-05, 900 pasos de aproximadamente 65k tokens cada uno y secuencias de hasta 16.384 tokens. Las opciones se barajan durante el entrenamiento y las entradas de hasta 12.000 caracteres se repiten una vez en el prompt. La pérdida es cross-entropy contra objetivos suaves (probabilidades) sobre los códigos de opción. Posteriormente se realiza un merge tipo "uniform soup" de 3 checkpoints (pasos 800, 850 y el último), fusionados en la base a escala completa y guardados en BF16.

El mecanismo de decisión es distintivo: cada pregunta del request se lista antes del estado, cada opción recibe un código de un solo token (A-Z, luego códigos de dos letras que son tokens únicos) y se leen las log-probabilidades del siguiente token normalizadas sobre las opciones mostradas, con una temperatura por tipo de pregunta (choice 1,13; yes/no 1,11; score 1,08) ajustada en datos de validación. El modelo solo incluye el modelo de lenguaje de Qwen3.5-9B; el tower de visión no está incluido, aunque el re-upload copia los pesos `visual.*` sin cambios del modelo base. El entrenamiento se realizó en una NVIDIA H200 durante aproximadamente 5,0 horas. Los datos de entrenamiento son los mismos que los de Turion Jev 31B: 157.106 filas, con verificación contra la suite Decision Index 0.3 mediante coincidencia de líneas, solapamiento de 13-gramas y coincidencia exacta.

## Capacidades

- Clasificación y decisión sobre estado textual: elección múltiple (hasta 255 opciones por pregunta), preguntas sí/no y puntuaciones 0-5, con probabilidad calibrada por opción.
- Enrutamiento de peticiones (routing) entre categorías definidas por el usuario, como equipos, departamentos o tipos de incidencia.
- Lectura de un único forward pass sin generación de texto, lo que reduce latencia y coste frente a un LLM generativo.
- Soporte de entradas de hasta 12.000 caracteres con repetición del prompt para mejorar la lectura.
- Contexto de hasta 65.536 tokens (peticiones superiores se rechazan).
- Integración mediante API compatible con OpenAI (`/v1/systemone`) a través del servidor `turion_jev.serve`.
- Compatibilidad con backends vLLM, transformers y llama.cpp (GGUF).
- No soporta generación de texto libre ni capacidades de visión en el checkpoint publicado (el tower de visión no está incluido).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada incidencia entrante en categorías como billing, tech, sales u other mediante preguntas de elección múltiple, aprovechando la lectura de probabilidades calibradas para priorizar casos ambiguos.
- Triaje de urgencia: combinar preguntas sí/no (por ejemplo, "¿necesita respuesta hoy?") con puntuaciones 0-5 para asignar prioridad en colas de atención.
- Filtrado de contenido en pipelines de moderación: evaluar un texto frente a un conjunto de criterios tipados y devolver probabilidades por criterio en una sola pasada.
- Sistemas de agentes con routing de herramientas: decidir qué herramienta o flujo debe activarse a partir del estado de la conversación, con hasta 255 opciones por decisión.
- Encuestas y anotación automática: convertir textos abiertos en etiquetas discretas o escalas 0-5 con probabilidades asociadas, útil para análisis de sentimiento o satisfacción.
- Clasificación de documentos largos: procesar entradas de hasta 12.000 caracteres (o contexto de hasta 65.536 tokens) para asignar categorías en flujos documentales.
- Despliegue en entornos sin GPU: ejecutar el modelo en CPU o Apple Silicon vía GGUF Q4_K_M para tareas de decisión de baja latencia en local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Index (índice público, suite 0.3; estimado sobre muestra estratificada de 4.214 peticiones) | 53,7 |
| Proxy Full en conjuntos de validación (0,6 × dominios vistos + 0,4 × dominios nuevos) | 80,62 |
| Tiempo de petición en conjuntos de validación (una petición a la vez) | mediana 83 ms · media 82 ms |
| Hardware de las cifras anteriores | una NVIDIA H200 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo principal ocupa 18,8 GB en BF16, y existe una variante GGUF Q4_K_M para reducir el consumo.
- GPU recomendadas: los números publicados se obtuvieron en una NVIDIA H200; con GPU se soportan backends vLLM y transformers.
- Cabe en GPU de consumo: sí, mediante la variante GGUF Q4_K_M en llama.cpp, según la model card (CPU, Apple Silicon o GPU pequeña).
- Opciones de despliegue: llama.cpp (GGUF), vLLM, transformers (backend `hf`) y el servidor `turion_jev.serve` con API `/v1/systemone`.
- Latencia y throughput estimados: mediana de 83 ms y media de 82 ms por petición en una H200, una petición a la vez; no hay datos de throughput en batch.
- También existe una opción de llamada sin GPU mediante la API alojada de Turion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zils Flash TJ9 (Turion Jev 9B) | 9B (base Qwen3.5-9B) | 65.536 tokens | Decision Index 53,7; Proxy Full 80,62 | Apache-2.0 | Hugging Face (repo principal y GGUF) |
| Turion Jev 31B | 31B (base Qwen3.5-31B, según su card) | No disponible | Mejor en razonamiento difícil y dominios alejados del entrenamiento (según la card del 9B) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible | Apache-2.0 | Hugging Face |

El modelo 9B es el hermano pequeño del 31B: comparte datos de entrenamiento, prompt y readout, pero está pensado para ejecutarse en un portátil. La model card recomienda el 31B cuando la precisión importa más que el coste.

## Limitaciones y advertencias

- Modelo pequeño: rinde peor que Turion Jev 31B en razonamiento difícil y en dominios alejados de sus datos de entrenamiento.
- Las peticiones de más de 65.536 tokens se rechazan.
- La atención es la del modelo base; el modelo no lee el prompt de forma bidireccional.
- Las probabilidades están calibradas sobre los datos de validación de Turion AI; hay que verificar la calibración con datos propios antes de confiar en los números.
- No genera texto libre: está diseñado exclusivamente para lectura de probabilidades sobre códigos de opción.
- El checkpoint publicado no incluye el tower de visión, aunque el re-upload copia los pesos `visual.*` del modelo base.
- El re-upload mantiene los pesos del modelo de lenguaje de turion-ai/turion-jev-9b sin cambios; los créditos corresponden a Turion AI y a Qwen.
- Los idiomas soportados no están documentados.
- Las fuentes de datos de entrenamiento conservan sus propias licencias, además de la Apache-2.0 del modelo.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/seba999721/zils-flash-tj9
- Modelo original (Turion Jev 9B): https://huggingface.co/turion-ai/turion-jev-9b
- Variante GGUF: https://huggingface.co/turion-ai/turion-jev-9b-GGUF
- Modelo hermano (Turion Jev 31B): https://huggingface.co/turion-ai/turion-jev-31b
- Modelo base (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Web de Turion AI (modelos y precios): https://turion.ai/models/
- Guía de modelos de decisión: https://turion.ai/docs/guides/decision-models/
