# olaverse/PurpleMIST-Mini-2.0

## Resumen

PurpleMIST-Mini-2.0 es un modelo de decisión ("system one") desarrollado por olaverse que, en lugar de generar texto, devuelve distribuciones de probabilidad calibradas para preguntas tipadas sobre un estado de entrada (un mensaje, una incidencia, un registro, una transcripción o una captura de pantalla). Se construye sobre el backbone Qwen3.5-4B-Base, conserva su codificador visual y sustituye la cabeza del modelo de lenguaje por una cabeza de tipo pointer de 5,3 millones de parámetros. El resultado es un modelo de 4.539 millones de parámetros (4,2B de texto más 0,33B de visión) que responde en un solo paso hacia delante.

Su relevancia actual radica en la combinación de tres factores: calidad cercana a su hermano mayor PurpleMIST-Flash-1.0 (7,9B) con la mitad de tamaño, cobertura real de contexto largo sin truncamiento (entrenado hasta 98.304 tokens y servido hasta 262.144) y un enfoque multilingüe poco habitual que incluye ocho lenguas africanas además de las principales lenguas europeas y asiáticas. Frente a Mini-1.0, la mejora en lenguas africanas es sustancial (0,636 de exactitud frente a 0,416).

El modelo está pensado para enrutado y clasificación probabilística en producción: atención al cliente, triaje de incidencias, moderación o extracción de señales estructuradas, donde interesa una probabilidad calibrada y no una respuesta en lenguaje natural. Se distribuye con licencia Apache 2.0 en safetensors bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen3.5: 32 capas (24 de atención lineal Gated DeltaNet y 8 de atención completa), tamaño oculto 2560, más codificador visual; cabeza pointer de 5,3M de parámetros |
| Parametros totales | 4.539.265.536 (4,2B de texto + 0,33B de visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 98.304 tokens por defecto (longitud de entrenamiento); hasta 262.144 del backbone; sin truncamiento, divide en varias pasadas o rechaza el estado |
| Tipos de cuantizacion | No disponible (el autor indica ejecutar en bf16, precisión en la que se calibró) |
| Idiomas soportados | 19 evaluados y calibrados: en, yo, ha, ig, pcm, sw, am, so, zu, fr, ar, pt, es, hi, zh, de, id, ru, tr; el backbone Qwen3.5 cubre 201 lenguas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors bf16 (8,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y elimina su cabeza de lenguaje. El tronco de texto tiene 32 capas, de las cuales 24 son de atención lineal Gated DeltaNet y 8 de atención completa con tamaño oculto 2560. Sobre las ocho capas de atención completa se aplica una máscara en dos bloques: el prefijo (cabecera, imágenes y estado) es causal y nunca ve las preguntas, de modo que se codifica igual sea cual sea la consulta; cada token de pregunta ve todo el prefijo y al resto de preguntas, lo que permite leer una pregunta junto con sus opciones. Las capas Gated DeltaNet permanecen causales.

La cabeza es un pointer head: el logit de cada opción es un producto escalar entre proyecciones (2560 → 1024) de la posición de respuesta y de la línea propia de la opción. El ajuste fino fue completo sobre todos los pesos del modelo de texto, con el codificador visual congelado. La calibración se realiza por tipo de pregunta con una temperatura propia, ajustada por separado para estados de texto y de imagen sobre datos de retención de cada fuente de entrenamiento. Los conjuntos de datos citados son olaverse/african-typed-decisions y LocalLLaMA/typed-decisions; la model card no detalla el número total de tokens de entrenamiento ni la composición exacta del corpus.

## Capacidades

- Clasificación probabilística tipada con tres tipos de pregunta: `choice` (opciones nombradas con criterios), `noul` (afirmación sí/no) y `score` (niveles ordenados, devuelve nivel esperado y distribución).
- Procesamiento conjunto de texto e imágenes: el estado puede incluir una o varias imágenes, colocadas en orden.
- Contexto largo sin truncamiento: gestiona estados de hasta 98.304 tokens por pasada y reparte preguntas en varias pasadas si no caben.
- Multilingüismo con preguntas en una lengua distinta a la del estado (0,937 de exactitud en preguntas cruzadas de retención).
- Calibración por tipo de pregunta y por modalidad (texto frente a imagen).
- No genera texto: no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM generativo; su salida es una distribución de probabilidad.
- Inferencia rápida: mediana de 70 ms y media de 92 ms por petición de texto en el conjunto Decision Index sobre una RTX PRO 6000.

## Casos de uso

- Enrutado de tickets de soporte: dada la transcripción de un mensaje y una pregunta `choice` con equipos como opciones, el modelo devuelve la probabilidad de cada equipo y permite fijar umbrales de escalado. Adecuado por su calibración y su latencia de decenas de milisegundos.
- Triaje de incidencias en contexto largo: con estados de hasta 98.304 tokens (hilos completos de correo o registros de auditoría), clasifica sin truncar y reparte preguntas en varias pasadas cuando es necesario.
- Moderación y cumplimiento: preguntas `noul` sobre si un contenido infringe una política, con probabilidad de sí directamente utilizable para decidir con umbral.
- Extracción de señales de documentos con imagen: recibos o capturas de pantalla como estado visual, con preguntas `score` sobre niveles de riesgo o urgencia.
- Atención al cliente en lenguas africanas: mensajes en yorùbá, hausa, igbo, pidgin nigeriano, suajili, amárico, somalí o isiZulu, con exactitud de 0,636 en African Typed Decisions, muy por encima de Mini-1.0.
- Enrutado multilingüe con pregunta en otro idioma: la consulta puede formularse en inglés o español sobre un estado en otra lengua, gracias a la exactitud de 0,937 en preguntas cruzadas.
- Puntuación de leads o priorización: pregunta `score` con niveles ordenados sobre un registro de cliente para obtener el nivel esperado y su distribución.

## Benchmarks y rendimiento

| Benchmark | PurpleMIST-Mini-2.0 | PurpleMIST-Flash-1.0 (7,9B) | PurpleMIST-Mini-1.0 |
|---|---|---|---|
| Jev Decision Index (suite pública) | 46,5 | 46,7 | 13,1 |
| LocalLLaMA/typed-decisions (zero-shot, exactitud) | 0,723 | 0,720 | 0,601 |
| LocalLLaMA/typed-decisions (KL) | 0,155 | No disponible | No disponible |
| LocalLLaMA/typed-decisions (Brier) | 0,082 | No disponible | No disponible |
| Decision Index, suite pública de visión | 63,7 (6.º de 24 modelos hasta 6B) | No disponible | No disponible |
| African Typed Decisions (8 lenguas, exactitud) | 0,636 | 0,668 | 0,416 |
| Preguntas cruzadas de retención (exactitud) | 0,937 | No disponible | No disponible |

En el Decision Index se respondieron las 140.178 peticiones de texto íntegras, sin truncamiento ni rechazos, con mediana de 70 ms y media de 92 ms por petición sobre una RTX PRO 6000.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB en bf16 para los pesos (8,5 GB) más memoria para activaciones; el autor recomienda ejecutar en bf16 por ser la precisión de calibración.
- GPU recomendadas: RTX PRO 6000 (usada en la medición del Decision Index), A100, H100 o L40S para producción; cualquier GPU con al menos 16-24 GB de VRAM debería alojar el modelo en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, 4090, 5080/5090) en bf16; no se documentan cuantizaciones oficiales.
- Opciones de despliegue: la librería `transformers` (>=5.22) con el módulo `purplemist.py` del repositorio; opcionalmente `flash-linear-attention` y `causal-conv1d` para kernels rápidos de las capas de atención lineal. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 70 ms y media de 92 ms por petición de texto en una RTX PRO 6000; también disponible como API gestionada (`purplemist-mini-2.0` en `POST /v1/decide`) sin necesidad de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleMIST-Mini-2.0 | 4,5B | 98.304 (hasta 262.144) | 46,5 | Apache 2.0 | Hugging Face y API Olaverse |
| PurpleMIST-Flash-1.0 | 7,9B | No disponible | 46,7 | No disponible | Hugging Face |
| PurpleMIST-Mini-1.0 | No disponible | No disponible | 13,1 | No disponible | Hugging Face |

La comparación con modelos generativos de propósito general no es directa, ya que PurpleMIST no produce texto y se evalúa con índices de decisión propios. Dentro de su categoría, Mini-2.0 iguala prácticamente a Flash-1.0 con la mitad de parámetros y supera ampliamente a Mini-1.0, a costa de una ligera desventaja en lenguas africanas frente a Flash-1.0 (0,636 frente a 0,668).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; su salida es una distribución de probabilidad.
- Solo está calibrado en 19 idiomas; fuera de ellos el backbone puede funcionar, pero las probabilidades no están verificadas y conviene probar umbrales con datos propios.
- El entrenamiento usó una imagen por estado: varias imágenes funcionan y se colocan en orden, pero el modelo nunca se entrenó para compararlas.
- El codificador visual quedó congelado durante el ajuste fino, lo que puede limitar la adaptación a dominios visuales muy específicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración defectuosa fuera de la distribución de entrenamiento; los umbrales deben validarse por dominio.
- No se documentan cuantizaciones oficiales ni despliegue en vLLM, llama.cpp, Ollama o TGI; la integración estándar es `transformers` con el módulo propio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B-Base y conviene verificar las condiciones de ese backbone.
- No se detallan sesgos conocidos ni la composición exacta del corpus de entrenamiento en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/PurpleMIST-Mini-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo hermano PurpleMIST-Flash-1.0: https://huggingface.co/olaverse/PurpleMIST-Flash-1.0
- Dataset African Typed Decisions: https://huggingface.co/datasets/olaverse/african-typed-decisions
- Dataset LocalLLaMA Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Consola de desarrollador Olaverse: https://console.olaverselab.com
- Documentación de la API de decisiones: https://docs.olaverselab.com/api/decisions/
