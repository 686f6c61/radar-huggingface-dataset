# tjhexa/librantial-quick-qwen2.5-1.5b

## Resumen

Librantial Quick es un adaptador LoRA de rango 16 (1,18 % de parámetros entrenables) sobre el modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario tjhexa bajo licencia Apache 2.0. Su propósito es acotado y muy específico: dado un enunciado o afirmación, devolver un objeto JSON compacto con exactamente tres argumentos a favor y tres en contra, sin veredicto, sin puntuación global y con estilo equilibrado (steelman). El adaptador se entrenó con datos sintéticos generados para el proyecto Librantial (librantial.com) y se distribuye tanto en formato PEFT (safetensors, 74 MB) como fusionado en GGUF Q4_K_M (941 MB) para llama.cpp.

El modelo está pensado como artefacto educativo y de investigación, no como el analista en producción del sitio web. Es relevante porque muestra hasta dónde puede llevar un fine-tune pequeño la adherencia a un formato y a una postura editorial concretos, y también dónde se queda un modelo de 1.5B parámetros. El repo ocupa 2,1 GB e incluye dos variantes GGUF (LoRA y QLoRA) para comparación, además del prompt de sistema exacto usado en entrenamiento, evaluación e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA r=16 |
| Parametros totales | 1.500 millones (base Qwen2.5-1.5B-Instruct); 1,18 % entrenables en el adaptador |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (941 MB por variante); adaptador PEFT en fp16/bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (Q4_K_M fusionado con la base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune mediante LoRA de rango 16 sobre Qwen2.5-1.5B-Instruct, con un 1,18 % de parámetros entrenables. También se entrenó una variante QLoRA para comparación, distribuida como GGUF independiente. El entrenamiento se realizó con datos sintéticos orientados a la generación de argumentos equilibrados en inglés, siguiendo un prompt de sistema fijo que exige un único objeto JSON con tres pros y tres cons, títulos de hasta 8 palabras, descripciones de 2 a 4 frases (máximo 80 palabras), puntos distintos entre sí y postura de steelman (argumentar cada lado en su versión más fuerte).

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El prompt de sistema se incluye literalmente en el repositorio (`system_prompt.txt`) y debe usarse tal cual. La evaluación se realizó con decodificación greedy y un juez con rúbrica que penaliza la longitud y la confianza excesiva.

## Capacidades

- Generación de texto en inglés con formato JSON estricto (un único objeto, sin fences ni preámbulo).
- Producción de exactamente 3 argumentos a favor (ids p1–p3) y 3 en contra (ids c1–c3) para una afirmación dada.
- Estilo steelman: cada lado se argumenta en su versión más fuerte, sin caricaturas.
- Prohibición explícita de inventar estadísticas, estudios, fechas, citas o URLs (regla de prompt más flag mecánico por regex, no garantía semántica).
- Decodificación greedy recomendada para mantener el tono sobrio y los recuentos equilibrados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Análisis de afirmaciones en paneles editoriales: el modelo recibe una tesis y devuelve un JSON con tres pros y tres cons que una interfaz puede renderizar como dos columnas equilibradas, sin veredicto ni puntuación.
- Evaluación de argumentos en herramientas educativas: útil para mostrar a estudiantes cómo se estructura un debate equilibrado y cómo se evita el sesgo de confirmación al exigir el mismo número de puntos en ambos lados.
- Generación de borradores para moderación de discusiones: un sistema puede pedir al modelo un resumen equilibrado de una propuesta antes de que un humano decida, con la ventaja de que el formato JSON es directamente parseable.
- Benchmarking de adherencia a formato en fine-tunes pequeños: el repo incluye dos variantes (LoRA y QLoRA) y el prompt exacto, lo que permite reproducir comparaciones de calidad de formato entre métodos de adaptación.
- Prototipado de asistentes de redacción argumentativa: integrado en un editor que sugiere contraargumentos cuando el usuario escribe una afirmación, siempre en inglés y con la postura steelman.
- Investigación sobre alineación de postura en modelos pequeños: el modelo sirve para estudiar hasta qué punto un 1.5B puede mantener una postura editorial (sin veredicto, sin estadísticas inventadas) y dónde falla.
- Despliegue local en entornos con recursos limitados: la variante GGUF Q4_K_M (941 MB) puede ejecutarse con llama.cpp o llama-server en portátiles y máquinas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación con juez y rúbrica, pero no se incluyen puntuaciones numéricas ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador PEFT ocupa 74 MB y el GGUF Q4_K_M fusionado 941 MB, por lo que la huella en memoria es la de un modelo de 1.5B cuantizado a 4 bits (del orden de 1–2 GB según overhead, estimación no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder ejecutar la variante GGUF.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, así como en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp / llama-server (variantes GGUF), transformers + PEFT (adaptador safetensors sobre Qwen2.5-1.5B-Instruct), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Librantial Quick (este) | 1.5B (LoRA r=16) | No disponible | Argumentación equilibrada 3 pros / 3 cons en JSON | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos de 1.5B genéricos (p. ej. fine-tunes de Qwen2.5) | 1.5B | No disponible | Tareas generales | Variable | Hugging Face |

La comparativa se limita a la familia base porque la información proporcionada no incluye otros fine-tunes comparables con el mismo propósito de argumentación estructurada.

## Limitaciones y advertencias

- El modelo es un artefacto educativo y de investigación, no el analista en producción de librantial.com; no debe usarse como sustituto del sistema real.
- Solo soporta inglés; no hay evidencia de calidad en otros idiomas.
- La prohibición de inventar estadísticas o citas es una regla de prompt más un flag por regex, no una garantía semántica: puede alucinar contenido aunque el formato sea correcto.
- El formato JSON estricto puede romperse con entradas ambiguas o fuera de dominio; se recomienda decodificación greedy y validación posterior.
- No se documentan sesgos específicos, pero al estar entrenado sobre datos sintéticos en inglés hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara explícitamente que no es el modelo de producción del producto.
- El recuento de parámetros no está verificado por la plataforma; no se deben inferir tamaños de pesos o VRAM a partir de él.
- No hay benchmarks públicos ni métricas de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/tjhexa/librantial-quick-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Sitio del proyecto: https://librantial.com
- Blog de lanzamiento: https://coddit64.com/blog/librantial-fair-fight
