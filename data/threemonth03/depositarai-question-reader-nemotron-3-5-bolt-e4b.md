# threemonth03/depositarai-question-reader-nemotron-3.5-bolt-e4b

## Resumen
El modelo `depositarai-question-reader-nemotron-3.5-bolt-e4b` es un ajuste fino (fine-tune) del modelo base `NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` de NVIDIA, desarrollado por el autor `threemonth03` para la aplicación de búsqueda de datos abiertos depositar AI. Su función específica es interpretar mensajes de usuarios escritos en chino tradicional o en inglés y devolver un objeto JSON que describe qué pide el mensaje, cuál es su tema y qué papel cumple cada condición detectada previamente por el programa anfitrión.

Se trata de un modelo especializado en comprensión de consultas y seguimiento del estado del diálogo (*dialogue state tracking*) para la búsqueda de datasets en portales de datos abiertos basados en CKAN. El modelo no realiza la extracción de entidades: el programa externo identifica las condiciones (lugares, fechas, formatos) y numera cada una, y el modelo determina su significado dentro de la consulta y del contexto de la página actual.

El modelo tiene 7.518.069.290 parámetros de pesos totales y se distribuye en formato GGUF cuantizado a 4 bits (6,2 GB), lo que permite su ejecución en GPUs de gama de consumo con alrededor de 4 GB de VRAM libre para un contexto de 16.384 tokens. Es relevante dentro del ecosistema de asistentes de búsqueda sobre catálogos de datos abiertos porque ofrece una alternativa local y de baja latencia frente a modelos mayores como gpt-oss 20B para esta tarea concreta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Nemotron 3.5 Bolt E4B, ajustado fino) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens probados (la petición más larga del entrenamiento tuvo 2.115 tokens con su respuesta) |
| Tipos de cuantizacion | GGUF a 4 bits (fichero de 6,2 GB); usa imatrix |
| Idiomas soportados | chino tradicional (zh) e inglés (en) |
| Licencia | apache-2.0-and-openmdw-1.1 (cambios del autor: Apache-2.0; modelo base: OpenMDW-1.1) |
| Formato de pesos | GGUF (con `Modelfile` para Ollama) |

## Arquitectura y entrenamiento
No se proporcionan detalles arquitectónicos internos del modelo base NVIDIA Nemotron 3.5 Bolt E4B en la información disponible; el modelo aquí presentado es un ajuste fino de ese modelo base en BF16. Los datos de entrenamiento disponibles indican que se usó un conjunto de 579 mensajes de ejemplo (339 en inglés y 240 en chino tradicional), con los que se enseñó al modelo a responder con un único objeto JSON que describe la interpretación de la consulta, el tipo de operación y el papel de cada condición.

La particularidad del enfoque es que el modelo no busca ni extrae condiciones: el programa anfitrión las identifica y numera, y el modelo solo interpreta su significado relativo a la consulta en curso. En los ejemplos de la model card se observan respuestas con campos como `topic`, `kind`, `roles` y `limits`, incluyendo operaciones de refinamiento y preguntas sobre un registro concreto de la página. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación en la información disponible. Tampoco se describe ninguna innovación técnica específica más allá del ajuste fino supervisado sobre el modelo base.

## Capacidades
- Comprensión de consultas de búsqueda sobre datos abiertos: interpreta si un mensaje inicia una nueva búsqueda, refina una búsqueda en curso o pregunta sobre un conjunto de datos mostrado.
- Seguimiento del estado del diálogo: mantiene el contexto de la búsqueda activa (tema, período, lugar) y actualiza o conserva cada filtro según el mensaje.
- Clasificación del papel de condiciones: asigna roles como `include`, `from`, `only`, `topic`, `remove`, `keep` o `near`/`exclude` a condiciones previamente detectadas por el programa.
- Respuesta estricta en JSON: genera un único objeto JSON conforme a un esquema (`json_schema` estricto), adecuado para integración programática.
- Bilingüe: chino tradicional e inglés.
- Integración con API compatible con OpenAI y despliegue en Ollama.
- No está orientado a conversación libre ni a respuestas en lenguaje natural.

