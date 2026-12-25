# NoMusic/LSLM-1

## Resumen

LSLM 1 (Logical Small Language Model) es un modelo de lenguaje de 253 millones de parámetros desarrollado por NoMusic, entrenado desde cero con un planteamiento poco habitual: no memorizar hechos en los pesos, sino buscarlos en tiempo de inferencia en "knowledge packs" externos (índices full-text SQLite) y citar la fuente. El modelo solo aprende lenguaje, razonamiento y uso de herramientas; el conocimiento vive en disco y se puede intercambiar sin reentrenar.

Es relevante ahora porque propone una separación limpia entre habilidades (en los pesos) y conocimiento (en los packs), lo que reduce drásticamente los requisitos de memoria y evita que el conocimiento quede obsoleto. Con 253M de parámetros, arquitectura transformer decoder-only con GQA y contexto de 2048 tokens (3072 en la aplicación), su objetivo es un asistente pequeño, rápido y honesto por diseño, licenciado bajo Apache 2.0 y distribuido en formato GGUF y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, RMSNorm, RoPE, GQA (16 cabezas / 8 KV), SwiGLU, embeddings atados |
| Parametros totales | 252.968.960 (253,01 M en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (3072 en la aplicación) |
| Tipos de cuantizacion | GGUF Q8_0 disponible; otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, layout Llama) y GGUF |

## Arquitectura y entrenamiento

LSLM 1 es un transformer decoder-only con normalización RMSNorm, embeddings posicionales rotatorios (RoPE), atención con query grouping (GQA) de 16 cabezas de atención y 8 cabezas KV, y activación SwiGLU. El vocabulario es de 32.000 tokens con un SentencePiece BPE personalizado. Los embeddings de entrada y salida están atados, lo que explica que los parámetros publicados (252.968.960) sean ligeramente inferiores a los 253.010.944 reportados en los metadatos del Hub.

El entrenamiento no se describe en detalle en la información disponible (no se indican número de tokens, composición del dataset ni si hubo RLHF o DPO). El punto diferencial es el objetivo de entrenamiento: el modelo debe buscar en los knowledge packs ante cualquier pregunta factual, responder únicamente a partir de los pasajes recuperados y citar la fuente, y declarar "no encontrado" cuando los packs no contienen información. Según el autor, los tests muestran que cuando un hecho se modifica en el pack, el modelo reporta el valor del pack el 90% de las veces y rara vez recurre al valor memorizado. Esta es la primera versión entrenada desde cero por NoMusic; la anterior, LSLM-beta, era un ajuste fino de Granite 4.2 3B.

## Capacidades

- Generación de texto en inglés con enfoque conversacional.
- Uso de herramientas (tool calling), en particular una herramienta de búsqueda sobre los knowledge packs.
- Razonamiento multi-paso para recuperar, leer y sintetizar pasajes antes de responder.
- Capacidad de citar fuentes y de responder "no encontrado" cuando no hay respaldo documental.
- Razonamiento sobre paquetes de conocimiento intercambiables (packs SQLite full-text).
- Compatible con endpoints y con el ecosistema llama.cpp / Ollama / LM Studio.
- No dispone de visión, audio ni capacidades multimodales.
- Aritmética prácticamente inexistente (0% en la evaluación del autor).

## Casos de uso

- Atención al cliente con base de conocimiento privada: el modelo consulta un pack con políticas y FAQs de la empresa y responde citando el documento, con la ventaja de que actualizar la política solo requiere regenerar el pack, no reentrenar.
- Asistente documental interno: indexar manuales técnicos o normativa en un pack SQLite y dejar que el modelo responda preguntas con trazabilidad de la fuente.
- RAG ligero en el borde (edge): con ~253M de parámetros cabe en portátiles y dispositivos modestos, permitiendo asistentes locales sin GPU dedicada.
- Búsqueda con respaldo en fuentes cambiantes: datos de mercado, precios o catálogos que se actualizan con frecuencia y no deben quedar "congelados" en los pesos.
- Educación y enciclopedias temáticas: distribuir un pack por materia (medicina, derecho, historia) y reutilizar los mismos pesos para distintos dominios.
- Asistente personal sobre notas propias: generar un pack con las notas del usuario y consultarlo manteniendo la privacidad en local.
- Integración en pipelines de agentes: el modelo actúa como planificador ligero que decide cuándo llamar a la herramienta de búsqueda y compone la respuesta final con citas.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 298 preguntas en siete conjuntos, en tres modos: "closed" (modelo solo, sin packs ni herramientas), "env" (con prompt, herramienta de búsqueda y packs) y "web" (env más búsqueda web en vivo).

