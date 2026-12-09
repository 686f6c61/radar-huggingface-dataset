# Programmer-RD-AI/disaster-tweet-classifier

## Resumen

El modelo `disaster-tweet-classifier` es un clasificador binario de texto desarrollado por Programmer-RD-AI que distingue tuits que describen desastres reales de aquellos que emplean vocabulario catastrofista de forma figurada o no relacionada. Se trata de un ajuste fino de `distilroberta-base`, una versión destilada de RoBERTa con 82,1 millones de parámetros, entrenado sobre el conjunto de datos de la competición de Kaggle "NLP with Disaster Tweets" (`nlp-getting-started`).

El modelo resuelve un problema clásico de desambiguación semántica en redes sociales: frases como "this new song is fire" contienen términos asociados a incendios pero no describen una emergencia. Su utilidad práctica radica en sistemas de monitorización de redes sociales para gestión de emergencias, donde el filtrado previo de falsos positivos reduce la carga de revisión humana.

Se publica bajo licencia Apache 2.0, con pesos en formato safetensors y una longitud máxima de secuencia de 128 tokens. Es un modelo pequeño (0,3 GB de repositorio) que puede ejecutarse en hardware de consumo modesto. La model card indica que se trata de un reentrenamiento de diciembre de 2026, no de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, destilacion de RoBERTa) |
| Parametros totales | 82.119.938 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion via bibliotecas externas como bitsandbytes u ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `distilroberta-base`, un encoder transformer de 6 capas obtenido mediante destilacion de conocimiento de RoBERTa. Sobre esta base se anade una cabeza de clasificacion para dos etiquetas (`not_disaster` y `disaster`). El entrenamiento se realizo durante 3 epocas con un batch size de 32, learning rate de 2e-5, weight decay de 0,01, optimizador AdamW y precision mixta fp16, con una longitud maxima de secuencia de 128 tokens. La particion de datos fue estratificada 85/15 con semilla 42, y el entrenamiento completo se ejecuto en una unica NVIDIA RTX 3060 de 12 GB en aproximadamente 65 segundos.

No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su origen en la competicion de Kaggle. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste fino supervisado convencional. La model card advierte explicitamente que el dataset contiene lenguaje informal, errores ortograficos y URLs, lo que puede llevar al modelo a apoyarse en senales superficiales en lugar de comprension semantica profunda.

## Capacidades

- Clasificacion binaria de texto: asigna una de dos etiquetas (`disaster` o `not_disaster`) con una puntuacion de confianza asociada.
- Desambiguacion semantica de vocabulario catastrofista: distingue usos literales de desastres de usos figurados o coloquiales.
- Procesamiento de texto corto en ingles: optimizado para tuits y mensajes breves de redes sociales.
- Integracion con la API `pipeline` de Transformers y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento. Es exclusivamente un clasificador de texto.
- Capacidad multilingue limitada al ingles; no se declara soporte para otros idiomas.

## Casos de uso

- Monitorizacion de redes sociales para gestion de emergencias: el modelo filtra en tiempo real el flujo de tuits y marca aquellos que probablemente describen un desastre real, reduciendo el volumen que los operadores humanos deben revisar manualmente.
- Verificacion de alertas ciudadanas: en plataformas de reporte ciudadano, se puede usar como primera capa para priorizar mensajes que describen incendios, terremotos o inundaciones frente a comentarios figurativos.
- Moderacion y enrutamiento de contenido: integrado en un pipeline de ingestion, dirige los tuits clasificados como `disaster` a un canal de analisis y el resto a otros flujos, con la puntuacion de confianza como criterio de umbral.
- Analisis retrospectivo de eventos: procesar grandes volumenes de tuits historicos para cuantificar la proporcion de mensajes que describian un desastre real durante un evento concreto.
- Filtrado previo en sistemas de alerta temprana: como componente de bajo coste computacional que descarta ruido antes de invocar modelos mas grandes o servicios de verificacion.
- Investigacion en NLP social: servir como linea base reproducible para experimentos sobre desambiguacion de vocabulario y clasificacion de texto corto, dado su bajo coste de entrenamiento (65 segundos en una RTX 3060).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, evaluados sobre el 15% reservado del conjunto de entrenamiento (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8555 |
| F1 | 0,8265 |

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Text classification | nlp-getting-started (disaster-tweets) | Accuracy | 0,8555 |
| Text classification | nlp-getting-started (disaster-tweets) | F1 | 0,8265 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (82 millones de parametros, aproximadamente 0,33 GB de pesos); en fp16 alrededor de 0,17 GB, mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una RTX 3060 de 12 GB, pero la inferencia cabe en GPUs mucho mas modestas (GTX 1650, T4, etc.).
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para volumentes moderados.
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (TEI), ONNX Runtime, y potencialmente llama.cpp/Ollama mediante conversion a GGUF (aunque no se documenta oficialmente).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por peticion en GPU y throughput alto en batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se puede situar frente a alternativas de la misma familia:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| disaster-tweet-classifier (este) | 82,1 M | 128 tokens | Apache 2.0 | Ajuste fino de distilroberta-base para clasificacion binaria |
| distilroberta-base (base) | 82,1 M | 512 tokens | MIT | Modelo base sin ajuste; requiere fine-tuning para la tarea |
| roberta-base | 125 M | 512 tokens | MIT | Mayor capacidad, mayor coste computacional |
| BERT-base | 110 M | 512 tokens | Apache 2.0 | Alternativa comun para clasificacion de texto |

Los datos de rendimiento de estas alternativas en la tarea concreta de disaster tweets no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con tuits cortos en ingles; el rendimiento se degrada con textos mas largos o en otros idiomas.
- El dataset de origen contiene lenguaje informal, errores ortograficos y URLs, por lo que el modelo puede apoyarse en senales superficiales en lugar de comprension semantica.
- El desbalance de clases y las etiquetas ruidosas del dataset original pueden sesgar las predicciones.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente en textos ambiguos o ironicos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- La model card indica que es un reentrenamiento de diciembre de 2026, no los pesos originales; esto puede afectar a la reproducibilidad respecto a versiones anteriores.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda validar el modelo en el dominio concreto de despliegue antes de produccion.
- No apto para uso como unico sistema de decision en contextos de emergencia real; debe combinarse con revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Programmer-RD-AI/disaster-tweet-classifier
- Codigo y pipeline de entrenamiento: https://github.com/prdai/disaster-tweet-classifier
- Dataset de la competicion: https://www.kaggle.com/competitions/nlp-getting-started
