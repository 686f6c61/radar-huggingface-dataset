# ryuma007/ettin-32m-cross-decide-GGUF

## Resumen

Ettin-32M cross-decide es un cross-encoder compacto de 32 millones de parámetros derivado de `jhu-clsp/ettin-encoder-32m`, un modelo de la familia ModernBERT desarrollado por el grupo JHU-CLSP. Lo publica el usuario ryuma007 en formato GGUF y está especializado en tareas de decisión: selección entre opciones (`choice`), respuesta sí/no (`noul`) y puntuación de relevancia (`score`). No es un modelo generativo, sino un clasificador de secuencias (`ModernBertForSequenceClassification` con una única etiqueta) que emite un logit escalar por cada candidato y lo normaliza con softmax sobre el conjunto de opciones.

Su relevancia práctica reside en el tamaño y el coste: con 32 M de parámetros y pesos cuantizados de 18,9 MB (Q4_0) o 34,2 MB (Q8_0), puede ejecutarse íntegramente en dispositivo, sin GPU dedicada, dentro de pipelines de agentes o sistemas de enrutamiento. Soporta hasta 8.000 tokens de contexto por par instrucción-opción, lo que permite incorporar estado conversacional o documentos largos en la decisión.

El modelo está pensado para decisiones con un número reducido de opciones (2 a 15) donde el matiz semántico importa, como negaciones o condiciones múltiples. Para catálogos grandes (20 a 500 o más opciones) el propio autor remite a su variante bi-encoder, que reduce el coste a una sola pasada por opción con latencia aproximadamente constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (`ModernBertForSequenceClassification`, `num_labels = 1`), cross-encoder |
| Parametros totales | 32.031.361 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8.000 tokens por par |
| Tipos de cuantizacion | Q4_0 (18,90 MB) y Q8_0 (34,19 MB); validación en BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf/ggml); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT en configuración de encoder bidireccional, adaptada a clasificación de secuencias con una sola salida. El formato de entrada es `[CLS] {instructions} {state} [SEP] {option_desc} [SEP]`, de modo que el modelo procesa conjuntamente la instrucción, el estado y la descripción de cada opción candidata. Por cada opción se ejecuta una pasada completa del encoder (comportamiento típico de cross-encoder) y se obtiene un logit de relevancia; los logits de todas las opciones se normalizan mediante softmax para producir una distribución de decisión.

El entrenamiento se realizó sobre las particiones no de evaluación de `experiments/decide/tasks.py`, con tareas de tipo `choice`, `noul` (sí/no) y `score`. La validación se hizo sobre 3.300 preguntas reservadas, con pesos en BF16 sobre una A100. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos no están disponibles. La innovación principal no es arquitectónica sino de empaquetado y propósito: un cross-encoder de decisión de 32 M parámetros exportado a GGUF para inferencia en CPU y en dispositivo.

## Capacidades

- Clasificación de decisión entre opciones (`choice`): asigna una probabilidad a cada descripción candidata dado un contexto.
- Decisión binaria sí/no (`noul`): responde a preguntas de confirmación con un logit escalar.
- Puntuación de relevancia (`score`): ordena o puntúa opciones según su adecuación a la instrucción y el estado.
- Manejo de matices semánticos: negaciones, condiciones múltiples y redacciones sutiles entre opciones.
- Contexto largo de hasta 8.000 tokens por par, útil para incluir historial o documentos extensos.
- Inferencia en dispositivo y en CPU gracias a los pesos GGUF de 18,9 MB y 34,2 MB.
- No soporta generación de texto libre, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador de decisión.
- Idiomas: únicamente inglés.

## Casos de uso

