# vivtrea/xlmr-base-uk-persuasion-techniques-pl-translated

## Resumen

`xlmr-base-uk-persuasion-techniques-pl-translated` es un modelo de clasificación de texto multi-etiqueta desarrollado por vivtrea (proyecto del curso UCU NLP 2026, firmado por Andrii Hovorov, Iryna Svyrydenko y Roman Pempus) que detecta 25 técnicas de persuasión en frases parlamentarias en ucraniano. Se construye mediante fine-tuning de `FacebookAI/xlm-roberta-base` sobre frases parlamentarias polacas con anotación humana traducidas automáticamente al ucraniano con el LLM Lapa.

El modelo resuelve la tarea de clasificación multi-etiqueta de técnicas de persuasión (Subtask 2 de la SlavicNLP 2025 Shared Task adaptada al ucraniano): una misma frase puede contener varias técnicas o ninguna. Es la variante base del proyecto, contraparte de una versión large del mismo autor que obtiene mejores resultados, especialmente en macro F1.

Su relevancia es metodológica: ilustra el uso de datos traducidos automáticamente para cubrir un idioma con pocos recursos anotados en un dominio especializado (debate parlamentario). Los resultados son modestos (micro F1 de 0,205 en el conjunto de test), por lo que debe considerarse un modelo experimental o de investigación más que una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (base), con cabeza de clasificación multi-etiqueta |
| Parametros totales | 278.062.873 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base); entrenamiento con `max_length=256` |
| Tipos de cuantizacion | No especificados en la model card; pesos en fp32/fp16 (fine-tuning en fp16) |
| Idiomas soportados | Ucraniano (uk), según la model card; el backbone es multilingüe (100 idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 1,1 GB) |
| Pipeline | text-classification |
| Etiquetas | 25 técnicas de persuasión (taxonomía SlavicNLP), salida sigmoide por etiqueta |
| Umbral recomendado | 0,3 global (también hay umbrales por técnica en `config.label_thresholds`) |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un encoder transformer preentrenado de forma multilingüe, al que se añade una cabeza de clasificación con 25 salidas independientes y activación sigmoide (clasificación multi-etiqueta). El entrenamiento usa `max_length=256`, learning rate 2e-5, batch size 8, 8 épocas y fp16 sobre una GPU Kaggle T4.

Los datos provienen de `data/PL/train.csv` del corpus SlavicNLP/SlavicPersuasionTechniques (Piskorski et al., LREC 2026): 2.809 fragmentos parlamentarios polacos con etiquetas humanas, traducidos al ucraniano con el LLM `lapa-llm/lapa-v0.1.3-instruct` en 4 bits; solo se usa el texto ucraniano. Se empleó una submuestra estratificada de 2.236 filas (misma que los modelos de detección, `random_state=42`), dividida 90/10 en 2.012 filas de entrenamiento y 224 de validación.

La innovación técnica principal está en la función de pérdida: BCE binaria ponderada, donde los positivos de cada técnica reciben un peso √(n_neg/n_pos) recortado al intervalo [1, 10]. Con BCE sin ponderar y learning rate 5e-5 el modelo colapsaba y no predecía ninguna técnica. La mejor época se eligió por micro F1 de validación con umbral 0,3; las dos primeras épocas no predijeron nada y el aprendizaje arrancó en la época 4.

## Capacidades

- Clasificación multi-etiqueta de 25 técnicas de persuasión en frases en ucraniano (por ejemplo `Loaded_Language`, `Doubt`, `Name_Calling-Labeling`, `Appeal_to_Fear-Prejudice`).
- Salida probabilística por técnica mediante sigmoide, con umbral global de 0,3 o umbrales por técnica.
- Detección de si una frase contiene alguna técnica de persuasión (uso binario tipo detector).
- Procesamiento a nivel de frase, sin contexto entre oraciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al backbone; el fine-tuning está orientado al ucraniano y entrenado solo con texto traducido.

## Casos de uso

