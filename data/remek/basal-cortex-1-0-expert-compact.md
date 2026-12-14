# Remek/basal-cortex-1.0-expert-compact

## Resumen

Basal-Cortex 1.0 Expert Compact es un modelo de clasificación de texto desarrollado por Remek, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la edición cuantizada a 4 bits del checkpoint Basal-Cortex 1.0 Expert, que a su vez se construye sobre Google gemma-4-26B-A4B-it. Su función no es generar texto, sino puntuar preguntas estructuradas: recibe un pasaje y un conjunto de opciones y devuelve una decisión con probabilidades asociadas. Admite hasta 255 alternativas, preguntas de sí/no, escalas ordinales, etiquetas múltiples y acciones con coste.

La arquitectura combina una base tipo transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos, organizada en seis capas de entrada, un núcleo recurrente de 18 capas y seis capas de salida (looped transformer con profundidad recurrente). El checkpoint ocupa 13,70 GiB frente a los 47,31 GiB del modelo original, manteniendo los 128 expertos por capa y seleccionando ocho por token. Está pensado para entornos de producción que necesitan decisiones tipadas y calibradas con baja latencia, en inglés y polaco.

Su relevancia actual radica en dos factores: la compresión agresiva a 4 bits con pérdida limitada de precisión (95,21% a 93,48% de exact match medio) y una mejora sustancial de throughput (28,53 s frente a 61,94 s para 400 peticiones). Además, incorpora calibración conformal y un error de calibración esperado (ECE) de 1,87 puntos porcentuales, lo que lo hace atractivo para sistemas de decisión automatizada donde la confianza de la predicción importa tanto como la predicción misma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con mezcla de expertos (MoE), basada en gemma4_text; 6 capas de entrada, núcleo recurrente de 18 capas y 6 capas de salida |
| Parametros totales | 26B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 4B (A4B, ocho expertos de 128 por token) |
| Longitud de contexto | no disponible (el runtime usa un presupuesto de tokens configurable, p. ej. `BASAL_TOKEN_BUDGET=4096` o 12.288 en las pruebas) |
| Tipos de cuantizacion | INT4 empaquetado (4,5 bits por peso empaquetado), con rotación de Hadamard y escala FP16 compartida por grupo de 32 pesos; capas densas internas y tabla de embedding/readout en 4 bits con signo; primeras y últimas proyecciones densas, puertas de bucle y adaptadores de segunda pasada en precisión original |
| Idiomas soportados | Inglés (en) y polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 13,70 GiB con `SHA256SUMS`), librería `basal` / `basal-engine` |

## Arquitectura y entrenamiento

El modelo sigue un diseño de transformer recurrente (looped transformer) con profundidad recurrente: seis capas de entrada, un núcleo de 18 capas que puede ejecutarse dos veces y seis capas de salida, con una puerta de umbral por defecto de 0,88 que decide si se activa la segunda pasada. La base es un MoE con 128 expertos por capa, de los cuales el router selecciona ocho por token, lo que da lugar a 4B parámetros activos sobre 26B totales. Las proyecciones de expertos se mantienen empaquetadas en INT4 y el runtime las lee directamente en GPU mediante kernels Triton agrupados que evitan padding y acotan las activaciones intermedias a 4.096 filas de entrada.

La cuantización combina una rotación de Hadamard con pesos de 4 bits con signo y una escala FP16 compartida por cada grupo de 32 pesos, lo que resulta en 4,5 bits por peso empaquetado. Las primeras y últimas proyecciones densas, las puertas de bucle y los adaptadores de segunda pasada conservan su precisión original. El readout puntúa únicamente los códigos de opción proporcionados, lo que evita generar texto libre. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Clasificación de texto estructurada: devuelve una decisión y probabilidades para preguntas de opción múltiple (hasta 255 opciones), sí/no, escalas ordinales, etiquetas múltiples y acciones con coste.
- Decisiones tipadas (typed decisions): la salida se ajusta a criterios predefinidos por el usuario, sin generación de texto libre.
- Calibración conformal: modo `--strict-calibration` que ajusta las probabilidades servidas.
- Razonamiento multi-paso mediante el núcleo recurrente de profundidad variable (una o dos pasadas).
- Capacidades multilingües limitadas a inglés y polaco.
- No soporta tool calling ni function calling en el sentido habitual de los LLM generativos; su interfaz es una API de puntuación (`/v1/systemone`).
- No se documentan capacidades de visión, audio ni modo thinking explícito.
- Soporte de etiquetas múltiples con criterio estricto: todas las etiquetas deben coincidir para contar como acierto.

## Casos de uso

