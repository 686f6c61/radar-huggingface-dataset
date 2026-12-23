# uchicagobooth/SWE-Decision-Programming-Implied-Hard-CE

## Resumen

SWE-Decision Programming — Implied Hard CE es un conjunto de cabezas de proyección (projection heads) entrenadas para la tarea de programación del conjunto de datos SWE-Decision, desarrollado por Giulio Frey y Kawin Ethayarajh (University of Chicago). No es un modelo generativo completo: se compone de dos cabezas de proyección y una escala de logit aprendida que se aplican sobre embeddings congelados de CLM-v0.1-8B (que a su vez se apoya en Qwen3-8B) para asignar probabilidades calibradas a un conjunto ordenado de opciones dado un estado (entorno y objetivo).

El repositorio contiene 48 checkpoints: 16 escalas de entrenamiento (desde 500 hasta 13.429.352 ejemplos) por tres semillas (11, 22 y 33). Cada checkpoint ocupa aproximadamente 75,6 MB y almacena únicamente las dos cabezas y el escalar `logit_scale`; el codificador congelado y los embeddings del dataset se cargan por separado. El checkpoint por defecto es el de datos completos con semilla 11.

Su relevancia radica en que aborda un problema de decisión y calibración en tareas de ingeniería de software: dado un estado y un objetivo, elegir entre opciones discretas con probabilidades bien calibradas (ECE objetivo-relativo del 12,55% en el checkpoint completo, con una precisión del 86,18% en el conjunto de test). El objetivo de entrenamiento es entropía cruzada frente a etiquetas categóricas inferidas de distribuciones de probabilidad de un ensemble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de proyección (MLP) sobre embeddings congelados de CLM-v0.1-8B / Qwen3-8B; entrada de 4096 dimensiones, anchura 1536, profundidad 3, GELU, LayerNorm oculta y proyección de 512 dimensiones |
| Parametros totales | 18.887.680 (metadatos del Hub; corresponden a las cabezas de proyección, no al codificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens por cadena codificada (sin truncamiento; menos de 32.768 tokens por texto) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en safetensors; el codificador Qwen3-8B se usa en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.safetensors` y `checkpoints/<training-size>/seed-<seed>.safetensors`) |

## Arquitectura y entrenamiento

El sistema no entrena el codificador: utiliza Qwen/Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`) en bfloat16, con atención SDPA y configuración posicional original sin escalado RoPE, para generar embeddings. El texto de estado se forma concatenando `env`, dos saltos de línea y `objective` sin modificar su contenido; cada opción se codifica de forma independiente con su texto exacto, sin prefijos de identificador ni plantilla de chat. Se aplica padding a la derecha en el batching, se hace pooling del último token no relleno, se convierte a float32 y se normaliza L2.

Sobre esos embeddings actúan dos cabezas de proyección y una escala de logit aprendida, inicializadas desde CLM-v0.1-8B. La puntuación final se calcula como `exp(logit_scale).clamp(max=100) × similitud coseno`, seguida de una normalización L2 adicional y de softmax sobre las opciones en el orden almacenado. El objetivo de entrenamiento es entropía cruzada contra etiquetas categóricas inferidas de las distribuciones de probabilidad de un ensemble. La selección de checkpoint se realiza por entropía cruzada de validación de cada objetivo. Se entrenaron 16 escalas de datos (500 a 13.429.352 ejemplos) con tres semillas cada una.

## Capacidades

- Clasificación y selección entre opciones discretas para tareas de programación: devuelve un diccionario de opción a probabilidad y el identificador de opción predicho.
- Calibración de probabilidades: el objetivo incluye métricas de ECE objetivo-relativo, con valores entre el 7,27% y el 13,12% según la escala de entrenamiento.
- Procesamiento de estados compuestos por entorno (`env`) y objetivo (`objective`) con contexto de hasta 32.768 tokens por cadena.
- Reutilización de embeddings: los mismos vectores de estado y opción pueden compartirse entre todos los checkpoints, lo que permite evaluar múltiples escalas sin recodificar.
- Soporte de banco de opciones compartido (`[options, 4096]`) además de vectores de opción por lote.
- Interfaz Python (`DecisionModel`, `FrozenEncoder`) y script de inferencia por línea de comandos con soporte de JSON y JSONL.
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio: es un modelo de decisión, no un modelo generativo.

## Casos de uso

- Selección de parches o acciones candidatas en pipelines de ingeniería de software: dado un entorno de repositorio y un objetivo de corrección, el modelo puntúa cada opción propuesta y devuelve la más probable con su probabilidad calibrada, lo que permite umbralizar y derivar a revisión humana las decisiones de baja confianza.
- Enrutamiento de tareas de programación: clasificar una solicitud entre un conjunto ordenado de opciones de tratamiento (por ejemplo, tipo de operación o categoría de cambio) usando las probabilidades del softmax sobre las opciones suministradas.
- Evaluación de la calibración de sistemas de decisión: el checkpoint completo ofrece un ECE objetivo-relativo del 12,55% y permite comparar escalas de entrenamiento (desde 500 ejemplos con 67,93% de precisión hasta 13,4 millones con 86,18%) para elegir el compromiso entre coste de entrenamiento y rendimiento.
- Investigación sobre leyes de escalado en cabezas de proyección: los 48 checkpoints (16 escalas × 3 semillas) permiten estudiar la curva de precisión y entropía cruzada frente al número de ejemplos con resultados por semilla en `results.csv`.
- Reutilización de embeddings en producción: al aceptar vectores float32 `[batch, 4096]` y `[batch, options, 4096]`, el modelo puede integrarse en un servicio que cachee embeddings del codificador y aplique solo las cabezas (75,6 MB por checkpoint) en CPU o GPU.
- Validación de sistemas de decisión en entornos con opciones variables: el softmax se aplica sobre las opciones suministradas en su orden almacenado, por lo que el número y contenido de opciones puede cambiar entre ejemplos sin reentrenar.
- Pruebas de humo y verificación de integridad: el script incluye `--self-test` con un fixture sintético que contiene probabilidades esperadas para cada checkpoint, útil en CI para validar la instalación sin descargar el codificador.

