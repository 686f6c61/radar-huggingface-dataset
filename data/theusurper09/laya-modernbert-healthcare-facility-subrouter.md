# TheUsurper09/laya-modernbert-healthcare-facility-subrouter

## Resumen

Laya-modernbert-healthcare-facility-subrouter es un modelo de clasificación de texto publicado en Hugging Face por el usuario TheUsurper09. Se trata de un ajuste fino de la familia ModernBERT, una arquitectura de encoder transformer presentada por Answer.AI y LightOn en diciembre de 2024 como sucesora moderna de BERT, con atención rotatoria, contexto extendido y entrenamiento sobre billones de tokens. El modelo tiene 149.606.402 parámetros totales y un repositorio de 0,6 GB en formato safetensors, lo que encaja con la variante base de ModernBERT.

Por el nombre del identificador, el modelo parece estar especializado en una tarea de enrutamiento o clasificación dentro del dominio sanitario (healthcare facility subrouter), es decir, decidir a qué subcomponente o categoría derivar una consulta relacionada con instalaciones sanitarias. Sin embargo, la model card está generada automáticamente y no contiene ninguna descripción funcional, datos de entrenamiento ni métricas, por lo que la mayor parte de las especificaciones no están disponibles.

El modelo es relevante únicamente como pieza de infraestructura para pipelines de clasificación y enrutamiento de bajo coste, no como modelo generativo. Su interés práctico depende de validar empíricamente su comportamiento, ya que no hay documentación del autor, cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, según el identificador del modelo; detalles no disponibles) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta hasta 8.192 tokens en su configuración original; el valor efectivo de este ajuste no está documentado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a int8/fp16 posible vía herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El identificador y la etiqueta `modernbert` indican que el modelo parte de un checkpoint ModernBERT. Esta arquitectura sustituye la atención tradicional por atención rotatoria (RoPE) con interpolación de posiciones, usa capas de normalización previas y una implementación de FlashAttention, y fue entrenada con un objetivo de enmascaramiento de tokens (masked language modeling) sobre datos web, código y texto científico. El tamaño de 149,6 millones de parámetros es coherente con la variante base de la familia.

No hay información sobre el proceso de ajuste fino: ni el dataset utilizado, ni el número de épocas, ni si se aplicó entrenamiento supervisado con etiquetas de enrutamiento sanitario. La model card no documenta hiperparámetros, composición del corpus ni evaluación. Tampoco se indica si el ajuste se hizo con la cabeza de clasificación estándar de ModernBERT o con una cabeza personalizada para la tarea de subrouter.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado a asignar una etiqueta a una entrada de texto.
- Enrutamiento por dominio: por el nombre, se espera que clasifique consultas sanitarias y las derive a un subcomponente concreto; esta función no está documentada ni verificada.
- Extracción de embeddings: la etiqueta `text-embeddings-inference` sugiere compatibilidad con despliegue como modelo de embeddings, aunque no se especifica la dimensionalidad de salida.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; al ser un encoder de clasificación, estas capacidades no aplican.
- Multilingüismo: no disponible.

## Casos de uso

- Triaje de consultas sanitarias: clasificar mensajes entrantes de pacientes o profesionales y derivarlos al servicio o instalación adecuada dentro de un sistema de atención. El modelo es ligero (0,6 GB) y adecuado para latencias bajas en producción.
- Enrutamiento en asistentes conversacionales sanitarios: actuar como subrouter que decide qué módulo (citas, urgencias, información de centros) debe responder a cada turno, reduciendo el coste frente a usar un LLM generativo para la clasificación.
- Etiquetado de tickets de soporte en entornos hospitalarios: categorizar incidencias de instalaciones, equipamiento o servicios para asignarlas al equipo correspondiente.
- Prefiltrado en pipelines RAG sanitarios: usar el modelo como clasificador previo que seleccione la base de conocimiento o el índice documental relevante antes de la recuperación.
- Moderación y clasificación de contenido en portales de salud: detectar y agrupar consultas por temática para su revisión por personal especializado.
- Generación de embeddings para búsqueda semántica: si el checkpoint expone representaciones útiles, emplearlo para indexar documentos de centros sanitarios y recuperar por similitud; requiere validación previa.
- Automatización de formularios: clasificar texto libre de formularios de admisión en categorías de instalación o servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (149,6 M de parámetros) y alrededor de 0,3 GB en fp16; en int8, unos 0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite throughput alto. Para lotes grandes, A100 o H100 no son necesarias pero ofrecen mayor paralelismo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers con pipeline de clasificación, Text Embeddings Inference (etiqueta `text-embeddings-inference`), ONNX Runtime, y exportación a llama.cpp no aplica por ser encoder. vLLM no soporta encoders de clasificación de forma nativa; TGI puede servir el modelo si se configura.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera latencia de milisegundos por petición en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Laya-modernbert-healthcare-facility-subrouter | 149,6 M | no disponible | no disponible | Hugging Face, 0 descargas |
| ModernBERT-base (Answer.AI/LightOn) | ~149 M | 8.192 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| BERT-base-uncased | 110 M | 512 tokens | Apache 2.0 | Hugging Face, estándar de la industria |
| DeBERTa-v3-base | 184 M | 512 tokens | MIT | Hugging Face, referente en clasificación |

La comparativa se basa en la familia arquitectónica declarada; no hay datos de rendimiento de este checkpoint que permitan comparar calidad. Frente a BERT-base, ModernBERT ofrece contexto mucho mayor y entrenamiento más reciente; frente a DeBERTa-v3, el tamaño es menor. La licencia de este ajuste no está declarada, lo que impide confirmar su uso comercial aunque el modelo base sea Apache 2.0.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta propósito, datos ni evaluación; no hay garantía de que el modelo funcione para la tarea que sugiere su nombre.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; hay que contactar con el autor o asumir la licencia del modelo base (Apache 2.0) con cautela.
- Idiomas no declarados: no se sabe si el ajuste es monolingüe (probablemente inglés) o multilingüe; el uso en castellano requeriría validación.
- Riesgo de sesgos y alucinación: al ser un clasificador, el riesgo se manifiesta como etiquetas erróneas o derivaciones incorrectas, especialmente en dominios sensibles como la salud.
- Contexto efectivo desconocido: aunque ModernBERT soporta 8.192 tokens, el ajuste podría haber reducido la ventana; no hay confirmación.
- Sin información sobre el dataset de entrenamiento, no se puede evaluar la cobertura de clases ni el equilibrio de etiquetas.
- Para producción, se recomienda evaluar con un conjunto propio antes de desplegar y considerar alternativas documentadas si la licencia o el rendimiento no son aceptables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheUsurper09/laya-modernbert-healthcare-facility-subrouter
- Paper de ModernBERT (referencia de la arquitectura): no disponible en la información proporcionada
- Paper citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact#compute
- Repositorio del autor: no disponible
- Demo: no disponible
