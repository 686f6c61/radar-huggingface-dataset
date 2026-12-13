# znaat/parrotflow-term-judge

## Resumen

ParrotFlow term judge es un adaptador LoRA de rango 8 entrenado sobre la conversión a 4 bits en MLX de Qwen3-1.7B-Base. Lo desarrolla el autor independiente znaat como componente del proyecto ParrotFlow, una aplicación local de dictado para macOS. El adaptador no es un modelo conversacional: resuelve una única tarea de clasificación binaria, decidir si una palabra mal transcrita por el reconocedor de voz debe sustituirse por un término de la lista personal del usuario.

La relevancia del modelo es acotada pero concreta: demuestra cómo un adaptador pequeño (rank 8 sobre las últimas 16 capas) puede resolver un problema de corrección post-ASR con datos sintéticos y sin depender de una API externa, ejecutándose íntegramente en local sobre Apple Silicon mediante MLX. El modelo base aporta 1.700 millones de parámetros y una ventana de contexto de 32.768 tokens según la familia Qwen3, aunque la model card no detalla el contexto efectivo usado en el entrenamiento.

El adaptador se publica bajo licencia Apache 2.0 y solo funciona con la revisión exacta del base indicada por el autor, lo que limita su portabilidad pero garantiza la reproducibilidad del binario de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el base |
| Parametros totales | 1.700 millones (base Qwen3-1.7B); adaptador LoRA de rango 8 no cuantificado en la ficha |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; la familia Qwen3-1.7B-Base declara 32.768 tokens |
| Tipos de cuantizacion | 4 bits (MLX, grupo de cuantizacion no especificado) en el base; el adaptador se distribuye sin cuantizar |
| Idiomas soportados | principalmente ingles, con aproximadamente un 16% de frances en el conjunto de entrenamiento; no se declaran idiomas oficiales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA para MLX); el base se distribuye como `model.safetensors` en 4 bits MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las últimas 16 capas del transformer Qwen3-1.7B-Base convertido a 4 bits con mlx-lm 0.32.2 y mlx 0.32.4. La configuración LoRA es rango 8, escala 20, learning rate 7e-5, batch 4, semilla 1, y se detuvo en la época 2 de 3. La tarea es de clasificación binaria: se compara la probabilidad del token " yes" frente a " no" en la última posición del prompt, no se genera texto libre. El prompt v2 incluye una línea `Term:` por candidato con definición opcional tras ` — ` y la frase con el tramo dudoso entre corchetes.

El conjunto de entrenamiento consta de 3.688 filas y 390 de validación, todas sintéticas: textos generados por modelos de lenguaje en torno a nombres inventados, palabras comunes usadas como nombres de producto, acrónimos escritos como palabras y nombres de personas. Las frases se sintetizaron con TTS local y se transcribieron con un reconocedor, de modo que los errores son salidas reales del ASR. No se usó dictado real de usuarios. La precisión de validación reportada es 0,936 en la época 2. No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares de decisión.

## Capacidades

- Clasificación binaria de sustitución léxica: decide si una palabra mal transcrita debe reemplazarse por un término de la lista del usuario.
- Puntuación calibrada mediante comparación de log-probabilidades entre los tokens " yes" y " no" en la última posición.
- Manejo de definiciones opcionales asociadas a cada término candidato, incluidas en el prompt en tiempo de inferencia.
- Generalización a nombres inventados y a términos no vistos en entrenamiento, ya que el adaptador aprendió la habilidad y no una lista concreta.
- Procesamiento de frases con el tramo dudoso delimitado entre corchetes en el prompt v2.
- Compatibilidad con la revisión anterior del adaptador (`ef04c0379b37db81d883dcfc7ad3b744fe64b907`) que responde al prompt v1 con lista `Terms:` sin corchetes.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación libre de texto; su función está acotada a la decisión de sustitución.

## Casos de uso

