# Profundal/Littoral-1

## Resumen

Littoral 1 es un modelo de lenguaje de 195.892.260 parámetros entrenado desde cero por Profundal, un desarrollador individual, y publicado con licencia Apache 2.0. Se trata de un transformer híbrido de 24 capas y anchura 768 que combina atención estándar con capas DeltaNet en los bloques 7, 15 y 23, y que utiliza los embeddings de entrada y salida compartidos. Su ventana de contexto es de 8.192 tokens, estirada 4x mediante YaRN desde los 2.048 tokens originales, y usa el tokenizador de SmolLM2 (49.152 tokens) en formato ChatML.

El modelo resuelve, en la práctica, un caso de estudio de entrenamiento a pequeña escala: 7,55 mil millones de tokens de preentrenamiento, 200 millones adicionales para añadir las capas de memoria y varias fases de ajuste fino con datos de chat, matemáticas, código, uso de herramientas y búsqueda. Incluye soporte de tool calling y un modo de chat multi-turno, pero el propio autor lo describe como un modelo de investigación con razonamiento débil y propensión a inventar hechos.

Su relevancia ahora es fundamentalmente metodológica: demuestra qué se puede conseguir con un presupuesto de cómputo mínimo (el ajuste fino se realizó en una única RTX 5060 Ti) y publica de forma transparente tanto los benchmarks como los fallos conocidos, incluyendo un análisis de contaminación de los conjuntos de evaluación. No es un modelo competitivo frente a alternativas del mismo tamaño como SmolLM2-135M o SmolLM2-360M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención estándar y capas DeltaNet (bloques 7, 15 y 23); 24 capas, anchura 768, SwiGLU de 2.048; 12 cabezas de atención y 4 cabezas clave-valor, QK-norm, RoPE |
| Parametros totales | 195.892.260 (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenado a 2.048 y estirado 4x con YaRN) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; el runtime admite ejecución en float32 en CPU) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 (tokenizador de SmolLM2, también Apache 2.0) |
| Formato de pesos | Safetensors, bfloat16, plantilla ChatML |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 24 capas y anchura 768 con MLP SwiGLU de dimensión intermedia 2.048, atención con 12 cabezas de consulta y 4 cabezas clave-valor (GQA), normalización QK y codificación posicional rotatoria (RoPE). La innovación principal son tres capas DeltaNet insertadas después de los bloques 7, 15 y 23 (contando desde 0), que actúan como memoria recurrente lineal intercalada con la atención cuadrática. El tokenizador es el de SmolLM2, con un vocabulario de 49.152 tokens, y los embeddings de entrada y salida están atados. El modelo requiere su propio código de inferencia: `AutoModel` de `transformers` no puede cargarlo.

El entrenamiento se realizó en cinco fases: (1) preentrenamiento desde cero con 7,55 mil millones de tokens; (2) 200 millones de tokens adicionales tras añadir las capas de memoria; (3) primera fase de chat con 160 millones de tokens de SmolTalk; (4) segunda fase de chat a 8.192 tokens cubriendo conversación, matemáticas, ciencia, código, uso de herramientas y búsqueda en textos largos, con la mayoría de las respuestas generadas por modelos mayores (Kimi, DeepSeek, Qwen, Gemma y Mixtral); y (5) una fase de lógica y búsqueda con puzles resueltos por código y preguntas de búsqueda construidas a partir de SQuAD 2.0. El ajuste fino se ejecutó en una sola RTX 5060 Ti. El autor no menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con plantilla ChatML y conversación multi-turno.
- Soporte de tool calling: el runtime construye cada llamada a partir del esquema JSON de la herramienta, de modo que el nombre, los argumentos obligatorios y los tipos son válidos, aunque los valores pueden ser incorrectos.
- Razonamiento multi-paso y uso de resultados de herramientas, con rendimiento limitado (5/24 en elegir y rellenar una llamada a herramienta; 7/12 en usar el resultado de una herramienta tras la última fase de entrenamiento).
- Búsqueda y respuesta con cita textual sobre documentos largos (10/54 tras la última fase, frente a 0/54 antes).
- Aritmética y problemas verbales básicos (12/32 y 10/30 tras la última fase).
- Puzles lógicos de tipos entrenados (33/116) y de tipos nuevos (10/48).
- Capacidad multilingüe: no disponible; solo inglés.
- Modo de razonamiento explícito o visión: no disponible.

