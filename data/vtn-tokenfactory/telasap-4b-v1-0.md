# VTN-TokenFactory/Telasap-4B-v1.0

## Resumen

Telasap-4B-v1.0 es un modelo de decisión de aproximadamente 4.500 millones de parámetros desarrollado por VTN-TokenFactory, derivado mediante ajuste fino del modelo base Qwen/Qwen3.5-4B. A diferencia de un modelo generativo convencional, Telasap no produce texto: en una única pasada hacia delante puntúa todas las opciones de una pregunta y devuelve probabilidades calibradas por opción. Está pensado, por tanto, para tareas de enrutamiento, clasificación y puntuación estructurada dentro de sistemas de agentes y pipelines de decisión.

El modelo se distribuye con un servidor de inferencia propio que implementa el protocolo JevBench `/v1/systemone`, con un adaptador `typesafe`. Esto implica que el uso mediante `transformers` estándar no reproduce su comportamiento: la generación de texto convencional no es la interfaz prevista. Acepta hasta 32.000 tokens de entrada, trabaja solo con texto (rechaza peticiones con imágenes) y requiere una única GPU con al menos 16 GB de memoria.

Su relevancia actual radica en la creciente demanda de componentes especializados que sustituyan llamadas generativas costosas en pasos de decisión acotados (elegir una ruta, estimar urgencia, asignar una puntuación ordinal), donde una salida probabilística calibrada es más útil y verificable que texto libre. La licencia Apache 2.0, heredada del modelo base, facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), ajustado para decisión; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (~4,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.000 tokens de entrada (límite del servidor) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5 con capacidad multimodal image-text-to-text en su forma original. Telasap-4B-v1.0 se obtiene por ajuste fino sobre esa base para convertirla en un modelo de puntuación de opciones: en lugar de decodificar tokens de forma autorregresiva, evalúa cada opción de una pregunta en una sola pasada y emite probabilidades por opción junto con una medida de confianza. Los detalles del dataset de ajuste, el número de tokens empleados y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación destacable no está en la arquitectura interna, sino en la interfaz y el protocolo: el modelo expone tres tipos de pregunta (`noul` para probabilidad de verdadero/falso, `choice` para selección entre 1 y 255 opciones con descripciones opcionales, y `score` para puntuación ordinal sobre 2 a 10 niveles ordenados). El servidor incluido implementa el protocolo JevBench `/v1/systemone` con adaptador `typesafe`, y ofrece endpoints `GET /healthz` y `GET /v1/models` para monitorización y descubrimiento.

## Capacidades

- Puntuación de decisiones de tipo binario (`noul`): devuelve p(true) para preguntas de sí/no con criterios opcionales de verdadero y falso.
- Selección entre opciones (`choice`): de 1 a 255 opciones, con descripciones opcionales por opción; devuelve la opción elegida, el vector de probabilidades y la confianza.
- Puntuación ordinal (`score`): sobre listas ordenadas de 2 a 10 niveles; devuelve el índice de nivel esperado, probabilidades, leyenda y confianza.
- Procesamiento de contexto de hasta 32.000 tokens de entrada en una sola pasada.
- Salidas probabilísticas calibradas, aptas para umbrales y lógica de escalado posteriores.
- Interfaz de servidor compatible con el protocolo JevBench `/v1/systemone` (adaptador `typesafe`).
- No genera texto libre; no procesa imágenes (las peticiones con imágenes se rechazan).
- Soporte de tool calling, agentes multi-paso o razonamiento extendido: no disponible como capacidades nativas del modelo; su papel es el de componente de decisión dentro de un agente mayor.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card muestra cómo decidir si un ticket va a facturación, envío o técnico mediante una pregunta `choice`, y si requiere respuesta en una hora mediante `noul`. Es adecuado porque devuelve probabilidades por ruta y una confianza que permite derivar a revisión humana si es baja.
- Triaje de urgencia en atención al cliente: usar `noul` con criterios de verdadero/falso para marcar conversaciones que necesitan respuesta inmediata, integrado en un sistema de colas.
- Clasificación multietiqueta controlada: con hasta 255 opciones por pregunta `choice`, se pueden modelar taxonomías de categorías, intenciones o productos sin reentrenar.
- Puntuación de calidad o riesgo: con preguntas `score` de 2 a 10 niveles (por ejemplo, satisfacción, toxicidad o prioridad), el índice esperado y la distribución sirven para ordenar y priorizar.
- Filtro previo en pipelines de agentes: sustituir llamadas generativas costosas por una pasada de decisión cuando el paso consiste en elegir entre alternativas acotadas, reduciendo latencia y variabilidad.
- Validación y moderación de contenido: decidir si un mensaje cumple una política concreta mediante preguntas binarias con criterios explícitos, y usar la confianza para escalar los casos dudosos.
- Enrutamiento en sistemas RAG o de herramientas: elegir qué herramienta, índice o modelo invocar a partir del estado de la conversación, usando `choice` con descripciones por opción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 16 GB en una única GPU, según indica la model card; los pesos en bfloat16 ocupan aproximadamente 9,1 GB, por lo que 16 GB deja margen para el contexto y el servidor.
- GPU recomendadas: una GPU con 16 GB o más; encajan A100, H100, L40S o RTX 4090 (24 GB). GPUs de 16 GB como RTX 4080 o A4000 quedan en el límite indicado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en modelos de 16 GB, siempre que se respete el límite de contexto.
- Opciones de despliegue: el servidor incluido (`inference/telasap_server.py`) con `pip install -r inference/requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la generación estándar con `transformers` no reproduce el comportamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telasap-4B-v1.0 | ~4,5B | 32k entrada | Probabilidades por opción (decisión) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Texto generativo y multimodal | no disponible | Hugging Face |
| Modelos de clasificación dedicados (p. ej. basados en BERT) | 0,1–1B | 512–8k | Etiquetas fijas | variable | Hugging Face |
| LLM generativos de ~4B con salida estructurada | ~4B | variable | Texto/JSON | variable | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: no se han publicado benchmarks del modelo ni de sus alternativas en la información proporcionada. Frente a clasificadores BERT, Telasap ofrece contexto mucho mayor y opciones definidas en tiempo de petición; frente a LLM generativos, evita la decodificación autorregresiva y devuelve distribuciones calibradas, a costa de no generar texto.

## Limitaciones y advertencias

- El modelo no genera texto: intentar usarlo con `transformers` de forma generativa no reproduce su comportamiento; es obligatorio el servidor incluido.
- Solo acepta texto: las peticiones con imágenes se rechazan, pese a que el modelo base es image-text-to-text.
- Límite de 32.000 tokens de entrada impuesto por el servidor; contextos mayores deben truncarse o dividirse.
- Idiomas soportados no documentados; no hay garantía de rendimiento fuera del inglés sin evaluación previa.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento; la confianza devuelta debe validarse con datos propios antes de usarla para umbrales automáticos.
- Sesgos: no se documentan sesgos conocidos ni evaluación de sesgo en la model card.
- Riesgo de alucinación: al no generar texto, el riesgo se traslada a decisiones erróneas con alta confianza; conviene monitorizar y establecer escalado a revisión humana.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar las condiciones de Qwen/Qwen3.5-4B.
- Modelo con muy poca adopción (40 descargas, 0 likes) y creado recientemente: madurez y soporte limitados.
- Dependencia de un protocolo propietario (JevBench `/v1/systemone`) y de un adaptador `typesafe`, lo que puede complicar la integración con infraestructura estándar de serving.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VTN-TokenFactory/Telasap-4B-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del servidor de inferencia: incluido en el propio repositorio del modelo (`inference/telasap_server.py`, `inference/requirements.txt`)
- Protocolo JevBench `/v1/systemone`: referenciado en la model card, sin enlace público disponible
- Paper, blog o demo adicionales: no disponibles
