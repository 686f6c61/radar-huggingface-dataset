# tattrongvu/Jeffan-26B-A4B-2511

## Resumen

Jeffan-26B-A4B-2511 es un modelo de investigación derivado de google/gemma-4-26B-A4B-it mediante ajuste fino, desarrollado por el usuario tattrongvu. Su propósito no es la generación de texto libre, sino responder preguntas de decisión estructuradas: recibe un estado (un documento, una conversación, una lista de herramientas) junto con una o varias preguntas de opción múltiple y devuelve, en un único forward pass, una distribución de probabilidad sobre los códigos de las opciones (A, B, C…). No genera ningún token de texto.

El modelo conserva la arquitectura mixture-of-experts del base: 30 capas, cada una con un MLP denso y 128 expertos enrutados de los que se activan 8 por token, lo que resulta en unos 4B parámetros activos sobre un total de 25,81B. Mantiene también el tokenizador, la plantilla de chat y el tower de visión (aunque este último no se utiliza). Soporta prompts de hasta 98.304 tokens con el motor de inferencia incluido.

Es relevante porque propone un paradigma distinto al de los LLM generativos: en lugar de razonar en texto y parsear la respuesta, lee la distribución del siguiente token directamente sobre los códigos de opción. Según el autor, esto reduce la latencia a una mediana de 15 ms en una NVIDIA B200, frente a los 43 ms de su predecesor denso Jeffan-31b-1710, a costa de una puntuación de 67,02 en el Jev Decision Index 0.3 (6,1 puntos por debajo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mixture-of-experts (MoE), basada en Gemma-4-26B-A4B-it |
| Parametros totales | 25.805.933.872 (25,81B) |
| Parametros activos | Aproximadamente 4B por token (8 de 128 expertos enrutados por capa) |
| Longitud de contexto | Hasta 98.304 tokens de prompt con el motor de inferencia incluido |
| Tipos de cuantizacion | bf16 (único formato verificado por el autor); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (heredados del base, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |
| Capas | 30 |
| Vision tower | Incluido en los pesos pero no utilizado |
| Carga | `AutoModelForCausalLM` (misma arquitectura, tokenizador y plantilla de chat que el base) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer causal con mezcla de expertos: 30 capas, cada una con un MLP denso y 128 expertos enrutados, de los que se activan 8 por token (unos 4B parámetros activos sobre 25,81B totales). La atención es causal estándar, sin código personalizado, y el modelo se carga con `AutoModelForCausalLM` exactamente igual que el base. Los pesos se distribuyen en bf16 y el tower de visión del base permanece en el checkpoint aunque no se emplea en esta tarea.

El ajuste fino convierte al modelo en un motor de decisión: en lugar de generar texto, se lee la distribución del siguiente token restringida a los códigos de opción (A, B, … hasta un máximo de 26 en el ejemplo de transformers y 255 en el motor del Decision Index). La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esa información no está disponible. El autor sí documenta que el modelo es la primera entrega sobre la base MoE, tras Jeffan-31b-1710 y Jeffan-31b-1511 sobre el modelo denso Gemma-4-31B-it, y que el formato de prompt es fijo (línea de sistema, `State:`, `Question:`, `Options:` con códigos y línea de cierre); otros formatos pueden alterar los resultados.

## Capacidades

- Clasificación y decisión sobre opción múltiple: devuelve la probabilidad de cada opción (hasta 26 códigos en el ejemplo de transformers, hasta 255 en el motor del Decision Index) en un único forward pass, sin generar texto.
- Entrada de estado flexible: acepta texto o cualquier objeto serializable en JSON como estado (documentos, conversaciones, listas de herramientas).
- Lectura de contexto largo: soporta prompts de hasta 98.304 tokens, suficiente para que todas las preguntas de la suite pública encajen sin truncamiento.
- Procesamiento de una sola pasada por pregunta: cada pregunta se lee una única vez, lo que reduce la latencia frente a esquemas generativos.
- Integración con vLLM 0.29.0 y con el kit Decision Index (`dm_decision_engine:DecisionEngine`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni agentes en el sentido habitual: su salida es exclusivamente una distribución sobre códigos de opción.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket como estado y una pregunta del tipo "¿qué equipo debe gestionarlo?", el modelo devuelve la probabilidad de cada equipo (facturación, daños en envío, soporte técnico) en una sola pasada, lo que permite umbrales de confianza y derivación automática.
- Clasificación de documentos largos: con hasta 98.304 tokens de contexto, puede leer contratos, informes o expedientes completos y asignar categorías mediante preguntas de opción múltiple sin truncar el documento.
- Selección de herramientas en pipelines: recibiendo la lista de herramientas disponibles como estado y una pregunta sobre cuál usar, devuelve la probabilidad de cada herramienta; útil como paso previo determinista en sistemas de agentes.
- Moderación y etiquetado de contenido: clasificación de conversaciones o publicaciones en categorías predefinidas con puntuaciones de probabilidad calibradas para revisión humana.
- Triage en atención al cliente: lectura de conversaciones multi-turno como estado para decidir la siguiente acción (escalar, responder, cerrar) con latencia de milisegundos, adecuada para entornos de alto volumen.
- Evaluación automática de respuestas: dado un par pregunta-respuesta como estado, decidir entre opciones como "correcta", "parcial" o "incorrecta" en pipelines de control de calidad.
- Enrutamiento de consultas en motores de búsqueda o RAG: decidir a qué índice o colección dirigir una consulta según su contenido, aprovechando la ventana de contexto para incluir metadatos e historial.

## Benchmarks y rendimiento

| Benchmark | Jeffan-26B-A4B-2511 | Jeffan-31b-1710 | Jeffan-27B-1211 |
|---|---|---|---|
| Jev Decision Index 0.3 (suite pública completa) | 67,02 | 73,12 (6,1 puntos más) | 73,42 (6,4 puntos más) |
| Latencia mediana en NVIDIA B200 (suite completa) | 15 ms | 43 ms | No disponible |

El autor indica que, en 400 preguntas de la suite pública, el ejemplo de transformers construye exactamente los mismos tokens de prompt que el motor del Decision Index (400 de 400) y elige la misma opción que el ejemplo de vLLM (400 de 400), con una diferencia mediana de la probabilidad superior de 0,0000. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 51,6 GB de pesos, más overhead de activaciones y caché KV; el autor probó el modelo en una NVIDIA B200 y menciona configuraciones para GPUs de 96 GB.
- GPU recomendadas: NVIDIA B200 (verificada por el autor), H100 de 80 GB y A100 de 80 GB como opciones viables para bf16; GPUs de 96 GB en adelante según las notas del motor.
- GPU de consumo: no cabe en GPUs de consumo en bf16 (los pesos superan los 51 GB); no se documentan cuantizaciones que lo permitan.
- Opciones de despliegue: transformers 5.20.0, vLLM 0.29.0 y el motor del Decision Index (`dm_decision_engine:DecisionEngine`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia: mediana de 15 ms en una B200 sobre la suite completa del Decision Index, con `max_len=98304` y `max_batched_tokens=4096`.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Jev Decision Index 0.3 | Latencia mediana (B200) | Licencia |
|---|---|---|---|---|---|
| Jeffan-26B-A4B-2511 | 25,81B totales / ~4B activos | 98.304 tokens | 67,02 | 15 ms | Apache 2.0 |
| Jeffan-31b-1710 | Denso (Gemma-4-31B-it) | No disponible | 73,12 | 43 ms | No disponible en la información |
| Jeffan-27B-1211 | No disponible | No disponible | 73,42 | No disponible | No disponible en la información |

La comparativa se limita a los modelos de la misma familia citados en la model card; no se dispone de datos de benchmarks frente a alternativas externas de la misma categoría.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier uso que requiera respuestas redactadas, razonamiento explícito o tool calling queda fuera de su alcance.
- Depende de un formato de prompt fijo; otros formatos pueden producir resultados distintos, según advierte el autor.
- Rendimiento inferior al de sus predecesores densos en el Jev Decision Index 0.3 (67,02 frente a 73,12 y 73,42), aunque con menor latencia.
- Solo se ha verificado en bf16 sobre una NVIDIA B200; no hay datos de otras GPUs, cuantizaciones o motores.
- El tower de visión está presente en los pesos pero no se utiliza; no debe asumirse capacidad multimodal.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni composición del dataset de ajuste; esa información no está disponible.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo es de investigación y su autor lo presenta como primera entrega sobre la base MoE, sin garantías de robustez en producción.
- El ejemplo de transformers limita las opciones a 26 códigos (A-Z); el motor del Decision Index admite hasta 255.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tattrongvu/Jeffan-26B-A4B-it
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Predecesor Jeffan-31b-1710: https://huggingface.co/tattrongvu/Jeffan-31b-1710
- Predecesor Jeffan-31b-1511: https://huggingface.co/tattrongvu/Jeffan-31b-1511
- Decision Index kit: https://github.com/apolinario/decision-index
