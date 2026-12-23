# sabdulmajid/gsm8k-mod10-muon-4l4h-circuit6-seed42

## Resumen

`sabdulmajid/gsm8k-mod10-muon-4l4h-circuit6-seed42` es un modelo GPT-2 de 3.181.312 parámetros entrenado desde cero por el usuario sabdulmajid para una tarea muy concreta: predecir un único dígito tras el signo `=` en expresiones aritméticas módulo 10 (por ejemplo, `2*3=` devuelve `6`). Forma parte de una línea de trabajo de interpretabilidad mecanicista orientada a descubrimiento de circuitos: el checkpoint se acompaña de un fichero `partition.json` que divide las neuronas en nodos objetivo y nodos de fondo.

El modelo emplea una arquitectura transformer de tipo GPT-2 con 4 capas y 4 cabezas de atención, un tokenizador de caracteres de 21 tokens y una longitud de contexto de 64 tokens. Se entrenó sobre las 41.562 peticiones limpias del split de entrenamiento del dataset `wonderwind271/gsm8k-mod10-operator-pairs`, utilizando el optimizador Muon y un esquema de entrenamiento que fuerza a un subconjunto de 6 nodos objetivo a aprender el dígito respuesta mientras los nodos de fondo reciben etiquetas aleatorias.

Su relevancia no es de aplicación general, sino metodológica: sirve como banco de pruebas reproducible para estudiar cómo se forman y localizan circuitos aritméticos en redes pequeñas, con resultados de ablación publicados (84,75 % de precisión en entrada limpia y caída al 7,46 % al sustituir las salidas de los nodos objetivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, 4 capas, 4 cabezas) |
| Parametros totales | 3.181.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador de caracteres de 21 tokens, orientado a expresiones aritméticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 estándar de 4 capas y 4 cabezas con red feed-forward en cada capa (en la partición de nodos, el índice 4 denota la FFN de cada capa). El tokenizador es de caracteres, con un vocabulario de 21 tokens, y la ventana de contexto es de 64 tokens, suficiente para las expresiones cortas del dataset.

Se entrenó desde cero sobre las 41.562 peticiones limpias del split de entrenamiento original de `wonderwind271/gsm8k-mod10-operator-pairs`, que conserva expresiones repetidas. Hiperparámetros: semilla de entrenamiento 42, semilla de circuito 6, 6 nodos objetivo de 20, tasa de aprendizaje Muon de 0,005, tasa auxiliar de 0,0005, tamaño de lote 64 y 15.000 pasos. La innovación técnica principal es el esquema de entrenamiento con partición de nodos: los nodos objetivo aprenden el dígito respuesta, los nodos de fondo reciben etiquetas aleatorias fijas de los 21 tokens y el entrenador aplica solo el 1 % de la actualización propuesta a los pesos exclusivos de fondo, mientras los pesos compartidos reciben ambos gradientes. La precisión de validación fue del 81,52 % sobre 2.132 filas.

## Capacidades

- Predicción de un único dígito tras `=` en expresiones aritméticas módulo 10 (por ejemplo, `2*3=` → `6`).
- Generación de texto extremadamente limitada: solo tiene sentido en el formato de expresión seguida de `=`.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de capacidades multilingües: el vocabulario es de 21 tokens de carácter.
- Capacidad especial: partición de nodos documentada (`partition.json`) para experimentos de descubrimiento de circuitos y ablación.

## Casos de uso

