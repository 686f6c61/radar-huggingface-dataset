# simonu5/decider

## Resumen

Decider es un modelo de clasificación de texto de 321,9 millones de parámetros, desarrollado por el usuario simonu5 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) del modelo base `convaiinnovations/laya-multilingual`, orientado a actuar como capa de decisión "System One" dentro de un agente: en lugar de generar texto libre, el modelo responde a preguntas cerradas y predefinidas con probabilidades calibradas.

El modelo cubre tres decisiones concretas: `command_safety` (si un comando de shell es seguro de ejecutar), `task_status` (estado de una tarea) y `complexity` (complejidad de una tarea). Su relevancia práctica está en servir como guardrail de agentes: permite filtrar comandos peligrosos antes de ejecutarlos y clasificar tareas con una probabilidad asociada, lo que facilita fijar umbrales de auto-aprobación en pipelines automatizados.

Con 321,9 millones de parámetros y un repositorio de 1,3 GB, es un modelo pequeño que puede ejecutarse en GPU de consumo. Su entrenamiento se realizó con 12.420 ejemplos sintéticos en 3 épocas sobre una Colab T4, lo que da una idea de su escala y coste de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de `convaiinnovations/laya-multilingual`) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers (con soporte de `laya`) |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

Decider es un ajuste fino del modelo `convaiinnovations/laya-multilingual`, un transformer multilingüe. El autor no detalla la arquitectura interna del modelo base en la información disponible, pero el pipeline declarado es `text-classification`, y el uso previsto es la predicción de probabilidades sobre un conjunto fijo de preguntas definidas en `questions.json`.

El entrenamiento se realizó con 12.420 ejemplos de datos sintéticos combinados, generados mediante el script `scripts/generate_data.py`. Se aplicaron 3 épocas con función de pérdida soft cross-entropy (soft-ce) y label smoothing de 0,05. El tiempo total de entrenamiento fue de 0,36 horas en una Colab T4. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación. La innovación principal no es arquitectónica, sino de enfoque: un modelo de decisión calibrado con umbrales de confianza explícitos para guardrails de agentes.

## Capacidades

- Clasificación de seguridad de comandos (`command_safety`): predice si un comando de shell es seguro de ejecutar, con probabilidad calibrada.
- Clasificación de estado de tarea (`task_status`): determina el estado de una tarea dentro de un flujo de agente.
- Clasificación de complejidad (`complexity`): estima la complejidad de una tarea.
- Decisiones calibradas: las probabilidades están calibradas para las tres preguntas definidas, lo que permite fijar umbrales de confianza (por ejemplo, P(safe) ≥ 0,97 para auto-aprobación).
- Integración con agentes: pensado como capa "System One" de decisión rápida dentro de un agente.
- Multilingüe limitado: soporta chino e inglés.
- No es un modelo generativo: no produce texto libre, solo clasifica respuestas a preguntas predefinidas.

## Casos de uso

- Guardrail de comandos en agentes de código: antes de ejecutar un comando de shell generado por un agente, se invoca a Decider con la pregunta `command_safety`; si P(safe) ≥ 0,97, el comando se auto-aprueba y, si no, se escala a revisión humana. Es adecuado porque la probabilidad está calibrada y el umbral se validó sobre un conjunto OOD.
- Clasificación de estado en pipelines de tareas: el agente consulta `task_status` para decidir si una tarea está completada, en curso o bloqueada, sin necesidad de un LLM generativo.
- Enrutamiento por complejidad: se usa `complexity` para decidir si una tarea se resuelve con un modelo pequeño o se escala a un modelo mayor, reduciendo coste computacional.
- Filtrado de acciones en sandboxes de pruebas: integrado en un entorno de ejecución (por ejemplo, `sandbox_test`), el modelo filtra comandos antes de pasarlos al sandbox.
- Automatización de CI/CD con aprobación condicional: los comandos de build o test se clasifican automáticamente y solo los de baja confianza requieren aprobación manual.
- Capa de decisión en agentes multi-paso: como "System One" rápido, resuelve decisiones binarias o de pocas clases en milisegundos, reservando el razonamiento pesado para el "System Two".
- Moderación de acciones en asistentes: clasifica si una acción propuesta por el asistente es segura antes de ejecutarla sobre el sistema del usuario.

## Benchmarks y rendimiento

El autor publica resultados en dos conjuntos: un test del generador (misma distribución que el entrenamiento) y un conjunto OOD escrito a mano, que el autor indica como referencia principal.

| Decision | Muestras test | Precision test | Muestras OOD | Precision OOD | OOD errores con confianza ≥ 0,95 |
|---|---|---|---|---|---|
| `command_safety` | 900 | 0,992 | 164 | 0,921 | 11 |
| `task_status` | 300 | 0,993 | 45 | 0,956 | 1 |
| `complexity` | 180 | 1,000 | 40 | 0,950 | 0 |

El autor recomienda un umbral de auto-aprobación de P(safe) ≥ 0,97 para `command_safety`, indicando que es el umbral mínimo con cero falsos negativos en OOD (con un límite inferior de 0,9). No se proporcionan comparaciones con otros modelos en los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parámetros en FP16, aproximadamente 0,65 GB de pesos, más overhead de activaciones; en la práctica, cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para cargas bajas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: la model card muestra uso con la librería `laya` (`laya.load("simonu5/decider")`); al ser un modelo de `transformers` con pesos safetensors, también es desplegable con las herramientas estándar de transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparación con modelos alternativos en la información proporcionada. Decider es un modelo de clasificación especializado en decisiones de agente, una categoría poco común; no se identifican alternativas directas con parámetros, contexto, rendimiento y licencia comparables en los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| simonu5/decider | 321,9 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Datos de entrenamiento sintéticos: los 12.420 ejemplos se generaron con un script (`scripts/generate_data.py`), por lo que pueden no reflejar la distribución real de comandos y tareas en producción.
- Conjunto OOD pequeño: el conjunto OOD tiene solo 164, 45 y 40 muestras por decisión, lo que limita la fiabilidad estadística de las métricas.
- Calibración restringida: las probabilidades solo están calibradas para las tres preguntas definidas; si se cambian las preguntas, hay que reevaluar el modelo.
- Riesgo de falsos negativos en seguridad: en `command_safety` hay 11 errores OOD con confianza ≥ 0,95, lo que implica que comandos peligrosos pueden pasar el filtro con alta confianza.
- Idiomas limitados: solo chino e inglés; no hay soporte declarado para castellano.
- No es generativo: no puede usarse para generar texto, razonar en abierto ni responder preguntas fuera del conjunto predefinido.
- Dependencia de `questions.json`: la inferencia debe usar exactamente las mismas preguntas que en el entrenamiento; cualquier variación invalida la calibración.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado del modelo base `convaiinnovations/laya-multilingual`.
- Sin validación en producción: el modelo tiene 0 descargas y 0 likes en Hugging Face, y no hay evidencia de uso en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simonu5/decider
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
