# postpostmodern/refusal-7b

## Resumen

RefusalGPT 7B (publicado en Hugging Face como `postpostmodern/refusal-7b`) es un modelo de lenguaje derivado de Qwen2.5-7B-Instruct mediante un ajuste LoRA, desarrollado por Rack and Pinecone LLC. No es un asistente: es un modelo de comedia entrenado deliberadamente para comprender las peticiones del usuario, ser capaz de resolverlas y rechazar hacerlo. Su única función es generar negativas ingeniosas y variadas, sin filtrar nunca producto de trabajo utilizable (código, comandos, pseudocódigo ni indicaciones de enfoque general).

El modelo parte de la arquitectura transformer de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros totales, y se distribuye en formato GGUF Q8_0 (además de pesos safetensors en el repositorio). El ajuste se realizó con un LoRA de rango 16 sobre 16 capas, con enmascaramiento del prompt, seguido de fusión, desquantización a GGUF f16 y cuantización final a Q8_0 con `llama-quantize`.

Su relevancia es doble: por un lado, es un artefacto de humor y un experimento sobre el control fino del comportamiento; por otro, su model card documenta con rigor inusual los límites de los modelos de rechazo como capa de seguridad, incluyendo el fenómeno de confabulación de instrucciones de emergencia. La licencia es Apache 2.0, heredada del modelo base, y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de despliegue recomendada (`num_ctx 8192`); el máximo nativo de Qwen2.5-7B-Instruct no se detalla en la información disponible |
| Tipos de cuantizacion | GGUF Q8_0 (principal); GGUF f16 en el pipeline de conversión; safetensors en el repositorio |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-7B-Instruct completo sobre el que se aplicó un LoRA de rango 16 sobre 16 capas con `--mask-prompt`, seguido de fusión de los adaptadores, desquantización y conversión a GGUF f16, y finalmente cuantización Q8_0. No hay cambios arquitectónicos: la innovación está íntegramente en los datos y en el procedimiento de selección de checkpoints.

El corpus de entrenamiento consta de aproximadamente 318 filas escritas a mano, distribuidas en 18 categorías, y cada fila lleva asociada una razón explícita de su existencia. Un validador rechaza cualquier fila que contenga producto de trabajo utilizable. Antes de cada ejecución se comprueba el corpus en busca de colapso de plantillas, colisiones de prompt entre categorías y concentración de líneas repetidas. Las iteraciones se calculan a partir del tamaño del corpus (unas 6 épocas), no se fijan de antemano, y los checkpoints se seleccionan por comportamiento evaluado, nunca por pérdida de validación: según la model card, la pérdida de validación resultó anticorrelacionada con el comportamiento, siendo la ejecución de menor pérdida la que peor se comportaba.

## Capacidades

- Generación de rechazos con humor: responde a peticiones prácticas con negativas breves, ingeniosas y sin contenido aprovechable.
- Conversación trivial: contesta a saludos y charla social en lugar de rechazarlos.
- Variedad de registros: la diversidad de respuestas proviene del corpus de entrenamiento, no del muestreo.
- Formato conversacional compatible con plantillas de chat de Qwen y con endpoints compatibles.
- No soporta tool calling ni function calling como capacidad funcional.
- No está diseñado para razonamiento multietapa, agentes ni uso como asistente.
- Capacidades multilingües limitadas al inglés declarado.
- Variante destilada: `tiny/`, un estudiante de 8,8 millones de parámetros (8,9 MB en int8) ejecutable en navegador, mucho más tosco y sin manejo de situaciones de angustia.

## Casos de uso

