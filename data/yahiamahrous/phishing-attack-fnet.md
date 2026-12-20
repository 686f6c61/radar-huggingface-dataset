# YahiaMahrous/phishing-attack-fnet

## Resumen

`YahiaMahrous/phishing-attack-fnet` es un modelo de clasificación de texto basado en FNet-base, desarrollado por Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University) y publicado en Hugging Face bajo licencia Apache 2.0. Su tarea es clasificar una petición HTTP o una dirección web como Normal (clase 0) o Ataque (clase 1), cubriendo inyección SQL, XSS y otros payloads maliciosos.

El modelo parte de `google/fnet-base` y se ha afinado en dos etapas: primero para detección de phishing en correos (`YahiaMahrous/phishing-fnet`) y después específicamente para detección de ataques en peticiones web. La entrada es un par de secuencias (método y ruta, más parámetros decodificados) truncado a 128 tokens. Con 82,86 millones de parámetros y un repositorio de 0,3 GB, es un modelo ligero orientado a inferencia rápida en producción.

Su relevancia actual radica en que FNet sustituye la atención por una transformada de Fourier, lo que reduce el coste computacional frente a BERT y permite entrenar en 15 minutos sobre una GPU de consumo (AMD Radeon RX 9060 XT, 16 GB). El modelo se distribuye junto a variantes BERT y DeBERTa para comparación directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FNet (transformer con mezcla por transformada de Fourier en lugar de self-attention) |
| Parametros totales | 82.862.594 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado y padding a 128) |
| Tipos de cuantizacion | no disponible (pesos en fp16/safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

FNet es una arquitectura transformer en la que las capas de self-attention se reemplazan por una transformada de Fourier 2D sin parámetros, lo que reduce la complejidad computacional y el numero de parametros entrenables. El modelo base `google/fnet-base` se ha afinado en dos fases: primero como clasificador de phishing en correos y después, sobre ese checkpoint, para deteccion de ataques en peticiones web. La entrada es un par de secuencias (método y ruta HTTP, y parametros decodificados con `urllib.parse.unquote_plus`), truncado a 128 tokens. FNet no usa `attention_mask`, por lo que en inferencia debe eliminarse esa clave del batch.

Los datos de entrenamiento combinan el dataset CSIC 2010 HTTP (espejo en Hugging Face `b1nch3f/csic-dataset`, sin duplicados, split estratificado 70/15/15) con parametros reales extraidos del split de entrenamiento de PhreshPhish: cada parametro aparece una vez como normal y otra con un valor sustituido por un payload de ataque (ataques de entrenamiento de CSIC y unos 40 payloads de manual que cubren 13 tipos de ataque). El conjunto de entrenamiento tiene 42.302 filas y el de validacion 7.021. Hiperparametros: AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10% de warm-up, batch 16, 3 épocas, gradient clipping 1,0, fp16, semilla 42, mejor checkpoint por F1 de validacion (0,9760). Entrenamiento sobre AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27.

## Capacidades

- Clasificacion binaria de peticiones HTTP o direcciones web en Normal (0) o Ataque (1).
- Deteccion de inyeccion SQL, XSS y otros payloads maliciosos (13 tipos de ataque cubiertos en el entrenamiento).
- Procesamiento de pares de secuencias: método y ruta HTTP, más parametros decodificados.
- Inferencia rapida y ligera gracias a la arquitectura FNet (sin attention mask).
- No soporta tool calling, agentes, razonamiento multi-paso ni vision.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Deteccion de ataques en un WAF (web application firewall): el modelo puede actuar como señal adicional junto a reglas de patrones para clasificar peticiones HTTP entrantes y marcar como sospechosas aquellas con payloads maliciosos, aprovechando su coste computacional bajo.
- Analisis de logs de acceso web: procesar en lote peticiones historicas de un servidor para identificar intentos de inyeccion SQL o XSS y priorizar la revision de incidentes.
- Filtrado previo en una pasarela API: clasificar parametros de consulta antes de que lleguen al backend, usando el modelo como una capa ligera de defensa en profundidad.
- Generacion de alertas en pipelines de seguridad: integrar el modelo en un sistema SIEM para puntuar peticiones y emitir alertas cuando la probabilidad de ataque supere un umbral configurable.
- Investigacion y evaluacion de modelos de deteccion web: el modelo sirve como referencia FNet frente a las variantes BERT y DeBERTa del mismo autor para comparar rendimiento y coste en tareas de clasificacion de ataques.
- Demo interactiva para validacion manual: la aplicacion Streamlit del autor ("Check a URL") permite probar direcciones concretas y ver la probabilidad de ataque, util para analistas que quieran contrastar una URL sospechosa.
- Clasificacion de parametros en URLs de phishing: aunque el modelo de correo es el principal para phishing, este modelo puede procesar las URLs y parametros asociados para señalar componentes sospechosos.

## Benchmarks y rendimiento

Resultados en el conjunto de test de CSIC (5.150 peticiones):

| Metrica | FNet-base (este modelo) | BERT-base | DeBERTa-v3-xsmall |
|---|---|---|---|
| Accuracy | 97,88% | 99,13% | 99,42% |
| Precision | 0,9917 | 0,9936 | 0,9983 |
| Recall | 0,9618 | 0,9873 | 0,9890 |
| F1 | 0,9765 | 0,9904 | 0,9936 |
| ROC-AUC | 0,9960 | 0,9987 | 0,9983 |
| Falsos negativos | 90 | 30 | 26 |
| Falsas alarmas | 19 | 15 | 4 |
| Tiempo de entrenamiento (3 épocas, GPU) | 15 min | 15 min | 11 min |
| Accuracy en el test de correos tras este entrenamiento | 92,18% | 95,89% | 94,51% |

Prueba sobre direcciones web reales (parametros normales del split de test de PhreshPhish, nunca vistos en entrenamiento, y los mismos parametros con un valor sustituido por un payload de ataque retenido):

| Detector | Falsas alarmas en parametros reales normales | Ataques detectados |
|---|---|---|
| 13 reglas | 0,20% (7 de 3.506) | 62,26% |
| FNet (solo CSIC) | 91,76% (3.217 de 3.506) | 99,80% |
| FNet (este modelo) | 8,01% (281 de 3.506) | 95,46% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 82,86 millones de parametros en fp16 el modelo ocupa aproximadamente 0,17 GB de pesos, por lo que cabe en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno sobre AMD Radeon RX 9060 XT (16 GB) con ROCm.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers (PyTorch), endpoints compatibles con Hugging Face (tag `endpoints_compatible`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el entrenamiento de 3 épocas tardo 15 minutos en una GPU de consumo, lo que sugiere inferencia muy rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test CSIC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YahiaMahrous/phishing-attack-fnet (este) | 82,86 M | 128 tokens | 97,88% | Apache 2.0 | Hugging Face |
| YahiaMahrous/phishing-attack-bert | no disponible | no disponible | 99,13% | no disponible | Hugging Face |
| YahiaMahrous/phishing-attack-deberta | no disponible | no disponible | 99,42% | no disponible | Hugging Face |
| google/fnet-base (base) | 82,86 M | 512 tokens (base) | no aplica (modelo base) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los parametros normales reales provienen mayoritariamente de direcciones de sitios de phishing (las paginas legitimas en PhreshPhish casi nunca tienen parametros); son parametros ordinarios, no ataques, pero no son una muestra representativa de todos los sitios web.
- Solo habia 62 payloads de ataque distintos retenidos para la prueba con direcciones reales.
- Genera mas falsas alarmas que reglas de patrones simples: la aplicacion web del autor usa 13 reglas para el veredicto de ataque y reporta este modelo como una señal separada de "sospechoso".
- Tras este entrenamiento el modelo es mucho mas debil en correos (92,18% frente a 95,89% de BERT y 94,51% de DeBERTa): para correos debe usarse el modelo especifico `YahiaMahrous/phishing-fnet`.
- Solo ingles.
- Es una señal entre varias, no una garantia: no debe usarse como unico mecanismo de defensa.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si existe riesgo de clasificacion erronea en entradas fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-attack-fnet
- Modelo base de correo: https://huggingface.co/YahiaMahrous/phishing-fnet
- Modelo base original: https://huggingface.co/google/fnet-base
- Modelo companion BERT: https://huggingface.co/YahiaMahrous/phishing-attack-bert
- Modelo companion DeBERTa: https://huggingface.co/YahiaMahrous/phishing-attack-deberta
- Demo en vivo (Streamlit): https://phishing-bert-vs-fnet.streamlit.app/
- Codigo, notebooks e informe: https://github.com/yahia-dev237/phishing-email-detection
- Dataset CSIC (espejo): https://huggingface.co/datasets/b1nch3f/csic-dataset
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