- Clasificación de intenciones en atención al cliente: el modelo recibe el mensaje del usuario y un conjunto de criterios (reprogramar, cancelar, rastrear) y devuelve la intención con probabilidad, como muestra el ejemplo de la model card. Es adecuado por su baja latencia y su calibración.
- Enrutamiento de tickets y colas de soporte: con hasta 255 opciones, puede asignar cada solicitud a una categoría o equipo concreto sin generar texto, integrándose en un pipeline de gestión de incidencias.
- Moderación de contenido con etiquetas múltiples: permite marcar un pasaje con varias etiquetas simultáneas (por ejemplo, spam, ofensivo, legítimo) y exige coincidencia exacta para considerar correcta la predicción.
- Puntuación ordinal en encuestas o evaluaciones: admite escalas ordinales, útil para convertir respuestas abiertas en puntuaciones numéricas calibradas.
- Decisión con coste en sistemas de agentes: las acciones con coste permiten seleccionar la opción de menor coste esperado entre alternativas, adecuado para políticas de decisión automatizada.
- Filtrado y triaje en pipelines de datos en inglés y polaco: clasificación rápida de documentos o pasajes antes de pasarlos a un modelo generativo más costoso, aprovechando su throughput (24,90 req/s en cargas de elección corta).
- Verificación de respuestas en sistemas RAG: dado un pasaje recuperado y una pregunta de sí/no, el modelo puede validar si el contexto responde a la consulta antes de generar una respuesta.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el checkpoint original con la edición Compact sobre 3.789 ítems de desarrollo (8.722 decisiones), con exact match medio no ponderado sobre tres conjuntos:

| Metrica | Expert original | Expert Compact |
|---|---:|---:|
| Tamano del checkpoint | 47,31 GiB | 13,70 GiB |
| Exact match medio | 95,21% | 93,48% |
| Tiempo para 400 peticiones | 61,94 s | 28,53 s |

Calibración (solo preguntas de elección, 2.400 preguntas de desarrollo):

| Metrica | Valor |
|---|---:|
| ECE (expected calibration error) | 1,87 pp |
| Confianza media | 93,67% |
| Precision | 95,54% |

Throughput en una NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB), 16 clientes concurrentes, presupuesto de tokens 12.288, modo fast:

| Carga de trabajo | Expert original (req/s) | Expert Compact (req/s) |
|---|---:|---:|
| Elección corta | 9,32 | 24,90 |
| Elección amplia | no disponible en el extracto | no disponible en el extracto |
| Cinco preguntas por petición | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 13,70 GiB; se recomienda al menos 24 GB de VRAM para margen de activaciones y kernels, aunque no se especifica un mínimo oficial.
- GPU recomendadas: NVIDIA con soporte BF16; las pruebas se realizaron en una RTX PRO 6000 Blackwell Max-Q de 96 GB. No se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: probablemente cabe en GPUs consumer con 24 GB o más (RTX 3090, RTX 4090) dado el tamaño del checkpoint, pero no hay confirmación oficial.
- Sistema operativo: Linux con Python 3.12, PyTorch 2.11.0 con CUDA 12.8, Triton 3.6.0 y Transformers 5.17.0 (entorno probado).
- Opciones de despliegue: `basal-serve` (versión >= 3.0.6) o la imagen Docker `ghcr.io/rkinas/basal-serve:3.0.6`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24,90 req/s en elección corta y 28,53 s para 400 peticiones con 16 clientes concurrentes en la configuración probada.
- Variables de entorno relevantes: `PYTORCH_ALLOC_CONF=expandable_segments:True` y `BASAL_TOKEN_BUDGET` (4.096 por defecto en el ejemplo, 12.288 en las pruebas de throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Basal-Cortex 1.0 Expert Compact | 26B totales / 4B activos | no disponible | Apache 2.0 | Hugging Face, librería `basal` | Cuantizado INT4, 13,70 GiB, ECE 1,87 pp |
| Basal-Cortex 1.0 Expert (original) | 26B totales / 4B activos | no disponible | Apache 2.0 | Hugging Face | 47,31 GiB, exact match 95,21%, 61,94 s para 400 peticiones |
| Google gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | no disponible | Hugging Face | Modelo base generativo sobre el que se construye; no es un clasificador especializado |

No se dispone de información sobre otros clasificadores especializados comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo admite inglés y polaco; no se documenta soporte para castellano ni otros idiomas.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento conversacional; su uso está restringido a puntuación de opciones.
- El recuento de parámetros (26B totales, 4B activos) proviene del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La evaluación se realizó sobre conjuntos de desarrollo propios, no sobre benchmarks públicos estándar; el rendimiento en dominios distintos puede diferir.
- El ECE de 1,87 pp corresponde únicamente a preguntas de elección con una sola respuesta correcta; la calibración en otros tipos de pregunta no está documentada.
- La mayoría de las predicciones se concentran en el bin de mayor confianza, por lo que las estimaciones individuales con baja confianza son menos precisas.
- Requiere `basal-engine >= 3.0.6` y un entorno Linux con GPU NVIDIA compatible con BF16; no se documenta soporte para otros runtimes.
- El checkpoint se publicó con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el modelo base (gemma-4-26B-A4B-it) puede tener condiciones adicionales que conviene revisar antes de un uso comercial.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración excesiva: confianzas altas no garantizan corrección en dominios fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-expert-compact
- Modelo base (Expert original): https://huggingface.co/Remek/basal-cortex-1.0-expert/tree/8758a3024c90899e1ef397982ea91a48e4757d0b
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Imagen Docker: ghcr.io/rkinas/basal-serve:3.0.6
- Los resultados de búsqueda web no contienen enlaces relevantes al modelo (solo referencias al cosmonauta Vladimír Remek y al término «remek» en wikcionario).