## Casos de uso

- Evaluación académica de arquitecturas híbridas atención-DeltaNet: el modelo permite reproducir y medir el efecto de insertar capas de memoria lineal en un transformer pequeño, con un coste de cómputo de una sola GPU de consumo.
- Prototipado de asistentes conversacionales en local: con 8.192 tokens de contexto y ChatML, sirve para probar pipelines de chat multi-turno en un portátil antes de migrar a un modelo mayor.
- Desarrollo de runtimes de tool calling: el runtime propio y los esquemas JSON permiten validar el diseño de un sistema de llamadas a herramientas y sus salvaguardas de aprobación humana, sin depender de APIs externas.
- Experimentos de búsqueda y extracción sobre documentos: la capacidad de responder citando un fragmento de un texto largo es útil para investigar técnicas de recuperación con modelos de menos de 200 millones de parámetros.
- Investigación sobre contaminación de benchmarks: el autor publica el método de detección (coincidencias de 12 palabras entre preguntas de test y datos de ajuste) y los resultados (hasta 19 de 14.042 preguntas de MMLU y 1 de 5.153 pasajes de LAMBADA), lo que lo convierte en una referencia metodológica reproducible.
- Docencia y formación en entrenamiento desde cero: las cinco fases de entrenamiento documentadas, con tamaños de dataset y modelos generadores de datos sintéticos, sirven como guion práctico de un pipeline completo de preentrenamiento y ajuste.
- Generación de datos sintéticos y investigación de dietas de ajuste: al haberse entrenado con respuestas de Kimi, DeepSeek, Qwen, Gemma y Mixtral, permite estudiar el efecto de mezclar generadores en modelos pequeños.

## Benchmarks y rendimiento

Porcentaje de acierto sobre conjuntos de test completos, en zero-shot y con todos los modelos ejecutados mediante el mismo código.

| Test | Azar | Littoral 1 (196M) | GPT-2 Medium (355M) | SmolLM2-135M | SmolLM2-360M |
|---|---|---|---|---|---|
| HellaSwag | 25 | 35,2 | 39,9 | 43,7 | 56,5 |
| ARC-Easy | ~25 | 49,7 | 43,7 | 58,3 | 67,4 |
| ARC-Challenge | ~25 | 25,5 | 25,7 | 29,0 | 36,9 |
| PIQA | 50 | 63,2 | 66,1 | 68,8 | 72,5 |
| WinoGrande | 50 | 50,7 | 53,0 | 53,4 | 59,4 |
| MMLU (texto de respuesta, sin letras) | 25 | 27,9 | 27,8 | 31,2 | 34,8 |
| LAMBADA (última palabra) | ~0 | 23,1 | 43,9 | 43,6 | 54,5 |

Conclusiones publicadas por el autor: solo supera claramente a GPT-2 Medium en ARC-Easy; pierde frente a SmolLM2-135M en los siete tests. ARC-Challenge y WinoGrande están a nivel de azar, y MMLU está unos tres puntos por encima.

Pruebas propias del autor, antes y después de la última fase de entrenamiento (lógica y búsqueda):

| Test | Antes | Después |
|---|---|---|
| Puzles lógicos, tipos entrenados | 9/116 | 33/116 |
| Puzles lógicos, tipos nuevos | 7/48 | 10/48 |
| Aritmética | 5/32 | 12/32 |
| Problemas verbales | 2/30 | 10/30 |
| Buscar y responder con una cita | 0/54 | 10/54 |
| Elegir y rellenar una llamada a herramienta | 4/24 | 5/24 |
| Usar el resultado de una herramienta | 3/12 | 7/12 |
| Encontrar un hecho en un texto largo | 39/48 | 26/48 |

La última fase mejoró la lógica pero empeoró la localización de hechos en textos largos.

## Requisitos de hardware