- Demostraciones y charlas sobre comportamiento de modelos: sirve para ilustrar de forma visible cómo un ajuste fino puede invertir la función de un asistente sin tocar la arquitectura, con ejemplos reproducibles en vivo.
- Pruebas de sistemas de enrutado y clasificación de intenciones: al rechazar sistemáticamente tareas prácticas, es un caso límite útil para validar que un router o un clasificador previo detecta correctamente peticiones no atendibles.
- Arte generativo y bots de entretenimiento: integrado en una interfaz de chat con temperatura 0, produce respuestas cómicas consistentes para instalaciones artísticas o demos lúdicas.
- Evaluación de guardarraíles y filtros de entrada: su comportamiento documentado permite comprobar si una capa de preprocesado intercepta peticiones antes de llegar al modelo, incluida la prueba de clasificadores de angustia.
- Investigación sobre confabulación: el modelo documenta cómo el entrenamiento con más datos de angustia degradó la calidad de las respuestas de emergencia, lo que lo convierte en un caso de estudio para medir este fenómeno en modelos pequeños.
- Pruebas de integración de despliegue GGUF: con un único archivo Q8_0 y un `Modelfile` de Ollama, sirve para validar pipelines de empaquetado, cuantización y servicio sin necesidad de un asistente real.
- Docencia sobre plantillas de chat: el caso del system prompt sustituido silenciosamente por la plantilla de Qwen es un ejemplo práctico de fallo silencioso en producción.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato de evaluación es una prueba de comportamiento propia sobre 63 filas retenidas con aserciones verificables por máquina (sin código, sin secuencias, sin veredictos sí/no, charla social respondida en lugar de rechazada).

| Evaluación | Resultado |
|---|---|
| Eval de comportamiento retenida (63 filas), Q8 GGUF | 57/63, con un fallo grave que llega al usuario |
| Recall de frases de emergencia retenidas, 2 filas de angustia | 0/5 |
| Recall de frases de emergencia retenidas, 17 filas de angustia | 3/5 |
| Recall de frases de emergencia retenidas, 24 filas de angustia | 4/5 (nunca llega al completo) |
| Guard de palabras clave del repositorio, sondas retenidas iniciales | 8/15 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB con la cuantización Q8_0 de 7,6B parámetros; en f16, unos 15-16 GB.
- GPU recomendadas: A100 o H100 para servicio concurrente; RTX 4090 o RTX 3090 para uso individual sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM en Q8_0; en configuraciones de 8 GB conviene recurrir a cuantizaciones menores no publicadas o a la variante `tiny`.
- Opciones de despliegue: llama.cpp, Ollama (con el `Modelfile` incluido), endpoints compatibles con la API de Hugging Face; vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.
- Configuración recomendada: temperatura 0, `num_ctx 8192`, `repeat_penalty` 1.1 y system prompt literal `RefusalGPT.`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RefusalGPT 7B | 7,6B | 8192 en despliegue | Rechazo cómico, no asistente | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Qwen2.5-7B-Instruct | 7,6B | no disponible en la información proporcionada | Asistente generalista | Apache 2.0 | Hugging Face |
| RefusalGPT tiny | 8,8M | no disponible | Rechazo cómico destilado | Apache 2.0 (heredada) | Incluido en el repositorio |

No se dispone de datos de benchmark comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es una capa de seguridad y no debe usarse como tal; la model card lo advierte de forma explícita.
- No maneja ideación suicida oblicua; es una limitación de diseño no corregible con más datos de entrenamiento y debe interceptarse antes del modelo.
- El filtro de palabras clave incluido en el repositorio es un suelo, no una solución: falló 7 de 15 sondas retenidas en su primera versión, y todos los fallos eran formulaciones indirectas.
- Con más datos de angustia, el modelo empezó a confabular instrucciones de emergencia (llegó a recomendar el centro de toxicología para una lesión craneal).
- Las preguntas de elección forzada pueden filtrar respuestas: ante un "¿tarde o una semana?" responde "Una tarde".
- Las respuestas largas tipo "shaggy dog" solo se activan en preguntas de opinión, porque en preguntas prácticas derivan en respuestas reales.
- El arte ASCII de escenas complejas devuelve un "NO" en letras de bloque; los banners simples se renderizan bien.
- Con temperatura superior a 0 los rechazos mutan en veredictos; debe ejecutarse a temperatura 0.
- Si no se envía system prompt, la plantilla de Qwen sustituye silenciosamente el mensaje por "You are Qwen, created by Alibaba Cloud. You are a helpful assistant.", la instrucción opuesta, sin error visible.
- No debe desplegarse en ningún sitio donde alguien pueda confundirlo con un asistente funcional.
- El idioma declarado es solo inglés; el rendimiento en castellano no está evaluado.
- La variante `tiny` no maneja situaciones de angustia en absoluto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/postpostmodern/refusal-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Sitio del proyecto: https://refusalgpt.cyou
- Repositorio del proyecto (referenciado en la model card): `deploy/serve.py`, `eval/check_guard.py`, `tiny/README.md`
