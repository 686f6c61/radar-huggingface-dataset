# yuanhau/commit-messages

## Resumen

El modelo `yuanhau/commit-messages` es un fine-tune experimental de Salesforce/codet5-base, un encoder-decoder de tipo T5 especializado en generación de texto a partir de texto, desarrollado por el usuario yuanhau para el proyecto hpware. Su tarea concreta es generar mensajes de commit en el estilo informal característico de ese proyecto a partir de un diff de código y contexto histórico del repositorio. No es un asistente conversacional: recibe una entrada estructurada (nombre de repositorio, metadatos del proyecto y diff) y produce un único mensaje de commit.

El modelo cuenta con 222.882.048 parámetros y se distribuye bajo licencia Apache 2.0 en formato safetensors para la librería transformers. Se entrenó mediante ajuste supervisado completo sobre 930 ejemplos retenidos de 62 repositorios públicos de hpware, con 813 ejemplos de entrenamiento y 117 reservados para evaluación. El autor advierte explícitamente de que las salidas pueden ser vagas o inexactas y de que cada sugerencia debe revisarse antes de confirmar el commit.

La relevancia de este modelo es acotada: se trata de un experimento de nicho, con 25 descargas y sin resultados agregados de benchmarks publicados. Resulta útil como ejemplo de fine-tune de CodeT5 para una tarea concreta de ingeniería de software con contexto de repositorio, pero no está pensado como solución general de generación de mensajes de commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, CodeT5-base) |
| Parametros totales | 222.882.048 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible como ventana única; el prompt reserva ~450 tokens para contexto de proyecto y ~1.100 para el diff |
| Tipos de cuantizacion | no disponible (checkpoint FP16 en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Salesforce/codet5-base, un encoder-decoder basado en T5 adaptado a código fuente, con 222.882.048 parámetros. El encoder recibe el nombre del repositorio, contexto del proyecto (README, metadatos de paquete y entradas del directorio raíz) y el diff real de código; el decoder genera un único mensaje de commit. El script `prompt.py` reserva aproximadamente 450 tokens de tokenizer para el contexto de proyecto y 1.100 para el diff, conservando extractos del principio y del final cuando la entrada excede ese tamaño. Los objetivos de entrenamiento son los mensajes de commit originales, truncados a 112 tokens incluidos los tokens especiales.

El entrenamiento consistió en un ajuste supervisado completo con AdamW (learning rate 5e-5, weight decay 0.01), batch de 1 con acumulación de 16, 3 épocas y precisión FP16 con respaldo FP32 ante desbordamiento, sobre una Tesla T4 de Google Colab. Se usaron 930 ejemplos retenidos de 62 repositorios públicos, divididos en 813 de entrenamiento y 117 de evaluación, con filtrado de commits generados por IA, mensajes de bots, merges, boilerplate, lockfiles y cambios binarios. No se aplicó RLHF ni DPO; el autor menciona que un experimento previo con un modelo de texto general (Pythia) colapsó a mensajes genéricos y fue sustituido por este enfoque centrado en código.

## Capacidades

- Generación de mensajes de commit en inglés a partir de un diff y contexto de repositorio.
- Comprensión de cambios de código en múltiples lenguajes presentes en los repositorios de hpware (el modelo base CodeT5 está entrenado sobre código).
- Resumen de cambios de código en una sola frase corta (hasta 112 tokens).
- Sensibilidad al contexto emparejado: la evaluación muestra que la pérdida empeora de 3.9599 a 4.5280 cuando se baraja el contexto de código/proyecto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de visión ni audio.
- Multilingüismo limitado al inglés en la tarea objetivo.

## Casos de uso

- Sugerencia de mensajes de commit en el flujo local de git: el script `infer.py` lee un diff preparado (`git diff --cached`) y el contexto del proyecto para imprimir una propuesta de mensaje antes de confirmar el commit, sin crear el commit automáticamente.
- Estandarización de estilo de commits en un equipo pequeño: al estar ajustado al estilo informal de hpware, puede servir como referencia para proyectos que quieran imitar ese tono en sus mensajes.
- Automatización de changelogs internos: los mensajes generados pueden alimentar un registro de cambios preliminar que luego se revisa manualmente.
- Herramienta educativa sobre fine-tuning de CodeT5: el repositorio incluye scripts de entrenamiento e inferencia y métricas, lo que lo hace útil para estudiar un pipeline completo de ajuste supervisado sobre datos de repositorio.
- Preetiquetado en revisiones de código: puede generar un borrador de descripción de cambio para que el revisor lo corrija, reduciendo el tiempo de redacción en diffs pequeños y bien delimitados.
- Investigación sobre generación de mensajes de commit con contexto de repositorio: sirve como punto de partida reproducible para comparar estrategias de construcción de prompt (contexto de proyecto frente a solo diff).
- Integración en hooks de pre-commit personalizados: dado su tamaño reducido (0,4 GB), puede ejecutarse en local para proponer un mensaje antes de que el desarrollador lo edite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pérdida de tokens sobre el conjunto reservado:

| Checkpoint | Pérdida (held-out) |
|---|---:|
| Base (Salesforce/codet5-base) | 9,9460 |
| Época 1 | 4,1286 |
| Época 2 | 3,9716 |
| Época 3 | 3,9599 |

La evaluación en FP32 con contexto correcto dio 3,9599 y con contexto barajado 4,5280. El autor indica que no se estableció ninguna métrica agregada de precisión ni de estilo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 para los 223 M de parámetros, más el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el propio autor entrenó en una Tesla T4.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (`AutoTokenizer` y `AutoModelForSeq2SeqLM`), con el script `infer.py` incluido; también es compatible con text-generation-inference según los tags, aunque la pipeline declarada es summarization.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuanhau/commit-messages | 222,9 M | ~1.550 tokens de prompt | Mensajes de commit estilo hpware | Apache 2.0 | Hugging Face, 25 descargas |
| Salesforce/codet5-base | 222,9 M | 512 tokens típicos | Code-to-code y code-to-text genérico | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos tipo CodeT5+ o LLM de código de mayor tamaño | no disponible | no disponible | Generación de mensajes de commit general | variable | no disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Las salidas pueden ser vagas, inexactas, repetitivas o estilísticamente distintas del estilo de hpware; el autor recomienda revisar cada sugerencia antes de confirmar el commit.
- El modelo no ve el repositorio completo: los extractos pueden omitir la parte importante de un cambio grande.
- Algunos mensajes de referencia del conjunto de datos son vagos o describen un estado roto, lo que limita la supervisión.
- No se ha demostrado generalización a nivel de repositorio; cambios similares pueden aparecer en distintos repositorios incluso tras la deduplicación exacta.
- El filtrado de atribución a IA se aplica solo al conjunto de fine-tuning, no a los datos de preentrenamiento del modelo base; pueden permanecer mensajes generados por IA sin marcar.
- El idioma de trabajo es únicamente el inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye como experimento sin garantías de calidad.
- El dataset de entrenamiento, los parches de código y el inventario completo de commits no se distribuyen en el repositorio del modelo.
- No hay métricas agregadas de precisión ni de estilo, por lo que no debe usarse como componente crítico en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuanhau/commit-messages
- Modelo base: https://huggingface.co/Salesforce/codet5-base
- Paper de CodeT5 (referencia arXiv del tag): https://arxiv.org/abs/2109.00859
