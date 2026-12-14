# Remek/basal-cortex-1.0-max-compact

## Resumen

Basal-Cortex 1.0 Max Compact es un checkpoint de clasificación de texto desarrollado por Remek, una versión cuantizada a 4 bits del modelo Basal-Cortex 1.0 Max, que a su vez se construye sobre Google gemma-4-12B-it. A diferencia de un modelo generativo convencional, no produce texto libre: recibe un pasaje y un conjunto de opciones (hasta 255) y devuelve una decisión estructurada con probabilidades, lo que lo sitúa en la categoría de modelos de toma de decisiones tipadas (typed decisions).

La arquitectura es un transformer con bucle (looped transformer) de profundidad recurrente: 12 capas de entrada, un núcleo recurrente de 24 capas y 12 capas de salida, manteniendo las 48 capas del modelo denso original. Incorpora un mecanismo de segunda pasada controlado por una compuerta con umbral 0,80 y calibración conforme (conformal prediction) para las probabilidades emitidas.

El checkpoint ocupa 7,49 GiB frente a los 22,81 GiB del original, aproximadamente un tercio del espacio, con una caída de exactitud media del 93,11% al 90,69% en los conjuntos de desarrollo. Es relevante para quienes necesitan decisiones deterministas y calibradas (clasificación de intenciones, enrutado, puntuaciones ordinales) con menor huella de memoria, y funciona sobre el runtime propio basal-engine, no sobre las librerías estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) de profundidad recurrente: 12 capas de entrada + 24 capas de núcleo recurrente + 12 capas de salida (48 capas en total) |
| Parametros totales | 12B denso (según la model card); recuento no verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card menciona presupuesto de tokens configurable, p. ej. 4096 o 12288, sin especificar el máximo) |
| Tipos de cuantizacion | Pesos empaquetados a 4 bits con rotación de Hadamard y escala FP16 compartida por grupo de 32 pesos (4,5 bits por peso empaquetado); primeras y últimas proyecciones densas, compuertas de bucle y adaptadores de segunda pasada en precisión original; etiqueta del repo: 8-bit |
| Idiomas soportados | Inglés (en) y polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,0 GB; checkpoint de 7,49 GiB) |

## Arquitectura y entrenamiento

El modelo parte de gemma-4-12B-it y reorganiza su pila en tres tramos: 12 capas de entrada, un núcleo de 24 capas que se aplica de forma recurrente y 12 capas de salida. Una compuerta con umbral por defecto de 0,80 decide si una consulta requiere una segunda pasada; en ese caso, el núcleo puede reenfocar la atención sobre las posiciones de token más relevantes y el contexto reciente. El runtime divide las operaciones intermedias grandes en bloques para limitar el pico de memoria.

La cuantización aplica una rotación de Hadamard a las proyecciones densas interiores y a la tabla compartida de embedding y lectura, con pesos de 4 bits con signo y una escala FP16 por cada grupo de 32 pesos. Las proyecciones densas primera y última, las compuertas de bucle y los adaptadores de segunda pasada conservan su precisión original. La cabeza de lectura solo puntúa los códigos de opción proporcionados, lo que evita generar texto. La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset; sí indica que las probabilidades se calibran con predicción conforme y que existe un modo `--strict-calibration` en el servidor.

## Capacidades

- Clasificación de opción múltiple con hasta 255 opciones por pregunta, devolviendo una decisión y probabilidades sin generar texto.
- Preguntas de sí/no y puntuaciones ordinales.
- Etiquetado múltiple (multi-label), donde todas las etiquetas deben coincidir para contar como acierto.
- Acciones basadas en coste (cost-based actions), útil para enrutado con penalizaciones.
- Segunda pasada de razonamiento opcional sobre posiciones relevantes del contexto.
- Calibración de confianza mediante predicción conforme (ECE de 1,54 puntos porcentuales en el análisis de 2.400 preguntas de opción).
- Multilingüe limitado a inglés y polaco.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso en el sentido de un agente generativo.

## Casos de uso

