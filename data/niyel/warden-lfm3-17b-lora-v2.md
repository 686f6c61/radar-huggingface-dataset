# niyel/warden-lfm3-17b-lora-v2

## Resumen

Warden LFM3-1.7B LoRA (v2) es un adaptador LoRA desarrollado por el usuario niyel sobre el modelo base LiquidAI/LFM3-1.7B, un transformer de 1.700 millones de parámetros de Liquid AI. El adaptador convierte peticiones habladas o escritas en una única llamada de herramienta estructurada en JSON para Warden, un asistente de voz local-first que opera un portátil con Windows. Es el modelo "capaz" de un diseño de dos modelos: actúa como modelo de acción para todo aquello que el modelo pequeño de 350M del mismo proyecto no debería decidir por sí solo.

El modelo resuelve un problema muy concreto: la traducción de lenguaje natural a llamadas de herramienta con un catálogo fijo de 57 herramientas agrupadas en diez categorías (apps y ventanas, ajustes del sistema, archivos, web, control de pantalla y ordenador, mensajería, productividad, memoria, código y seguridad). La salida es siempre un objeto JSON único `{"tool": ..., "args": {...}}` o, para peticiones de dos a cuatro acciones, un plan ordenado `{"steps": [...]}`. El catálogo está aprendido en los pesos, de modo que el system prompt se mantiene corto y cacheable.

