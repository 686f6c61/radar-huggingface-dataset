# olaverse/PurpleMIST-Mini-1.0

## Resumen

PurpleMIST-Mini-1.0 es un modelo de decisión ("System One") desarrollado por olaverse, orientado a clasificación probabilística con tipado de preguntas en lugar de generación de texto. Se construye sobre el backbone de texto de Qwen/Qwen3.5-2B-Base, al que se le eliminan la torre de visión y la cabeza de lenguaje, y se le acopla una cabeza de tipo pointer de 4,2 M de parámetros. El resultado es un modelo de 1.881.825.088 parámetros que, dado un estado no estructurado (mensaje, ticket, registro o transcripción) y un conjunto arbitrario de preguntas tipadas, devuelve distribuciones de probabilidad calibradas en una sola pasada hacia adelante.

Su relevancia radica en tres factores: eficiencia (mediana de 46 ms y media de 67 ms por petición sobre 140.620 solicitudes en una única GPU), calibración explícita (ECE de 0,058 en inglés y 0,050 en ocho lenguas africanas) y soporte multilingüe para inglés, yoruba, hausa, igbo, pcm, swahili, amárico, somalí y zulú. Con 0,601 de exactitud zero-shot en inglés en LocalLLaMA/typed-decisions supera a modelos hasta cuatro veces más grandes como Bongard-mini (7,5B, 0,594) o Jeff-Gemma4-E2B (4,6B, 0,561).

La arquitectura combina 24 capas (18 de atención lineal Gated DeltaNet y 6 de atención completa) con tamaño oculto 2048 y contexto de hasta 32.768 tokens por pasada. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 24 capas (18 Gated DeltaNet de atención lineal + 6 de atención completa), hidden size 2048, cabeza pointer de 4,2 M de parámetros |
| Parametros totales | 1.881.825.088 (~1,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens por pasada; 2.048 por defecto en el cliente `Decider` |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en bf16; el autor recomienda ejecutar en fp32) |
| Idiomas soportados | en, yo, ha, ig, pcm, sw, am, so, zu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,8 GB) |

## Arquitectura y entrenamiento

El backbone es el modelo de texto de Qwen/Qwen3.5-2B-Base con la torre de visión y la cabeza de lenguaje eliminadas, lo que deja 24 capas: 18 de atención lineal Gated DeltaNet y 6 de atención completa, con dimensión oculta 2048. Sobre esa base se añade una cabeza pointer de 4,2 M de parámetros: el logit de cada opción es un producto escalar escalado entre proyecciones (2048 → 1024) de la posición de respuesta y la línea propia de la opción. El modelo no genera texto; puntúa opciones.

El ajuste fue un full fine-tune de todos los pesos (a diferencia de PurpleMIST-Flash-1.0, que usa LoRA). Se entrenó con pesos en fp32 y multiplicaciones de matriz en bf16, por lo que el autor recomienda inferencia en fp32: ejecutar todo en bf16 cuesta unos 3 puntos de exactitud (0,568 frente a 0,601 en inglés). Los datasets citados son olaverse/african-typed-decisions y LocalLLaMA/typed-decisions. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO.

Una innovación destacable es el diseño de "una pasada por estado": todas las preguntas sobre un mismo estado comparten una única secuencia, y el número de opciones es arbitrario. Cuando las preguntas no caben junto al estado, se reparten automáticamente en varias pasadas. Se ofrecen kernels opcionales (flash-linear-attention, causal-conv1d) para acelerar las capas de atención lineal.

## Capacidades

- Clasificación probabilística tipada con tres tipos de pregunta: `choice` (opciones nombradas con criterios), `noul` (afirmación sí/no con probabilidad de "sí") y `score` (niveles ordenados con puntuación esperada).
- Salida calibrada: distribuciones de probabilidad por opción, con ECE de 0,058 en inglés y 0,050 en ocho lenguas africanas.
- Procesamiento de estado no estructurado: cadenas o cualquier objeto serializable en JSON (mensajes, tickets, registros, transcripciones).
- Multilingüe en nueve lenguas: inglés, yoruba, hausa, igbo, pcm, swahili, amárico, somalí y zulú.
- Contexto largo de hasta 32.768 tokens por pasada con reparto automático de preguntas cuando no caben.
- Servido por HTTP mediante `serve.py` con la forma de petición System One (`POST /v1/systemone`), compatible con la API de decisión de Ollama 0.35+.
- No es un modelo generativo: no produce texto libre, no hace tool calling en el sentido clásico y no soporta visión ni audio (la torre de visión fue eliminada).

## Casos de uso