## Casos de uso
- Búsqueda de datos abiertos en portales CKAN: el modelo interpreta mensajes de usuario sobre catálogos de datos y determina si se trata de un filtro nuevo, un refinamiento o una pregunta sobre un dataset mostrado, integrándose en el flujo de depositar AI.
- Asistente de consulta sobre catálogo de datos: el programa extrae lugares y fechas del mensaje y el modelo asigna su papel (incluir, excluir, ordenar por proximidad) para construir la consulta final al portal.
- Mantenimiento de filtros en diálogos multi-turno: cuando el usuario dice "sin importar el año" o "solo GeoJSON", el modelo decide qué filtro conservar y cuál eliminar, gracias al estado de búsqueda que se le pasa en el prompt.
- Preguntas sobre un resultado concreto: con tres datasets listados en la página, el modelo identifica a cuál se refiere una pregunta del usuario y devuelve el índice del registro junto con la intención detectada.
- Pipeline programático de búsqueda en producción: al devolver siempre un objeto JSON válido y ajustarse a un esquema estricto, encaja en un servicio backend que llama al modelo con temperatura cero y semilla fija para obtener resultados deterministas.
- Asistente para ciudades de Taiwán: el modelo conoce los condados de Taiwán como lugares en sus ejemplos de entrenamiento, adecuado para aplicar la misma lógica de búsqueda a portales de datos regionales de Taiwán.

## Benchmarks y rendimiento
No se han publicado resultados detallados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona una comparación propia ("our test") en la que no se observó que el modelo fuese peor que gpt-oss 20B para esta tarea, y en la que fue mucho más rápido en una tarjeta pequeña. También indica que en una GTX 1080 Ti la mediana de 204 respuestas tardó 0,57 s.

## Requisitos de hardware
- VRAM estimada: unos 4 GB libres de VRAM para un contexto de 16.384 tokens, más unos 3 GB de memoria del sistema.
- GPU recomendadas: tarjetas de gama de consumo (los tests se hicieron con una GTX 1080 Ti); al ser GGUF de 4 bits, cabe en GPUs con 6 GB o más de VRAM.
- Cabe en GPU de consumo: sí, siempre que se disponga de aproximadamente 4 GB de VRAM libres.
- Opciones de despliegue: Ollama (con su `Modelfile`), llama.cpp por ser GGUF, y servidor compatible con la API de OpenAI. No se menciona vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: mediana de 0,57 s por respuesta en una GTX 1080 Ti sobre 204 respuestas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depositarai-question-reader-nemotron-3.5-bolt-e4b | 7.518.069.290 | 16.384 tokens probados | No peor que gpt-oss 20B y mucho más rápido en tarjeta pequeña según la model card | apache-2.0-and-openmdw-1.1 | Hugging Face, GGUF |
| NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (base) | no disponible | no disponible | no disponible | OpenMDW-1.1 | Hugging Face |
| gpt-oss 20B | no disponible en la información | no disponible | Referencia de comparación empleada por el autor | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgo y alcance geográfico: sus ejemplos de entrenamiento solo cubren los condados de Taiwán como lugares; en la model card se advierte de que no se ha probado en otros portales.
- Alucinación: la model card indica que el modelo solo aprendió a responder con un objeto JSON y no a conversar; un uso fuera del esquema o del prompt esperado puede producir respuestas inválidas.
- Restricción de prompt: aprendió una única petición con formato concreto; si se cambian campos, roles o el prompt, la model card recomienda usar el modelo base o entrenar de nuevo.
- No filtra mensajes inseguros: solo uno de los 579 mensajes de entrenamiento intenta romper las reglas; se recomienda usar un filtro de peticiones aparte.
- Longitud de contexto: la petición más larga del entrenamiento tuvo 2.115 tokens con su respuesta; no se probó nada por encima de 16.384 tokens.
- Licencia: las modificaciones del autor están bajo Apache-2.0 y el modelo base bajo OpenMDW-1.1; ambas permiten uso comercial según la model card, pero deben revisarse los términos de cada licencia.
- Parámetro obligatorio: se debe mantener `reasoning_effort="none"`; si se activa el razonamiento, el modelo no lo ha aprendido.
- No está respaldado ni ejecutado por depositar: la propia model card indica que depositar no ejecuta ni respalda el modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/threemonth03/depositarai-question-reader-nemotron-3.5-bolt-e4b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Repositorio depositar AI: https://github.com/ThreeMonth03/depositarAI
- Filtro de peticiones relacionado: https://huggingface.co/threemonth03/depositarai-request-filter-ministral-3-8b
- Enlace de licencia (NOTICE): https://huggingface.co/threemonth03/depositarai-question-reader-nemotron-3.5-bolt-e4b/blob/main/NOTICE