Es relevante ahora porque demuestra un patrón de ajuste fino muy económico (unos 95 minutos en GPUs T4, 32,2M parámetros entrenables) orientado a un caso de uso de agente local con restricciones estrictas de formato, y porque la model card publica una evaluación honesta sobre un conjunto held-out con métricas separadas de "herramienta correcta" y "todo exactamente correcto". La versión v2 está marcada como superada por la v3, que además soporta Mac y Linux.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer LiquidAI/LFM3-1.7B (adaptador PEFT) |
| Parámetros totales | 1.700 millones (modelo base); 32,2 millones entrenables en el adaptador |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (los ejemplos de entrenamiento se truncaron a 1.024 tokens) |
| Tipos de cuantización | no disponible (se está produciendo un GGUF fusionado de 4 bits, según la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (license: other; enlace a la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en preparación |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LFM3-1.7B de Liquid AI mediante LoRA de rango 32 y alpha 64, sin dropout, sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj`, `out_proj`, `w1`, `w2` y `w3`, lo que suma 32,2 millones de parámetros entrenables. Los pesos base se mantuvieron en fp16, con learning rate de 2e-4 con decaimiento coseno, dos épocas (2.203 pasos), batch efectivo de 16 y checkpointing de activaciones. La pérdida se calculó solo sobre los tokens de respuesta. El entrenamiento completo llevó unos 95 minutos en GPUs T4. Cabe señalar que el run se reanudó: los primeros 800 pasos se ejecutaron en una máquina cuya sesión se perdió y los 1.403 restantes continuaron en otra desde el checkpoint del paso 800, con un optimizador nuevo (warm-up de 20 pasos) y el learning rate donde había llegado el schedule (1,47e-4); los batches posteriores se extrajeron de un orden rebarajado, por lo que algunos ejemplos se vieron ligeramente más o menos veces que en un run ininterrumpido.

El conjunto de datos consta de 17.694 ejemplos, de los que se usaron 17.628 (66 superaban los 1.024 tokens). De ellos, 13.695 se escribieron para el proyecto y cada uno se conservó solo si un segundo modelo independiente, respondiendo a ciegas, elegía la misma herramienta o la misma secuencia ordenada: 7.420 comandos simples (unos 120 a 500 por herramienta, escritos por gpt-oss-120b con dieciséis personas de usuario), 2.761 ejemplos estilo JARVIS (planes multi-paso, seguimientos dependientes de turnos anteriores, rutinas guardadas, eventos del sistema), 2.518 ejemplos dirigidos (seguimientos dependientes del historial, pares emparejados preguntar-o-actuar, pares de herramientas parecidas, restricciones explícitas, planes ordenados) y 996 planes adicionales. Los otros 4.000 ejemplos (aproximadamente el 23% de la mezcla) son ejemplos abiertos convertidos: xLAM function-calling 60K (CC-BY-4.0), NVIDIA When2Call (CC-BY-4.0), NousResearch Hermes function-calling v1 (Apache-2.0) y Glaive function-calling v2 (Apache-2.0). Cada ejemplo se validó contra un JSON schema de su herramienta y se eliminaron duplicados y valores que la petición no mencionaba. Alrededor de una cuarta parte de la mezcla mostró además una lista de herramientas dentro del prompt, de modo que el modelo puede leer herramientas con las que no fue entrenado, con menor fiabilidad.

## Capacidades

- Generación de llamadas de herramienta en JSON estricto: una única llamada `{"tool": ..., "args": {...}}` o un plan ordenado `{"steps": [...]}` para dos a cuatro acciones.
- Catálogo de 57 herramientas en diez grupos aprendido en los pesos, incluyendo `ask_user`, `cancel` y `reply`.
- Manejo de seguimientos dependientes del historial: hasta tres turnos anteriores en el prompt.
- Planificación multi-paso de dos a cuatro acciones en una sola petición.
- Lectura de herramientas no vistas en entrenamiento cuando se incluyen en el prompt (fiabilidad menor).
- Distinción entre actuar y preguntar, con pares emparejados de entrenamiento para ese caso.
- Control de un portátil Windows: apps y ventanas, ajustes del sistema, archivos, web, pantalla, mensajería, productividad, memoria, código y seguridad.
- Capacidad multilingüe: no disponible (solo inglés).
- Modo thinking: la plantilla de chat lo usa con el thinking desactivado, según la model card.
- No se documentan capacidades de visión, audio o matemáticas más allá de la tarea de tool calling.

## Casos de uso

- Asistente de voz local para Windows: el modelo recibe la transcripción de una petición hablada y devuelve la llamada de herramienta que el runtime de Warden ejecuta, aprovechando que el catálogo está en los pesos y el system prompt es corto y cacheable.
- Automatización de ajustes del sistema: peticiones como "baja el brillo" o "activa el modo avión" se traducen a llamadas de la categoría de ajustes del sistema, con validación posterior contra el esquema.
- Gestión de archivos y productividad: abrir aplicaciones, crear recordatorios o gestionar archivos mediante las herramientas de las categorías de archivos y productividad, con planes ordenados cuando la petición implica varios pasos.
- Control de pantalla y del ordenador: clics, escritura y control de ventanas a través de las herramientas de control de pantalla, útil para tareas de automatización de escritorio supervisadas.
- Mensajería y correo con confirmación previa: las herramientas de mensajería se benefician de la distinción preguntar-o-actuar entrenada, de modo que el runtime puede pedir confirmación antes de enviar.
- Rutinas guardadas y eventos del sistema: los ejemplos estilo JARVIS del entrenamiento permiten manejar seguimientos dependientes de turnos anteriores y rutinas predefinidas en un asistente doméstico o de oficina.
- Evaluación de pipelines de function calling: el adaptador sirve como referencia barata (95 minutos en T4) para medir la calidad de un catálogo de herramientas concreto antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Conjunto held-out de 1.135 peticiones escritas por una familia de modelos distinta (Qwen 3.8 27B) con personas no usadas en entrenamiento. Solo se conservaron las peticiones en las que un segundo modelo eligió independientemente la misma herramienta o secuencia, y se eliminó todo lo presente también en entrenamiento.

| Tipo | Ejemplos | Herramienta correcta (v1 a v2) | Todo exactamente correcto (v2) |
|---|---|---|---|
| Comandos simples | 893 | 93,8% a 93,3% | 67,3% |
| Seguimientos | 133 | 76,7% a 90,2% | 68,4% |
| Planes | 109 | 81,7% a 88,1% | 52,3% |
| **Global** | **1.135** | **90,7% a 92,4%** | **66,0%** |

Como comparación, el modelo de 350M ajustado por completo sobre el mismo conjunto obtiene 86,8% (herramienta correcta) y 58,7% (exacto). La métrica "exactamente correcto" compara todos los argumentos y es estricta; no se compara la redacción de respuestas y preguntas. La mejora en seguimientos (13,5 puntos sobre 133 peticiones) se considera real; los comandos simples no cambiaron. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 1,8 GB en el repositorio y se aplica sobre un modelo base de 1.700 millones de parámetros, por lo que la huella depende de la cuantización del base (no publicada).
- GPU recomendadas: el entrenamiento se hizo en GPUs T4; para inferencia se espera que cualquier GPU con suficiente VRAM para el base en fp16 o cuantizado sea válida.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del base, aunque no se publican cifras concretas.
- Opciones de despliegue: PEFT (librería del adaptador); se está produciendo un GGUF fusionado de 4 bits para llama.cpp u Ollama; vLLM y TGI no se mencionan en la información.
- Latencia y throughput: la latencia en portátil no se ha medido todavía, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (herramienta correcta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warden LFM3-1.7B LoRA v2 | 1.700M base + 32,2M adaptador | no disponible | 92,4% global en held-out | lfm1.0 | Hugging Face |
| Warden 350M (fine-tune completo, mismo proyecto) | 350M | no disponible | 86,8% global | no disponible | no disponible en la información |
| Warden LFM3-1.7B LoRA v3 (sucesor) | 1.700M base + adaptador | no disponible | no disponible | lfm1.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es una capa de seguridad: alrededor del 8% de las elecciones de herramienta son incorrectas. El runtime de Warden debe validar cada llamada contra los esquemas de las herramientas y aplicar niveles de permiso (las de solo lectura se ejecutan automáticamente; las destructivas y las que envían mensajes o correos piden confirmación). Nunca se debe ejecutar la salida del modelo sin comprobar.
- Los planes son el área más débil en respuestas exactas (88,1% herramienta correcta, 52,3% exacto): los pasos suelen ser correctos y a menudo un argumento no lo es.
- Errores comunes documentados: preguntar cuando debería actuar, adivinar cuando debería preguntar y confundir herramientas parecidas (click y type, remember y otras).
- Solo soporta Windows en la versión v2; la v3 añade Mac y Linux.
- Idioma limitado al inglés.
- La licencia lfm1.0 impone restricciones que deben revisarse antes de un uso comercial.
- Los resultados provienen de una única medición sobre un conjunto held-out; deben tratarse como primera medición, no como garantía.
- El entrenamiento se reanudó tras perder una sesión, con batches rebarajados, lo que introduce cierta variabilidad no controlada.
- La latencia en portátil no se ha medido.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/niyel/warden-lfm3-17b-lora-v2
- Versión sucesora v3: https://huggingface.co/niyel/warden-lfm3-17b-lora-v3
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset xLAM function-calling 60K: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset NVIDIA When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset NousResearch Hermes function-calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive function-calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