- Clasificación de intenciones en atención al cliente: dado un mensaje como "mueve mi entrega del viernes al lunes" y un conjunto de criterios (reprogramar, cancelar, seguir), el modelo devuelve la intención con probabilidad calibrada, tal como muestra el ejemplo de la model card.
- Enrutado de tickets y solicitudes: con hasta 255 opciones, puede asignar categorías y subcategorías en un solo paso, lo que reduce la necesidad de cadenas de clasificadores.
- Moderación y etiquetado multi-etiqueta: permite marcar un contenido con varias etiquetas simultáneas (por ejemplo, categorías de riesgo) y exige coincidencia completa para validar el resultado.
- Puntuación ordinal de calidad: útil para valorar respuestas, reseñas o conversaciones en escalas ordenadas sin generar texto explicativo.
- Decisión con coste en sistemas de automatización: el soporte de acciones basadas en coste permite elegir la acción con menor penalización esperada en pipelines de decisión.
- Clasificación bilingüe inglés-polaco en producción: adecuado para mercados de Europa central y del este donde se mezclan ambos idiomas.
- Evaluación de confianza en flujos críticos: la calibración conforme y el modo `--strict-calibration` permiten fijar umbrales de abstención antes de derivar a revisión humana.

## Benchmarks y rendimiento

| Metrica | Original Max | Max Compact |
|---|---:|---:|
| Tamano del checkpoint | 22,81 GiB | 7,49 GiB |
| Exactitud media (exact match, 3 conjuntos) | 93,11% | 90,69% |
| Tiempo para 400 peticiones | 59,68 s | 59,16 s |
| Short choice (peticiones/s) | 13,59 | 12,45 |
| Wide choice (peticiones/s) | 4,32 | 5,11 |
| Cinco preguntas por petición (peticiones/s) | 4,59 | 4,25 |

La evaluación de exactitud usó 3.789 elementos de desarrollo y 8.722 decisiones, con la media no ponderada de los tres conjuntos. El análisis de calibración sobre 2.400 preguntas de opción arrojó un ECE de 1,54 puntos porcentuales, con confianza media del 89,87% y exactitud del 88,75%. Las pruebas de throughput se ejecutaron en una NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB) con 16 clientes concurrentes y un presupuesto de tokens de 12.288. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 7,49 GiB, por lo que la inferencia requiere al menos esa cantidad más el espacio de activaciones; la model card no publica una cifra de VRAM total.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB) es el entorno probado; se requiere una GPU NVIDIA con soporte BF16.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 16-24 GB de VRAM, aunque no está confirmado en la documentación.
- Despliegue: exclusivamente mediante `basal-engine >= 3.0.6` (servidor `basal-serve`) o la imagen Docker `ghcr.io/rkinas/basal-serve:3.0.6`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Entorno probado: Python 3.12, PyTorch 2.11.0 con CUDA 12.8, Triton 3.6.0 y Transformers 5.17.0, con `PYTORCH_ALLOC_CONF=expandable_segments:True`.
- Throughput: entre 4,25 y 13,59 peticiones por segundo según la carga, con 16 clientes concurrentes en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Basal-Cortex 1.0 Max Compact | 12B denso (cuantizado 4 bits) | No disponible | Clasificación de decisiones tipadas | Apache 2.0 | Hugging Face, runtime basal-engine |
| Basal-Cortex 1.0 Max | 12B denso | No disponible | Clasificación de decisiones tipadas (precisión completa) | Apache 2.0 | Hugging Face, runtime basal-engine |
| Gemma 4 12B IT | 12B | No disponible | Generación de texto instructiva | Términos de Google | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de clasificación de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés y polaco; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No genera texto: no sirve para tareas de resumen, redacción, código ni conversación abierta.
- La exactitud cae unos 2,4 puntos porcentuales respecto al modelo original (90,69% frente a 93,11%), por lo que en aplicaciones sensibles a la precisión conviene evaluar el checkpoint completo.
- La calibración reportada (ECE de 1,54) se limita a preguntas de opción con una única respuesta correcta; las estimaciones individuales en bins de baja confianza son menos precisas.
- Depende de un runtime propietario (`basal-engine`) y de una versión mínima concreta; no es compatible con el ecosistema estándar de Transformers sin ese motor.
- Requiere GPU NVIDIA con BF16; no se documenta soporte para CPU ni para aceleradores no NVIDIA.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en entradas ambiguas o fuera de distribución.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (gemma-4-12B-it) puede arrastrar condiciones adicionales de Google que conviene revisar.
- No se publican datos sobre sesgos demográficos o lingüísticos; se recomienda probar con datos propios antes de desplegar.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Remek/basal-cortex-1.0-max-compact)
- [Modelo base: Basal-Cortex 1.0 Max](https://huggingface.co/Remek/basal-cortex-1.0-max/tree/bfe9c840488f5faba16757440012a66891a6959e)
- [Google gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
- Imagen Docker del servidor: `ghcr.io/rkinas/basal-serve:3.0.6`
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
