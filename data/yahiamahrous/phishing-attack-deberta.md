# YahiaMahrous/phishing-attack-deberta

## Resumen

phishing-attack-deberta es un modelo de clasificacion de texto basado en DeBERTa-v3-xsmall (70,8 millones de parametros) desarrollado por Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University) que clasifica una peticion HTTP o una direccion web como Normal (clase 0) o Attack (clase 1), cubriendo inyeccion SQL, XSS y otros payloads de ataque web.

El modelo parte de phishing-deberta, un detector de phishing en correo electronico del mismo autor, y se reentrena especificamente sobre datos de peticiones HTTP. La entrada es un par de secuencias (metodo y ruta, por ejemplo "GET /shop/item.jsp", y parametros decodificados con urllib.parse.unquote_plus), truncado o rellenado a 128 tokens. Su relevancia practica radica en que combina el dataset CSIC 2010 con parametros reales de direcciones web del split de entrenamiento de PhreshPhish, lo que reduce drasticamente las falsas alarmas frente a versiones anteriores entrenadas solo con CSIC (de 98,92% a 2,31% en direcciones reales normales).

El modelo se publica con licencia Apache 2.0, en formato safetensors, solo para ingles, y esta disenado como una senal mas dentro de una cadena de deteccion, no como unico mecanismo de defensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (variante xsmall, transformer encoder con atencion desacoplada) |
| Parametros totales | 70.830.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado o rellenado a max_length=128) |
| Tipos de cuantizacion | no disponible (pesos en fp32/fp16; compatible con cuantizacion posterior via herramientas estandar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un DeBERTa-v3-xsmall (etiquetado como deberta-v2 en el Hub) con cabeza de clasificacion de secuencias para dos clases. Se inicializa desde YahiaMahrous/phishing-deberta, a su vez derivado de microsoft/deberta-v3-xsmall, y se ajusta finamente solo en la tarea de deteccion de ataques en peticiones web. La entrada es un par de oraciones: metodo y ruta como primera secuencia y parametros decodificados como segunda.

El conjunto de entrenamiento combina el dataset CSIC 2010 HTTP (espejo b1nch3f/csic-dataset, sin duplicados, split estratificado 70/15/15) con parametros reales de query strings del split de entrenamiento de PhreshPhish. Cada parametro real aparece dos veces: una como normal y otra con un valor sustituido por un payload de ataque (ataques de entrenamiento de CSIC mas unos 40 payloads de manual que cubren 13 tipos de ataque). Como solo cambia el payload entre las dos copias, el modelo aprende la forma del codigo de ataque y no la procedencia del sitio. Total: 42.302 filas de entrenamiento y 7.021 de validacion. El test es el split de test de CSIC sin modificar (5.150 peticiones).

Hiperparametros: AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10% de warm-up, batch 16, 3 epocas, gradient clipping 1,0, precision mixta fp16, semilla 42, mejor checkpoint por F1 de validacion (0,9910). Entrenamiento en una AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27, en 11 minutos.

## Capacidades

- Clasificacion binaria de peticiones HTTP o direcciones web en Normal (0) o Attack (1).
- Deteccion de inyeccion SQL, XSS y otros payloads de ataque web (13 tipos de ataque cubiertos en el entrenamiento).
- Procesamiento de pares de secuencias (metodo/ruta + parametros decodificados) con truncado a 128 tokens.
- Salida de probabilidades por clase mediante softmax sobre los logits.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- Solo ingles; sin capacidades de generacion, razonamiento multi-paso, tool calling ni agentes.

## Casos de uso

- Filtrado previo en un WAF o reverse proxy: el modelo clasifica cada peticion HTTP entrante (metodo/ruta + query string decodificado) y marca como sospechosas las que superan un umbral de probabilidad, como senal adicional a las reglas de patrones existentes.
- Analisis de logs forenses: procesar en lote peticiones historicas de un servidor web para localizar intentos de inyeccion SQL o XSS y priorizar la investigacion de incidentes.
- Deteccion de payloads en parametros de URL: al decodificar con urllib.parse.unquote_plus y pasar el par (ruta, parametros) al modelo, se detectan ataques ofuscados en query strings que las reglas simples no capturan.
- Senal complementaria en un pipeline de seguridad por capas: el autor lo integra en su aplicacion web como indicador "sospechoso" separado del veredicto de 13 reglas, aprovechando su alta tasa de deteccion (96,66% en direcciones reales) aunque con mas falsas alarmas.
- Monitorizacion de APIs: clasificar peticiones a endpoints con parametros de usuario para detectar intentos de ataque en tiempo casi real, dado que el modelo es pequeno (70,8 M de parametros) y la inferencia es rapida.
- Investigacion y evaluacion de modelos: servir como linea base reproducible (codigo, notebooks y split publicados) para comparar detectores basados en transformers frente a reglas o modelos BERT/FNet.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido de CSIC (5.150 peticiones):

| Metrica | DeBERTa-v3-xsmall (este modelo) | BERT-base | FNet-base |
|---|---|---|---|
| Accuracy | 99,42% | 99,13% | 97,88% |
| Precision | 0,9983 | 0,9936 | 0,9917 |
| Recall | 0,9890 | 0,9873 | 0,9618 |
| F1 | 0,9936 | 0,9904 | 0,9765 |
| ROC-AUC | 0,9983 | 0,9987 | 0,9960 |
| Falsos negativos | 26 | 30 | 90 |
| Falsas alarmas | 4 | 15 | 19 |
| Tiempo de entrenamiento (3 epocas, GPU) | 11 min | 15 min | 15 min |
| Accuracy en el test de correo electronico tras el entrenamiento | 94,51% | 95,89% | 92,18% |

Prueba sobre direcciones web reales (parametros normales del split de test de PhreshPhish, nunca vistos en entrenamiento, y los mismos parametros con un valor sustituido por un payload de ataque retenido):

| Detector | Falsas alarmas en parametros reales normales | Ataques detectados |
|---|---|---|
| 13 reglas | 0,20% (7 de 3.506) | 62,26% |
| DeBERTa (solo CSIC) | 98,92% (3.468 de 3.506) | 100,00% |
| DeBERTa (este modelo) | 2,31% (81 de 3.506) | 96,66% |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,3 GB en fp32 (70,8 M de parametros) y aproximadamente 0,15 GB en fp16; con overhead de runtime, menos de 1 GB en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entreno en una AMD Radeon RX 9060 XT (16 GB) con ROCm, y el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo y tambien en CPU para inferencia por lotes, dado su tamano reducido.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference, endpoints compatibles del Hub; tambien es viable exportarlo a ONNX o cuantizarlo para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento de 3 epocas sobre 42.302 filas tardo 11 minutos en una RX 9060 XT, lo que sugiere inferencia muy rapida por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en CSIC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phishing-attack-deberta (este) | 70,8 M | 128 tokens | 0,9936 | Apache 2.0 | Hugging Face |
| phishing-attack-bert | no disponible | no disponible | 0,9904 | no disponible | Hugging Face (YahiaMahrous) |
| phishing-attack-fnet | no disponible | no disponible | 0,9765 | no disponible | Hugging Face (YahiaMahrous) |
| phishing-deberta (modelo de correo) | no disponible | no disponible | no aplica (tarea de correo) | Apache 2.0 | Hugging Face (YahiaMahrous) |

Los tres modelos de ataque web se entrenaron con los mismos datos y ajustes; DeBERTa obtiene el mejor F1 (0,9936) y menos falsos negativos (26), BERT-base queda cerca (0,9904) y FNet-base es el mas debil (0,9765) aunque el mas rapido en teoria por su arquitectura sin atencion.

## Limitaciones y advertencias

- Los parametros reales normales provienen mayoritariamente de direcciones de sitios de phishing (las paginas legitimas de PhreshPhish casi nunca tienen parametros), por lo que no son una muestra representativa de todos los sitios web.
- Solo habia 62 payloads de ataque retenidos distintos para la prueba con direcciones reales, lo que limita la generalizacion de esa evaluacion.
- Genera mas falsas alarmas que reglas de patrones simples (2,31% frente a 0,20%); el autor lo usa como senal "sospechosa" separada y no como veredicto.
- Tras este entrenamiento el modelo es mucho mas debil en correos electronicos (94,51% de accuracy frente al modelo de correo original); para correos debe usarse phishing-deberta.
- Solo ingles: no se ha validado en otros idiomas.
- Es una senal entre varias, no una garantia: no debe usarse como unico mecanismo de defensa en produccion.
- Contexto limitado a 128 tokens: peticiones o parametros mas largos se truncan.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de los datasets de origen (CSIC 2010 y PhreshPhish) si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-attack-deberta
- Modelo base (correo): https://huggingface.co/YahiaMahrous/phishing-deberta
- Modelo original DeBERTa-v3-xsmall: https://huggingface.co/microsoft/deberta-v3-xsmall
- Demo en vivo: https://phishing-bert-vs-fnet.streamlit.app/
- Codigo, notebooks y reporte: https://github.com/yahia-dev237/phishing-email-detection
- Modelos acompanantes: https://huggingface.co/YahiaMahrous/phishing-attack-bert y https://huggingface.co/YahiaMahrous/phishing-attack-fnet
- Dataset CSIC 2010 (espejo): https://huggingface.co/datasets/b1nch3f/csic-dataset
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
