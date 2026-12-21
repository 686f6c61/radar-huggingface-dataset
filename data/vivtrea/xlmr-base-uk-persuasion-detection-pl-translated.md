# vivtrea/xlmr-base-uk-persuasion-detection-pl-translated

## Resumen

`vivtrea/xlmr-base-uk-persuasion-detection-pl-translated` es un clasificador binario de texto en ucraniano que determina si una frase parlamentaria contiene al menos una tecnica de persuasion. Lo desarrollan Andrii Hovorov, Iryna Svyrydenko y Roman Pempus en el marco del proyecto de curso "Detecting and Classifying Persuasion Techniques in Ukrainian Parliamentary Texts" (UCU NLP 2026), y corresponde a la Subtarea 1 de la tarea compartida SlavicNLP 2025 adaptada al ucraniano.

El modelo parte de `FacebookAI/xlm-roberta-base` (278 millones de parametros) y se ha ajustado fino sobre 2.809 fragmentos parlamentarios en polaco con etiquetas humanas, traducidos automaticamente al ucraniano con el LLM Lapa (`lapa-llm/lapa-v0.1.3-instruct`, cuantizacion 4-bit y decodificacion greedy). Es la variante base del modelo `vivtrea/xlmr-large-uk-persuasion-detection-pl-translated`, que obtiene puntuaciones superiores.

Su relevancia es metodologica: muestra una via de bajo coste para construir detectores de propaganda y persuasion en idiomas con pocos recursos etiquetados, reutilizando corpus anotados de un idioma eslavo cercano mediante traduccion automatica. El modelo es pequeno, se entrena en una GPU T4 de Kaggle y se despliega con la libreria `transformers` o mediante text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion binaria |
| Parametros totales | 278.045.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible de forma explicita; pesos en safetensors, compatible con fp16 |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa base con una cabeza de clasificacion binaria sobre la representacion del token `[CLS]`. La entrada se trunca a 256 tokens. El ajuste fino se realizo con learning rate 2e-5, tamano de lote 16, 4 epocas, precision fp16 sobre una GPU T4 de Kaggle, seleccionando la mejor epoca por F1 de validacion.

Los datos de entrenamiento provienen de `data/PL/train.csv` del corpus `SlavicNLP/SlavicPersuasionTechniques` (Piskorski et al., LREC 2026): 2.809 fragmentos parlamentarios polacos, mayoritariamente frases sueltas, de los cuales 1.496 contienen al menos una tecnica de persuasion. El texto se tradujo al ucraniano con Lapa y se conservo unicamente la version ucraniana. La etiqueta es 1 si el fragmento contiene alguna de las 25 tecnicas de la taxonomia y 0 en caso contrario. Se tomo una submuestra estratificada de 2.236 filas (`random_state=42`), dividida 90/10 de forma estratificada en 2.012 filas de entrenamiento y 224 de validacion. No se menciona uso de RLHF ni DPO; es un ajuste fino supervisado clasico.

## Capacidades

- Clasificacion binaria de texto: devuelve `neutral` (0) o `persuasive` (1) para una frase en ucraniano.
- Deteccion de al menos una tecnica de persuasion entre las 25 de la taxonomia del corpus SlavicPersuasionTechniques.
- Procesamiento de frases cortas (hasta 256 tokens), orientado a fragmentos parlamentarios.
- Inferencia mediante `transformers` pipeline `text-classification` y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Monitorizacion de discurso parlamentario: clasificar automaticamente intervenciones en ucraniano para marcar frases potencialmente persuasivas y priorizar su revision por analistas, aprovechando que el modelo procesa frases individuales a bajo coste.
- Investigacion en ciencias politicas: construir indicadores cuantitativos de densidad de persuasion en corpus de debates (por ejemplo ParlaMint-UA) y correlacionarlos con variables politicas.
- Filtrado previo en pipelines de moderacion: descartar rapidamente contenido neutral antes de aplicar modelos mas costosos de analisis fino de tecnicas concretas.
- Anotacion asistida: preetiquetar fragmentos para acelerar el etiquetado humano en nuevos corpus en ucraniano, con revision posterior dado el sesgo hacia la clase `persuasive`.
- Educacion y alfabetizacion mediatica: generar alertas sobre tecnicas de persuasion en textos politicos para herramientas divulgativas.
- Baseline de comparacion: servir como referencia base-size en experimentos de deteccion de propaganda multilingue frente a variantes large o modelos multilingues mayores.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test polaco (460 frases, 222 persuasivas, etiquetas humanas, traducidas al ucraniano con Lapa):

| Metrica | Valor |
|---|---|
| Accuracy | 0,750 |
| Precision | 0,703 |
| Recall | 0,833 |
| F1 | 0,763 |
| Macro F1 | 0,749 |

Los resultados se calculan con argmax (umbral 0,5 sobre P(persuasive)). El autor advierte de que el entrenamiento en fp16 no es determinista: una ejecucion anterior con ajustes identicos alcanzo F1 0,794.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (tamano del repo) y en torno a 0,6 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna; el propio entrenamiento se hizo en una T4 de Kaggle, por lo que una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 2060, RTX 3050 y superiores.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference y endpoints compatibles del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia por debajo de decenas de milisegundos por frase en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en la misma evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivtrea/xlmr-base-uk-persuasion-detection-pl-translated | 278 M | 256 tokens | 0,763 | no disponible | Hugging Face |
| vivtrea/xlmr-large-uk-persuasion-detection-pl-translated | no disponible (variante large de XLM-R) | no disponible | superior al base segun el autor; 0,81 sobre texto traducido y ~0,57 sobre ucraniano real | no disponible | Hugging Face |
| FacebookAI/xlm-roberta-base (modelo base sin ajustar) | 278 M | 512 tokens | no disponible (no es clasificador) | MIT | Hugging Face |

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre texto traducido automaticamente; el rendimiento sobre ucraniano real cae de forma acusada (el modelo large baja de 0,81 a aproximadamente 0,57 de F1 en habla ucraniana real).
- Sesgo hacia la clase `persuasive`: predice "persuasive" en el 57 % de las frases de test frente al 48 % de las etiquetas de referencia, lo que favorece el recall a costa de la precision.
- Clasificacion a nivel de frase y sin contexto; los resultados no son comparables con las puntuaciones a nivel de parrafo de la tarea compartida.
- La traduccion con Lapa puede introducir artefactos que el modelo aprenda como senales espurias.
- Licencia no especificada en la model card: conviene contactar con los autores antes de un uso comercial.
- No se ha publicado informacion sobre sesgos demograficos o politicos del modelo.
- El entrenamiento en fp16 no es determinista, por lo que los resultados pueden variar entre ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivtrea/xlmr-base-uk-persuasion-detection-pl-translated
- Variante large: https://huggingface.co/vivtrea/xlmr-large-uk-persuasion-detection-pl-translated
- Codigo del proyecto: https://github.com/vivtrea/2026_NLP_Course_Project_Detecting_Persuasion_UKRParlTexts
- Corpus SlavicPersuasionTechniques: https://github.com/SlavicNLP/SlavicPersuasionTechniques
- Dataset ParlaMint-UA persuasion: https://huggingface.co/datasets/vivtrea/parlamint-ua-persuasion
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- LLM de traduccion Lapa: https://huggingface.co/lapa-llm/lapa-v0.1.3-instruct
