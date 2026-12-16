# xf3s/looped-lens-xf3s

## Resumen

Looped Lens (equipo XF3S) es un conjunto de pesos auxiliares publicados en Hugging Face para participar en el Looped Lens Challenge de NDIF. No es un modelo de lenguaje generativo, sino un conjunto de "lentes" de interpretabilidad (logit lens entrenados) y una sonda lineal (gate) que permiten leer el estado interno de un modelo concreto, Inkling 2 Mini de Thinking Machines, en una visita intermedia de su arquitectura en bucle, justo en el token anterior a la respuesta. El objetivo del reto es construir una lente capaz de extraer la respuesta que el modelo tiene "en mente" antes de emitirla.

El repositorio contiene tres ficheros safetensors: `lens46.safetensors` (lente afín de bajo rango, rango 8, sobre el estado que entra en la visita 46, que corresponde a la capa 22), `lens46-avg.safetensors` (versión de rango 16 que es la media exacta de dos lentes de rango 8) y `gate.safetensors` (sonda lineal que distingue preguntas de cálculo de preguntas de recuperación de memoria). El tamaño del repositorio es de 0,0 GB, lo que concuerda con matrices muy pequeñas (2304 x 8 o 2304 x 16) comparadas con los pesos de un LLM completo.

La relevancia de este artefacto es metodológica: documenta con detalle cómo se entrenan y validan lentes de interpretabilidad (pruebas de estado constante, estados cruzados entre preguntas de la misma familia, lectura de los propios pesos a través del unembedding) y muestra un caso práctico de análisis de una arquitectura con bucles recurrentes. La licencia es MIT, lo que facilita su reutilización en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes afines de bajo rango (rank 8 y rank 16) y sonda lineal sobre estados ocultos de 2304 dimensiones |
| Parametros totales | No disponible (matrices U, V de 2304 x 8 o 2304 x 16 y vector c de 2304; el conteo exacto no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo, Inkling 2 Mini) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión nativa, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada lente es una transformación afín de bajo rango aplicada al estado oculto normalizado a RMS unitaria en la posición de lectura: `y = x + (x @ V) @ U.T + c`. Después se aplica la normalización final del propio modelo y su unembedding para obtener una distribución de tokens. `lens46.safetensors` usa rango 8; `lens46-avg.safetensors` usa rango 16 y equivale exactamente a la media de dos lentes de rango 8 (concatenando mitades de U con las dos V y promediando c). La sonda `gate.safetensors` contiene `probe_w` (2304), `probe_b` y un umbral, y clasifica si la pregunta requiere cálculo (aritmética, calendario, letras) o recuperación de memoria.

Los datos de entrenamiento son unas 3.000 preguntas en 30 familias escritas por el equipo (aritmética, letras, días y meses; capitales, monumentos, atletas, músicos, colores, etc.), formateadas en el chat del modelo y leídas en el token `<|message_model|>`. Se excluyeron las seis entidades nombradas del conjunto de práctica del reto. La lente se entrenó con rango 8 durante 20 épocas para colocar las grafías de la respuesta verdadera en la parte superior; la sonda se entrenó después con etiquetas de cálculo frente a recuperación. Una variante "union" se entrenó además con 1.284 preguntas de 107 tipos para los que el equipo no había escrito preguntas, usando como objetivos suaves los 20 tokens siguientes más probables del propio modelo.

## Capacidades

- Lectura de estados internos: extrae la distribución de siguiente token desde la visita 46 (capa 22) de Inkling 2 Mini aplicando la lente afín y el unembedding del modelo.
- Clasificación cálculo frente a recuperación: la sonda lineal indica si la pregunta exige computar (aritmética, calendario, letras) o recuperar.
- Integración con el pipeline del reto: los ficheros se cargan mediante `lenses.fetch` del código de envío del Looped Lens Challenge.
- Combinación con logit lens plano: las entradas #4 y #5 usan la lente como un votante más junto a las nueve visitas planas del modelo.
- Regla de vocabulario: la lente solo se usa cuando su token más probable es un número, un día, un mes o una letra suelta.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso por sí mismo; su función es analítica.

## Casos de uso

