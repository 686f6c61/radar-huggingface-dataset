# OceanLabs/Coral-2-3B

## Resumen

Koral 2 es un modelo de decisión multimodal publicado por OceanLabs y construido sobre LiquidAI/d1-3B (LFM2.5-VL-3B). No es un modelo generativo al uso: en lugar de producir texto libre, devuelve respuestas tipadas (sí/no, elección entre opciones, puntuación ordenada, ranking o extracción de presencia) en un único forward pass y sin generar tokens de salida. Esa arquitectura "system-one" lo orienta a clasificación, enrutamiento y calibración de decisiones en entornos de borde.

La corrección publicada por el autor el 23 de noviembre de 2026 es clave para interpretar el modelo: los pesos son byte a byte idénticos a los de LiquidAI/d1-3B bajo LFM Open License v1.0. Las mejoras de Koral 2 se concentran exclusivamente en el código de inferencia, no en los pesos. Es decir, el valor añadido es un envoltorio Python (`Koral2`), un esquema de preguntas tipadas, soporte de cuantización de 4 y 8 bits, empaquetado agresivo y `torch.compile` opcional.

Con 3.123.483.888 parámetros, ventana multimodal de texto e imagen, soporte declarado para 16 idiomas y una latencia declarada de 5 a 8 ms por pregunta en una RTX 4090 con compilación, el modelo apunta a pipelines de decisión de baja latencia donde un LLM generativo sería sobredimensionado. Las cifras de velocidad y benchmark no han sido re-medidas por el autor y remiten al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5-VL (LiquidAI/d1-3B); transformer híbrido multimodal con código personalizado |
| Parametros totales | 3.123.483.888 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 nativo; 4-bit y 8-bit vía bitsandbytes |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (repo de 6,3 GB) |
| Libreria | transformers (>= 5.14), `trust_remote_code=True` |
| Pipeline | image-text-to-text |
| Modelo base | LiquidAI/d1-3B |
| Descargas / likes | 75 / 3 |

## Arquitectura y entrenamiento

Koral 2 hereda la arquitectura del modelo base LiquidAI/d1-3B, etiquetado como LFM2.5-VL, un transformer híbrido multimodal que procesa texto e imágenes. La innovación propia de Koral 2 no está en los pesos (idénticos al original, según la corrección del autor) sino en la capa de inferencia: un esquema de preguntas tipadas (`noul`, `choice`, `score`, `rank`, `extract`) que se resuelven en un solo forward pass sin generar tokens de salida. El estado del modelo se calcula una vez y se reutiliza para múltiples preguntas, lo que reduce coste por consulta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card tampoco detalla la innovación interna de LFM2.5-VL. Las mejoras declaradas por OceanLabs son de ingeniería: empaquetado agresivo de consultas, `torch.compile` opcional, calibración por temperatura y escalado vectorial, y una API Python más limpia bajo el nombre `Koral2`. La cita bibliográfica apunta al blog de Liquid AI sobre "Open d1: Edge decision models for text, vision, and audio" (2026).

## Capacidades

- Decisión tipada en un solo paso: respuestas sí/no (`noul`), elección única (`choice`), puntuación ordenada (`score`), ranking (`rank`) y extracción de presencia (`extract`).
- Salida calibrada con `confidence` y `probabilities` por pregunta, más `legend` en el caso de `score`.
- Multimodal: procesa texto e imágenes en la misma pasada.
- Multilingüe: 16 idiomas declarados (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Reutilización de estado: varias preguntas comparten la misma lectura del contexto.
- Cuantización 4-bit y 8-bit para despliegue con menos VRAM.
- No genera texto libre; solo devuelve respuestas estructuradas.
- No se declara soporte explícito de tool calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Enrutamiento de tickets de soporte: con las preguntas `choice` se clasifica cada mensaje en equipos (facturación, técnico, fraude) en una sola pasada, con `confidence` para derivar a revisión humana los casos dudosos.
- Moderación y triaje de contenido: preguntas `noul` y `score` permiten decidir si un contenido requiere revisión y con qué urgencia, sin coste de generación de texto.
- Extracción de señales en documentos: la pregunta `extract` detecta la presencia de campos o cláusulas en texto e imágenes (por ejemplo, si un formulario incluye una firma) sin necesidad de un LLM generativo.
- Clasificación de imágenes en pipelines de borde: al ser multimodal y de 3B parámetros, puede etiquetar imágenes o capturas en dispositivos con GPU modesta usando cuantización de 4 bits.
- Priorización de colas: la pregunta `score` con leyenda ordenada ("puede esperar", "hoy", "bloqueante") produce una prioridad numérica directamente consumible por un sistema de tickets.
- Ranking de candidatos: la pregunta `rank` ordena opciones (por ejemplo, productos, respuestas o rutas) con probabilidades asociadas, útil en sistemas de recomendación de baja latencia.
- Filtro previo a un LLM generativo: usar Koral 2 como primera etapa para decidir si una consulta merece invocar un modelo mayor, reduciendo coste y latencia en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras de velocidad y benchmark se refieren al modelo original LiquidAI/d1-3B y no fueron re-medidas por OceanLabs. El único dato de rendimiento declarado es una latencia típica de 5 a 8 ms por pregunta en una RTX 4090 con `compile=True`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,3 GB en bfloat16 (tamaño del repo); en torno a 2-3 GB con cuantización de 4 bits vía bitsandbytes.
- GPU recomendadas: RTX 4090 (referencia de latencia declarada), A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Despliegue: transformers >= 5.14 con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 5-8 ms por pregunta en RTX 4090 con compilación; el throughput agregado no está disponible.
- Requiere `torch`, `torchvision` y `pillow` además de transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koral 2 (OceanLabs) | 3,12B | no disponible | Decisiones tipadas calibradas | lfm1.0 | Hugging Face |
| LiquidAI/d1-3B | 3B (base) | no disponible | Decisiones tipadas | lfm1.0 | Hugging Face |
| LLM generativo de ~3B | ~3B | variable | Texto libre | variable | Hugging Face |

La comparación más directa es con el propio modelo base: Koral 2 añade tipos de pregunta `rank` y `extract`, calibración por temperatura y escalado vectorial, y una API Python más limpia, pero comparte pesos. Frente a un LLM generativo de tamaño similar, la diferencia es de paradigma: Koral 2 no produce texto y está optimizado para latencia de decisión, no para generación. No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Los pesos son idénticos a LiquidAI/d1-3B; las mejoras son solo de código de inferencia, no de calidad del modelo.
- Solo produce respuestas tipadas; no hay generación de texto libre.
- Los valores de `confidence` son estimaciones del modelo: hay que validar la calibración con datos propios antes de fijar umbrales en producción.
- Requiere `trust_remote_code=True`, lo que implica revisar los archivos Python incluidos antes de ejecutarlo.
- Las cifras de velocidad y benchmark remiten al modelo base y no han sido re-medidas por el autor.
- Licencia LFM Open License v1.0 (etiquetada como "other"): conviene revisar sus términos antes de uso comercial.
- No se documenta la longitud de contexto, lo que limita la planificación de entradas largas.
- Riesgo de alucinación en la estimación de probabilidades y sesgos del modelo base no documentados en la ficha.
- Modelo con pocas descargas (75) y 3 likes: ecosistema y validación comunitaria muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/OceanLabs/Coral-2-3B
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia: https://huggingface.co/OceanLabs/Coral-2-3B/blob/main/LICENSE.txt
- Blog de Liquid AI sobre d1: https://www.liquid.ai/blog/d1-open
