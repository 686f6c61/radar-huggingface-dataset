# thienlng/Telasap-1.0-Small

## Resumen

Telasap-1.0-Small es un modelo de clasificación de texto de 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) desarrollado por el usuario thienlng y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B, orientado a lo que el autor denomina "modelo de decisión": dado un estado (por ejemplo, el texto de una incidencia) y una serie de preguntas tipadas (elección múltiple, puntuación o verdadero/falso), devuelve una probabilidad para cada opción.

El modelo no está pensado para generación de texto libre, sino para tomar decisiones estructuradas dentro de pipelines o agentes. Su API expone un endpoint `POST /v1/systemone` compatible con el adaptador `typesafe` de JevBench, lo que permite integrarlo en flujos de evaluación y enrutamiento sin modificaciones. Requiere una GPU CUDA de arquitectura Ampere o superior y opera en bfloat16 con una ventana de contexto de 32.768 tokens por llamada.

Su relevancia actual radica en la creciente demanda de modelos pequeños y especializados que actúen como "capa de decisión" en sistemas multiagente: clasificar tickets, puntuar opciones o resolver preguntas booleanas con contexto largo. Al derivar de Qwen3.5-2B, hereda una arquitectura transformer moderna y un tamaño que cabe en GPUs de consumo con cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, familia qwen3_5) |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por llamada |
| Tipos de cuantizacion | No disponible (el autor indica ejecución en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,2 mil millones de parámetros perteneciente a la familia Qwen3.5. La model card no detalla la composición del dataset de ajuste fino, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO; únicamente se declara la relación `base_model_relation: finetune`. La innovación principal no reside en la arquitectura, sino en la interfaz de decisión: el modelo recibe un estado textual y un conjunto de preguntas tipadas (`choice`, `score`, `true/false`) con criterios asociados, y devuelve una distribución de probabilidad sobre cada opción.

El servidor de referencia (`serve.py`) se ejecuta en bfloat16 sobre una GPU CUDA Ampere o superior y expone endpoints HTTP (`/v1/systemone`, `/v1/models`, `/healthz`). La compatibilidad con el adaptador `typesafe` de JevBench sugiere que el ajuste fino se orientó a tareas de evaluación y enrutamiento estructurado, aunque no se publican detalles sobre la función de pérdida ni sobre el proceso de anotación de los datos de entrenamiento.

## Capacidades

- Clasificación de texto mediante preguntas tipadas: elección múltiple (`choice`), puntuación (`score`) y verdadero/falso (`true/false`).
- Devolución de probabilidades por opción, lo que permite umbrales de confianza y decisiones calibradas.
- Procesamiento de estados textuales largos gracias a su contexto de 32.768 tokens.
- Integración vía API HTTP con el adaptador `typesafe` de JevBench.
- Enrutamiento o triaje de incidencias (por ejemplo, asignar un ticket a un equipo según criterios definidos).
- No se documentan capacidades de generación libre, tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto de la incidencia como `state` y una pregunta de tipo `choice` con criterios por equipo (facturación, técnico, ventas), devolviendo la probabilidad de cada opción para enrutar automáticamente.
- Puntuación de leads o candidatos: con preguntas de tipo `score`, se puede asignar una puntuación probabilística a un texto según criterios definidos, útil en CRM o procesos de selección.
- Verificación de condiciones booleanas: preguntas `true/false` permiten comprobar si un texto cumple una política (por ejemplo, si una reseña contiene lenguaje ofensivo) con una probabilidad asociada.
- Capa de decisión en agentes: el modelo actúa como "sistema 1" que decide entre acciones o rutas antes de invocar un modelo generativo mayor, reduciendo coste y latencia.
- Evaluación automatizada de respuestas: integrado en JevBench mediante el adaptador `typesafe`, sirve para puntuar o clasificar salidas de otros modelos en pipelines de evaluación.
- Moderación y clasificación de contenido: con contexto de 32.768 tokens, puede clasificar documentos largos o hilos de conversación completos sin truncamiento.
- Enrutamiento en pipelines de CI/CD o backend: al exponerse como API HTTP local, se integra en servicios internos para decisiones estructuradas sobre logs o incidencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos (2,2 B × 2 bytes), más overhead de activaciones y contexto; se recomienda al menos 8-12 GB para contexto largo.
- GPU recomendadas: cualquier GPU CUDA Ampere o superior, tal como exige el autor (A100, H100, L40S, RTX 3090, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 y previsiblemente en modelos con 12 GB o más en bfloat16; con cuantización no documentada podría reducirse, pero el autor no la soporta oficialmente.
- Opciones de despliegue: servidor propio incluido (`serve.py`) sobre CUDA; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telasap-1.0-Small | ~2,2 B | 32.768 | Clasificación/decisión tipada | Apache-2.0 | Hugging Face (60 descargas) |
| Qwen/Qwen3.5-2B (base) | ~2 B | No disponible | Generación general | No disponible en la informacion | Hugging Face |
| Otros clasificadores pequeños | No disponible | No disponible | Clasificación | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos directamente comparables en la misma categoría de "modelo de decisión tipada", por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo muy reciente y con escasa adopción (60 descargas, 0 likes), lo que implica poca validación comunitaria.
- No se documentan los datos de entrenamiento, por lo que se desconocen sesgos potenciales.
- Riesgo de alucinación en las probabilidades: al ser un modelo pequeño ajustado, la calibración de las probabilidades no está verificada públicamente.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe más allá del heredado de Qwen3.5-2B.
- Requiere GPU CUDA Ampere o superior; no hay soporte documentado para CPU ni para cuantización.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE.
- Dependencia de un servidor de referencia propio (`serve.py`) y de la compatibilidad con JevBench; no se documentan integraciones con frameworks estándar de serving.
- El contexto de 32.768 tokens es por llamada; no se especifica comportamiento más allá de ese límite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thienlng/Telasap-1.0-Small
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