- Enrutamiento de intenciones en agentes: dado el historial de conversación y una lista de 2 a 15 acciones posibles, el modelo puntúa cada acción y el orquestador selecciona la de mayor probabilidad. El contexto de 8.000 tokens permite incluir el estado completo del diálogo.
- Filtro de seguridad o conformidad: decidir sí/no sobre si una petición cumple una política concreta, usando la tarea `noul` con instrucción y texto de entrada.
- Clasificación de tickets de soporte: mapear cada mensaje a una de las categorías predefinidas del equipo (estilo Banking77), con la ventaja de ejecutarse en el propio servidor sin GPU.
- Validación de respuestas en pipelines RAG: puntuar si un fragmento recuperado responde realmente a la pregunta del usuario antes de pasarlo al modelo generativo, reduciendo alucinaciones en la cadena.
- Decisión en el borde (on-device): integrar el modelo en aplicaciones móviles o de escritorio con llama.cpp para tareas de selección de opción sin conexión ni coste de API.
- Moderación de contenido con criterios matizados: evaluar si un texto infringe una norma descrita en lenguaje natural, aprovechando la capacidad del cross-encoder para distinguir negaciones y condiciones.
- Evaluación automática de respuestas: usar la tarea `score` para puntuar la adecuación de una respuesta candidata frente a una referencia en sistemas de evaluación de calidad.

## Benchmarks y rendimiento

Resultados de validación en BF16 sobre A100 con 3.300 preguntas reservadas (según la model card):

| Conjunto | Preguntas | Precisión |
|---|---:|---:|
| AG News | 1.000 | 88,5% |
| SST-2 | 800 | 81,8% |
| Banking77 | 1.000 | 79,9% |
| Yelp | 500 | 58,2% |
| Media | 3.300 | 77,09% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantización; el modelo completo en Q8_0 ocupa 34,19 MB y en Q4_0 18,90 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con más de 1 GB de memoria es suficiente (GTX 1050, RTX 3050, etc.).
- Cabe en cualquier GPU de consumo e incluso en microcontroladores y dispositivos móviles.
- Opciones de despliegue: llama.cpp y bindings GGUF (llama-cpp-python, Ollama si se empaqueta), o bien el modelo base en safetensors con Transformers y PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada. El coste escala linealmente con el número de opciones, ya que se ejecuta una pasada por opción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ettin-32m-cross-decide (este) | 32 M | 8.000 | Cross-encoder de decisión | Apache 2.0 | GGUF en HF |
| ryuma007/ettin-32m-decide-GGUF | 32 M | no disponible | Bi-encoder de decisión | Apache 2.0 | GGUF en HF |
| ryuma007/ettin-17m-decide-distill-GGUF | 17 M | no disponible | Bi-encoder destilado | Apache 2.0 | GGUF en HF |
| jhu-clsp/ettin-encoder-32m | 32 M | no disponible | Encoder base ModernBERT | Apache 2.0 | Safetensors en HF |

La diferencia clave frente a los bi-encoders del mismo autor es el coste por opción: el cross-encoder requiere una pasada por candidato y ofrece mejor precisión en decisiones con matices, mientras que los bi-encoders permiten precalcular embeddings y escalar a cientos de opciones con latencia casi constante.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas, lo que limita su uso en productos multilingües.
- No es generativo: no produce texto, no hace tool calling ni razonamiento multi-paso; cualquier capacidad de agente debe construirse alrededor del clasificador.
- Coste lineal con el número de opciones: para catálogos grandes (más de 15 opciones) el autor recomienda las variantes bi-encoder.
- Rendimiento desigual por dominio: la precisión cae al 58,2% en Yelp frente al 88,5% en AG News, lo que sugiere sensibilidad al estilo y la longitud del texto de entrada.
- Riesgo de calibración: los logits se normalizan con softmax sobre las opciones presentadas, de modo que la probabilidad depende del conjunto de candidatos y no es comparable entre consultas distintas.
- Sesgos: no se documentan análisis de sesgo en la model card; al derivar de un encoder entrenado en corpus web en inglés, es probable que herede sesgos de esos datos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución y verificar la licencia del modelo base.
- Datos de entrenamiento incompletos: no se especifican tokens, composición del dataset ni técnicas de alineación, lo que dificulta evaluar la robustez fuera de los conjuntos de validación publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryuma007/ettin-32m-cross-decide-GGUF
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Variante bi-encoder hermana: https://huggingface.co/ryuma007/ettin-32m-decide-GGUF
- Variante bi-encoder destilada: https://huggingface.co/ryuma007/ettin-17m-decide-distill-GGUF
