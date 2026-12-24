# Privoid-ai/Privoid-Jarvis-30M

## Resumen

Privoid Jarvis 30M es un modelo de lenguaje de 29,9 millones de parámetros desarrollado por Privoid-ai, entrenado íntegramente desde cero (tokenizador SentencePiece propio, transformer de estilo Llama propio y bucle de entrenamiento propio). Su función es convertir una petición en lenguaje natural en una llamada a herramienta exacta en formato JSON, o devolver una lista vacía cuando ninguna herramienta encaja. Está pensado para colocarse detrás de un modelo conversacional: el modelo grande habla con el usuario y delega en Jarvis la extracción de la llamada.

Su relevancia radica en el despliegue en dispositivo: con menos de 30 millones de parámetros y licencia Apache-2.0, puede ejecutarse en hardware muy limitado para tareas de detección de intención, relleno de slots y function calling determinista. El entrenamiento se hizo en una única NVIDIA L4 en dos fases: un calentamiento en inglés con texto web educativo (0,66B tokens) y un ajuste posterior sobre 20.013 ejemplos de petición y llamada. Solo soporta inglés. El repositorio ocupa 0,1 GB y el modelo está disponible en safetensors y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de estilo Llama, entrenado desde cero |
| Parámetros totales | 29.893.120 (29,9M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (etiqueta del repositorio); niveles concretos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de estilo Llama con tokenizador SentencePiece propio, inicializado con pesos aleatorios y sin partir de ningún modelo preentrenado. El entrenamiento constó de dos etapas ejecutadas en una sola NVIDIA L4: primero un calentamiento en inglés sobre 0,66B tokens de texto web educativo procedente de HuggingFaceFW/fineweb-edu; después, un ajuste para llamadas a herramientas sobre 20.013 ejemplos de petición y llamada, construidos a partir de los conjuntos AmazonScience/massive, google/mobile-actions y clinc/clinc_oos.

La selección de la mejor época se hizo con parada temprana sobre el conjunto de desarrollo: la mejor época fue la 3 de 7, con parada tras 4 épocas sin mejora. El modelo admite dos conjuntos de herramientas, `assistant` (herramientas de asistente de voz de MASSIVE) y `phone` (funciones de Mobile Actions, que requieren fecha y hora actuales en la petición). No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de llamadas a herramientas en JSON a partir de peticiones en lenguaje natural.
- Detección de intención (intent detection) y relleno de slots (slot-filling) sobre los esquemas de MASSIVE y Mobile Actions.
- Rechazo de peticiones fuera de alcance devolviendo la lista vacía `[]` (con una tasa de acierto baja, ver benchmarks).
- Salida JSON estructuralmente válida en el 97,7 % de los casos en el peor conjunto de test.
- Elección correcta del nombre de herramienta en el 97,3 % de los casos en Mobile Actions.
- Soporte de dos conjuntos de herramientas predefinidos (`assistant` y `phone`), con manejo de fecha y hora en el segundo.
- Capacidad multilingüe limitada al inglés.
- No dispone de razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think no mencionadas).

## Casos de uso

- Asistente de voz en dispositivo: Jarvis traduce órdenes como "wake me up at five am this week" a llamadas `alarm_set` con argumentos estructurados; su tamaño permite ejecutarlo localmente sin depender de la nube.
- Automatización de acciones en móvil: con el conjunto `phone` y la fecha/hora inyectada en la petición, genera llamadas como `create_contact` o `send_email` con todos los argumentos extraídos de la frase.
- Enrutamiento de intenciones en un chatbot: clasifica la petición del usuario en una herramienta concreta o devuelve `[]` para derivar a un modelo mayor, reduciendo el coste computacional del enrutamiento.
- Filtro previo a modelos generativos: al devolver JSON validado en la mayoría de los casos, puede usarse como capa de parsing de comandos antes de invocar APIs externas.
- Orquestación detrás de un LLM conversacional: el modelo grande mantiene el diálogo y pasa la petición a Jarvis, que produce la llamada exacta, separando conversación de ejecución.
- Pruebas de extracción de argumentos en pipelines de voz: sirve como componente de slot-filling para evaluar o prototipar sistemas de voz con requisitos de privacidad, dado el entrenamiento y ejecución locales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos de test oficiales (MASSIVE: 2.974 peticiones; Mobile Actions: 961; clinc_oos: 1.000), con decodificación codiciosa y comparación de argumentos ignorando orden, mayúsculas y espacios extra:

