# pcteja/EchoMentor-TalkBack-CPU

## Resumen

EchoMentor TalkBack CPU es un clasificador de texto experimental desarrollado por el usuario pcteja, orientado a un caso de uso educativo muy concreto: evaluar si la explicación de un estudiante sobre el comportamiento de la función `range()` de Python demuestra comprender si el límite superior está incluido o excluido. El modelo etiqueta cada transcripción en una de tres clases: `excludes_stop`, `includes_stop` o `unclear`.

No se trata de un modelo generativo ni de un transformer: es un clasificador lineal con cabeza softmax de tres vías sobre características dispersas de n-gramas de caracteres y palabras, entrenado desde cero en CPU. El checkpoint completo son 19.881 parámetros ajustados almacenados en un `weights.json` de 248.704 bytes, lo que lo convierte en un artefacto extremadamente ligero y reproducible con la biblioteca estándar de Python.

Su relevancia es fundamentalmente metodológica: ilustra cómo construir un clasificador educativo con datos sintéticos, mecanismos de abstención y evaluación honesta de limitaciones. El propio autor advierte que no es fiable para sustituir la puntuación del alumno ni la política de la lección, y que no se midió precisión sobre audio real ni hablantes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal (regresión softmax de tres vías) sobre características dispersas de n-gramas de caracteres y palabras, más características de señal (cue features) |
| Parametros totales | 19.881 parámetros ajustados (6.626 vectores de características × 3 pesos, más 3 sesgos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo procesa transcripciones cortas mediante n-gramas; no se especifica ventana) |
| Tipos de cuantizacion | No aplica; pesos en JSON de precisión nativa (no se ofrecen variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | JSON plano (`weights.json`, 248.704 bytes, SHA-256 `186b9315fe5417db5142a900c9ea025e89136d13898a7e17eda2bf98699df90d`) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal con cabeza softmax de tres clases entrenado desde cero con inicialización a cero sobre CPU. Las entradas se representan como n-gramas dispersos y normalizados de caracteres y palabras, complementados con características de señal diseñadas manualmente (detección de límites de parada y señales de incertidumbre). Los coeficientes de estas características se aprenden durante el entrenamiento; el diseño de las señales es manual. Un umbral y una puerta de margen de clase permiten devolver la etiqueta `unclear` cuando la predicción no supera la confianza mínima.

El entrenamiento utilizó 1.772 ejemplos sintéticos derivados de plantillas. Doce casos redactados aparte fijaron el umbral y 62 casos también redactados de forma independiente se usaron para comprobar el comportamiento. Todo el texto fue escrito específicamente para el experimento: no se incluyen registros de estudiantes, grabaciones de usuarios ni archivos privados. El autor reconoce explícitamente que la evaluación no fue independiente ni ciega, ya que las iteraciones de diseño usaron el conjunto de desafío durante el desarrollo.

## Capacidades

- Clasificación de transcripciones de texto en tres categorías: `excludes_stop`, `includes_stop` y `unclear`.
- Detección de señales de límite de parada (si el alumno menciona que el límite superior queda excluido).
- Detección de señales de incertidumbre en la explicación del alumno.
- Abstención controlada mediante umbral y margen de clase para devolver `unclear`.
- Inferencia en CPU con la biblioteca estándar de Python, sin dependencias externas en tiempo de ejecución.
- Reproducibilidad completa del entrenamiento con NumPy (`train.py`).
- No transcribe audio, no genera voz ni otorga créditos de lección.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- Sin capacidades multilingües: solo inglés.

## Casos de uso

- Evaluación formativa en un curso introductorio de Python: el clasificador recibe la transcripción de la explicación del alumno sobre `range()` y devuelve si demuestra comprender la exclusión del límite superior, lo que permite dar retroalimentación inmediata sin intervención del docente.
- Prototipado de sistemas de "teach-back" (explicar para aprender): sirve como componente de referencia para validar la arquitectura de un pipeline educativo antes de invertir en un modelo mayor o en datos reales.
- Filtro de abstención en flujos de evaluación automática: la etiqueta `unclear` permite derivar a revisión humana los casos ambiguos, reduciendo falsos positivos en la corrección automática.
- Investigación sobre clasificación con datos sintéticos: el repositorio incluye plantillas de entrenamiento y casos de evaluación separados, lo que facilita estudiar el efecto de la generación sintética en la generalización.
- Despliegue en entornos con recursos mínimos: al ejecutarse con la biblioteca estándar de Python y pesar menos de 250 KB, puede integrarse en servidores sin GPU, contenedores ligeros o incluso dispositivos embebidos.
- Docencia sobre evaluación de modelos: el informe `evaluation.json` y la advertencia explícita sobre evaluación no ciega lo convierten en un caso de estudio útil para enseñar buenas prácticas de validación y calibración.
- Reproducción de experimentos: cualquier investigador puede regenerar los pesos ejecutando `OPENBLAS_NUM_THREADS=1 python train.py` y comparar el informe resultante.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados proceden del conjunto de desafío de 62 casos redactados por el autor:

| Metrica | Resultado |
|---|---|
| Clasificaciones argmax correctas (sin puerta) | 48/62 |
| Clasificaciones correctas con puerta de abstención | 42/62 |
| Predicciones definitivas correctas | 18/23 |
| Ejemplos ambiguos clasificados como definitivos | 2 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que no se midió precisión sobre teléfono ni hablantes reales, y que la evaluación no fue independiente ni ciega.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU convencional es suficiente.
- Cabe en cualquier GPU de consumo y en entornos sin GPU; el checkpoint ocupa 248.704 bytes.
- Opciones de despliegue: ejecución directa con `inference.py` usando solo la biblioteca estándar de Python; entrenamiento con `train.py` y NumPy (`OPENBLAS_NUM_THREADS=1`).
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo ni usa formatos de pesos estándar de esos motores.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo y la ausencia de operaciones matriciales pesadas, se espera una latencia de milisegundos en CPU, aunque no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores lineales educativos sobre n-gramas con abstención). Las alternativas habituales serían clasificadores basados en transformers pequeños (por ejemplo, destilaciones de BERT), pero no se dispone de datos de rendimiento de este modelo frente a ellos.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es lo bastante fiable para sustituir la puntuación ni la política de la lección.
- La evaluación no fue independiente ni ciega: las iteraciones de diseño usaron el conjunto de desafío durante el desarrollo, lo que puede inflar los resultados.
- Solo se evaluó sobre texto escrito; no se midió precisión sobre audio telefónico ni hablantes reales.
- Dos ejemplos ambiguos fueron clasificados como definitivos, lo que indica riesgo de falsos positivos en la puerta de abstención.
- Los datos de entrenamiento son sintéticos y derivados de plantillas, lo que limita la generalización a explicaciones reales y diversas.
- Solo admite inglés; no hay soporte multilingüe.
- No transcribe audio, no genera voz ni otorga créditos de lección; su alcance es exclusivamente la clasificación de transcripciones.
- Las puntuaciones son salidas del modelo, no probabilidades calibradas de corrección.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Las diferencias de coma flotante o de versión de biblioteca pueden alterar los decimales serializados en los pesos.
- No debe extrapolarse su precisión a la exactitud en conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU
- Space público de EchoMentor CPU: https://huggingface.co/spaces/pcteja/EchoMentor-CPU
- Pesos (`weights.json`): https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU/blob/main/weights.json
- Inferencia (`inference.py`): https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU/blob/main/inference.py
- Entrenamiento (`train.py`): https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU/blob/main/train.py
- Informe de evaluación (`evaluation.json`): https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU/blob/main/evaluation.json
