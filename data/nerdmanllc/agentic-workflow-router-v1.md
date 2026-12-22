# NerdManLLC/agentic-workflow-router-v1

## Resumen

`agentic-workflow-router-v1` es un clasificador de texto de cinco clases obtenido mediante fine-tuning de DistilBERT (`distilbert-base-uncased`) por NerdMan LLC, una consultora de IA y flujos agénticos con sede en Milwaukee. Su tarea no es generar texto, sino clasificar una petición empresarial redactada en inglés y predecir cuál de cinco patrones de arquitectura de IA encaja mejor: RAG sobre base de conocimiento, uso de herramientas agéntico, automatización determinista, modelo especialista ajustado o flujo con aprobación humana.

El modelo tiene aproximadamente 66,96 millones de parámetros, una ventana de contexto de 512 tokens heredada de DistilBERT y un tamaño de repositorio de 0,3 GB. Su relevancia práctica reside en el coste de inferencia: al ser un transformer encoder destilado, puede ejecutarse en CPU en milisegundos, lo que lo convierte en una pieza de triaje previa a sistemas más grandes y caros, como un enrutador de bajo coste en pipelines de diseño de soluciones o formularios de admisión de proyectos.

Se distribuye en formato safetensors bajo licencia Apache-2.0, solo en inglés, y está entrenado sobre un conjunto sintético propio de 370 peticiones empresariales repartidas entre finanzas, sanidad, seguros, manufactura, logística, retail, legal, administración pública y educación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilación de BERT-base, 6 capas) |
| Parametros totales | 66.957.317 (~67 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT); entrenamiento con max_length 128 |
| Tipos de cuantizacion | No disponible en la model card; al ser un modelo de 67 M puede ejecutarse en fp32 en CPU, y admite cuantización estándar de PyTorch/ONNX no documentada por el autor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Otros metadatos: pipeline `text-classification`, etiquetado de un solo valor entre 5 clases, autor Anthony Horton (CEO de NerdMan LLC), contacto hello@nerdmanai.com, repo de 0,3 GB, 0 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es un fine-tune de `distilbert/distilbert-base-uncased`, un encoder de 6 capas y ~67 M de parámetros obtenido por destilación de BERT-base. Se le añade una cabeza de clasificación de secuencia con 5 etiquetas: `rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist` y `human_in_the_loop`. No hay decodificador, ni modo de razonamiento, ni capacidades generativas: la salida es una distribución de probabilidad sobre las cinco clases.

