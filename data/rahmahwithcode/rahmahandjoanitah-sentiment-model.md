# RahmahwithCode/rahmahandjoanitah-sentiment-model

## Resumen

rahmahandjoanitah-sentiment-model es un clasificador de sentimiento binario (positivo/negativo) obtenido mediante fine-tuning de distilbert-base-uncased. Lo desarrollan Namugwanya Rahmah y Nattabi Joanitah, autoras del repositorio RahmahwithCode en Hugging Face, y esta pensado para analisis de opinion sobre resenas de peliculas en ingles. El modelo resuelve una tarea acotada de clasificacion de texto y su interes es principalmente academico o de prototipado rapido, no de produccion a gran escala.

Se trata de un transformer encoder de tipo DistilBERT, una version destilada de BERT con 6 capas y 66.955.010 parametros totales, segun los pesos en safetensors del repositorio (0,8 GB). La longitud de contexto no esta declarada en la model card, aunque por herencia de distilbert-base-uncased corresponde a 512 tokens. El modelo declara un rendimiento de 0,91 en accuracy y F1 sobre su conjunto de test, si bien no se detalla la composicion de dicho conjunto.

Su relevancia actual es limitada: se publico en octubre de 2026, acumula 23 descargas y ninguna interaccion social, y no incluye informacion sobre licencia ni sobre el dataset de entrenamiento mas alla de una referencia circular al propio nombre del modelo. Resulta util como ejemplo de fine-tuning ligero de clasificacion y como baseline rapido de sentimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica a int8 en ONNX/PyTorch) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DistilBERT, con 6 capas, 12 cabezas de atencion y una dimension oculta de 768, derivado por destilacion de bert-base-uncased. Sobre ese backbone se anade una cabeza de clasificacion con dos etiquetas (positivo y negativo). El modelo base fue preentrenado con los objetivos de masked language modeling y destilacion, y aqui se ha ajustado de forma supervisada para la tarea de sentimiento.

La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; indica unicamente que el dataset se denomina igual que el modelo y que se trata de resenas de peliculas en ingles. Tampoco se documentan hiperparametros, epocas, learning rate ni estrategia de validacion. No se declara ninguna innovacion tecnica adicional (no hay decodificacion especulativa, atencion lineal ni mecanismos híbridos).

## Capacidades

- Clasificacion de texto binaria: asigna una etiqueta POSITIVE o NEGATIVE con una puntuacion de confianza asociada.
- Analisis de sentimiento sobre resenas y opiniones en ingles.
- Inferencia rapida y ligera gracias al tamano reducido del modelo (67 M de parametros).
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue practicamente nula: solo declara ingles y la propia model card reconoce dificultades con texto mixto Luganda/ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No genera texto: es exclusivamente un clasificador.

## Casos de uso

- Clasificacion de resenas de peliculas en pipelines de analitica: el modelo etiqueta cada resena como positiva o negativa y devuelve una probabilidad, lo que permite agregar el sentimiento por pelicula o por plataforma en dashboards internos.
- Moderacion de opiniones en foros o webs de cine: se puede usar como primer filtro para detectar resenas negativas que requieran revision manual, dado su bajo coste computacional.
- Etiquetado automatico de datasets: sirve como preetiquetador para generar un corpus inicial de sentimiento que luego se revise manualmente, acelerando la anotacion.
- Baseline en experimentos academicos: por su simplicidad y su rendimiento declarado de 0,91 en F1, es util como referencia contra la que comparar modelos de sentimiento mas grandes.
- Prototipado rapido en entornos con recursos limitados: cabe en CPU y en GPUs de consumo, por lo que permite montar una demo de analisis de sentimiento en minutos.
- Analisis de opinion en encuestas internas en ingles: se puede procesar texto libre de comentarios de empleados o clientes para obtener una metrica agregada de satisfaccion.
- Filtrado previo en un sistema de atencion al cliente: clasificar mensajes entrantes en ingles como queja o comentario positivo para enrutarlos al equipo adecuado.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los del conjunto de test propio, sin detallar su composicion ni el metodo de evaluacion:

| Metrica | Valor |
|---|---|
| Accuracy | 0,91 |
| F1 | 0,91 |

No se han publicado resultados en benchmarks estandar (MMLU, GLUE, SST-2, etc.) en la informacion disponible, por lo que no es posible comparar de forma rigurosa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB (67 M de parametros x 4 bytes), mas overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 0,14 GB; en int8, en torno a 0,07 GB.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), ONNX Runtime, TorchServe, FastAPI con Transformers, o exportacion a llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rahmahandjoanitah-sentiment-model | 67 M | 512 tokens (heredado) | Accuracy 0,91 / F1 0,91 en test propio | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Ampliamente validado en SST-2 (referencia de la comunidad) | Apache 2.0 | Hugging Face |
| roberta-base (fine-tuned para sentimiento) | 125 M | 512 tokens | Habitualmente superior a DistilBERT en SST-2 | MIT | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment | 125 M | 512 tokens | Entrenado en Twitter, tres clases | MIT | Hugging Face |

La comparativa es orientativa: no se dispone de resultados del modelo evaluado en los mismos benchmarks que las alternativas, por lo que la comparacion de rendimiento no es directa.

## Limitaciones y advertencias

- Entrenado exclusivamente con resenas de peliculas en ingles; el rendimiento en otros dominios (productos, redes sociales, soporte tecnico) puede degradarse notablemente.
- La propia model card reconoce dificultades con el sarcasmo y con texto mixto Luganda/ingles.
- Clasificacion binaria: no distingue neutralidad ni intensidad del sentimiento, lo que puede forzar etiquetas en textos ambiguos.
- Riesgo de sesgo heredado de distilbert-base-uncased y del dataset de entrenamiento, no documentado por el autor.
- Posible sobreajuste al conjunto de test: el 0,91 de F1 no se acompana de la composicion del test ni de validacion cruzada.
- Licencia no disponible: no se puede confirmar el uso comercial, por lo que en produccion habria que contactar con el autor o asumir riesgo legal.
- Sin informacion sobre el dataset de entrenamiento (tamano, procedencia, licencia de los datos), lo que impide evaluar su calidad y posibles problemas de derechos.
- Modelo con muy poca traccion (23 descargas, 0 likes) y sin mantenimiento documentado; no se recomienda como dependencia critica en produccion sin validacion propia.
- No apto para generacion de texto, agentes ni tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RahmahwithCode/rahmahandjoanitah-sentiment-model
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de BERT: https://arxiv.org/abs/1810.04805