## Benchmarks y rendimiento

Resultados publicados en la model card (medias de tres semillas sobre los objetivos de test publicados; precisión frente a `gold_label`; entropía cruzada de test en bits; ECE objetivo-relativo con 15 bins de igual recuento por semilla):

| Ejemplos de entrenamiento | Precision de test | Entropia cruzada de test (bits) | ECE objetivo-relativo |
|---:|---:|---:|---:|
| 500 | 67,93% | 0,9546 | 7,63% |
| 1.000 | 70,67% | 0,9502 | 9,43% |
| 2.000 | 73,07% | 0,9472 | 8,88% |
| 4.000 | 73,77% | 0,8944 | 7,45% |
| 8.000 | 76,52% | 0,8661 | 7,27% |
| 16.000 | 77,00% | 0,8596 | 8,11% |
| 32.000 | 79,23% | 0,8941 | 10,20% |
| 64.000 | 80,37% | 0,8691 | 10,42% |
| 128.000 | 81,39% | 0,8524 | 9,99% |
| 256.000 | 81,86% | 0,8677 | 11,11% |
| 512.000 | 84,14% | 0,9302 | 12,79% |
| 1.024.000 | 85,17% | 0,9680 | 13,12% |
| 2.048.000 | 85,64% | 0,9586 | 12,86% |
| 4.096.000 | 85,87% | 0,9257 | 12,54% |
| 8.192.000 | 85,77% | 0,9339 | 12,74% |
| 13.429.352 | 86,18% | 0,9290 | 12,55% |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para las cabezas de proyección: cada checkpoint ocupa aproximadamente 75,6 MB en safetensors; la inferencia sobre vectores precalculados puede ejecutarse en CPU (el script admite `--device cpu` para el self-test).
- Codificador: se requiere una GPU con CUDA para codificar texto con Qwen3-8B en bfloat16; el peso completo del codificador no está incluido en el repositorio (el repo ocupa 3,6 GB, correspondiente a los 48 checkpoints y ficheros auxiliares).
- GPU recomendadas: no disponible en la información proporcionada; el codificador es Qwen3-8B en bfloat16, por lo que se necesita una GPU con capacidad suficiente para un modelo de 8.000 millones de parámetros en bfloat16.
- Cabe en GPU de consumo: no disponible de forma explícita; las cabezas sí caben en cualquier GPU o CPU, pero el codificador Qwen3-8B en bfloat16 no está confirmado para GPU de consumo en la documentación.
- Opciones de despliegue: script `inference.py` con interfaz Python (`DecisionModel`, `FrozenEncoder`) y CLI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (cabezas de proyección para decisión en tareas de programación). El modelo se apoya en Contrastive-LM/CLM-v0.1-8B y Qwen/Qwen3-8B como base, pero no se ofrecen métricas de comparación frente a alternativas.

## Limitaciones y advertencias

- Solo inglés: el conjunto de datos y el modelo están etiquetados con el idioma `en`.
- Es un modelo de decisión sobre opciones suministradas, no un generador: no produce texto libre ni código, solo probabilidades sobre un conjunto ordenado de opciones.
- Dependencia estricta del recetario de embeddings: cualquier desviación en la concatenación de `env` y `objective`, el pooling del último token no relleno, la normalización L2 o el orden de las opciones altera las probabilidades; el script incluido implementa el recetario exacto.
- Límite de contexto: menos de 32.768 tokens por cadena codificada, sin truncamiento; las entradas más largas no están soportadas según la receta.
- Calibración degradada en escalas grandes: el ECE objetivo-relativo empeora del 7,27% (8.000 ejemplos) al 12,55% (datos completos), aunque la precisión sube; conviene elegir el checkpoint según el compromiso precisión-calibración.
- Riesgo de sobreajuste a la distribución del dataset SWE-Decision: el rendimiento en dominios de programación distintos no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B y CLM-v0.1-8B tienen sus propias condiciones que deben verificarse; el repositorio incluye ficheros LICENSE y NOTICE.
- El repositorio no incluye el codificador congelado ni los embeddings del dataset: es necesario descargarlos por separado, lo que añade dependencias externas y coste de almacenamiento.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de robustez fuera del conjunto de test publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uchicagobooth/SWE-Decision-Programming-Implied-Hard-CE
- Dataset SWE-Decision: https://huggingface.co/datasets/uchicagobooth/SWE-Decision
- Esquema del dataset: https://huggingface.co/datasets/uchicagobooth/SWE-Decision#schema
- Contrastive Language Models: https://contrastive-lm.notion.site/
- Modelo base CLM-v0.1-8B: https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
