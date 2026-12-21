# wz-123/distilbert-emotion-hw2

## Resumen

`distilbert-emotion-hw2` es un modelo de clasificacion de texto basado en `distilbert-base-uncased`, afinado por el usuario `wz-123` para la deteccion de emociones en publicaciones de Twitter en ingles. Clasifica cada texto en una de seis categorias: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`. El modelo tiene 66.958.086 parametros y un tamano de repositorio de 0,3 GB, lo que lo situa en la categoria de modelos encoder ligeros aptos para inferencia en CPU o GPU de gama baja.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y es compatible con la libreria `transformers` y con Text Embeddings Inference (endpoints compatibles). Su interes practico reside en que ofrece una tarea de clasificacion supervisada bien delimitada, con metricas declaradas por el autor sobre el conjunto CARER Emotion (accuracy de 0,9305 y F1 ponderado de 0,93 en test), y un coste de despliegue muy bajo.

Al tratarse de un fine-tuning de DistilBERT, hereda la arquitectura encoder de 6 capas y un limite de contexto corto (512 tokens), lo que lo hace adecuado para textos breves como tuits, resenas o mensajes de chat, pero no para documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.958.086 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de DistilBERT) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamano del repositorio | 0,3 GB |
| Etiquetas de salida | sadness, joy, love, anger, fear, surprise |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert-base-uncased`, un encoder transformer destilado de BERT con 6 capas, 12 cabezas de atencion y una dimension oculta de 768. DistilBERT se entreno originalmente mediante destilacion de conocimiento de BERT-base, conservando aproximadamente el 97 % del rendimiento de BERT con un 40 % menos de parametros y una velocidad de inferencia superior. Sobre esa base se ha anadido una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) con seis clases de emocion.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en un clasificador supervisado). El autor indica que el entrenamiento se realizo sobre el conjunto CARER Emotion, orientado a emociones en Twitter en ingles, y que se incluyen el tokenizer y los mapeos de etiquetas en el repositorio. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion de texto en seis emociones: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`.
- Inferencia directa mediante `AutoModelForSequenceClassification` y `AutoTokenizer` de la libreria `transformers`.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles del Hub.
- Procesamiento de textos en ingles de hasta 512 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo: no produce texto, solo etiquetas y logits.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.

## Casos de uso

- Moderacion de comunidades en redes sociales: el modelo puede etiquetar automaticamente publicaciones de Twitter o foros en ingles con la emocion predominante, permitiendo priorizar contenido de `anger` o `fear` para revision humana. Su contexto de 512 tokens cubre publicaciones individuales y respuestas breves.
- Analisis de sentimiento y emociones en encuestas abiertas: integrado en un pipeline de procesamiento por lotes, clasifica respuestas cortas de clientes o empleados en las seis categorias, facilitando agregaciones por emocion sin necesidad de GPU dedicada.
- Monitorizacion de marca en tiempo real: al ser un modelo de 67 millones de parametros, puede desplegarse en CPU con latencia baja y procesar flujos continuos de menciones en ingles para detectar picos de emocion negativa.
- Enrutamiento de tickets de soporte: las emociones detectadas (`anger`, `fear`) pueden usarse como senal para escalar automaticamente conversaciones a agentes humanos o a colas prioritarias.
- Investigacion academica en analisis de emociones: sirve como linea base reproducible para experimentos sobre CARER Emotion u otros corpus de Twitter, con metricas declaradas de accuracy y F1 ponderado.
- Filtrado previo en pipelines de datos: antes de alimentar un LLM generativo con publicaciones de redes sociales, este clasificador puede etiquetar y segmentar el corpus por emocion para construir subconjuntos tematicos.
- Deteccion de crisis o malestar en foros de apoyo: la clase `sadness` combinada con `fear` puede activar alertas en plataformas de salud mental, siempre con supervision humana dado el riesgo de falsos positivos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados) sobre el conjunto CARER Emotion:

| Metrica | Valor |
|---|---|
| Validation accuracy | 0,9425 |
| Validation weighted F1 | 0,9423 |
| Test accuracy | 0,9305 |
| Test weighted F1 | 0,9300 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. Las metricas anteriores corresponden exclusivamente a la tarea de clasificacion de emociones sobre CARER Emotion y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB para los pesos (67 M de parametros), mas overhead de activaciones y tokenizer; en la practica, menos de 1 GB en cualquier configuracion.
- VRAM estimada en FP16: aproximadamente 135 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU con latencia aceptable para lotes pequenos.
- Opciones de despliegue: `transformers` (Python), Text Embeddings Inference (TEI), endpoints compatibles del Hub. No se declara soporte especifico para vLLM, llama.cpp ni Ollama, aunque al ser un encoder de 67 M de parametros podria convertirse a otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera inferencia en milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-emotion-hw2 | 66,9 M | 512 tokens | Clasificacion de emociones (6 clases, ingles) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base (MLM), sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 tokens | Modelo base (MLM), sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125 M | 512 tokens | Modelo base (MLM), sin cabeza de clasificacion | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros clasificadores de emociones especificos en la informacion proporcionada. La comparativa se limita a modelos base de la misma familia y tamano, ya que no se han identificado alternativas afinadas equivalentes con metricas publicadas en el material disponible.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre Twitter en ingles, el modelo puede reflejar sesgos de dominio, estilo informal y distribucion demografica de la plataforma; su comportamiento en otros generos textuales (formal, literario, tecnico) no esta documentado.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o con emociones mixtas, ya que el modelo asigna una unica etiqueta por secuencia.
- Limitacion de contexto: 512 tokens; textos mas largos se truncan y pueden perder la senal emocional relevante.
- Limitacion de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se declaran restricciones adicionales.
- Caveat de produccion: las metricas declaradas no estan verificadas de forma independiente y provienen del propio autor; conviene validar el modelo sobre un conjunto propio antes de desplegarlo.
- El modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion comunitaria.
- No se documenta el preprocesado aplicado durante el entrenamiento (limpieza de tuits, manejo de emojis, normalizacion), lo que puede afectar a la reproducibilidad.
- No se proporcionan datos sobre calibracion de probabilidades ni sobre el rendimiento por clase, solo metricas agregadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wz-123/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Libreria transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Dataset CARER Emotion (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada.