| Modelo | Parámetros | MASSIVE exact match | MASSIVE intent accuracy | MASSIVE argument F1 | Mobile Actions exact match | Fuera de alcance rechazado correctamente |
|---|---|---|---|---|---|---|
| Privoid Jarvis 30M (desde cero) | 29,9M | 52,6 % | 79,6 % | 61,7 % | 78,6 % | 5,5 % |
| Google FunctionGemma 270M | 268,1M | 67,3 % | 86,3 % | 76,1 % | 88,4 % | 19,4 % |
| Qwen3-0.6B-Base | 596,0M | 69,5 % | 87,0 % | 79,3 % | 93,1 % | 41,4 % |

| Modelo | MASSIVE: `[]` devuelto por error (menor es mejor) | Mobile Actions: nombres de herramienta correctos | JSON válido (peor conjunto) |
|---|---|---|---|
| Privoid Jarvis 30M | 0,6 % | 97,3 % | 97,7 % |
| Google FunctionGemma 270M | 0,4 % | 99,1 % | 99,7 % |
| Qwen3-0.6B-Base | 1,8 % | 99,9 % | 100,0 % |

Notas de la evaluación publicadas por el autor: la métrica de argument F1 es sobre pares nombre-valor y no equivale al slot F1 basado en spans del paper de MASSIVE; la fila de FunctionGemma corresponde a un ajuste propio con el mismo protocolo, no a las cifras oficiales de Google (85 % en Mobile Actions con su propia puntuación). Las épocas óptimas fueron 3 de 7 para Jarvis, 3 de 4 para FunctionGemma y 2 de 3 para Qwen3-0.6B-Base.

## Requisitos de hardware

- VRAM estimada: alrededor de 60 MB en fp32 (29,9M × 4 bytes); unos 30 MB en fp16/bf16; aproximadamente 15-20 MB en cuantizaciones GGUF de 4 bits, sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para ellas; el entrenamiento se realizó en una NVIDIA L4.
- Cabe en GPU de consumo y en CPU: por tamaño puede ejecutarse en tarjetas integradas, móviles y microcontroladores con memoria suficiente.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp u Ollama mediante los pesos GGUF del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (MASSIVE exact match) |
|---|---|---|---|---|---|
| Privoid Jarvis 30M | 29,9M | No disponible | Apache-2.0 | Hugging Face (safetensors, GGUF) | 52,6 % |
| Google FunctionGemma 270M | 268,1M | No disponible | No disponible | No disponible en la ficha | 67,3 % (ajuste propio del autor) |
| Qwen3-0.6B-Base | 596,0M | No disponible | No disponible | No disponible en la ficha | 69,5 % (ajuste propio del autor) |

Jarvis es aproximadamente entre 9 y 20 veces más pequeño que sus competidores, pero obtiene entre 14 y 17 puntos menos de exact match y presenta una tasa muy baja de rechazo correcto fuera de alcance (5,5 % frente a 19,4 % y 41,4 %).

## Limitaciones y advertencias

- Las métricas de exact match, intención y argumentos están por debajo de los baselines de mayor tamaño en todos los conjuntos evaluados.
- El rechazo de peticiones fuera de alcance es muy débil: solo el 5,5 % se rechaza correctamente; en los ejemplos publicados, peticiones como "how much has the dow changed today" o preguntas de matemáticas producen llamadas incorrectas en lugar de `[]`.
- Solo soporta inglés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar integraciones con conversaciones largas.
- Riesgo de alucinación de herramientas o argumentos en peticiones ambiguas, aunque la validez JSON es alta (97,7 %).
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no detalla sesgos ni limitaciones de datos más allá de las fuentes declaradas.
- El modelo está diseñado como capa de llamada a herramientas detrás de un LLM; no debe usarse como generador de texto conversacional general.
- Las cifras comparativas de FunctionGemma corresponden a un ajuste propio con puntuación propia y no son directamente comparables con las publicadas por Google.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Jarvis-30M
- Datasets referenciados: https://huggingface.co/datasets/AmazonScience/massive, https://huggingface.co/datasets/google/mobile-actions, https://huggingface.co/datasets/clinc/clinc_oos, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Gráfica de resultados citada en la model card: benchmark/results.png (en el repositorio del modelo)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
