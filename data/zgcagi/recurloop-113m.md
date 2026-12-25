# zgcagi/Recurloop-113M

## Resumen

Recurloop-113M es un modelo de lenguaje base de 113,3 millones de parámetros únicos perteneciente a la familia Recurloop Transformer, desarrollada por el autor zgcagi y descrita en el artículo arXiv:2612.03907 ("Recurloop Transformer: Superposition Across Depth and Tokens"). Se trata de un transformer con núcleo compartido que se itera verticalmente varias veces por token (looped transformer) y que además propaga el estado oculto final de cada posición a la siguiente como retroalimentación entre tokens.

El modelo se entrenó sobre 10.000 millones de tokens del dataset AI2 Dolma 3 Dolmino Mix (100B-1025), con una longitud de contexto de 2.048 tokens. Su interés radica en que propone una arquitectura alternativa a los transformers apilados convencionales: reutiliza un mismo bloque de parámetros en varias pasadas de profundidad y añade un mecanismo de retroalimentación entre posiciones, lo que según el artículo permite alcanzar la misma pérdida de validación que un baseline con bucle usando un 41,8 % de los FLOPs de entrenamiento en un experimento separado de 400M.

Es un modelo base (sin ajuste por instrucciones ni RLHF documentado) orientado a investigación en arquitecturas eficientes y a tareas de generación de texto y evaluación de lenguaje. Forma parte de una colección junto a variantes de 400M, 766M y 1.3B; la variante de 1.3B reporta una media de 55,65 % en diez tareas frente al 53,60 % de Qwen3.5-2B-Base según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de profundidad (looped transformer) y retroalimentación de estado entre tokens; núcleo compartido iterado 8 veces por pasada, con Dynamic Hyper-Connections entre dos flujos |
| Parametros totales | 113.336.440 únicos (113.598.584 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (el checkpoint se distribuye en FP32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

Recurloop reutiliza un núcleo Transformer compartido para refinar la representación de cada token a lo largo de varios pasos de profundidad, en lugar de apilar capas con parámetros independientes. Además, el estado oculto resultante de una posición se pasa a la posición siguiente como retroalimentación. La arquitectura emplea dos flujos: uno que parte únicamente del embedding del token y otro que añade retroalimentación con compuerta (gated feedback) del estado anterior; durante las iteraciones del núcleo, Dynamic Hyper-Connections mezclan ambos flujos.

El entrenamiento se realiza en paralelo sobre todas las posiciones de token: la primera pasada usa retroalimentación nula y, en las siguientes, la posición t recibe el estado de la posición t-1 de la pasada anterior. En el ejemplo de tres pasadas descrito en la model card, las pasadas 2 y 3 contribuyen a la pérdida de siguiente token, mientras que la pasada 1 aprende a través de la retroalimentación que suministra a la pasada 2. Los datos de entrenamiento son 10.000 millones de tokens de AI2 Dolma 3 Dolmino Mix (100B-1025). No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones.

En decodificación se describen dos modos: decodificación con caché de una sola pasada (se ejecutan una o más pasadas sobre el prompt, se conserva el KV cache de la última pasada y cada token nuevo requiere una pasada) y decodificación de prefijo completo con Parallel KV (cada token generado ejecuta las K pasadas, cada una con su propio KV cache). Los resultados principales del artículo usan K = 2 pasadas con ocho iteraciones del núcleo compartido por pasada.

## Capacidades

- Generación de texto autoregresiva en modo modelo base (continuación de texto, no ajustado para seguir instrucciones).
- Razonamiento y matemáticas básicas: la model card reporta resultados en GSM8K (16,00 %) y MATH-500 (5,00 %).
- Generación de código: resultados en HumanEval+ (8,54 %) y MBPP+ (9,79 %).
- Evaluación de conocimiento y lenguaje: CORE22 (15,74) y Extended46 (10,77), además de QA BPB (1,23) y pérdida de entropía cruzada de validación (1,89).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del bucle interno de la arquitectura.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- No se documenta modo de pensamiento (etiquetas think), visión, audio ni otras modalidades.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como referencia reproducible para estudiar transformers con bucle de profundidad y retroalimentación entre tokens, comparando su pérdida de validación y coste de entrenamiento con transformers apilados convencionales.
- Experimentos de decodificación con Parallel KV: permite validar en un modelo pequeño (113M) los dos modos de decodificación descritos (caché de una pasada y prefijo completo con K = 2), midiendo el compromiso entre trabajo de prefill y coste por token generado.
- Evaluación de modelos base en tareas de lenguaje: útil para ejecutar protocolos de evaluación como CORE22, Extended46, GSM8K, MATH-500, HumanEval+ y MBPP+ con los scripts publicados en el repositorio del proyecto.
- Educación y prototipado en FP32: al ser un modelo de 113M parámetros distribuido en FP32 (repo de 0,5 GB), se puede inspeccionar y ejecutar en entornos académicos o de laboratorio sin infraestructura de GPU de gran escala.
- Generación de texto de dominio general como continuación de prefijo: aplicable a tareas de completado de texto y perplejidad en corpus, siempre que se respete la ventana de 2.048 tokens.
- Base para ajuste fino posterior: al ser un modelo base, puede servir como punto de partida para experimentos de ajuste supervisado o comparativas de arquitectura en tamaños pequeños, aunque no hay datos publicados de dicho ajuste.

## Benchmarks y rendimiento

Resultados del checkpoint Recurloop-113M publicados en la model card (porcentajes con decodificación greedy en BF16, dos pasadas con Parallel KV y ocho iteraciones del núcleo por pasada):

| Metrica | Valor |
|---|---:|
| Validación CE (↓) | 1,89 |
| QA BPB (↓) | 1,23 |
| CORE22 (↑) | 15,74 |
| Extended46 (↑) | 10,77 |
| GSM8K | 16,00 |
| MATH-500 | 5,00 |
| HumanEval+ | 8,54 |
| MBPP+ | 9,79 |

No se han publicado en la información disponible resultados de benchmarks comparativos directos del modelo de 113M frente a alternativas del mismo tamaño. La model card sí menciona resultados de la variante Recurloop-1.3B (media de 55,65 % en diez tareas frente a 53,60 % de Qwen3.5-2B-Base) y un experimento separado de 400M en el que Recurloop alcanza la pérdida de validación final del baseline con bucle usando el 41,8 % de sus FLOPs de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB solo para pesos (113,6M × 4 bytes), más overhead de activaciones y KV cache; el repositorio completo ocupa 0,5 GB.
- En cuantización de 8 bits o 4 bits la huella de pesos bajaría a unos 0,11-0,23 GB, aunque la información disponible no documenta checkpoints cuantizados ni herramientas de cuantización probadas para esta arquitectura.
- Cabe holgadamente en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU, dado el tamaño del modelo.
- Opciones de despliegue: la model card indica el uso de `transformers` con `custom_code` y un script propio (`python -m examples.generate`), con un backend rápido opcional (`--backend fast`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La decodificación con Parallel KV a K = 2 requiere dos conjuntos de KV cache, lo que aumenta el coste de memoria y cómputo por token respecto a la decodificación de una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Recurloop-113M | 113,3M únicos | 2.048 | CE 1,89; CORE22 15,74; GSM8K 16,00 | No disponible | Hugging Face (zgcagi/Recurloop-113M) |
| Recurloop-400M | No disponible | No disponible | Usado en experimento de eficiencia (41,8 % de FLOPs del baseline) | No disponible | Hugging Face (zgcagi/Recurloop-400M) |
| Recurloop-1.3B | No disponible | No disponible | Media 55,65 % en diez tareas | No disponible | Hugging Face (zgcagi/Recurloop-1.3B) |
| Qwen3.5-2B-Base | No disponible | No disponible | Media 53,60 % en diez tareas (según model card de Recurloop) | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar Recurloop-113M con modelos de terceros del mismo tamaño (por ejemplo, GPT-2 124M o Pythia 160M) en parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no debe esperarse que siga órdenes ni mantenga formatos de conversación de forma fiable.
- Los resultados en tareas de razonamiento, matemáticas y código son bajos en términos absolutos (GSM8K 16,00 %, MATH-500 5,00 %, HumanEval+ 8,54 %, MBPP+ 9,79 %), coherentes con un modelo de 113M entrenado con 10B tokens.
- Riesgo de alucinación alto en preguntas factuales, dado el tamaño y la ausencia de datos de ajuste documentados.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no disponibles; no se puede asumir un rendimiento multilingüe más allá del inglés del dataset de entrenamiento (Dolma).
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Requiere `custom_code` y el repositorio de código del proyecto para la inferencia; no se documenta compatibilidad con motores de inferencia estándar como vLLM, llama.cpp, Ollama o TGI.
- Los modos de decodificación con Parallel KV (K = 2) duplican los KV caches, lo que afecta al consumo de memoria y a la latencia por token.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre Dolma, es esperable que herede sesgos del corpus web, pero no hay análisis publicado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgcagi/Recurloop-113M
- Artículo (arXiv): https://arxiv.org/abs/2612.03907
- Colección Recurloop: https://huggingface.co/collections/zgcagi/recurloop
- Repositorio de código: https://github.com/zgcagi/Recurloop
- Ejemplo de inferencia: https://github.com/zgcagi/Recurloop/blob/main/examples/generate.py
- Guía de evaluación: https://github.com/zgcagi/Recurloop/blob/main/evaluation/README.md
- Variante 400M: https://huggingface.co/zgcagi/Recurloop-400M
- Variante 766M: https://huggingface.co/zgcagi/Recurloop-766M
- Variante 1.3B: https://huggingface.co/zgcagi/Recurloop-1.3B
- Procedencia del checkpoint: https://huggingface.co/zgcagi/Recurloop-113M/blob/main/provenance.json
