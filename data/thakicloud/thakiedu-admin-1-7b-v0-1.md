# ThakiCloud/ThakiEdu-Admin-1.7B-v0.1

## Resumen

ThakiEdu-Admin-1.7B-v0.1 es un adaptador LoRA de tipo research preview publicado por ThakiCloud sobre el modelo base Qwen/Qwen3-1.7B. Su función es muy concreta: transformar una petición de administración escolar en coreano en una única línea de JSON con formato de llamada a herramienta (`{"tool": ..., "args": {...}}`). No es un modelo de propósito general, sino un especialista en enrutamiento de tool calling dentro del dominio de gestión escolar coreana.

El adaptador se entrenó exclusivamente con respuestas generadas por un profesor autoalojado de 27B (Qwen3.8-27B) que superaron una verificación determinista estricta (nombre de herramienta exacto, claves de argumento y valores de argumento idénticos). El conjunto de entrenamiento final contiene 2.405 filas, con solapamiento cero respecto a los conjuntos de evaluación sellado e independiente.

La relevancia del modelo reside en su relación tamaño/rendimiento: con solo 1.7B parámetros y un adaptador LoRA de rango 16, supera a su profesor de 27B sin adaptador en las métricas publicadas (0.820 frente a 0.685 en strict accuracy sobre el conjunto sellado). La licencia es Apache-2.0, aunque parte de los datos de entrenamiento provienen de AI-Hub con restricciones de redistribución que el autor declara no reproducir en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=16, α=32, dropout 0.05, todos los módulos lineales) |
| Parametros totales | 1.7B (modelo base Qwen3-1.7B); el adaptador LoRA añade un conjunto reducido de pesos adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); la ventana nativa del base Qwen3-1.7B no se especifica en la información disponible |
| Tipos de cuantizacion | no disponible (el autor reporta pesos fusionados en bf16 para evaluación con vLLM; no se listan cuantizaciones publicadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio ocupa 0.1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen/Qwen3-1.7B (revisión `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, licencia Apache-2.0). La configuración del adaptador es r=16, α=32, dropout 0.05, aplicado a todos los módulos lineales, con learning rate 2e-4, scheduler coseno, 30 pasos de warmup, 600 pasos totales, batch efectivo de 16 y longitud máxima de 4.096 tokens. La semilla del checkpoint liberado es 20261128.

El entrenamiento se basa en destilación desde un profesor de 27B (Qwen3.8-27B) con verificación determinista: solo se conservaron las respuestas del profesor que pasaron comprobación de esquema y coincidencia estricta. El conjunto final tiene 2.405 filas, de las cuales 505 toman el contexto de petición del dataset AI-Hub de comprensión lectora de documentos administrativos. El solapamiento con los conjuntos de evaluación sellado e independiente es cero según comprobación de hash normalizado, y las familias de tareas no vistas y las herramientas no vistas de los conjuntos de evaluación no tienen ninguna fila de entrenamiento. El entrenamiento y la evaluación se realizaron con `enable_thinking=False` y decodificación greedy; solo se entrenó el formato con lista de herramientas (nombre, descripción y claves de argumento) en el prompt.

## Capacidades

- Generación de llamadas a herramienta en formato JSON de una línea (`{"tool": ..., "args": {...}}`) a partir de una petición en coreano y una lista de herramientas con sus argumentos.
- Enrutamiento de intención: selecciona la herramienta correcta entre las disponibles en el prompt.
- Extracción y copia fiel de valores de argumento desde la petición del usuario (identificadores de estudiante, títulos de libro, nombres de club, fechas, lugares).
- Generalización a familias de tareas no vistas en entrenamiento (1.0 de tool-call accuracy en las 66 muestras selladas de familias no vistas).
- Generalización a herramientas no vistas en entrenamiento (1.0 en las 240 muestras independientes con herramientas no vistas).
- Tool calling y function calling en el sentido estricto de emitir la estructura de llamada; no ejecuta las herramientas.
- Capacidades multilingües: únicamente coreano; no se reporta soporte de otros idiomas.
- No se reportan capacidades de visión, audio, matemáticas avanzadas, razonamiento multi-paso ni modo de pensamiento (el entrenamiento usa `enable_thinking=False`).

## Casos de uso

- Automatización de la consulta de préstamos bibliotecarios: el modelo recibe la petición del alumno y la lista de herramientas del sistema escolar y emite la llamada `library_loan_query` con `student_id` y `book_title` extraídos literalmente, lista para validar y ejecutar contra la base de datos de la biblioteca.
- Registro de clubes escolares: convierte una solicitud como "apúntame al club de ajedrez este semestre" en una llamada `club_register` con `student_id`, `club_name` y `semester`, lo que permite construir un chatbot de secretaría que no necesita comprender lenguaje natural en el backend.
- Gestión de objetos perdidos: transforma descripciones de objetos perdidos en llamadas `lost_item_report` con `place`, `item` y `date`, adecuado para portales de conserjería donde el estudiante describe el objeto en lenguaje libre.
- Capa de enrutamiento en asistentes conversacionales escolares: dado que el modelo solo emite JSON de una línea, puede actuar como primer eslabón de un pipeline de agentes, decidiendo qué herramienta invocar antes de que un modelo mayor redacte la respuesta al usuario.
- Prototipado rápido en entornos con hardware limitado: al ser un adaptador de 1.7B en bf16, cabe en GPUs de consumo y permite iterar sobre catálogos de herramientas y prompts sin infraestructura dedicada.
- Investigación sobre destilación verificada: el par (profesor 27B, estudiante 1.7B) con verificación determinista y pre-registro de métricas sirve como caso de estudio reproducible para evaluar hasta qué punto un modelo pequeño puede igualar el formato y la fidelidad de un profesor grande.
- Filtrado y prevalidación de peticiones administrativas: el JSON emitido puede validarse contra un esquema antes de llegar al sistema real, de modo que las peticiones mal formadas se rechacen o se redirijan a un humano.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados con vLLM en modo greedy y puntuación determinista. El conjunto sellado tiene 400 elementos; el independiente, 480.

| Metrica | Liberado (s28) | Media 3 semillas | 27B A0 (sin adaptador) | 27B A3 (no liberado) |
|---|---|---|---|---|
| Tool-call accuracy sellado (400) | 0.9975 | 0.9958 | 0.9125 | 1.0 |
| Sellado, familias no vistas (66) | 1.0 | 1.0 | 0.7727 | 1.0 |
| Strict sellado | 0.820 | 0.8108 | 0.685 | 0.9075 |
| Strict sellado, familia no vista (66) | 0.7879 | no disponible | 0.7424 | 0.7879 |
| Tool-call conjunto independiente (480) | 1.0 | no disponible | 0.5708 | 1.0 |
| Conjunto independiente, herramientas no vistas (240) | 1.0 | 1.0 | 0.5583 | 1.0 |
| Strict conjunto independiente (480) | 0.9792 | 0.9834 | 0.5667 | 1.0 |

El límite inferior del intervalo de confianza del 95% por bootstrap emparejado de la tool-call accuracy sellada frente a A0 es +0.0568 para el checkpoint liberado, positivo en las tres semillas. Las seis puertas pre-registradas se superaron. El autor advierte que gran parte de la ventaja del 1.7B sobre el 27B A0 se debe a que el modelo está entrenado en este formato concreto y no a una mejor comprensión de las tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, el modelo base de 1.7B requiere aproximadamente 3.4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para secuencias de hasta 4.096 tokens. Cuantizado a 8 bits bajaría a unos 2 GB y a 4 bits a alrededor de 1.2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; RTX 3060, RTX 4060, RTX 4070, RTX 4090, L4, A10, A100 y H100 son válidas. Para despliegue en producción con vLLM se recomienda A10 o superior por throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores, siempre que se use el adaptador sobre el base en bf16 o cuantizado.
- Opciones de despliegue: vLLM (usado por el autor para la evaluación con pesos fusionados en bf16), transformers con PEFT, llama.cpp u Ollama si se fusionan y convierten los pesos a GGUF, y TGI con soporte de adaptadores LoRA. El repositorio incluye `examples/infer_peft.py`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool-call estricto (sellado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-Admin-1.7B-v0.1 | 1.7B + LoRA | 4.096 (entrenamiento) | 0.820 | Apache-2.0 | Público en Hugging Face |
| Qwen3.8-27B (A0, referencia) | 27B | no disponible | 0.685 | no disponible | Referencia interna del autor |
| Qwen3.8-27B + LoRA A3 | 27B + LoRA | no disponible | 0.9075 | no disponible | No liberado |
| Qwen3-1.7B base | 1.7B | no disponible | no disponible | Apache-2.0 | Público en Hugging Face |

La comparación significativa es con el modelo base sin adaptador: el adaptador mejora la adherencia al esquema `{tool, args}` de forma sustancial, pero no se publican métricas del base sin adaptador en la información disponible. Frente al profesor de 27B, el adaptador gana en formato y fidelidad de copia, pero pierde frente a un LoRA de 27B entrenado con la misma familia de datos.

## Limitaciones y advertencias

- Es un research preview: las cifras provienen de un conjunto sellado interno y de un conjunto determinista independiente, no de integración con un sistema escolar real.
- El conjunto independiente se construyó con plantillas deterministas sin LLM y la mayoría de peticiones incluyen los valores de argumento literalmente, por lo que mide sobre todo cumplimiento de formato y copia fiel; la normalización difícil de valores (fechas, códigos) se refleja mejor en el strict sellado de 0.82.
- Debilidad residual: errores de normalización de valores de argumento, como orden de fechas o notación de códigos, que explican la diferencia entre 0.9975 de tool-call y 0.820 de strict.
- Solo se entrenó el formato con lista de herramientas en el prompt y con `enable_thinking=False`; otros formatos de prompt o el modo de pensamiento pueden degradar el rendimiento.
- El modelo no ejecuta herramientas ni comprueba permisos: el JSON debe parsearse y validarse contra un esquema antes de cualquier ejecución, y las llamadas reales son responsabilidad del llamador.
- Idioma: únicamente coreano; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Riesgo de alucinación: puede inventar nombres de herramienta o claves de argumento si la lista del prompt es ambigua o incompleta; la validación de esquema es obligatoria.
- Licencia Apache-2.0 para los pesos, pero 505 de las 2.405 filas de entrenamiento usan contexto del dataset AI-Hub, cuyos términos prohíben la redistribución y limitan el uso interno al solicitante. El repositorio declara no contener datos originales ni reprocesados de AI-Hub, solo pesos entrenados y métricas agregadas; conviene revisar los términos de AI-Hub antes de un uso comercial derivado.
- Sin datos publicados sobre sesgos demográficos, latencia, throughput ni comportamiento fuera del dominio de administración escolar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1
- Model card en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1/blob/main/MODEL_CARD.ko.md
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Ejemplo de inferencia con PEFT: https://huggingface.co/ThakiCloud/ThakiEdu-Admin-1.7B-v0.1/blob/main/examples/infer_peft.py
- Dataset AI-Hub (términos de uso): https://www.aihub.or.kr
