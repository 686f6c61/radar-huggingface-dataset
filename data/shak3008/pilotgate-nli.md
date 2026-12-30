# shak3008/PilotGate-NLI

## Resumen

PilotGate-NLI es un modelo de clasificación de texto publicado en Hugging Face por el usuario shak3008 el 30 de diciembre de 2026. Los metadatos del Hub indican que emplea la arquitectura ModernBERT, con 149.607.171 parámetros totales y un tamaño de repositorio de 0,6 GB. El sufijo "NLI" sugiere que está orientado a inferencia de relación entre frases (natural language inference), es decir, tareas de clasificación de pares de oraciones para determinar si una frase entraña, contradice o es neutral respecto a otra.

Es relevante como ejemplo de modelo encoder de tamaño medio basado en ModernBERT, un diseño que sustituye RoBERTa en tareas de clasificación y que incorpora contexto extendido y atención optimizada. Sin embargo, la model card del autor es la plantilla autogenerada de Hugging Face sin rellenar: no documenta datos de entrenamiento, proceso de ajuste, idiomas, licencia ni evaluación. Cualquier uso en producción debería ir precedido de una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (según metadatos del Hub) |
| Parametros totales | 149.607.171 (metadatos de pesos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repositorio | 0,6 GB |
| Descargas / Likes | 0 / 0 |

## Arquitectura y entrenamiento

Las etiquetas del Hub apuntan a una arquitectura ModernBERT (encoder transformer con atención lineal y contexto extendido en su diseño base). No obstante, la model card no detalla la arquitectura real del checkpoint, la longitud de contexto efectiva ni la tarea exacta de la cabeza de clasificación configurada.

Tampoco hay información sobre datos de entrenamiento, número de tokens, composición del dataset, proceso de ajuste supervisado, RLHF/DPO ni hiperparámetros. El autor mantiene la plantilla estándar de Hugging Face sin completar. El identificador "NLI" sugiere un ajuste para inferencia de lenguaje natural sobre pares de secuencias, pero esto es una inferencia por nombre y no está documentado por el autor.

## Capacidades

- Clasificación de texto (un texto o pares de textos según la configuracion de la tarea).
- Posible uso para inferencia de lenguaje natural (entailment/contradiction/neutral) por el nombrado "NLI"; no confirmado por el autor.
- Compatible con el pipeline text-classification de transformers.
- Compatible con endpoints de inferencia (etiqueta endpoints_compatible) y con text-embeddings-inference según etiquetas del Hub.
- No se documentan capacidades de generacion, codigo, herramientas, agentes, vision ni audio.

## Casos de uso

- Clasificacion de pares de frases: su uso mas probable dada la denominacion NLI es determinar la relacion entre una hipotesis y una premisa en pipelines de verificacion de afirmaciones.
- Moderacion de contenido: encoder de 150M parametros que puede clasificar textos cortos con baja latencia en servidores sin GPU dedicada.
- Enrutado de tickets de soporte: clasificacion de intenciones y categorias de consultas antes de derivarlas a un modelo generativo mayor.
- Filtrado de datos para preentrenamiento: etiquetar pares de oraciones en corpus de entrenamiento o en tareas de limpieza de datasets.
- Integracion como cabeza de clasificacion en sistemas de recuperacion (reranker): util en pipelines RAG donde se necesita reordenar y clasificar fragmentos recuperados.
- Servicio via text-embeddings-inference: la etiqueta indica compatibilidad con TEI, lo que facilita el despliegue en infraestructura compartida con otros encoders de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en FP32 por el tamano del repo; alrededor de 0,3 GB en FP16/BF16 para los pesos. El pico real dependera de la longitud de secuencia configurada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien ejecutable en CPU para inferencia por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3050, GTX 1660 o superiores; incluso en CPU con latencias aceptables para carga moderada.
- Opciones de despliegue: transformers con `pipeline("text-classification")`, text-embeddings-inference (compatible segun tag), endpoints gestionados de Hugging Face (etiqueta endpoints_compatible). No se documenta conversión a GGUF.
- Latencia y throughput: no disponibles. Al ser un encoder de 150M parametros, en GPU de consumo se esperan latencias del orden de unos pocos milisegundos por ejemplo corto, pero esto es una estimacion general y no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shak3008/PilotGate-NLI | 149,6 M | No disponible | No disponible | Hugging Face |
| Comparable de la familia ModernBERT | No disponible | No disponible | No disponible | No disponible |
| Otros clasificadores NLI tipo MiniLM | No disponible | No disponible | No disponible | No disponible |

No se conocen alternativas comparables verificables a partir de la informacion proporcionada. La model card no referencia papers, repositorios ni demos adicionales más allá de la cita generica a Lacoste et al. (2019) en el bloque de impacto ambiental de la plantilla.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide asumir permisos de uso comercial; es imprescindible contactar con el autor antes de integrarlo en produccion.
- La model card no documenta datos de entrenamiento, idiomas ni evaluacion; existe riesgo significativo de sesgos desconocidos y de rendimiento erratico fuera del dominio de entrenamiento.
- Al ser un modelo de clasificacion, no tiene capacidad generativa ni de razonamiento multi-paso; cualquier expectativa de tool calling o agentes es infundada.
- El identificador "NLI" no va acompanado de etiquetas ni documentacion, por lo que el etiquetado de clases (id2label) y la tarea exacta deben verificarse al cargar el modelo.
- Con 0 descargas y 0 likes y sin revisiones publicas, no hay evidencia externa de calidad o estabilidad.
- El contexto maximo no esta confirmado; ModernBERT admite secuencias largas en su variante base, pero debe validarse en este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shak3008/PilotGate-NLI
- Articulo citado en la plantilla de la model card: https://arxiv.org/abs/1910.09700 (Lacoste et al., 2019, Machine Learning Impact calculator)
- Resto de enlaces del autor (repositorio, paper, demo): no disponibles.