| Modelo | Closed | Env | Web |
|---|---|---|---|
| lfm3-1.7b (1.7B) | 48% | 94% | 97% |
| LSLM 1 (253M) | 0% | 70% | 53% |
| baguettotron (321M) | 34% | 56% | 100% |
| Baguettotron-600M (600M) | 38% | 1% | 0% |

Resultados por conjunto de LSLM 1 en modo entorno:

| Conjunto | LSLM 1 |
|---|---|
| Hechos de articulos no vistos | 92% |
| Valor del pack prevalece sobre memoria | 90% |
| Sujeto inventado -> "no encontrado" | 87% |
| Hechos conocidos | 79% |
| Dos packs en desacuerdo -> reportar ambos | 6% |
| Aritmetica | 0% |

Según el autor, el modelo corre a ~360 tokens/s en su aplicación, unas 4 veces más rápido que un modelo de referencia de 1.7B. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 253M de parámetros, un modelo en bf16 ocupa en torno a 0,5 GB; en GGUF Q8_0, alrededor de 0,27 GB más overhead. Es viable en CPU con llama.cpp.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y similares, aunque el modelo está pensado para entornos modestos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta integrada o dedicada moderna, y también en Mac con Apple Silicon.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (los tres mencionados por el autor) y la aplicación propia de LSLM con interfaz web local. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: ~360 tokens/s según el autor en su aplicación; no se especifica el hardware de esa medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (env) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LSLM 1 | 253M | 2048 (3072 en app) | 70% (0% sin packs) | Apache 2.0 | GGUF + safetensors en HF |
| lfm3-1.7b | 1.7B | no disponible | 94% | no disponible | no disponible |
| baguettotron | 321M | no disponible | 56% | no disponible | no disponible |
| Baguettotron-600M | 600M | no disponible | 1% | no disponible | no disponible |

La comparativa se limita a los cuatro modelos evaluados por el autor; la licencia y disponibilidad de las alternativas no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Alucinación fuera del entorno: en modo "closed" el modelo obtiene 0% de acierto, lo que es intencional, pero significa que sin packs ni herramienta de búsqueda no debe usarse para preguntas factuales.
- Aritmética inexistente (0%): no puede hacer cálculo ni sustitución de valores en fórmulas.
- Resolución de conflictos entre packs muy débil (6%): no informa de forma fiable de ambos lados cuando dos fuentes discrepan.
- Rendimiento con búsqueda web (53%) inferior al modo entorno (70%), lo que indica fragilidad ante fuentes ruidosas.
- Únicamente inglés; no hay soporte multilingüe declarado.
- Contexto limitado a 2048 tokens de serie.
- El repositorio está en formato GGUF como librería principal; verificar la disponibilidad actual del safetensors bf16 antes de desplegar.
- No hay datos públicos de sesgos ni de evaluación estándar (MMLU, HumanEval, GSM8K).
- El modelo está en su primera versión y el propio autor documenta debilidades que se abordarán en iteraciones futuras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NoMusic/LSLM-1
- Paper: https://huggingface.co/NoMusic/LSLM-1/blob/main/paper.pdf
- Aplicación y repositorio en GitHub: https://github.com/andrewtab4-commits/LSLM
- Referencias arXiv señaladas en los tags: arxiv:2504.18225, arxiv:2607.12831
