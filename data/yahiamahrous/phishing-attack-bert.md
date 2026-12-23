# YahiaMahrous/phishing-attack-bert

## Resumen

`YahiaMahrous/phishing-attack-bert` es un clasificador binario de peticiones HTTP y direcciones web desarrollado por Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University), bajo la supervision de la Dra. Fatma Hossam. Su tarea es etiquetar una entrada como Normal (clase 0) o Attack (clase 1), cubriendo inyeccion SQL, XSS y otros payloads de ataque web. Parte de `bert-base-uncased` a traves del modelo intermedio de phishing por correo `YahiaMahrous/phishing-bert` y se reajusta despues especificamente para esta tarea.

El modelo tiene 109.483.778 parametros y una ventana de 128 tokens. La entrada se construye como par de frases: metodo y ruta HTTP (`GET /search`) en el primer segmento y parametros decodificados (`q=red shoes&page=2`) en el segundo. Sobre el conjunto de test retenido de CSIC 2010 (5.150 peticiones) alcanza un 99,13 % de accuracy y un F1 de 0,9904, con 30 falsos negativos y 15 falsas alarmas.

Su relevancia practica esta en que sustituye heuristicas de expresiones regulares por un clasificador semantico que generaliza a payloads no vistos, aunque con una tasa de falsas alarmas sobre trafico real (2,45 %) superior a la de un conjunto de 13 reglas (0,20 %). Se publica con licencia Apache 2.0 y formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, bidireccional) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior via transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-classification (clasificacion binaria) |
| Modelo base | YahiaMahrous/phishing-bert (fine-tuned desde bert-base-uncased) |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 20 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT-base estandar con cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`), sin atencion dispersa ni mecanismos lineales: el propio autor indica que los modelos FNet de la comparativa son los que carecen de `attention_mask`. El modelo recibe un par de frases (metodo+ruta y parametros decodificados con `urllib.parse.unquote_plus`), truncado o rellenado a 128 tokens con `truncation="longest_first"` y `padding="max_length"`.

Los datos de entrenamiento combinan dos fuentes. Por un lado, el dataset CSIC 2010 HTTP (Consejo Superior de Investigaciones Cientificas), obtenido a traves del espejo de Hugging Face `b1nch3f/csic-dataset`, con duplicados eliminados y particion estratificada 70/15/15. Por otro, parametros reales extraidos de query strings del split de entrenamiento de PhreshPhish, cada uno en dos copias: una normal y otra con un unico valor sustituido por un payload de ataque (ataques del split de entrenamiento de CSIC y unos 40 payloads de manual que cubren 13 tipos de ataque). El objetivo de disenar los pares asi es que el modelo aprenda la forma del codigo de ataque y no la procedencia del sitio. El total es de 42.302 filas de entrenamiento y 7.021 de validacion, con un test retenido de 5.150 peticiones de CSIC sin modificar.

Hiperparametros: AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10 % de warm-up, batch 16, 3 epocas, gradient clipping 1,0, precision mixta fp16, semilla 42 y seleccion del mejor checkpoint por F1 de validacion (F1 de validacion maximo: 0,9896). El entrenamiento se ejecuto en una AMD Radeon RX 9060 XT de 16 GB con PyTorch 2.11 (ROCm) y Transformers 5.27, en unos 15 minutos.

## Capacidades

- Clasificacion binaria de peticiones HTTP y URLs: Normal (0) frente a Attack (1).
- Deteccion de inyeccion SQL, XSS y otros payloads web, entrenada sobre 13 tipos de ataque.
- Generalizacion a payloads de ataque no vistos durante el entrenamiento (95,89 % de ataques detectados sobre parametros reales de PhreshPhish).
- Entrada en formato de par de frases (metodo+ruta, parametros), lo que separa la estructura de la peticion del contenido de los parametros.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento ni etiquetas think, ni de vision o audio.

## Casos de uso

- WAF (web application firewall) como senal complementaria: el modelo actua como segundo filtro sobre peticiones que ya pasan un conjunto de reglas regex, marcando como "sospechosas" las que superan un umbral de probabilidad de la clase 1. El propio autor lo integra asi en su aplicacion web, donde el veredicto de ataque lo dan 13 reglas y este modelo se reporta como senal separada.
- Analisis de logs HTTP en batch: clasificar peticiones historicas de un servidor web para priorizar la revision manual de incidentes, con un coste de inferencia bajo (109 M de parametros, 128 tokens de entrada).
- Deteccion de inyeccion SQL y XSS en APIs: inspeccionar el metodo, la ruta y los parametros decodificados de cada llamada antes de que lleguen al backend, aprovechando que el modelo aprende la forma del payload y no la URL concreta.
- Enriquecimiento de alertas SIEM: etiquetar eventos de red con una probabilidad de ataque que permita ordenar la cola de triaje de un SOC.
- Investigacion y evaluacion de modelos: servir como baseline reproducible de clasificacion de ataques web, con hiperparametros y particiones documentados, para comparar con FNet y DeBERTa en el mismo pipeline.
- Filtrado previo en entornos de desarrollo: marcar peticiones sospechosas en un proxy de pruebas para revisar manualmente antes de desplegar reglas nuevas, aceptando la tasa de falsas alarmas del 2,45 %.
- No es adecuado para clasificar correos de phishing: tras este reajuste la precision sobre el conjunto de test de correo cae al 95,89 %, por lo que para ese caso debe usarse `YahiaMahrous/phishing-bert`.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido de CSIC 2010 (5.150 peticiones), comparados con los modelos hermanos entrenados con los mismos ajustes:

| Metrica | BERT-base (este modelo) | FNet-base | DeBERTa-v3-xsmall |
|---|---|---|---|
| Accuracy | 99,13 % | 97,88 % | 99,42 % |
| Precision | 0,9936 | 0,9917 | 0,9983 |
| Recall | 0,9873 | 0,9618 | 0,9890 |
| F1 | 0,9904 | 0,9765 | 0,9936 |
| ROC-AUC | 0,9987 | 0,9960 | 0,9983 |
| Falsos negativos | 30 | 90 | 26 |
| Falsas alarmas | 15 | 19 | 4 |
| Tiempo de entrenamiento (3 epocas, GPU) | 15 min | 15 min | 11 min |
| Accuracy en el test de correo tras el reajuste | 95,89 % | 92,18 % | 94,51 % |

Prueba sobre direcciones web reales (parametros normales del split de test de PhreshPhish, nunca vistos en entrenamiento, y los mismos parametros con un valor sustituido por un payload retenido):

| Detector | Falsas alarmas sobre parametros reales normales | Ataques detectados |
|---|---|---|
| 13 reglas | 0,20 % (7 de 3.506) | 62,26 % |
| BERT (solo CSIC) | 99,86 % (3.501 de 3.506) | 100,00 % |
| BERT (este modelo) | 2,45 % (86 de 3.506) | 95,89 % |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,45 GB en fp32 (109 M de parametros) y unos 0,25 GB en fp16; el repositorio ocupa 0,4 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre. El entrenamiento se realizo en una AMD Radeon RX 9060 XT de 16 GB con ROCm, pero la inferencia cabe holgadamente en GPU consumer de gama baja (GTX 1650, RTX 3050) e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con soporte CUDA o ROCm, y en CPU con latencias de decenas de milisegundos por peticion.
- Opciones de despliegue: `transformers` (referencia), Text Embeddings Inference (el modelo esta etiquetado con `text-embeddings-inference` y `endpoints_compatible`), vLLM y TGI no aplican de forma nativa a clasificadores de secuencia; llama.cpp y Ollama no ofrecen soporte directo para cabezas de clasificacion BERT.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El entrenamiento completo (3 epocas sobre 42.302 filas) tardo 15 minutos en GPU, lo que da una idea del orden de magnitud del coste por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (CSIC test) | F1 | Licencia | Notas |
|---|---|---|---|---|---|---|
| YahiaMahrous/phishing-attack-bert | 109,5 M | 128 tokens | 99,13 % | 0,9904 | apache-2.0 | Este modelo; 2,45 % de falsas alarmas en URLs reales |
| YahiaMahrous/phishing-attack-deberta | no disponible | no disponible | 99,42 % | 0,9936 | no disponible en la informacion | DeBERTa-v3-xsmall; mejores metricas, menos falsas alarmas (4) |
| YahiaMahrous/phishing-attack-fnet | no disponible | no disponible | 97,88 % | 0,9765 | no disponible en la informacion | FNet-base; peor recall (0,9618) y 90 falsos negativos |
| Conjunto de 13 reglas | no aplica | no aplica | no disponible | no disponible | no aplica | 0,20 % de falsas alarmas, 62,26 % de ataques detectados |

Frente a los modelos hermanos, DeBERTa-v3-xsmall obtiene mejores resultados en todas las metricas y menos falsas alarmas, mientras que FNet-base es el mas debil en recall. La ventaja de este BERT-base es que sirve como referencia intermedia y que su arquitectura es la mas estandar de las tres para integrarse en pipelines de `transformers`.

## Limitaciones y advertencias

- Los parametros reales normales provienen mayoritariamente de direcciones de sitios de phishing (las paginas legitimas de PhreshPhish casi nunca llevan parametros); son parametros ordinarios, no ataques, pero no son una muestra representativa de todos los sitios web.
- Solo habia 62 payloads de ataque retenidos distintos para la prueba sobre direcciones reales, por lo que la cifra de 95,89 % de ataques detectados tiene un soporte estadistico limitado.
- Genera mas falsas alarmas que reglas de patron simples (2,45 % frente a 0,20 %), por lo que el autor no lo usa como veredicto unico en su aplicacion web.
- Tras este reajuste el modelo es mucho mas debil en correos (95,89 % de accuracy frente a la version de correo): para correos debe usarse `YahiaMahrous/phishing-bert`.
- Solo ingles.
- Es una senal mas entre varias, no una garantia: no debe usarse de forma aislada como unico mecanismo de defensa.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y negativos) ante payloads ofuscados o codificaciones no vistas en entrenamiento.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se documentan garantias ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-attack-bert
- Modelo base (phishing por correo): https://huggingface.co/YahiaMahrous/phishing-bert
- Modelo base original: https://huggingface.co/bert-base-uncased
- Modelo hermano FNet: https://huggingface.co/YahiaMahrous/phishing-attack-fnet
- Modelo hermano DeBERTa: https://huggingface.co/YahiaMahrous/phishing-attack-deberta
- Demo en Streamlit: https://phishing-bert-vs-fnet.streamlit.app/
- Codigo, notebooks y memoria: https://github.com/yahia-dev237/phishing-email-detection
- Dataset CSIC 2010 (espejo): https://huggingface.co/datasets/b1nch3f/csic-dataset
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
