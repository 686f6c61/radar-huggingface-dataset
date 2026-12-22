# Ter-Arut/fin-distilbert-mlm-phrasebank

## Resumen

Fin-DistilBERT es un encoder de dominio financiero desarrollado por el usuario Ter-Arut, obtenido mediante adaptacion de dominio con entrenamiento continuado de tipo Masked Language Modeling (MLM, tambien llamado TAPT) sobre `distilbert-base-uncased`. El corpus utilizado son 4.846 frases de noticias financieras en ingles del subconjunto `Sentences_50Agree` del dataset `takala/financial_phrasebank`. El modelo tiene 66.985.530 parametros y una ventana de contexto de 96 tokens segun la configuracion de entrenamiento documentada.

Su relevancia practica radica en que mejora de forma medible al backbone base en una tarea downstream de clasificacion de sentimiento financiero en tres clases, con un protocolo A/B controlado (mismo seed, mismo esquema de validacion cruzada, mismos hiperparametros). El resultado es un encoder pequeno, ligero (repo de 0,3 GB) y con licencia Apache 2.0, util como punto de partida para tareas de NLP financiero en ingles donde no se justifica el coste de un modelo grande.

El modelo no es un generador de texto ni un modelo conversacional: es un encoder enmascarado pensado para `fill-mask` y como backbone para fine-tuning de clasificacion, extraccion o NER en el ambito financiero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.985.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens (`max_length` usado en entrenamiento y evaluacion; `p99` de longitud = 68 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dinamica via PyTorch/ONNX no documentada) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas y 66M parametros obtenido por destilacion de BERT-base. Sobre ese backbone se aplico un segundo preentrenamiento con MLM (TAPT, Task-Adaptive Pretraining) usando como corpus las 4.846 frases no etiquetadas de `Sentences_50Agree` de `takala/financial_phrasebank`. La auditoria del tokenizador reporta `fertility = 1.238`, `unk_rate = 0.00%` y `p99 length = 68 tokens`, lo que motivo fijar `max_length = 96`.

Los hiperparametros de MLM fueron 2 epocas, `batch_size = 32`, `lr = 5e-5` y `mlm_probability = 0.15` con el esquema estandar 80% `[MASK]` / 10% token aleatorio / 10% sin cambio. La progresion de perdida fue de 2,5828 (perplejidad ~13,2) en la epoca 1 a 2,2687 (perplejidad ~9,7) en la epoca 2. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con un encoder de enmascaramiento.

## Capacidades

- Relleno de mascaras (`fill-mask`) en frases financieras en ingles, con vocabulario y distribuciones adaptadas al dominio.
- Extraccion de representaciones contextuales para clasificacion de sentimiento financiero (positivo, neutral, negativo).
- Backbone para fine-tuning en tareas de sequence classification, token classification (NER financiero) y extraccion de caracteristicas.
- No soporta generacion de texto autoregresiva, tool calling, function calling, razonamiento multi-paso ni uso como agente.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito.
- Soporte multilingue limitado al ingles; el tokenizador `uncased` no cubre otros idiomas.

## Casos de uso

- Clasificacion de sentimiento en noticias financieras: el modelo sirve como backbone afinado con `AutoModelForSequenceClassification` (`num_labels=3`) para etiquetar titulares y frases de prensa economica; el A/B test del autor muestra +0,97 pp de accuracy y +1,13 pp de Macro F1 frente al backbone base.
- Analisis de sentimiento en alertas de mercado: integrado en un pipeline que procesa comunicados y notas de analistas en ingles, aprovechando la adaptacion al vocabulario financiero para reducir errores en terminos tecnicos.
- Relleno asistido de plantillas financieras: con `pipeline("fill-mask")` se pueden completar frases como "Operating [MASK] rose by 14% in the fourth quarter" para generar variantes o validar terminologia en informes.
- Etiquetado de datasets financieros: uso como modelo de preetiquetado para acelerar la anotacion de sentimiento en corpus propios, con revision humana posterior.
- Extraccion de caracteristicas para busqueda semantica en documentos financieros: los embeddings contextuales del encoder pueden indexarse para recuperacion de frases similares en ingles.
- Clasificacion de riesgo o intencion en formularios y correos financieros: fine-tuning ligero sobre el backbone para tareas de triaje en atencion al cliente o compliance, con coste de inferencia bajo.
- Baseline reproducible en investigacion: el protocolo A/B documentado (3-fold StratifiedKFold, seed 42, 3 epocas, lr 3e-5) sirve como referencia para comparar tecnicas de adaptacion de dominio.