- Inferencia en CPU: viable en float32 (el repo ocupa 0,4 GB), tal como indica el autor; el runtime usa GPU NVIDIA si está disponible y CPU en caso contrario.
- VRAM estimada: alrededor de 0,4 GB en bfloat16 para los pesos (195,9 millones de parámetros), más la memoria del contexto de 8.192 tokens y las cachés de atención y de las capas DeltaNet; el autor no publica cifras exactas.
- GPU recomendadas: cualquier GPU de consumo con soporte de bfloat16, incluida una RTX 5060 Ti, que es la tarjeta usada para el ajuste fino. En GPU de gama alta (A100, H100) el cuello de botella sería la latencia más que la memoria.
- Cabe holgadamente en GPU de consumo; el límite práctico es más el contexto de 8.192 tokens que el tamaño del modelo.
- Opciones de despliegue: no se han publicado conversiones a GGUF, ni soporte en vLLM, TGI, llama.cpp u Ollama. La única vía documentada es el repositorio con su propio código (`runtime.py`, `chat.py`) y `huggingface_hub` para la descarga.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Littoral 1 | 195,9M | 8.192 | HellaSwag 35,2; ARC-Easy 49,7; MMLU 27,9; LAMBADA 23,1 | Apache 2.0 | Repo propio, sin integración en `transformers` |
| GPT-2 Medium | 355M | 1.024 | HellaSwag 39,9; ARC-Easy 43,7; MMLU 27,8; LAMBADA 43,9 | MIT | Integrado en `transformers`, GGUF y múltiples runtimes |
| SmolLM2-135M | 135M | 8.192 | HellaSwag 43,7; ARC-Easy 58,3; MMLU 31,2; LAMBADA 43,6 | Apache 2.0 | Integrado en `transformers`, llama.cpp, Ollama y vLLM |
| SmolLM2-360M | 360M | 8.192 | HellaSwag 56,5; ARC-Easy 67,4; MMLU 34,8; LAMBADA 54,5 | Apache 2.0 | Integrado en `transformers`, llama.cpp, Ollama y vLLM |

Littoral 1 es el único de los cuatro con capas DeltaNet y soporte de tool calling documentado, pero también el que obtiene los resultados más bajos en la mayoría de los tests. La ventana de contexto de 8.192 tokens lo sitúa al nivel de la familia SmolLM2, muy por encima de GPT-2 Medium.

## Limitaciones y advertencias

- Inventa hechos y fuentes: el autor cita como ejemplo que atribuyó el cuadro *Guernica* a «los nazis» junto a una cita que sí estaba en la fuente.
- Olvida información proporcionada momentos antes y pierde el hilo de la conversación.
- A veces entra en bucle cuando no debería, o afirma que un texto no contiene una respuesta que sí está presente.
- Se repite; el runtime corta la repetición exacta, pero no variantes.
- Entrenado solo en inglés y sin entrenamiento de seguridad, por lo que no debe usarse para moderación ni como filtro de contenido.
- Las llamadas a herramientas pueden tener argumentos con valores incorrectos (el autor documenta una petición de clima para «Olympic» en lugar de Oslo); no debe permitírsele ejecutar comandos ni modificar archivos sin aprobación humana en cada paso.
- La última fase de ajuste degradó la capacidad de localizar hechos en textos largos (de 39/48 a 26/48), por lo que la ventana de 8.192 tokens no se traduce en recuperación fiable de información lejana.
- Razonamiento débil: ARC-Challenge y WinoGrande están a nivel de azar y MMLU solo unos tres puntos por encima.
- La evaluación de contaminación solo cubrió los datos de ajuste fino; el preentrenamiento no se comprobó, y las preguntas de menos de 12 palabras no se detectan con el método usado.
- Parte de los datos de entrenamiento tiene licencia propia (SQuAD 2.0 es CC BY-SA 4.0), lo que puede afectar a la distribución de derivados.
- No es apto para producción como modelo general de asistencia: el propio autor lo recomienda como modelo de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Profundal/Littoral-1
- Tokenizador base (SmolLM2-135M): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Licencia Apache 2.0: https://huggingface.co/Profundal/Littoral-1/blob/main/LICENSE
- Repositorio o paper adicional, demo: no disponibles en la información proporcionada.
