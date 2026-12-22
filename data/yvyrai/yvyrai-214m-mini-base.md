# YvyrAI/YvyrAI-214m-Mini-Base

## Resumen

YvyrAI-214m-Mini-Base es un modelo de lenguaje base de 213,9 millones de parámetros desarrollado por YvyrAI y entrenado desde cero en Paraguay. Es un transformer denso de 18 capas, con tokenizador y corpus propios, entrenado sobre 6.561 millones de tokens usando una única GPU de consumo (RTX 4090, ~29 horas). Su rasgo diferencial es la inclusión explícita de contenido paraguayo y guaraní en el corpus: aproximadamente 314,4 millones de tokens proceden de fuentes paraguayas (prensa, leyes, cultura, ciencia, web `.py`) y de guaraní.

El modelo se distribuye como base, sin instruction tuning ni SFT clásico, orientado a generación de texto en español y guaraní. Es relevante porque demuestra que un modelo de tamaño reducido (menos de 0,5 GB en BF16) puede entrenarse íntegramente desde una inicialización aleatoria con recursos muy limitados y obtener un conocimiento específico de Paraguay notablemente superior al de modelos multilingües más grandes como Gemma 3 270M o Qwen3 0.6B en la evaluación propia PY-AIEval.

La ficha se basa únicamente en la información publicada en la model card de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 18 capas |
| Parametros totales | 213.949.696 (213,9 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Español (es) y guaraní (gn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; sin safetensors ni GGUF documentados) |

## Arquitectura y entrenamiento

YvyrAI-214m-Mini-Base es un transformer denso de 18 capas, sin mecanismos de deliberación recurrente (a diferencia del modelo anterior YvyrAI-100m-Nano, que usaba un bloque de deliberación recurrente con profundidad `k=7`). El tokenizador, el corpus y los pesos se construyeron específicamente para el proyecto, partiendo de una inicialización aleatoria y sin ser un fine-tune de otro modelo.

El entrenamiento consumió 6.561.614.015 tokens en dos etapas: una etapa 1 de preentrenamiento y una etapa 2 orientada a conversación e identidad. El corpus incluye aproximadamente 314,4 millones de tokens de fuentes paraguayas y guaraní (Paraguay-HQ 301M + Guaraní 13,4M), lo que representa el 6,1 % de los tokens. La relación tokens por parámetro es de 30,7. El entrenamiento se realizó en una RTX 4090 durante aproximadamente 29 horas. No se documentan detalles sobre RLHF, DPO ni otras técnicas de alineación; el modelo es explícitamente base, sin IT ni SFT. Se menciona el uso de una etiqueta de razonamiento (etiquetas think) en la evaluación y en algunos ejemplos de respuesta.

## Capacidades

- Generación de texto en español y guaraní.
- Conversación multi-turno básica (9/15 turnos coherentes en la prueba cualitativa de 5 diálogos × 3 turnos).
- Conocimiento específico de Paraguay: prensa, leyes, cultura, ciencia, web `.py` y guaraní (60,0 % en la métrica de conocimiento de Paraguay de PY-AIEval).
- Aritmética básica directa (5/10 en la prueba cualitativa de 10 preguntas; ejemplo documentado: 15 + 27 = 42).
- Identidad y autoconocimiento (5/5 en la prueba de identidad con etiquetas think).
- Razonamiento básico (10,0 % en PY-AIEval; 0/5 en la prueba cualitativa de 5 problemas).
- Uso de etiquetas think para modo de razonamiento explícito (documentado en la evaluación y en ejemplos).
- Tool calling / function calling: no soportado de forma nativa (0,0 % en la métrica de herramientas JSON de PY-AIEval).
- Capacidades de agente y multi-step reasoning: no disponibles de forma fiable (0/5 en la prueba de razonamiento).
- Visión, audio: no disponibles.

## Casos de uso

- Atención al cliente en español y guaraní: el modelo puede gestionar conversaciones multi-turno sencillas (9/15 turnos coherentes en pruebas) y responde con identidad propia en español, lo que lo hace adecuado para asistentes de bajo coste en el mercado paraguayo.
- Consultas sobre legislación y actualidad paraguaya: su corpus incluye prensa, leyes y contenido paraguayo (301M tokens de Paraguay-HQ), por lo que puede responder preguntas factuales sobre Paraguay con una precisión notablemente superior a modelos multilingües más grandes (60,0 % frente a 8,0 % de Gemma 3 270M y 24,0 % de Qwen3 0.6B en PY-AIEval).
- Educación y soporte en guaraní: el tokenizador incluye guaraní (13,4M tokens en el corpus), lo que permite generar texto en esta lengua y atender consultas bilingües español-guaraní.
- Despliegue en dispositivos de consumo: con menos de 0,5 GB de pesos en BF16 y 121,8 tok/s en CPU BF16 (Apple M5), es viable en portátiles y equipos sin GPU dedicada para aplicaciones de generación de texto en tiempo real.
- Prototipado e investigación en modelos pequeños desde cero: sirve como referencia reproducible para estudiar el entrenamiento de modelos de ~200M parámetros con corpus regionales y tokenizadores propios.
- Generación de texto general en español: obtiene resultados competitivos en tareas de opción múltiple en español (XStoryCloze-es 53,7; COPA-es 59,0; OpenBookQA-es 33,6), adecuado para tareas de clasificación y completado de texto.
- Base para fine-tuning posterior: al ser un modelo base sin IT ni SFT, es un punto de partida para aplicar instruction tuning o SFT específicos en dominios paraguayos o bilingües.

## Benchmarks y rendimiento

Resultados de PY-AIEval (evaluación comparativa del modelo base, en %):

| Métrica | YvyrAI-214M (Base) | YvyrAI-100m-Nano (k=7) | Gemma 3 270M (IT) | Qwen3 0.6B (IT) |
|---|---:|---:|---:|---:|
| Total PY-AIEval | 18,18 | 0,0 | 3,3 | 15,3 |
| Conocimiento de Paraguay | 60,0 | 0,0 | 8,0 | 24,0 |
| Razonamiento | 10,0 | 0,0 | 6,0 | 14,0 |
| Herramientas JSON | 0,0 | 0,0 | 0,0 | 25,0 |
| pass@5 | 27,27 | 0,0 | 7,0 | 27,0 |

Pérdida por token (NLL, menor es mejor) sobre 4.565.616 tokens de validación:

| Conjunto | Etapa 1: preentrenamiento | Etapa 2: modelo final | Cambio |
|---|---:|---:|---:|
| Conversación | 1,680 | 1,571 | -6,4 % |
| Razonamiento | 1,395 | 1,371 | -1,7 % |
| Texto general | 2,644 | 2,677 | +1,3 % |

Español general (7 tareas de opción múltiple, 0-shot, exactitud en %):

| Tarea | YvyrAI-214M (Base) | Gemma 3 270M (IT) | Qwen3 0.6B (IT) |
|---|---:|---:|---:|
| XStoryCloze-es | 53,7 | 54,1 | 53,6 |
| COPA-es | 59,0 | 58,0 | 59,6 |
| PAWS-X-es | 47,2 | 53,2 | 61,2 |
| XNLI-es | 42,0 | 42,5 | 43,5 |
| OpenBookQA-es | 33,6 | 29,8 | 30,4 |

Pruebas cualitativas (misma máquina, Apple M5, CPU BF16):

| Prueba | YvyrAI-100m-Nano (k=7) | YvyrAI-214M (Base) |
|---|---:|---:|
| 10 preguntas de Paraguay (pass@5) | 0/10 | 7/10 (4/10 en pass@1) |
| Aritmética básica (10 preguntas) | 0/10 | 5/10 |
| Identidad (5 preguntas) | 0/5 | 5/5 (con etiquetas think; 4/5 sin) |
| Razonamiento (5 problemas) | 0/5 | 0/5 |
| Multiturno (5 diálogos × 3 turnos) | 0/15 turnos coherentes | 9/15 turnos coherentes |

Velocidad de inferencia local (Apple M5, 16 GB, CPU BF16, PyTorch 2.5.1, sin cuantizar):

| Modelo | Configuración óptima | Benchmark continuo | Suite de 30 preguntas |
|---|---|---:|---:|
| YvyrAI-214M (Base) | CPU bf16 | 121,8 tok/s | 88,3 tok/s (con etiquetas think) / 80,2 tok/s (sin) |
| YvyrAI-100m-Nano (k=7) | CPU bf16, threads=4 | 84,5 tok/s | 86,3 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,5 GB en BF16 (213,9M parámetros). Cabe en cualquier GPU de consumo y en CPU.
- GPU recomendadas: entrenamiento documentado en una RTX 4090; para inferencia basta con CPU (medido en Apple M5, 16 GB, 121,8 tok/s) o cualquier GPU de consumo.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos ~1 GB de VRAM (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch (librería oficial); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, ni pesos GGUF.
- Latencia y throughput estimados: 121,8 tok/s en benchmark continuo y 88,3 tok/s en suite de 30 preguntas con CPU BF16 en Apple M5 (16 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PY-AIEval Total | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| YvyrAI-214M (Base) | 213,9 M | No disponible | 18,18 | CC-BY-4.0 | Hugging Face (YvyrAI) |
| YvyrAI-100m-Nano (k=7) | 105,9 M | No disponible | 0,0 | No disponible | Hugging Face (YvyrAI) |
| Gemma 3 270M (IT) | ~270 M | No disponible | 3,3 | No disponible en la información | Google |
| Qwen3 0.6B (IT) | ~0,6 B | No disponible | 15,3 | No disponible en la información | Alibaba |

## Limitaciones y advertencias

- Modelo base sin instruction tuning ni SFT: no está optimizado para seguir instrucciones complejas ni para conversación avanzada; los resultados de conversación son limitados (9/15 turnos coherentes).
- Razonamiento débil: 10,0 % en PY-AIEval y 0/5 en la prueba cualitativa de 5 problemas; no es fiable para tareas de razonamiento multi-paso.
- Sin soporte de tool calling / function calling (0,0 % en herramientas JSON).
- Riesgo de alucinación: al ser un modelo pequeño entrenado con 6.561M de tokens, puede generar contenido plausible pero incorrecto, especialmente fuera del dominio paraguayo.
- Limitaciones de idioma: solo español y guaraní; no se documenta soporte para otros idiomas.
- Longitud de contexto no disponible: no se especifica la ventana máxima, lo que dificulta planificar aplicaciones con contexto largo.
- Evaluación limitada: una sola semilla, sin barras de error; la validación de NLL procede de las mismas fuentes que el entrenamiento, por lo que mide ajuste al corpus y no capacidad general.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- Formato de pesos solo PyTorch: no hay GGUF ni safetensors publicados, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversión previa.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/YvyrAI/YvyrAI-214m-Mini-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