El entrenamiento se realizó sobre un dataset sintético propio de NerdMan LLC, `nerdmanai/enterprise-agentic-eval-suite`, con 370 peticiones empresariales distintas (74 por clase). El split es estratificado 70/15/15 (259 train, 55 validación, 56 test) con semilla 42. Los controles de fuga reportados indican solapamiento exacto nulo entre particiones y una similitud coseno TF-IDF máxima de 0,41 entre dos ejemplos cualesquiera. Hiperparámetros: 6 épocas, batch size 16, learning rate 3e-5, longitud máxima 128 y entrenamiento en CPU. El checkpoint final se seleccionó por macro-F1 de validación (época 4 de 6). No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de texto en inglés en cinco clases de arquitectura de IA empresarial, con salida de puntuaciones para todas las clases (`top_k=None`).
- Detección implícita de señales como "citar una fuente" (RAG), "llamar a varias APIs" (agéntico), "ejecución programada" (automatización), "clasificación masiva" (especialista) o "requiere aprobación" (human-in-the-loop).
- Ejecución en CPU con latencia de milisegundos, apta para triaje de alto volumen.
- Integración directa con `transformers` (`pipeline("text-classification")`) y compatibilidad declarada con text-embeddings-inference y endpoints.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Triaje de preventa y descubrimiento: clasificar automáticamente las solicitudes entrantes de clientes antes de un taller de arquitectura, para asignar cada una al equipo o plantilla de solución adecuada (RAG, agente, automatización, especialista o flujo con aprobación).
- Enrutador de bajo coste en pipelines agénticos: colocar el clasificador delante de un sistema mayor para decidir qué rama de arquitectura activar, evitando invocar modelos generativos caros cuando la petición es claramente de automatización determinista o de clasificación masiva.
- Formularios de admisión de proyectos internos: etiquetar solicitudes de empleados o departamentos con el patrón recomendado y priorizar las que requieren revisión humana (`human_in_the_loop`).
- Clasificación de casos de uso para consultoría: generar un inventario etiquetado de peticiones de IA de una organización y estimar la distribución de patrones antes de dimensionar presupuesto o infraestructura.
- Filtrado previo en mesas de ayuda de IA: separar peticiones que piden una respuesta documentada (RAG) de las que piden una acción sobre sistemas (agéntico) o una ejecución programada (automatización).
- Docencia y formación técnica: usar las predicciones y puntuaciones como ejemplo didáctico para explicar las diferencias entre RAG, agentes, automatización, fine-tuning y human-in-the-loop con casos reales de negocio.
- Etiquetado asistido de datasets: preanotar peticiones empresariales antes de una revisión humana, acelerando la construcción de corpus de evaluación propios.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el split de test estrictamente reservado (56 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9821 (55/56) |
| Macro-F1 | 0,9826 |

Desglose por clase:

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| `rag_knowledge_base` | 1,0000 | 0,9167 | 0,9565 | 12 |
| `agentic_tool_use` | 1,0000 | 1,0000 | 1,0000 | 11 |
| `workflow_automation` | 1,0000 | 1,0000 | 1,0000 | 11 |
| `fine_tuned_specialist` | 0,9167 | 1,0000 | 0,9565 | 11 |
| `human_in_the_loop` | 1,0000 | 1,0000 | 1,0000 | 11 |

El único error del test fue una petición de tipo RAG ("a tool that answers 'what does our SLA say about uptime credits' using the signed SLA documents") clasificada como `fine_tuned_specialist`. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~0,27 GB en fp32 para los ~67 M de parámetros; ~0,13 GB en fp16. Cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso un portátil sin GPU es suficiente.
- Cabe en GPU consumer: sí, en todas las actuales y en la mayoría de las antiguas con más de 1 GB de memoria.
- Opciones de despliegue: `transformers` con pipeline de text-classification, text-embeddings-inference (compatibilidad declarada), endpoints de Hugging Face, exportación a ONNX o TorchScript para inferencia en CPU, y servidores ligeros tipo FastAPI o BentoML.
- Latencia y throughput estimados: no disponibles de forma explícita; el autor afirma "milisegundos en CPU", coherente con un encoder de 6 capas y secuencias de hasta 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| `agentic-workflow-router-v1` | ~67 M | 512 tokens | Clasificación 5 clases (enrutado de arquitectura IA) | Apache-2.0 | Fine-tune de DistilBERT, entrenado en 370 ejemplos sintéticos |
| `distilbert-base-uncased` | ~67 M | 512 tokens | Clasificación general / MLM | Apache-2.0 | Modelo base sin fine-tune; no predice patrones de arquitectura |
| `roberta-base` | ~125 M | 512 tokens | Clasificación general / MLM | MIT | Más parámetros y mejor rendimiento general, pero sin la cabeza de 5 clases específica |
| `bert-base-uncased` | ~110 M | 512 tokens | Clasificación general / MLM | Apache-2.0 | Base más grande; mayor coste de inferencia sin ventaja en esta tarea concreta |

No se dispone de comparaciones publicadas con otros enrutadores de arquitectura de IA, por lo que la comparativa se limita a los modelos base de la familia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos propios de 370 ejemplos: el rendimiento en peticiones reales de clientes, con jerga, abreviaturas o dominios no representados, puede degradarse notablemente respecto al 0,98 reportado.
- Solo inglés: cualquier petición en castellano u otro idioma debe traducirse antes de la inferencia o el modelo fallará.
- Ventana de contexto de 512 tokens (y 128 durante el entrenamiento): las peticiones largas o con mucho contexto adjunto deben truncarse o resumirse.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto), pero existe riesgo de clasificación errónea en fronteras entre clases, como demuestra el único error del test (RAG confundido con especialista).
- La etiqueta `fine_tuned_specialist` puede absorber peticiones ambiguas que en realidad encajan en otras categorías; conviene revisar manualmente los casos con puntuaciones cercanas.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y avisos de licencia; no impone restricciones adicionales.
- Al ser un modelo de clasificación de 5 clases fijas, no puede extenderse a nuevas categorías sin reentrenamiento.
- El modelo no proporciona explicaciones de sus decisiones; las puntuaciones de softmax no deben interpretarse como calibración perfecta.
- El autor es una consultora pequeña; no hay garantía de mantenimiento continuado ni de soporte comunitario (0 descargas, 1 like en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NerdManLLC/agentic-workflow-router-v1
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/nerdmanai/enterprise-agentic-eval-suite
- Fichero de evaluación: https://huggingface.co/NerdManLLC/agentic-workflow-router-v1/blob/main/eval_results.json
- Directorio de datos: https://huggingface.co/NerdManLLC/agentic-workflow-router-v1/tree/main/data
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: hello@nerdmanai.com
