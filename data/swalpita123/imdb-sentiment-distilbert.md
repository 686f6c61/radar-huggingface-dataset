# Swalpita123/imdb-sentiment-distilbert

## Resumen

El modelo `Swalpita123/imdb-sentiment-distilbert` es un clasificador binario de sentimiento (positivo/negativo) construido mediante fine-tuning de DistilBERT sobre el conjunto de datos IMDb Movie Reviews. Lo desarrolla Swalpita Ray Nayak, un autor individual, y se publica en Hugging Face bajo licencia MIT. Su proposito es resolver la tarea de analisis de sentimiento en resenas cinematograficas, un caso de uso clasico de procesamiento de lenguaje natural con gran demanda en analitica de opinion.

Tecnicamente se trata de un transformer encoder de tipo DistilBERT con 66.955.010 parametros totales, derivado de la destilacion de BERT-base y adaptado a clasificacion de secuencias con dos etiquetas de salida. El repositorio ocupa aproximadamente 0,8 GB y se distribuye en formato safetensors compatible con la libreria `transformers` y con text-embeddings-inference y endpoints compatibles.

Su relevancia es limitada como modelo de produccion: el propio autor reconoce que el fine-tuning se realizo con 500 muestras de entrenamiento y 250 de evaluacion durante una sola epoca, y que la precision reportada de aproximadamente 82,8% corresponde a ese conjunto de evaluacion reducido, no a un benchmark sobre el dataset completo. Es, por tanto, una pieza util para experimentacion, prototipado rapido o como ejemplo didactico de fine-tuning, mas que un clasificador listo para entornos criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card usa truncamiento a 256 tokens en el ejemplo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (presumiblemente ingles por el dataset IMDb, sin confirmacion del autor) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, una version destilada de BERT-base que reduce el numero de capas a la mitad (6 capas frente a 12) manteniendo el tamano de representacion, lo que da lugar a los 66.955.010 parametros observados en los pesos. Sobre esta base se anade una cabeza de clasificacion de secuencias con dos clases (positivo y negativo), tal como indica la model card. El modelo se entrena con PyTorch y la libreria Hugging Face Transformers.

Los detalles de entrenamiento son muy escasos: 500 muestras de entrenamiento, 250 de evaluacion y una sola epoca, sin que se especifiquen la tasa de aprendizaje, el optimizador concreto, la composicion completa del dataset mas alla de "IMDb Movie Reviews" ni si hubo tecnicas de regularizacion o ajuste fino adicional. No se menciona RLHF, DPO ni ninguna innovacion tecnica destacable (decodificacion especulativa, atencion lineal, etc.). La model card remite a "la configuracion de entrenamiento" para el resto de hiperparametros, pero esa informacion no se incluye en el texto proporcionado.

## Capacidades

- Clasificacion binaria de sentimiento en texto: devuelve una etiqueta POSITIVE o NEGATIVE con puntuaciones de probabilidad via softmax.
- Analisis de resenas cinematograficas en ingles, segun el dataset de entrenamiento IMDb.
- Inferencia por lotes mediante `AutoModelForSequenceClassification` con truncamiento y padding configurables.
- Integracion con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no confirmadas; el autor no declara idiomas soportados.

## Casos de uso

- Prototipado rapido de analisis de sentimiento: el modelo se carga en pocas lineas con `transformers` y permite validar un pipeline de clasificacion de opiniones antes de invertir en un modelo mayor o en un dataset propio.
- Filtrado preliminar de resenas en ingles: util para separar opiniones positivas y negativas en volumenes moderados de texto cinematografico, dado su tamano reducido y su baja huella de memoria.
- Ejemplo didactico de fine-tuning: sirve como referencia en cursos o tutoriales sobre como adaptar DistilBERT a una tarea de clasificacion con Hugging Face.
- Clasificacion de comentarios en foros de cine o plataformas de streaming en ingles, con supervision humana posterior dado el limitado tamano del conjunto de entrenamiento.
- Componente de un pipeline de analitica de opinion: se puede encadenar con tecnicas de agregacion para calcular la polaridad media de un conjunto de resenas.
- Pruebas de integracion con text-embeddings-inference: el tag `endpoints_compatible` permite desplegarlo en infraestructuras de inferencia estandar y validar el flujo de extremo a extremo.
- Baseline en experimentos de investigacion: como punto de comparacion barato frente a clasificadores mas grandes o especializados.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precision (accuracy) | ~82,8% | Sobre 250 muestras de evaluacion propias, no sobre el dataset IMDb completo |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SST-2, etc.) en la informacion disponible. El unico dato de rendimiento es la precision de aproximadamente 82,8% reportada por el autor, que el propio autor advierte que no debe interpretarse como un benchmark sobre el dataset completo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp32 (66,9 M de parametros x 4 bytes) mas el overhead de activaciones y tokenizador; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, T4, A100, H100 y tambien en CPU para volumenes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en hardware integrado para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con PyTorch, text-embeddings-inference, endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swalpita123/imdb-sentiment-distilbert | 66,9 M | no disponible | ~82,8% en 250 muestras propias | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens (BERT estandar) | Benchmark SST-2 publicado por el autor | Apache 2.0 | Hugging Face |
| roberta-base (fine-tuned en IMDb, variantes) | ~125 M | 512 tokens | Variable segun fine-tuning | MIT | Hugging Face |

La comparativa se limita a alternativas de la misma familia y tamano; no se dispone de datos de benchmarks comparables publicados para este modelo concreto, por lo que la comparacion de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- Fine-tuning con solo 500 muestras y una epoca: alta probabilidad de sobreajuste y baja generalizacion fuera del dominio IMDb.
- Precision reportada de ~82,8% sobre 250 muestras de evaluacion, no sobre el dataset completo; el autor lo advierte explicitamente.
- Riesgo elevado de alucinacion en el sentido de clasificaciones erroneas con alta confianza, especialmente en sarcasmo, opiniones mixtas o resenas complejas, tal como reconoce la model card.
- Las puntuaciones de confianza son probabilidades del modelo, no garantias de acierto.
- Idiomas soportados no declarados; el entrenamiento en IMDb sugiere dominio del ingles, pero no hay confirmacion.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de rendimiento en produccion.
- No se documentan sesgos especificos, pero al entrenarse sobre resenas de cine puede heredar sesgos del dataset IMDb.
- Uso recomendado como prototipo o baseline, no como clasificador de produccion sin validacion adicional sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swalpita123/imdb-sentiment-distilbert
- Perfil del autor en Hugging Face: https://huggingface.co/Swalpita123
- Repositorio GitHub del proyecto: https://github.com/Swalpita123/AI-Sentiment-Analysis
