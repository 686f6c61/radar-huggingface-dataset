# uncharted-intelligence/Nabu-27B

## Resumen
Nabu-27B es un modelo de lenguaje especializado en demostración de teoremas en Lean 4, desarrollado por Uncharted Intelligence. Su tarea concreta es predecir el siguiente táctica (tactic) a partir del estado de prueba actual: recibe hipótesis y objetivos tal como los presenta Lean y devuelve una táctica o un bloque corto de tácticas.

Es el miembro de mayor tamaño de la familia Nabu, construido mediante post-entrenamiento sobre el componente de texto de Qwen/Qwen3.8-27B (26.896 millones de parámetros, según los metadatos del Hub). El modelo está orientado a asistentes de demostración formal y pipelines de búsqueda automática de pruebas, no a conversación general. Su relevancia radica en que ofrece una alternativa de 27B con licencia Apache 2.0 para generar pasos de prueba verificables en Lean 4, complementaria a su hermano Nabu-2B pensado para equipos con menos recursos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B (tag `qwen3_5_text`); detalles de capas y atención no disponibles |
| Parámetros totales | 26.895.998.464 (26,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; los pesos publicados son BF16 (unos 54 GB) |
| Idiomas soportados | no disponible (no lista idiomas; orientado a sintaxis y notación de Lean 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`; repo de 53,8 GB) |

## Arquitectura y entrenamiento
Nabu-27B se obtiene por post-entrenamiento del componente de texto de Qwen/Qwen3.8-27B (26,896 mil millones de parámetros), según consta en los metadatos del modelo base y su relación `finetune`. La model card no detalla hiperparámetros (número de capas, dimensiones, mecanismo de atención) más allá de la arquitectura heredada del Qwen base.

El post-entrenamiento se realizó sobre pasos de prueba verificados de Lean, incluyendo trazas generadas por búsqueda automatizada de demostraciones; el informe de investigación de Uncharted Intelligence describe la composición de los datos, el procedimiento de búsqueda y la evaluación. El modelo no usa plantilla de chat para el uso directo con Transformers: la model card indica añadir `:::` al estado de prueba sin espacios intermedios, tokenizar con `add_special_tokens=False` y detener la generación en `<|endoftext|>` (token ID 248044) o en un `:::` generado.

## Capacidades
- Predicción del siguiente paso de demostración en Lean 4: devuelve una táctica o un bloque corto de tácticas a partir de hipótesis y objetivos.
- Generación de múltiples muestras por estado de prueba (`samples`, `temperature`, `seed`) con log-probabilidad asociada a cada sugerencia.
- Procesamiento por lotes de varios objetivos mediante `suggest_batch`.
- Ordenación de candidatos por puntuación (log-probabilidad y frecuencia de muestreo), útil para guiar búsqueda de pruebas.
- Integración con vLLM mediante servidor HTTP (`nabu-lean-serve`) y cliente sin dependencia de PyTorch.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.
- No se documentan capacidades multilingües; el formato de entrada es la sintaxis de Lean 4.

## Casos de uso
- Asistente de demostración interactivo en el editor: integrado en IDE o editor de Lean, el modelo sugiere tácticas a partir del estado de prueba que muestra el entorno, reduciendo el tiempo de escritura manual en demostraciones complejas.
- Búsqueda automática de pruebas: el cliente puede muestrear varias tácticas por objetivo y usar la puntuación logarítmica para priorizar ramas en un algoritmo de búsqueda guiada sobre Lean, verificando cada paso con el kernel de Lean.
- Autocompletado en pipelines de formalización: en proyectos de matemáticas formalizadas, sugiere pasos repetitivos (simplificación, reescritura, aplicación de lemas) de forma coherente con las hipótesis disponibles.
- Evaluación de modelos y datos: como paso generador en benchmarking interno de capacidades formales, comparando sugerencias contra pruebas verificadas y midiendo tasas de aceptación en Lean.
- Generación de datos sintéticos: producir trazas de tácticas candidatas que, tras verificación con Lean, alimenten corpus de entrenamiento para modelos más pequeños.
- Despliegue en servidor de investigación: con vLLM en GPU NVIDIA, servir a varios usuarios o procesos de búsqueda concurrentes mediante la API HTTP que trae el repositorio.
- Soporte educativo en lógica formal: mostrar tácticas candidatas con su puntuación para que el usuario compare alternativas y entienda la estructura de la demostración, siempre con verificación posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite al informe de investigación de Uncharted Intelligence para los datos de evaluación, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware
- Pesos BF16: aproximadamente 54 GB, más memoria adicional para inferencia (KV cache), según la propia model card.
- GPU recomendadas: no disponibles explícitamente; por tamaño, requiere GPUs con al menos 80 GB en BF16 (A100 80 GB, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090). La model card redirige a Nabu-2B para uso local en portátil; no se documentan cuantizaciones GGUF o AWQ para el 27B.
- Opciones de despliegue: `transformers` con el cliente `nabu_lean` (PyTorch) y servidor vLLM (`nabu-lean-serve`) en Linux con GPU NVIDIA; cliente HTTP sin PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nabu-27B | 26,9 mil millones | no disponible | Lean 4 (predicción de tácticas) | Apache 2.0 | Hugging Face, código en GitHub |
| Nabu-2B | no disponible en esta ficha | no disponible | Lean 4 (predicción de tácticas) | no disponible en esta ficha | Hugging Face (misma familia) |
| Qwen/Qwen3.8-27B | no disponible en esta ficha | no disponible | Modelo base generalista | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparados ni de otros modelos de demostración formal en Lean 4 en la información proporcionada.

## Limitaciones y advertencias
- Una sugerencia no es una prueba verificada: la model card advierte que hay que comprobar la demostración completa en Lean contra el enunciado original.
- Las tácticas generadas deben tratarse como código no confiable: se recomienda aislar en sandbox cualquier ejecución automatizada.
- La puntuación (log-probabilidad) ordena movimientos candidatos, pero no indica si Lean aceptará la táctica.
- El cliente con el modelo predice tácticas, pero no incluye el arnés de búsqueda usado en los benchmarks.
- No se documentan sesgos, idiomas soportados, longitud de contexto ni cuantizaciones; cualquier uso en producción debe validar el comportamiento en el dominio concreto.
- Licencia Apache 2.0: permite uso comercial, siempre que se cumplan las condiciones de atribución y se revisen los archivos LICENSE y NOTICE del repositorio.
- El uso directo con Transformers requiere el formato específico (`:::` al final del estado, sin plantilla de chat, `add_special_tokens=False` y parada en el token 248044 o en `:::`); un formato incorrecto degrada la salida.
- El tamaño (53,8 GB de repo) implica descargas largas y verificación de integridad (SHA-256 indicado en la model card).

## Enlaces
- Hugging Face: https://huggingface.co/uncharted-intelligence/Nabu-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Código de inferencia: https://github.com/Uncharted-Intelligence/nabu
- Nabu-2B: https://huggingface.co/uncharted-intelligence/Nabu-2B
- Web del autor: https://www.unchartedintelligence.ai/
- Informe de investigación: https://www.unchartedintelligence.ai/blog/nabu
- Licencia: https://huggingface.co/uncharted-intelligence/Nabu-27B/blob/main/LICENSE
- NOTICE: https://huggingface.co/uncharted-intelligence/Nabu-27B/blob/main/NOTICE