- Descubrimiento de circuitos en interpretabilidad mecanicista: el checkpoint y su `partition.json` permiten reproducir experimentos de ablación sobre los 6 nodos objetivo frente a los 14 nodos de fondo, comparando precisión en entrada limpia con precisión tras restaurar o sustituir salidas.
- Validación de metodologías de atribución de componentes: al conocerse a priori qué nodos fueron entrenados para la tarea, el modelo sirve como ground truth para evaluar técnicas de localización de circuitos (path patching, ablación por nodos, etc.).
- Estudio del efecto del optimizador Muon en redes pequeñas: el checkpoint permite comparar curvas y representaciones frente a variantes entrenadas con otros optimizadores o semillas.
- Reproducibilidad de experimentos de entrenamiento con etiquetas auxiliares: el esquema de etiquetas aleatorias en nodos de fondo y el escalado del 1 % de la actualización permite analizar cómo se separan representaciones objetivo y de fondo.
- Docencia e investigación en mecánica interna de transformers: con 3,18 M de parámetros y contexto de 64 tokens, el modelo se ejecuta en CPU y permite inspeccionar activaciones completas sin infraestructura GPU.
- Evaluación de robustez aritmética módulo 10: las 2.466 pares de cambio de operador del conjunto de test permiten medir sensibilidad a cambios de operador y a la sustitución de salidas de nodos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 2.466 pares de cambio de operador, evaluando el dígito respuesta en todo el vocabulario:

| Condicion | Correctas | Precision |
|---|---:|---:|
| Entrada limpia | 2.090 | 84,75 % |
| Restaurar salidas objetivo | 2.090 | 84,75 % |
| Sustituir salidas objetivo | 184 | 7,46 % |
| Sustituir salidas de fondo | 2.058 | 83,45 % |

Precisión de validación: 81,52 % sobre 2.132 filas. En el cálculo separado con un voto por cada uno de los 447 prompts limpios distintos, la precisión es del 76,51 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (3,18 M de parámetros, unos 12,7 MB de pesos más activaciones y overhead del runtime); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en todas, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según las etiquetas del Hub; también es viable exportar a GGUF para llama.cpp u Ollama, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-mod10-muon-4l4h-circuit6-seed42 | 3,18 M | 64 tokens | 84,75 % (entrada limpia, 2.466 pares) | no disponible | Hugging Face |
| Otras variantes de la misma familia (otras semillas o circuitos) | no disponible | no disponible | no disponible | no disponible | no disponible |
| GPT-2 small estándar (referencia de arquitectura) | 124 M | 1.024 tokens | no disponible para esta tarea | MIT (según el modelo original) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparativa con GPT-2 small se incluye solo como referencia de arquitectura y escala.

## Limitaciones y advertencias

- Modelo de juguete orientado a investigación: no es un asistente general ni un modelo de chat; solo predice un dígito tras `=`.
- Riesgo de alucinación: la salida es un único token elegido por argmax sobre el vocabulario; fuera de la distribución de expresiones aritméticas módulo 10 la respuesta no tiene garantía alguna.
- Limitación de contexto: 64 tokens, con tokenizador de caracteres de 21 tokens; no admite texto libre ni instrucciones.
- Limitación de idioma: no soporta idiomas naturales; el vocabulario está restringido a caracteres de expresiones aritméticas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Precisión limitada: 84,75 % en entrada limpia y 76,51 % con un voto por prompt distinto; no es adecuado para aplicaciones donde se exija exactitud aritmética.
- Dependencia de la partición de nodos: los resultados de ablación solo son interpretables junto con `partition.json`; sin él, el checkpoint no aporta la información de qué nodos fueron entrenados para la tarea.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sabdulmajid/gsm8k-mod10-muon-4l4h-circuit6-seed42
- Dataset de pares de operador (autor): https://huggingface.co/datasets/sabdulmajid/gsm8k-mod10-operator-pairs
- Dataset original de entrenamiento: https://huggingface.co/datasets/wonderwind271/gsm8k-mod10-operator-pairs
- Partición de nodos: https://huggingface.co/sabdulmajid/gsm8k-mod10-muon-4l4h-circuit6-seed42/blob/main/partition.json
- Configuración de entrenamiento: https://huggingface.co/sabdulmajid/gsm8k-mod10-muon-4l4h-circuit6-seed42/blob/main/training_config.json
- Resultados de evaluación: https://huggingface.co/sabdulmajid/gsm8k-mod10-muon-4l4h-circuit6-seed42/blob/main/evaluation_results.json
