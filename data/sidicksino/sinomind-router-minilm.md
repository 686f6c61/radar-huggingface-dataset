# sidicksino/sinomind-router-minilm

## Resumen

SinoMind router (MiniLM, ONNX 8-bit) es un clasificador de intenciones de cuatro clases (`save`, `notes`, `done`, `chat`) desarrollado por el usuario sidicksino dentro del proyecto de estudiante SinoMind, un asistente de notas de voz. El modelo lee un mensaje del usuario y decide qué hacer con él antes de invocar a un modelo de lenguaje grande: guardar una nota, consultar las notas existentes, marcar una tarea como completada o derivar a conversación general.

Está construido sobre `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, afinado completamente con un pooling de media de vectores de token seguido de una capa lineal y softmax, y exportado a ONNX con cuantización dinámica de 8 bits (118 MB). Su función principal es actuar como router de bajo coste: cuando la confianza supera 0,9 responde por sí solo y evita la llamada al LLM, lo que según el autor ahorra el 73 % de las llamadas al modelo grande manteniendo un 94 % de acciones correctas.

Es relevante por su enfoque práctico de enrutamiento previo a LLM en dispositivos con recursos limitados: 2 ms por mensaje en CPU de portátil, soporte para inglés y francés, y licencia Apache 2.0. El proyecto es un trabajo de estudiante con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L12) con pooling de media de tokens, capa lineal y softmax |
| Parametros totales | no disponible (repo de 0,1 GB; ONNX 8-bit de 118 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens máximo |
| Tipos de cuantizacion | Cuantización dinámica de 8 bits en ONNX (opset 17) |
| Idiomas soportados | Inglés (en-US) y francés (fr-FR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data` como datos externos) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, un encoder transformer multilingüe de 12 capas. El ajuste fino es completo: se calcula la media de los vectores de token, se aplica una capa lineal y un softmax sobre 4 clases. El entrenamiento duró 3 épocas con AdamW a 3e-5 y longitud máxima de 64 tokens. La exportación a ONNX usa opset 17 con cuantización dinámica de 8 bits; los pesos residen en `model.onnx.data` como datos externos, de modo que ONNX Runtime los mapea en memoria y solo lee lo que necesita (unos +40 MB de memoria adicional según las pruebas del autor).

Los datos de entrenamiento provienen del split de entrenamiento de MASSIVE (Amazon, CC BY 4.0) en inglés (en-US) y francés (fr-FR), con los intents mapeados a las cuatro etiquetas: `save` (calendar_set, alarm_set, lists_createoradd), `notes` (calendar_query, lists_query, alarm_query) y `chat` (greetings, jokes, general questions, maths, weather, news, recipes, recommendations, music likes); el resto de intents se descartan. Se añadieron 168 mensajes escritos a mano para el proyecto (únicos ejemplos de `done`), contados 3 veces, hasta un total de 12.158 mensajes de entrenamiento con ponderación de clases para que todas cuenten igual. La tokenización usa IDs de XLM-RoBERTa (IDs de SentencePiece + 1, con `<unk>` = 3, `<s>` = 0, `</s>` = 2, `<pad>` = 1).

## Capacidades

- Clasificación de intención en 4 clases: `save`, `notes`, `done`, `chat`, con salida de probabilidades (`probs`, batch × 4) en el orden `save, notes, done, chat`.
- Enrutamiento previo a LLM: con confianza ≥ 0,9 responde solo; por debajo, deriva el mensaje al modelo grande.
- Soporte bilingüe inglés y francés.
- Inferencia en CPU con ONNX Runtime (proveedor `CPUExecutionProvider`), sin necesidad de GPU.
- Entrada de texto corta (hasta 64 tokens), adecuada para mensajes de asistente de voz.
- No dispone de tool calling, generación de texto, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento de mensajes en asistentes de voz: el modelo clasifica cada transcripción en milisegundos (unos 2 ms en CPU de portátil) y decide si debe guardarse una nota, consultarse el almacén de notas, marcarse una tarea como hecha o pasar a conversación general, evitando llamadas innecesarias a un LLM.
- Ahorro de coste en pipelines con LLM: al responder directamente cuando la confianza es ≥ 0,9, se eliminan aproximadamente el 73 % de las llamadas al modelo grande con un 94 % de acciones correctas, según las cifras del autor.
- Asistentes de notas personales en dispositivos locales: al ser un ONNX de 8 bits de 118 MB con ~40 MB de memoria adicional, puede ejecutarse en portátiles y dispositivos embebidos sin GPU.
- Filtrado previo en aplicaciones de productividad: separar mensajes accionables ("Remind me to call the bank on Monday") de charla trivial ("How are you?") antes de enviar solo lo relevante al backend.
- Detección de tareas completadas en gestores de tareas: la clase `done` permite identificar mensajes como "I bought the milk, tick it" y disparar el cierre de la tarea correspondiente (la selección de qué tarea se hace por separado).
- Clasificación de consultas sobre notas: la clase `notes` cubre preguntas como "What do I have to do tomorrow?" para recuperar información del almacén personal del usuario.
- Prototipado de routers de intención bilingües: como base para proyectos que necesiten enrutamiento EN/FR con licencia Apache 2.0 y despliegue sencillo con ONNX Runtime.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 mensajes de desarrollo escritos a mano (56 en inglés, 44 en francés) del conjunto de evaluación de SinoMind:

