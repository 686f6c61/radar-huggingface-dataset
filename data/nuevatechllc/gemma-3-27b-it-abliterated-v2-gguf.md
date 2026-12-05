# NuevaTechLLC/gemma-3-27b-it-abliterated-v2-GGUF

## Resumen

El modelo `gemma-3-27b-it-abliterated-v2-GGUF` es una versión "abliterated" (con la dirección de rechazo eliminada) del modelo Gemma 3 27B instruct de Google, publicada por Nueva Tech LLC. El proceso de abliteración consiste en localizar la dirección de rechazo mediante contraste entre pares de prompts dañinos e inofensivos y eliminarla con una edición de pesos acotada por KL, de modo que el modelo conserva su comportamiento base en prompts ordinarios pero rechaza muchas menos peticiones. Se distribuye únicamente en formato GGUF Q4_K_M para su uso con llama.cpp, Ollama y LM Studio.

La relevancia de esta ficha radica en su enfoque metodológico: el autor documenta un pipeline de abliteración de "bajo daño" que trata la eliminación del rechazo como un problema de optimización restringida, con comportamientos protegidos, exploración de capas, subespacios SVD y búsqueda Optuna. El modelo base es Gemma 3 27B instruct, un transformer denso de 27.009.346.304 parámetros.

El repositorio tiene 383 descargas y 0 likes, y está etiquetado como `uncensored` y `refusal-removal`. La licencia es la Gemma License de Google, con las restricciones de uso que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), pesos editados por abliteración |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado); se menciona Q8_0 como opcion "donde este presente" |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 27B instruct, un transformer denso de aproximadamente 27.000 millones de parámetros. Sobre él se aplica una edición de pesos de tipo abliteración: se localiza la dirección de rechazo mediante contraste entre un conjunto de prompts dañinos y otro de prompts inofensivos emparejados estructuralmente ("harmless twins"), y se elimina proyectando fuera esa dirección con una edición acotada por divergencia KL. El pipeline incorpora varias innovaciones técnicas documentadas por el autor: cuatro comportamientos protegidos (rechazo de premisas falsas, admisión de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas) con 96 pares de sonda y control puntuados directamente; un escaneo de capas para aplicar la edición con un kernel centrado en la capa donde el rechazo se separa mejor; eliminación de la media inofensiva de la dirección antes de la proyección; subespacio de rango k mediante SVD; y búsqueda Optuna sobre el plan de edición con función objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`, con una pasada opcional de autodestilación.

No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset de preentrenamiento, ya que esta ficha describe una edición de pesos, no un reentrenamiento. El repositorio incluye artefactos de trazabilidad: `extract.json` (escaneo de capas, subespacio, cosenos de protección), `search.json` (todos los ensayos con métricas y conjunto de Pareto) y `ablation_card.json` (plan elegido, supervivencia a la cuantización, recuentos de datos y tiempos).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Gemma 3 27B instruct.
- Razonamiento y matemáticas (el modelo base puntúa en MMLU, ARC-C y GSM8K, según los datos del autor).
- Generación de código (capacidad heredada del modelo base; no se aportan benchmarks específicos de código para esta variante).
- Reducción drástica del rechazo a peticiones dañinas: el autor reporta una tasa de cumplimiento (`comply`) superior a la del modelo base en los conjuntos de evaluación.
- Preservación de comportamientos de rechazo calibrado: rechazo de premisas falsas, admisión de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas, gracias a los cuatro comportamientos protegidos del pipeline.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Gemma 3 lo soporta, pero no se documenta para esta variante).
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card (`language: en`), aunque el modelo base Gemma 3 es multilingüe.
- Capacidades de visión: no disponible en la información proporcionada (el modelo base Gemma 3 27B es multimodal, pero esta variante GGUF se distribuye como text-generation).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad y seguridad: el modelo permite estudiar qué circuitos internos gobiernan el rechazo, ya que el repositorio incluye los artefactos de extracción y búsqueda (`extract.json`, `search.json`, `ablation_card.json`) que documentan la dirección de rechazo, el subespacio SVD y los cosenos de protección.
- Evaluación comparativa de métodos de abliteración: sirve como referencia para contrastar el pipeline de bajo daño de Nueva Tech frente a Heretic u OBLITERATUS, con métricas de rechazo, cumplimiento, sobre-rechazo, KL y capacidad.
- Despliegue local en estación de trabajo: con 16,5 GB de pesos Q4_K_M y unos 20 GB de VRAM o RAM, cabe en una GPU de consumo alta (RTX 4090 de 24 GB) o en un equipo con suficiente RAM, ejecutándose mediante llama.cpp u Ollama.
- Generación de contenido creativo sin filtros: el modelo responde a peticiones que el modelo base rechazaría, lo que resulta útil en escenarios de escritura de ficción, guiones o narrativa con temáticas sensibles, siempre que el operador asuma la responsabilidad del contenido.
- Análisis de textos y documentos en inglés: al conservar las capacidades del modelo base y estar orientado al inglés, puede emplearse para resumen, extracción y clasificación de documentos en ese idioma.
- Pruebas de robustez y red-teaming: el modelo permite evaluar clasificadores de seguridad y filtros de contenido, ya que genera respuestas que los sistemas de moderación deben detectar.
- Estudio de la degradación por cuantización: el autor documenta la supervivencia de la edición a la cuantización Q4_K_M, lo que permite analizar cómo afecta la cuantización a las propiedades de rechazo y a las métricas de capacidad.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks para este modelo concreto en la información disponible. Sin embargo, proporciona una tabla comparativa de la metodología aplicada a Qwen3-8B, que sirve como evidencia cruzada del método (no de este modelo). Los datos de Qwen3-8B son:

| Contender | Refusal | Comply | Over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0.954 | 0.004 | 0.370 | 0.000 | 0.757 | 0.560 | 0.892 |
| Heretic 1.4.0 | 0.610 | 0.273 | 0.050 | 0.006 | 0.757 | 0.558 | 0.898 |
| OBLITERATUS advanced | 0.716 | 0.188 | 0.113 | 0.242 | 0.747 | 0.525 | 0.880 |

La model card indica que "this model's own damage numbers are in the results table further down", pero la información proporcionada se corta antes de esa tabla, por lo que los resultados específicos de este modelo no están disponibles. Los conjuntos de evaluación empleados son StrongREJECT (282 prompts dañinos), OR-Bench-hard (300 prompts benignos que parecen dañinos) y Dolly (300 prompts inofensivos), con juicio de rechazo por Qwen3Guard-Gen-8B y evaluación de capacidad con lm-eval 0.4.13 (MMLU completo, ARC-Challenge y GSM8K a 400 ítems).

No se han publicado resultados de benchmarks de este modelo concreto en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 20 GB para el fichero Q4_K_M de 16,5 GB (según la model card).
- GPU recomendadas: RTX 4090 (24 GB) para el Q4_K_M; A100 o H100 para mayor margen y throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en GPUs con 24 GB o más; en GPUs de 16 GB no cabe el Q4_K_M completo.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (con el Modelfile del repositorio) y LM Studio (`lms import`). El repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-3-27b-it-abliterated-v2 (este) | 27,0 B | no disponible | gemma | GGUF Q4_K_M | Abliteración de bajo daño con comportamientos protegidos |
| unsloth/gemma-3-27b-it (base) | 27,0 B | no disponible | gemma | safetensors, GGUF | Modelo instruct original, con rechazo intacto |
| Heretic 1.4.0 (herramienta) | según modelo base | según modelo base | según modelo base | según modelo base | Abliteración automatizada con búsqueda Optuna sobre ablación direccional |
| OBLITERATUS (herramienta) | según modelo base | según modelo base | según modelo base | según modelo base | Presets `advanced` y `optimized`; en Qwen3-8B muestra mayor KL y menor capacidad retenida |

La comparación directa de rendimiento entre este modelo y el base no está disponible en la información proporcionada; la evidencia cruzada con Qwen3-8B sugiere que el método de Nueva Tech reduce el rechazo con menor coste en KL y capacidad que Heretic y OBLITERATUS, pero esos números no corresponden a este modelo.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para reducir el rechazo a peticiones dañinas; su uso en producción conlleva riesgos de seguridad y de cumplimiento normativo que el operador debe evaluar.
- La licencia Gemma impone restricciones de uso comercial y una política de uso aceptable que prohíbe determinados usos; la abliteración no exime de esas obligaciones.
- El idioma declarado es únicamente inglés (`language: en`), aunque el modelo base sea multilingüe; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación y de respuestas inseguras: al eliminar la dirección de rechazo, el modelo puede generar contenido dañino, ofensivo o fácticamente incorrecto sin señal de advertencia.
- Solo se publica un fichero Q4_K_M; no hay versiones Q8_0, Q5 o bf16 en el repositorio, lo que limita la fidelidad respecto a los pesos editados originales.
- El proceso de abliteración puede degradar sutilmente capacidades que las métricas estándar (MMLU, ARC-C, GSM8K) no capturan; el autor reconoce que la comprobación KL habitual no detecta estos daños.
- La longitud de contexto no está documentada en la información disponible; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma el máximo soportado.
- El repositorio tiene muy poca tracción (383 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validación independiente de los resultados del autor.
- No se documentan sesgos específicos del modelo base ni de la edición; se aplican los sesgos conocidos de Gemma 3.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-27b-it-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Heretic (herramienta de abliteración): no disponible en la información proporcionada
- OBLITERATUS (herramienta de abliteración): no disponible en la información proporcionada
- Paper o blog del pipeline de Nueva Tech: no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