- Corrección post-ASR en dictado local: la aplicación ParrotFlow envía la frase transcrita y los términos del usuario al adaptador, que devuelve una decisión de sustitución por cada candidato; al ejecutarse en MLX sobre Apple Silicon, todo el flujo permanece en el dispositivo sin enviar audio ni texto a servicios externos.
- Sustitución de jerga técnica en entornos de desarrollo: un ingeniero dicta "validamos el payload con sod" y el adaptador decide cambiar "sod" por "Zod" si ese término figura en su lista con la definición "TypeScript schema validation library", reduciendo correcciones manuales en notas y commits.
- Normalización de nombres propios y de producto: el adaptador maneja nombres de personas y marcas inventadas durante el entrenamiento, por lo que puede aplicarse a listas de clientes, proyectos o productos donde el ASR tiende a producir variantes fonéticas.
- Desambiguación de acrónimos dictados como palabras: casos como "API" transcrito como "apí" o "a pi" se resuelven comparando la probabilidad de sustitución frente al término correcto de la lista del usuario.
- Filtrado previo a la inserción de texto: en lugar de reescribir automáticamente, la puntuación permite fijar un umbral de confianza y solo aplicar sustituciones por encima de él, dejando el resto para revisión humana.
- Integración en pipelines de accesibilidad: usuarios con dictado como entrada principal pueden mantener listas de términos propios y delegar en el adaptador la corrección de nombres poco frecuentes, con latencia baja al ejecutarse sobre un modelo de 1.700 millones de parámetros en 4 bits.
- Evaluación de adaptadores LoRA en producción: sirve como referencia de cómo un adaptador de rango 8 sobre un modelo pequeño puede resolver una tarea de clasificación estrecha con datos sintéticos y validación medida (0,936 de precisión).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta precisión de validación de 0,936 en la época 2 sobre 390 filas sintéticas; no hay MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el base en 4 bits MLX ocupa aproximadamente 1 GB de pesos; con overhead de ejecución y el adaptador, el consumo se sitúa en torno a 1,5-2 GB de memoria unificada.
- GPU recomendadas: cualquier chip Apple Silicon con al menos 8 GB de memoria unificada (M1 en adelante); no está pensado para GPU NVIDIA ni CUDA, ya que la librería es MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no aplica a GPU discretas de consumo tipo RTX 4090 porque MLX no las soporta.
- Opciones de despliegue: mlx-lm para carga del base y del adaptador; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este adaptador, ya que dependen de la revisión exacta del base en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de una clasificación de un solo token sobre un prompt corto, la latencia esperada es baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParrotFlow term judge (este) | 1,7 B (base) + LoRA r8 | no disponible | Clasificación de sustitución léxica post-ASR | Apache 2.0 | Hugging Face, MLX |
| Qwen3-1.7B-Base | 1,7 B | 32.768 tokens | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de corrección ASR genéricos | variable | variable | Corrección de transcripciones | variable | no disponible |
| Modelos de clasificación tipo BERT pequeño | 100-300 M | 512 tokens | Clasificación de texto | variable | Hugging Face |

La comparación directa con alternativas es limitada porque el adaptador resuelve una tarea muy específica y no publica benchmarks frente a otros sistemas de corrección post-ASR. Frente al base Qwen3-1.7B sin ajustar, la diferencia es la especialización: el base requeriría prompting e instrucciones para una tarea similar, mientras que este adaptador está entrenado para emitir la decisión en un formato fijo.

## Limitaciones y advertencias

- Dependencia estricta de la revisión del base `bluevisor/Qwen3-1.7B-Base-4bit-mlx` en la revisión `d12621072e81eb70d6ba1f01583141785c74fa6a` y del hash sha256 indicado; cualquier otra conversión o cuantización invalida el adaptador.
- Entrenado exclusivamente con datos sintéticos generados por modelos de lenguaje y TTS; no se validó con dictado real de usuarios, por lo que el rendimiento en dominios reales puede diferir del 0,936 reportado.
- Sesgo hacia el inglés con aproximadamente un 16% de francés; no se declaran idiomas oficiales y el comportamiento en castellano u otras lenguas no está evaluado.
- Riesgo de alucinación bajo en la tarea de clasificación, pero la decisión se basa en log-probabilidades de dos tokens y puede ser sensible a la formulación del prompt o a términos con definiciones ambiguas.
- No es un modelo generativo: no debe usarse para texto libre, razonamiento, código ni conversación.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar que la aplicación ParrotFlow y el base Qwen3-1.7B-Base mantengan licencias compatibles en la versión desplegada.
- El repositorio muestra 0 descargas y 0 likes, sin pipeline declarado ni idiomas oficiales; la madurez del proyecto y el soporte a largo plazo no están garantizados.
- La model card no documenta el contexto efectivo usado en entrenamiento ni la longitud máxima de frase soportada, lo que obliga a validar empíricamente los límites en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/znaat/parrotflow-term-judge
- Repositorio del proyecto ParrotFlow: https://github.com/znat/parrotflow
- Modelo base: https://huggingface.co/bluevisor/Qwen3-1.7B-Base-4bit-mlx
- Modelo original Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
