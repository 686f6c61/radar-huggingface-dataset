# Soho77/mbert-xnli-multilingual

## Resumen

mBERT Multilingual XNLI es un modelo de inferencia de lenguaje natural (NLI) obtenido mediante fine-tuning de `google-bert/bert-base-multilingual-cased` sobre un subconjunto del corpus XNLI. Lo desarrolla el usuario Soho77 como proyecto academico, con el objetivo de demostrar el uso de una arquitectura transformer encoder-only para la clasificacion de pares de frases en tres categorias logicas: implicacion (entailment), neutral y contradiccion.

El modelo resuelve una tarea clasica de comprension del lenguaje: dado un par premisa-hipotesis, determinar si la hipotesis se deduce de la premisa, la contradice o es independiente. Es relevante unicamente como material educativo y de experimentacion, ya que su rendimiento medido es muy bajo (35,25 % de exactitud en el subconjunto de test), lejos de lo esperable en un sistema NLI utilizable en produccion.

Arquitectonicamente es un BERT base multilingue con una cabeza de clasificacion de tres clases, entrenado durante dos epocas sobre 10.000 ejemplos de entrenamiento con longitud maxima de 128 tokens. No incorpora innovaciones tecnicas adicionales ni ajuste por RLHF; su interes es exclusivamente didactico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (transformer), con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (modelo base: bert-base-multilingual-cased, aproximadamente 178 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (heredado de mBERT; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch (formato estandar de transformers; no se detalla en la model card) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-multilingual-cased`, un transformer encoder-only preentrenado de forma multilingue. Sobre el encoder se anade una capa de clasificacion de secuencias con `num_labels=3`, correspondiente a las clases entailment, neutral y contradiction. La tokenizacion se realiza con el tokenizador de mBERT, procesando premisa e hipotesis como par de frases con truncamiento a 128 tokens.

El fine-tuning se ejecuto en Google Colab sobre la configuracion `all_languages` del dataset `facebook/xnli`, usando un subconjunto de 10.000 ejemplos de entrenamiento, 2.000 de validacion y 2.000 de test. La configuracion fue: learning rate 2e-5, batch size 8 en entrenamiento y evaluacion, 2 epocas, weight decay 0,01 y evaluacion y guardado por epoca. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un fine-tuning supervisado convencional.

## Capacidades

- Clasificacion de pares de frases en tres clases: implicacion, neutral y contradiccion.
- Comprension de texto multilingue heredada del modelo base mBERT.
- Inferencia de relaciones logicas entre premisa e hipotesis en tareas de NLI.
- Uso como componente en pipelines de clasificacion de texto con la libreria transformers.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Experimentacion academica en NLI: util como punto de partida para comparar configuraciones de fine-tuning sobre XNLI en entornos con recursos limitados (Colab).
- Demostracion didactica de transformers encoder-only: sirve para ilustrar el flujo completo de tokenizacion por pares, entrenamiento con `AutoModelForSequenceClassification` y evaluacion.
- Deteccion de contradicciones en pares de frases: con las debidas reservas por su baja exactitud, puede emplearse en prototipos para marcar posibles inconsistencias entre dos textos.
- Filtrado preliminar en investigacion sobre verificacion de afirmaciones: como clasificador de bajo coste en etapas iniciales de un pipeline, siempre con revision humana.
- Base para comparativas de modelos multilingues: permite contrastar el efecto del tamano del subconjunto de entrenamiento frente a modelos NLI entrenados con el corpus completo.
- Docencia sobre evaluacion de modelos: su exactitud de 35,25 % constituye un caso practico para discutir limites de datos, epocas y metricas en proyectos academicos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de evaluacion sobre el subconjunto de test de 2.000 ejemplos:

| Metrica | Resultado |
|---|---|
| Test loss | 1,1007 |
| Test accuracy | 0,3525 (35,25 %) |
| Training loss final (tras 2 epocas) | 1,0961 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, XNLI completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo base de aproximadamente 178 M de parametros; no se detalla en la model card.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es suficiente; el entrenamiento se realizo en Google Colab, lo que indica requisitos modestos.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (pipeline de `text-classification`), y por compatibilidad con el formato estandar de BERT, tambien servidores de inferencia basados en transformers como TGI; no se documenta soporte especifico de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Soho77/mbert-xnli-multilingual | no disponible (base ~178 M) | 128 tokens | Apache 2.0 | Fine-tuning sobre 10.000 ejemplos de XNLI; exactitud de 35,25 % en test |
| google-bert/bert-base-multilingual-cased | ~178 M | 512 tokens | Apache 2.0 | Modelo base preentrenado, sin fine-tuning para NLI |
| Modelos NLI multilingues basados en XLM-R o mBERT entrenados con XNLI completo | no disponible | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Exactitud muy baja (35,25 %) en el subconjunto de test, cercana a la de un clasificador trivial en un problema de tres clases; no es apto para uso en produccion.
- Entrenado con solo 10.000 ejemplos y 2 epocas, frente a los 392.702 ejemplos del conjunto de entrenamiento completo de XNLI.
- Longitud maxima de 128 tokens, lo que trunca premisas o hipotesis largas.
- Riesgo elevado de alucinacion en el sentido de predicciones sin fundamento; el modelo no genera texto, pero sus clasificaciones pueden ser arbitrarias.
- No se documentan sesgos especificos, aunque al heredar mBERT puede reproducir sesgos del corpus de preentrenamiento.
- Licencia Apache 2.0, que permite uso comercial, pero el bajo rendimiento desaconseja cualquier aplicacion real.
- Proyecto academico sin mantenimiento documentado; descargas y likes nulos en el momento de la consulta.
- La model card advierte que los resultados no deben interpretarse como el rendimiento del mBERT original ni como referencia de benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soho77/mbert-xnli-multilingual
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Dataset XNLI en Hugging Face: https://huggingface.co/datasets/facebook/xnli
