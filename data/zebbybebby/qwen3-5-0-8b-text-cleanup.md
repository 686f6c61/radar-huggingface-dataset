# ZebbyBebby/Qwen3.5-0.8B-text-cleanup

## Resumen

ZebbyBebby/Qwen3.5-0.8B-text-cleanup es un modelo de lenguaje de 0,8 miles de millones de parámetros (772.845.888 pesos según los metadatos del Hub) publicado por el usuario ZebbyBebby. Se distribuye en formato GGUF y está etiquetado como compatible con endpoints conversacionales, lo que sugiere que su uso previsto es la limpieza o normalización de texto en flujos conversacionales. El nombre indica que deriva de la familia Qwen3.5 en su variante más pequeña, ajustada específicamente para tareas de limpieza de texto.

La información pública disponible es muy escasa: la model card únicamente declara la licencia MIT y no incluye descripción de la arquitectura, datos de entrenamiento, idiomas ni resultados de evaluación. El repositorio ocupa 0,5 GB, coherente con pesos cuantizados de un modelo de menos de mil millones de parámetros. Con 43 descargas y 1 like, se trata de un modelo de nicho, probablemente un ajuste comunitario experimental.

Su relevancia radica en el caso de uso concreto: un modelo pequeño, de licencia permisiva y desplegable en hardware muy modesto para tareas de post-procesado de texto (corrección, normalización, eliminación de ruido) dentro de pipelines conversacionales. No obstante, la ausencia de documentación técnica obliga a tratarlo con cautela en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere derivación de Qwen3.5, sin confirmar) |
| Parámetros totales | 772.845.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene archivos GGUF; no se detallan los niveles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna del modelo. El identificador sugiere que parte de un modelo base de la familia Qwen3.5 de aproximadamente 0,8B parámetros, pero no se confirma en la model card ni se especifica si se trata de un transformer denso estándar o de otra variante. Tampoco se detalla el proceso de ajuste (fine-tuning supervisado, DPO, RLHF u otros) ni la composición del dataset utilizado para la tarea de limpieza de texto.

Los únicos datos técnicos verificables son el recuento de parámetros (772.845.888), el formato GGUF y el tamaño del repositorio (0,5 GB). Cualquier afirmación sobre innovaciones técnicas, longitud de contexto o datos de entrenamiento sería especulativa y no debe asumirse.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el Hub y compatibilidad con endpoints).
- Limpieza de texto: el nombre del modelo indica que está orientado a normalizar, corregir o depurar texto, aunque no se documenta el formato exacto de entrada/salida.
- No hay evidencia publicada de soporte de tool calling, function calling ni agentes multi-paso.
- No hay evidencia publicada de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el campo de idiomas del Hub está vacío.

## Casos de uso

- Normalización de texto en pipelines de datos: usar el modelo para limpiar entradas de usuario (espacios, puntuación, erratas) antes de pasarlas a un modelo mayor, aprovechando su tamaño reducido para ejecutarse en CPU o GPU de gama baja.
- Post-procesado de salidas conversacionales: depurar respuestas generadas por otro sistema (eliminar artefactos, reformatear listas o corregir mayúsculas) en un paso dedicado con un modelo de 0,8B.
- Preprocesado de corpus para entrenamiento: aplicar limpieza automática a grandes volúmenes de texto en local con GGUF y llama.cpp, sin depender de APIs externas.
- Prototipado de asistentes conversacionales ligeros: desplegar un endpoint conversacional mínimo en entornos con recursos limitados (por ejemplo, un portátil o un contenedor pequeño) gracias a la licencia MIT y al formato GGUF.
- Filtrado de ruido en transcripciones o chats: eliminar muletillas y reformatear diálogos antes de almacenarlos o indexarlos en un sistema de búsqueda.
- Evaluación comparativa de ajustes comunitarios: servir como referencia para medir el efecto de un fine-tuning específico de limpieza frente al modelo base Qwen3.5-0.8B, siempre que se valide con un conjunto de prueba propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 772.845.888 parámetros en GGUF, una cuantización de 4 bits ocuparía aproximadamente 0,4-0,5 GB de pesos; en 8 bits, alrededor de 0,8 GB; en FP16, unos 1,5 GB. Son estimaciones basadas en el recuento de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM debería poder ejecutarlo en cuantización baja (GTX 1650, RTX 3050, RTX 4060, etc.). En GPU de datacenter (A100, H100) funcionaría sin problema, aunque estaría muy infrautilizada.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), servidores compatibles con la API de endpoints del Hub; vLLM y TGI no están confirmados para este artefacto concreto.
- Latencia y throughput: no disponibles. Por el tamaño, se espera una latencia muy baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZebbyBebby/Qwen3.5-0.8B-text-cleanup | 772.845.888 | no disponible | MIT | GGUF | Ajuste comunitario para limpieza de texto; sin benchmarks |
| Qwen3.5-0.8B (base, referencia) | ~0,8B | no disponible en esta ficha | no disponible | no disponible | Modelo base del que probablemente deriva; sin datos verificados aquí |
| Otros ajustes GGUF de <1B para limpieza de texto | variable | variable | variable | GGUF | Categoría poco documentada; no se dispone de comparativas publicadas |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, datos de entrenamiento, idiomas ni evaluación; cualquier uso en producción requiere validación propia.
- Riesgo de alucinación: no evaluado; en tareas de limpieza de texto, un modelo pequeño puede introducir cambios no deseados o inventar contenido al "corregir".
- Idiomas: no declarados; no se puede asumir soporte multilingüe ni siquiera en castellano.
- Contexto: longitud no disponible; no apto para documentos largos sin verificación previa.
- Licencia MIT: permisiva para uso comercial, pero el usuario debe verificar que los pesos derivados cumplan las condiciones del modelo base (si procede de Qwen3.5, revisar su licencia original).
- Reputación del repositorio: 43 descargas y 1 like; sin evidencia de mantenimiento ni de comunidad que lo respalde.
- Cuantizaciones: no se especifican los niveles GGUF incluidos; comprobar los archivos del repo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ZebbyBebby/Qwen3.5-0.8B-text-cleanup
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