## Benchmarks y rendimiento

Evaluacion downstream en clasificacion de sentimiento financiero de 3 clases sobre `Sentences_AllAgree` (2.264 frases), con 3-fold StratifiedKFold (`seed=42`), 3 epocas, `lr=3e-5`, `max_length=96` y mean pooling. Metricas OOF (out-of-fold) medias:

| Metrica (3-fold OOF) | Base `distilbert-base-uncased` | Este encoder MLM | Delta |
|---|---:|---:|---:|
| Accuracy | 0,9470 | 0,9567 | +0,97 pp |
| Macro F1 | 0,9306 | 0,9419 | +1,13 pp |
| ROC-AUC (OvR) | 0,9914 | 0,9935 | +0,0021 |
| Log-Loss | 0,1495 | 0,1306 | -12,6% |
| MCC | 0,9019 | 0,9200 | +0,0181 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es un encoder y no aplica a esos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para pesos (67M parametros x 4 bytes), mas overhead de activaciones; en fp16/bf16 baja a unos 135 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090, y tambien en CPU para lotes pequenos.
- GPU recomendadas para fine-tuning: RTX 3060 o superior; para entrenamiento con lotes grandes, A100 o H100 no son necesarias dado el tamano del modelo.
- Opciones de despliegue: `transformers` (pipeline `fill-mask` y `AutoModelForSequenceClassification`), exportacion a ONNX y TorchScript; compatible con servidores de inferencia que soporten modelos de Hugging Face (por ejemplo, TGI o FastAPI con `transformers`). No hay GGUF publicado, por lo que llama.cpp/Ollama requeririan conversion propia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano (67M parametros, contexto de 96 tokens) se espera inferencia en milisegundos por lote en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Adaptacion financiera | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Fin-DistilBERT (este) | 66,99M | 96 tokens (entrenamiento) | MLM sobre Financial PhraseBank | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` | 66M | 512 tokens (arquitectura) | No | Apache 2.0 | Hugging Face |
| FinBERT (ProsusAI) | ~110M (BERT-base) | 512 tokens | Preentrenado en corpus financiero | Apache 2.0 | Hugging Face |
| FinBERT (yiyanghkust) | ~110M (BERT-base) | 512 tokens | Preentrenado en comunicados y noticias financieras | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles: no se han publicado metricas de FinBERT en la informacion proporcionada para contrastar directamente con la tabla A/B del autor. Frente al backbone base, la ventaja documentada es la mejora en la tarea de sentimiento financiero; frente a FinBERT, el modelo es mas pequeno (66M frente a ~110M) pero su contexto de entrenamiento es mas corto (96 tokens).

## Limitaciones y advertencias

- Dominio y corpus muy acotados: el preentrenamiento adicional se hizo sobre 4.846 frases de un unico dataset; la ganancia puede no generalizar a otros generos financieros (informes largos, transcripciones, contratos).
- Ventana de contexto efectiva de 96 tokens: no apta para documentos largos sin truncado o chunking.
- Solo ingles: no soporta espanol ni otros idiomas.
- Riesgo de sesgo heredado de `distilbert-base-uncased` y del corpus Financial PhraseBank, que proviene de un numero limitado de fuentes de noticias.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de predicciones erroneas en `fill-mask` fuera de dominio.
- No es un modelo generativo ni conversacional; no debe usarse para tareas de generacion, agentes o tool calling.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado en diciembre de 2026: no hay validacion externa ni adopcion comunitaria documentada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos del dataset `takala/financial_phrasebank` para usos derivados.
- No hay informacion sobre cuantizacion ni despliegue en formatos ligeros (GGUF, ONNX publicado), lo que puede requerir trabajo adicional para entornos de produccion restrictivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ter-Arut/fin-distilbert-mlm-phrasebank
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/takala/financial_phrasebank
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de Financial PhraseBank: https://arxiv.org/abs/1307.0401