- Análisis de discurso parlamentario: aplicar el modelo frase a frase sobre transcripciones para cuantificar la presencia de técnicas de persuasión por intervención o por partido, usando el umbral 0,3 como criba inicial.
- Investigación en ciencias políticas y comunicación: generar indicadores agregados de técnicas de persuasión en corpus ucranianos, con la cautela de que el modelo se entrenó en texto traducido.
- Detección preliminar de propaganda: usar la salida binaria de detector (F1 de 0,620 en test) para filtrar frases candidatas que luego revisa un anotador humano.
- Etiquetado asistido (human-in-the-loop): preanotar frases para acelerar la construcción de un corpus anotado en ucraniano, aprovechando que el modelo sobrepredice y por tanto no deja escapar candidatos (recall micro de 0,396).
- Línea base de investigación: servir como referencia base-size para comparar con la variante large del mismo autor o con modelos entrenados en datos nativos.
- Evaluación de sistemas de moderación o análisis de contenido: integrar el clasificador en un pipeline de análisis de textos políticos, siempre con revisión humana por los bajos valores de precisión.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test polaco (460 frases con etiquetas humanas, traducidas al ucraniano con Lapa):

| Umbrales | Micro F1 | Macro F1 | Micro P | Micro R | Group micro F1 | Group macro F1 | Como detector, F1 |
|---|---|---|---|---|---|---|---|
| 0,3 para todos | 0,205 | 0,104 | 0,138 | 0,396 | 0,384 | 0,284 | 0,620 |
| Ajustados por técnica | 0,142 | 0,103 | 0,086 | 0,415 | 0,351 | 0,319 | 0,681 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,1 GB en fp32 (278 millones de parámetros) y aproximadamente 0,55 GB en fp16; con cuantización a 8 bits bajaría a ~0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entrenó en una Kaggle T4 (16 GB). Para inferencia bastan GPUs como RTX 3060, RTX 4090 o incluso CPU.
- Cabe ampliamente en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, y en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: `transformers` (uso mostrado en la model card), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles (`endpoints_compatible`); también es posible exportar a ONNX por el tamaño reducido.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (micro F1 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`xlmr-base-uk-persuasion-techniques-pl-translated`) | 278 M | 512 (entrenado a 256) | 0,205 (umbral 0,3) | No disponible | Hugging Face |
| `vivtrea/xlmr-large-uk-persuasion-techniques-pl-translated` | No disponible (variante large de XLM-R) | No disponible | Claramente mejor, especialmente en macro F1 (sin cifras en la información) | No disponible | Hugging Face |
| `FacebookAI/xlm-roberta-base` (modelo base sin fine-tuning) | 278 M | 512 | No aplica (no clasifica técnicas de persuasión) | MIT (según el modelo original) | Hugging Face |

No se dispone de datos de otros clasificadores comparables de técnicas de persuasión en ucraniano en la información proporcionada.

## Limitaciones y advertencias

- Sobrepredicción: unas 2,3 técnicas por frase con umbral 0,3 (3,9 con umbrales ajustados), frente a 0,8 en las etiquetas de referencia; la precisión micro es de solo 0,138.
- Solo utiliza 14 de las 25 técnicas con umbral 0,3; las técnicas raras casi nunca se reconocen correctamente.
- Entrenado y evaluado únicamente con texto traducido automáticamente (Lapa); se esperan resultados peores en ucraniano real.
- Clasificación a nivel de frase, sin contexto entre oraciones.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Rendimiento bajo para producción: micro F1 de 0,205 y macro F1 de 0,104 hacen recomendable usarlo solo con revisión humana o como línea base de investigación.
- Riesgo de sesgo derivado de los datos fuente (debate parlamentario polaco traducido) y de la traducción automática.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivtrea/xlmr-base-uk-persuasion-techniques-pl-translated
- Variante large: https://huggingface.co/vivtrea/xlmr-large-uk-persuasion-techniques-pl-translated
- Código del proyecto: https://github.com/vivtrea/2026_NLP_Course_Project_Detecting_Persuasion_UKRParlTexts (notebook `classification/classification_pl_translated_2236.ipynb`)
- Corpus fuente (SlavicNLP): https://github.com/SlavicNLP/SlavicPersuasionTechniques
- Dataset ParlaMint-UA persuasion: https://huggingface.co/datasets/vivtrea/parlamint-ua-persuasion
- LLM de traducción: `lapa-llm/lapa-v0.1.3-instruct` (Hugging Face)
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
