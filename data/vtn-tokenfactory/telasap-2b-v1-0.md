# VTN-TokenFactory/Telasap-2B-v1.0

## Resumen

Telasap-2B-v1.0 es un modelo de decisión de aproximadamente 1.900 millones de parámetros desarrollado por VTN-TokenFactory, afinado a partir de Qwen/Qwen3.5-2B. No es un modelo generativo al uso: en lugar de producir texto libre, evalúa todas las opciones de una pregunta en un único forward pass y devuelve probabilidades calibradas por opción. El problema que resuelve es el de la toma de decisiones estructurada dentro de pipelines de agentes y sistemas de enrutamiento, donde se necesita una salida tipada y calibrada en lugar de una cadena de texto que haya que parsear.

El modelo se distribuye con un servidor de inferencia propio que implementa el protocolo JevBench `/v1/systemone` con adaptador `typesafe`, y expone tres tipos de pregunta: `noul` (booleana, devuelve p(true)), `choice` (entre 1 y 255 opciones con descripciones) y `score` (escala ordinal de 2 a 10 niveles que devuelve el nivel esperado). Acepta hasta 8.192 tokens de entrada, solo texto, y requiere una única GPU con al menos 8 GB de VRAM. Es relevante porque cubre un nicho poco habitual: clasificación y enrutamiento calibrado con un modelo de 2B desplegable en hardware modesto y con licencia Apache 2.0.