- Enrutado de tickets de soporte: dado un mensaje de cliente y un conjunto de preguntas `choice` con criterios por equipo (facturación, entregas, técnico), el modelo devuelve la distribución de probabilidad por equipo en una sola pasada de 46 ms de mediana, lo que permite umbralizar y escalar a revisión humana cuando la confianza es baja.
- Detección de intención de reembolso: con preguntas `noul` del tipo "el cliente pide devolución de dinero", se obtiene una probabilidad calibrada directamente utilizable como señal en un pipeline de atención al cliente, sin necesidad de un LLM generativo.
- Priorización de urgencia: con preguntas `score` de niveles ordenados ("puede esperar", "cola normal", "hoy", "inmediatamente"), se obtiene una puntuación esperada que puede alimentar un sistema de colas o SLA.
- Moderación y clasificación de contenido en lenguas africanas: el soporte para yoruba, hausa, igbo, pcm, swahili, amárico, somalí y zulú permite clasificar mensajes en esos idiomas con calibración medida (ECE 0,050), algo poco común en modelos de este tamaño.
- Extracción de señales estructuradas de transcripciones largas: con 32.768 tokens de contexto por pasada, se pueden formular decenas de preguntas tipadas sobre una transcripción completa y obtener todas las respuestas en una única pasada.
- Servicio local de decisión compatible con Ollama: `serve.py` expone `POST /v1/systemone` con la misma forma que la API de decisión de Ollama 0.35+, lo que permite sustituir un backend por otro sin reescribir clientes.
- Evaluación de riesgo o scoring en registros financieros o de seguros: el modelo acepta cualquier objeto JSON como estado y devuelve probabilidades por opción o nivel, adecuado para modelos de decisión auditables con calibración explícita.

## Benchmarks y rendimiento

| Metrica | PurpleMIST-Mini-1.0 | Bongard-mini (7,5B) | Jeff-Gemma4-E2B (4,6B) | Jeff-Qwen3.5-2B (2,2B) | OpenDecider-small (4B) | Prior (input-blind) |
|---|---|---|---|---|---|---|
| Exactitud zero-shot (en) | 0,601 | 0,594 | 0,561 | 0,511 | 0,648 | 0,470 |
| KL | 0,280 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Brier | 0,156 | no disponible | no disponible | no disponible | no disponible | no disponible |
| ECE (en) | 0,058 | no disponible | no disponible | no disponible | no disponible | no disponible |
| ECE (8 lenguas africanas) | 0,050 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Latencia mediana / media | 46 ms / 67 ms | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos medidos sobre LocalLLaMA/typed-decisions y 140.620 solicitudes de todas las longitudes, una a una en una GPU. En ejecución totalmente en bf16 la exactitud en inglés baja a 0,568.

## Requisitos de hardware

- VRAM estimada: unos 7,5 GB en memoria en fp32 (según el autor); en bf16 sería aproximadamente la mitad, aunque con pérdida de unos 3 puntos de exactitud.
- GPU recomendadas: el autor reporta pruebas en una GPU de 96 GB (fp32, 140.620 solicitudes); por tamaño, cabe en GPUs de 16 GB o más en fp32 y de 8-10 GB en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB en bf16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070) o 12-16 GB en fp32 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080).
- Opciones de despliegue: Transformers (>= 5.19) con el cliente `Decider` incluido en el repo; `serve.py` para servidor HTTP local con `POST /v1/systemone`, `GET /health` y `GET /v1/models`; kernels opcionales `flash-linear-attention` y `causal-conv1d` para las capas de atención lineal; compatible con la API de decisión de Ollama 0.35+.
- Latencia y throughput: mediana de 46 ms y media de 67 ms por petición, una a una en una GPU, sobre 140.620 solicitudes. El servidor `serve.py` procesa una petición cada vez. No se dispone de datos de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleMIST-Mini-1.0 | 1,9B | 32.768 | 0,601 | Apache 2.0 | Hugging Face (olaverse) |
| Jeff-Qwen3.5-2B | 2,2B | no disponible | 0,511 | no disponible | Hugging Face |
| OpenDecider-small | 4B | no disponible | 0,648 | no disponible | Hugging Face |
| Jeff-Gemma4-E2B | 4,6B | no disponible | 0,561 | no disponible | Hugging Face |
| Bongard-mini | 7,5B | no disponible | 0,594 | no disponible | Hugging Face |
| PurpleMIST-Flash-1.0 | no disponible (mayor que Mini) | no disponible | no disponible | Apache 2.0 | Hugging Face (olaverse) |

PurpleMIST-Mini-1.0 es el más pequeño de la comparativa y supera a Jeff-Qwen3.5-2B, Jeff-Gemma4-E2B y Bongard-mini en exactitud zero-shot en inglés; solo OpenDecider-small, con el doble de parámetros, lo supera (0,648). Frente a PurpleMIST-Flash-1.0 comparte interfaz con menos de una cuarta parte del tamaño, pero no se han publicado cifras de exactitud de Flash en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas conversacionales; solo puntúa opciones y devuelve distribuciones.
- La ejecución en bf16 reduce la exactitud en inglés de 0,601 a 0,568 (unos 3 puntos); el autor recomienda fp32.
- La precisión depende de la calidad de las preguntas tipadas y de los criterios proporcionados; preguntas ambiguas o mal formuladas degradan la calibración.
- El servidor `serve.py` procesa una petición cada vez, sin batching; para producción de alto tráfico sería necesario envolverlo o usar otro servidor.
- La cobertura lingüística se limita a las nueve lenguas declaradas; no hay datos de rendimiento en otras lenguas.
- No se han publicado datos sobre sesgos, tasas de alucinación (en sentido de falsos positivos en clasificación) ni comportamiento fuera de dominio.
- El contexto máximo de 32.768 tokens se validó en fp32 sobre una GPU de 96 GB; en GPUs de menor memoria habrá que reducir `max_len` o repartir en varias pasadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen/Qwen3.5-2B-Base.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Mini-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- PurpleMIST-Flash-1.0: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset olaverse/african-typed-decisions: https://huggingface.co/datasets/olaverse/african-typed-decisions