- Investigación en interpretabilidad de arquitecturas con bucles: la lente permite inspeccionar qué información está disponible en una visita intermedia concreta (visita 46, capa 22) antes de que el modelo responda, algo útil para estudiar cómo se propaga la información a lo largo de las pasadas recurrentes.
- Evaluación de mecanismos de cálculo frente a memoria: la sonda `gate.safetensors` permite separar preguntas que requieren computación de preguntas de recuperación, lo que sirve para diseñar experimentos controlados sobre qué capas resuelven cada tipo de tarea.
- Reproducción de resultados del Looped Lens Challenge: los pesos permiten reproducir las entradas #4, #5 y #7b del equipo XF3S y comparar su rendimiento (por ejemplo, 0,6142 en el tablero para #7b frente a 0,6033 para #4b).
- Auditoría de modelos mediante pruebas de estado cruzado: el método descrito (sustituir el estado de una pregunta por el de otra de la misma familia) se puede reutilizar para verificar que una lente lee el estado real y no sesgos de familia.
- Análisis de la representación de categorías en el espacio de tokens: leer los pesos de la lente a través del unembedding revela direcciones que intercambian el nombre de una categoría ("arithmetic", "calendar") por sus miembros (dígitos, meses), útil para estudiar cómo se organiza el vocabulario en el modelo.
- Docencia y formación en interpretabilidad: el repositorio es un ejemplo compacto y bien documentado de entrenamiento de logit lenses de bajo rango, con protocolo de validación y análisis de fallos (swap test, lectura aislada).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Entrada #7b en el tablero del reto | 0,6142 |
| Entrada #4b en el tablero del reto | 0,6033 |
| Lente sobre estado medio (preguntas retenidas) | 4 % de acierto |
| Lente con estados de otra pregunta de la misma familia | Cae al azar |
| Swap test (328 pares, 231 con acierto previo) | Nombra el intermedio original en el 87 % de los casos; solo el intercambiado en 0 de 231 |
| Salida aislada (solo estado de la posición de lectura) | 37 % de acierto frente al 75 % con contexto completo |
| Salida aislada como votante en la entrada | +0,1 puntos sobre #4b (12 ganadas, 11 perdidas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo de lenguaje evaluable con esas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima. Los ficheros son matrices de 2304 x 8 o 2304 x 16 y vectores de 2304, del orden de decenas o centenares de kilobytes; el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU capaz de ejecutar el modelo objetivo (Inkling 2 Mini) con acceso a sus estados ocultos; la lente en sí no impone requisitos.
- Cabe en GPU de consumo: sí, con holgura; el cuello de botella es el modelo base, no la lente.
- Opciones de despliegue: carga mediante el código del Looped Lens Challenge (`lenses.fetch`) y lectura de safetensors con las librerías estándar (safetensors, PyTorch). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del modelo objetivo y del pipeline de extracción de estados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Looped Lens XF3S (este) | Lentes de interpretabilidad + sonda | Matrices 2304 x 8/16 | No aplica | 0,6142 en tablero (#7b) | MIT | Hugging Face |
| Entradas de equipo mingly | Lentes de interpretabilidad | No disponible | No aplica | No disponible | No disponible | Model card citada |
| Entradas de equipo Residual Scream | Lentes de interpretabilidad | No disponible | No aplica | No disponible | No disponible | Model card citada |
| Logit lens plano (línea base del reto) | Lectura directa del unembedding | 0 | No aplica | Usado como votante base | No aplica | Código del reto |

La comparación con modelos de lenguaje de propósito general no es aplicable, porque este artefacto no genera texto. La comparativa relevante es frente a otras entradas del mismo reto, cuyos detalles completos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con Inkling 2 Mini: las matrices están dimensionadas para estados de 2304 y para la visita 46 (capa 22) de ese modelo concreto; no son transferibles a otras arquitecturas sin reentrenamiento.
- Sesgo hacia preguntas de cálculo: la lente ayuda en preguntas computadas pero perjudica en preguntas de recuperación; por eso el equipo recomienda usar la sonda y la regla de vocabulario (número, día, mes o letra) antes de aplicar la lente.
- Riesgo de contaminación por familia: aunque las pruebas de estados cruzados muestran caída al azar, la lente puede empujar palabras aprendidas en otras familias de preguntas si se aplica fuera de su dominio.
- Dependencia del contexto en la entrada #7b: el swap test indica que la mayor parte de la ganancia proviene del contexto y no de la lectura del estado en la posición de lectura; la salida aislada rinde 37 % frente a 75 % con contexto completo.
- Cobertura de datos limitada: el entrenamiento usa unas 3.000 preguntas en 30 familias, más 1.284 de 107 tipos para la variante union; familias no vistas pueden degradar el rendimiento.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías de idoneidad para producción; es un artefacto de investigación.
- No sustituye a una evaluación de seguridad: al ser una herramienta de interpretabilidad, no se han documentado análisis de sesgos ni de alucinación propios del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/xf3s/looped-lens-xf3s
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
- Modelo objetivo Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