La familia Telasap se presenta como modelo de decisión, no conversacional; el autor advierte explícitamente de que la generación de texto con `transformers` no reproduce su comportamiento y que debe usarse el servidor incluido. El repositorio ocupa 3,8 GB y los pesos están en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tag `qwen3_5_text`); detalles de capas y atención no disponibles |
| Parametros totales | 1.881.825.088 (~1,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada (límite del servidor) |
| Tipos de cuantizacion | No disponible; pesos publicados en bfloat16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de la familia Qwen3.5, y se afina para una tarea de scoring de opciones en un solo forward pass. La model card no detalla el número de capas, la configuración de atención ni la composición del dataset de afinado, por lo que esos datos figuran como no disponibles. Tampoco se especifica si se emplearon RLHF, DPO u otras técnicas de alineación durante el ajuste.

La innovación destacable no está en la arquitectura sino en la capa de calibración posterior. El servidor aplica transformaciones post-hoc ajustadas sobre datos de validación retenidos: para `noul` en perfil `benchmark`, la confianza c = max(p, 1−p) se transforma mediante sigmoid(a · logit c) y se restringe al intervalo [0,801, 0,999]; para `choice` en perfil `benchmark`, cada probabilidad se eleva a 1/T con T = 1,46 y se renormaliza; para `score`, la distribución se espeja alrededor del nivel mediano para que el nivel esperado coincida con la mediana. Estas transformaciones no alteran la opción elegida ni el orden de las opciones, solo la confianza reportada.

## Capacidades

- Scoring de opciones múltiples: devuelve probabilidades calibradas para entre 1 y 255 opciones con descripción opcional.
- Preguntas booleanas (`noul`): devuelve p(true) calibrada, con variante decisiva en perfil `benchmark`.
- Escalas ordinales (`score`): devuelve nivel esperado, distribución de probabilidad, leyenda y confianza para escalas de 2 a 10 niveles.
- Enrutamiento y clasificación: pensado para decidir a qué equipo, categoría o etiqueta corresponde una entrada.
- Procesamiento de contexto largo de hasta 8.192 tokens en una sola pasada.
- Salida tipada y estructurada mediante el protocolo `/v1/systemone`, apta para consumo programático directo.
- Endpoints auxiliares `GET /healthz` y `GET /v1/models` para integración en infraestructura.
- No soporta tool calling ni function calling en el sentido habitual de los modelos generativos.
- No soporta razonamiento multi-paso generativo ni modo thinking.
- No procesa imágenes: las peticiones con imágenes se rechazan; es solo texto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card muestra cómo clasificar un ticket ("me han cobrado dos veces") entre equipos de facturación, envío o técnico, y decidir en la misma llamada si requiere respuesta en una hora mediante una pregunta `noul`. El modelo devuelve probabilidades por equipo y una p(true) calibrada, lo que permite fijar umbrales de escalado.
- Triaje de correo y bandejas de entrada: clasificación de mensajes en categorías predefinidas con confianza por categoría, útil para priorizar colas o derivar a humanos cuando la confianza cae por debajo de un umbral.
- Moderación de contenido con escala ordinal: uso del tipo `score` para asignar un nivel de gravedad (por ejemplo, de 1 a 5) a un texto, con nivel esperado y distribución completa para auditar decisiones limítrofes.
- Enrutamiento dentro de pipelines de agentes: el modelo actúa como cabecera de decisión que elige qué herramienta, subagente o rama de un grafo ejecutar, sustituyendo a un LLM generativo por un clasificador calibrado de menor latencia y coste.
- Clasificación de documentos largos: con 8.192 tokens de entrada puede procesar contratos, informes o hilos de conversación completos y decidir su categoría o urgencia sin trocear el texto.
- Sistemas de encuestas y formularios inteligentes: evaluación de respuestas abiertas en escalas ordinales con distribución de probabilidad, útil para investigación de mercado o evaluación de calidad.
- Verificación de condiciones en automatizaciones: preguntas booleanas calibradas para decidir si se cumple una condición antes de disparar una acción, con la variante decisiva del perfil `benchmark` cuando se necesita evitar abstenciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los parámetros de calibración (`posthoc.noul_benchmark` y `posthoc.choice_benchmark`) se ajustaron sobre datos retenidos y sobre ítems difíciles, pero no reporta cifras de precisión, calibración (ECE) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: al menos 8 GB para una GPU única, según indica la model card; en bfloat16 los pesos de 1,9B ocupan aproximadamente 3,8 GB, por lo que 8 GB deja margen para el contexto y el servidor.
- GPU recomendadas: cualquier GPU con 8 GB o más; una RTX 3070/4060 Ti de 8 GB o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño, pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más (RTX 3060 Ti 8 GB, RTX 4060 Ti 8 GB, RTX 4070, etc.).
- Opciones de despliegue: el servidor propio `inference/telasap_server.py` incluido en el repositorio, con perfiles `default` y `benchmark`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el autor advierte que la generación de texto estándar con `transformers` no reproduce el comportamiento del modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión calibrada de ~2B), ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B es un transformer generativo de ~2B con licencia propia del autor original; Telasap-2B-v1.0 lo reutiliza bajo Apache 2.0 y lo especializa en scoring de opciones, por lo que no son intercambiables en tareas de generación de texto.

## Limitaciones y advertencias

- El modelo no genera texto: no debe usarse para completar, resumir ni conversar. Requiere el servidor incluido; `transformers` estándar no reproduce su comportamiento.
- Solo acepta texto: las peticiones con imágenes se rechazan explícitamente.
- Límite de 8.192 tokens de entrada; textos más largos deben truncarse o dividirse, lo que puede degradar la decisión.
- Límite de 255 opciones por pregunta `choice` y de 10 niveles por pregunta `score`.
- Las probabilidades del perfil `default` son las calibradas; el perfil `benchmark` aplica transformaciones post-hoc que alteran la confianza reportada (nunca la opción elegida). Consumir esas probabilidades como si fueran calibradas en el perfil `benchmark` introduce sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar alta probabilidad a opciones incorrectas en dominios fuera de su distribución de entrenamiento; no se documentan datos de calibración por dominio.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen3.5-2B, puede heredar sesgos del modelo base y de sus datos de entrenamiento.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento uniforme fuera del idioma o idiomas de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda conservar los avisos de licencia y verificar las condiciones del modelo base Qwen3.5-2B.
- Madurez: 69 descargas y 0 likes en el momento de la consulta; proyecto reciente (creado en noviembre de 2026) sin validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VTN-TokenFactory/Telasap-2B-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
