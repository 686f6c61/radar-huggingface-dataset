# unfold-labs/unfold-insights-xlmr-fren

## Resumen

Unfold insights XLM-R (francés e inglés) es un clasificador de texto derivado de `FacebookAI/xlm-roberta-large`, ajustado por el equipo de unfold-labs para detectar, en cada segmento de una transcripción de reunión, si el segmento formula una pregunta y si expresa una acción (un compromiso o una petición), además de etiquetar el tipo de acción. El modelo se distribuye en formato ONNX en precisión completa (fp32) y está pensado para ejecutarse en local, sin conexión, dentro de la aplicación Unfold Note, que lo utiliza como componente de extracción de "insights" sobre las notas de reunión.

La relevancia del modelo no está en el rendimiento bruto de un LLM, sino en su carácter de componente especializado y ligero: recibe un par de segmentos (el anterior y el actual) truncados a 128 tokens y devuelve tres salidas (`q` y `act` como probabilidades, `kind` como logits) con umbrales de decisión fijados en 0,67 para preguntas y 0,95 para acciones. Está entrenado sobre datos sintéticos y reuniones reales anonimizadas, y la model card compara su comportamiento con el detector basado en reglas que la aplicación mantiene como respaldo.

Se trata de un modelo pequeño en el ecosistema actual (un encoder de 559 millones de parámetros), monolítico, sin generación de texto ni tool calling. Su interés para desarrolladores e investigadores está en el enfoque de despliegue: un clasificador ONNX determinista, verificable por hash, con licencia MIT y con puertas de calidad públicas medidas contra un sistema de reglas, lo que lo convierte en un caso práctico de sustitución progresiva de heurísticas por modelos en un producto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large), clasificación multi-cabeza |
| Parametros totales | 559 M (XLM-RoBERTa large; vocabulario podado a francés e inglés) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens por par de segmentos (segmento anterior + segmento actual) |
| Tipos de cuantizacion | no disponible; el modelo se publica en fp32 |
| Idiomas soportados | francés (fr) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (fp32); `insights-model.json` con tamaños y sha256 de cada fichero |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-large` (revisión `c23d21b0620b635a76227c604d44e43a9f0ee389`) y se exporta a ONNX en fp32. La entrada es un par de textos (segmento anterior y segmento actual) truncado a 128 tokens, y la salida se descompone en tres cabezas: probabilidad de pregunta (`q`), probabilidad de acción (`act`) y logits de tipo de acción (`kind`). Los umbrales de decisión son 0,67 para `q` y 0,95 para `act`. El vocabulario se podó a francés e inglés, lo que reduce el tamaño del modelo respecto al XLM-R original.

El entrenamiento combina datos sintéticos (conjunto `2026.10.25`, 2145 filas, sha256 `aec4a6d6be1a70d4c51bb98c3b18e39cae765dd9d41936c73cf356104589dea3`, más un conjunto A de reuniones sintéticas escritas a mano) y reuniones reales anonimizadas (versión `2026.11.17`, 65 016 segmentos, de los que solo se usó el split de entrenamiento). La anonimización sustituyó nombres de personas, organizaciones, productos, proyectos y lugares, importes, números, fechas e identificadores por marcadores y después por valores inventados, con una auditoría posterior de datos personales residuales. Los umbrales se eligieron únicamente sobre datos sintéticos de desarrollo. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO; al ser un clasificador, no aplica decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación de segmentos de transcripción de reunión como pregunta o no pregunta (salida `q`).
- Detección de acciones, entendidas como compromisos o peticiones (salida `act`).
- Etiquetado del tipo de acción mediante la cabeza `kind` (logits).
- Procesamiento bilingüe francés-inglés en el mismo modelo.
- Inferencia offline en CPU sobre ONNX, sin dependencia de servicios externos.
- Verificación de integridad de los pesos mediante `insights-model.json` (tamaño y sha256 por fichero).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción de tareas en notas de reunión: la aplicación Unfold Note pasa cada par de segmentos al modelo y usa `act` con umbral 0,95 para proponer compromisos y peticiones al usuario, reduciendo falsos positivos frente al detector de reglas (0 falsas acciones en los conjuntos neg-en y neg-fr, frente a 2 y 1 del sistema de reglas).
- Detección de preguntas abiertas: con `q` y umbral 0,67, el modelo marca intervenciones que formulan preguntas, útil para generar resúmenes de "preguntas pendientes" al final de una reunión.
- Clasificación del tipo de acción: la cabeza `kind` permite agrupar las acciones detectadas en categorías (por ejemplo, compromisos frente a peticiones) para organizar el seguimiento en la interfaz.
- Sustitución progresiva de heurísticas: equipos que mantienen un detector basado en reglas pueden usar este modelo como capa principal y conservar las reglas como respaldo, tal como hace la aplicación, comparando ambas salidas sobre sus propios conjuntos de evaluación.
- Procesamiento local con requisitos de privacidad: al ejecutarse en ONNX sobre CPU y sin conexión, es adecuado para entornos donde las transcripciones no pueden salir del dispositivo del usuario.
- Evaluación de pipelines de anonimización: el modelo, entrenado sobre reuniones anonimizadas, sirve como referencia para medir si un pipeline de sustitución de entidades preserva la señal accionable del texto.
- Filtrado previo en sistemas de actas automáticas: usar el clasificador como primera etapa barata que descarta segmentos sin pregunta ni acción antes de pasarlos a un modelo generativo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el modelo fp32 en CPU sobre fixtures y conjuntos guionizados, comparados con el detector de reglas r3 de la aplicación:

| Conjunto | n | q F1 | act F1 | act P | act R | Falsas acciones |
|---|---|---|---|---|---|---|
| setB-en modelo | 116 | 1,000 | 0,912 | 0,912 | 0,912 | - |
| setB-en reglas r3 | 116 | 0,987 | 0,793 | 0,958 | 0,676 | - |
| setB-fr modelo | 116 | 0,987 | 0,882 | 0,882 | 0,882 | - |
| setB-fr reglas r3 | 116 | 0,987 | 0,714 | 0,909 | 0,588 | - |
| neg-en modelo | 42 | - | - | - | - | 0 |
| neg-en reglas r3 | 42 | - | - | - | - | 2 |
| neg-fr modelo | 42 | - | - | - | - | 0 |
| neg-fr reglas r3 | 42 | - | - | - | - | 1 |
| f1script-en modelo | 38 | 1,000 | 0,933 | 1,000 | 0,875 | - |
| f1script-en reglas r3 | 38 | 1,000 | 0,933 | 1,000 | 0,875 | - |
| f1script-fr modelo | 38 | 1,000 | 0,933 | 1,000 | 0,875 | - |
| f1script-fr reglas r3 | 38 | 1,000 | 0,933 | 1,000 | 0,875 | - |
| f1whistle-en modelo | 38 | 0,923 | 0,933 | 1,000 | 0,875 | - |
| f1whistle-en reglas r3 | 38 | 0,923 | 0,933 | 1,000 | 0,875 | - |
| f1whistle-fr modelo | 38 | 0,923 | 0,857 | 1,000 | 0,750 | - |
| f1whistle-fr reglas r3 | 38 | 0,727 | 0,769 | 1,000 | 0,625 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 5,6 GB e incluye el modelo fp32 (el XLM-RoBERTa large fp32 ronda 1,4 GB según la model card, aunque el tamaño del repo sugiere artefactos adicionales).
- Inferencia sobre CPU: la model card indica que las puertas públicas se midieron con el modelo fp32 en CPU, por lo que no requiere GPU.
- GPU recomendadas: no disponible; al ser un encoder de 559 M de parámetros, cualquier GPU consumer reciente puede ejecutarlo con holgura, pero no se publican cifras específicas.
- Cabe en GPU consumer: sí, por tamaño de parámetros, aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) es la vía indicada por la librería del modelo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unfold-insights-xlmr-fren | 559 M | 128 tokens por par | Clasificación pregunta/acción en reuniones (fr, en) | MIT | ONNX en Hugging Face |
| FacebookAI/xlm-roberta-large | 559 M | 512 tokens | Modelo base multilingüe (encoder) | MIT | Hugging Face |
| Detector de reglas r3 (Unfold Note) | no aplica | no aplica | Clasificación por heurísticas | propietario, incluido en la app | Solo en la aplicación |

No se dispone de datos publicados sobre otros clasificadores especializados de actas de reunión en la información proporcionada, por lo que la comparativa se limita al modelo base y al sistema de reglas de referencia.

## Limitaciones y advertencias

- El modelo es más débil en segmentos cortos, informales y ruidosos procedentes de transcripción automática de voz, según reconoce la model card.
- Las puertas de calidad son "report-only": una versión puede publicarse por debajo del sistema de reglas en algún conjunto, y la aplicación mantiene las reglas como respaldo. No debe interpretarse como una garantía de superioridad.
- Los umbrales de decisión (0,67 para `q`, 0,95 para `act`) se eligieron solo sobre datos sintéticos de desarrollo, lo que puede no transferir a dominios reales distintos.
- El contexto de entrada está limitado a 128 tokens por par de segmentos; no hay comprensión de documentos completos ni de reuniones largas de una sola pasada.
- Solo cubre francés e inglés; el vocabulario está podado a esos dos idiomas, por lo que el rendimiento en otras lenguas no está soportado.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- Los datos de entrenamiento reales no se publican y solo se describe su anonimización; no es posible auditar la composición del dataset.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base XLM-RoBERTa y de los artefactos incluidos en el repositorio.
- El modelo está diseñado como componente interno de la aplicación Unfold Note (versión mínima 2.4.0); su uso fuera de ese contexto no está documentado ni validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unfold-labs/unfold-insights-xlmr-fren
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Resultados de búsqueda web no relacionados con el modelo (herramientas y empresas homónimas): https://unfold.com/, http://unfold.be/, https://unfold.com/pro, https://fr.linkedin.com/company/unfold-production, https://www.linguee.fr/anglais-francais/traduction/unfold.html