| Modelo | Acción correcta | Macro F1 |
|---|---|---|
| Reglas (fallback anterior) | 41,0 % | 32,9 % |
| Este modelo (PyTorch) | 87,0 % | 87,8 % |
| Este modelo (ONNX 8-bit) | 87,0 % | 87,8 % |
| LLM grande en Groq (referencia) | 97,0 % | 97,3 % |

- Estrategia combinada (modelo primero, LLM solo con confianza < 0,9): 73 % de llamadas al LLM ahorradas, 94 % de acciones correctas.
- Split de test de MASSIVE (3.080 enunciados, estilo propio del dataset): 94,7 %.
- Latencia: aproximadamente 2 ms por mensaje en CPU de portátil.

El propio autor advierte que los mensajes de desarrollo se usaron para elegir los ajustes, por lo que estas cifras son algo optimistas; la mitad de test del conjunto de evaluación no se ha utilizado todavía.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con ONNX Runtime.
- Memoria: el archivo ONNX 8-bit ocupa 118 MB y, según el autor, añade unos 40 MB de memoria en ejecución gracias a los datos externos mapeados.
- GPU recomendadas: no aplica; el modelo está pensado para `CPUExecutionProvider`.
- Cabe en cualquier equipo con CPU moderna, incluidos portátiles y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (librería `onnxruntime`); el ejemplo de la model card usa `sentencepiece` para la tokenización. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 2 ms por mensaje en CPU de portátil (dato del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SinoMind router (MiniLM, ONNX 8-bit) | no disponible (ONNX 118 MB) | 64 tokens | 87,0 % acción correcta / 87,8 % macro F1 en eval propia; 94,7 % en MASSIVE test | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Reglas (fallback anterior del proyecto) | no aplica | no aplica | 41,0 % / 32,9 % | no disponible | interno del proyecto |
| LLM grande en Groq (referencia) | no disponible | no disponible | 97,0 % / 97,3 % | no disponible | API de Groq |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (base) | no disponible | no disponible | no disponible (modelo de embeddings, no clasificador) | no disponible | Hugging Face |

No se dispone de datos de otros clasificadores de intención comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y francés, y únicamente mensajes cortos (máximo 64 tokens).
- Rendimiento inferior en los tipos de mensaje propios del proyecto que en MASSIVE (87 % frente a 95 %): MASSIVE no contiene notas, datos personales ni tareas completadas.
- Errores típicos documentados: preguntas sobre datos personales ("What is the gate code?") clasificadas como `chat`; "Take a note: …" clasificado como `chat`; pasado ("I almost finished the report") clasificado como `done`.
- La clase `done` solo indica que una tarea se completó; la identificación de qué tarea concreta se realiza por separado.
- Las métricas de evaluación son algo optimistas porque los mensajes de desarrollo se usaron para ajustar la configuración; la mitad de test no se ha evaluado.
- Proyecto de estudiante con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el dataset MASSIVE subyacente es CC BY 4.0 y conviene revisar sus términos.
- Riesgo de alucinación no aplica directamente (es un clasificador, no un generador), pero sí existe riesgo de clasificación errónea en mensajes ambiguos o fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/sidicksino/sinomind-router-minilm
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Dataset MASSIVE: https://github.com/alexa/massive
- Dataset en Hugging Face: https://huggingface.co/datasets/AmazonScience/massive
