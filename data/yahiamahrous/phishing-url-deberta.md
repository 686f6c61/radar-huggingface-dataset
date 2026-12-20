# YahiaMahrous/phishing-url-deberta

## Resumen

YahiaMahrous/phishing-url-deberta es un modelo de clasificación de texto basado en DeBERTa-v3-xsmall, desarrollado por Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University), que clasifica una dirección web (URL) como legítima (clase 0) o de phishing (clase 1) a partir únicamente de la propia dirección. Se obtuvo partiendo del modelo de phishing por correo electrónico YahiaMahrous/phishing-deberta (él mismo fine-tune de microsoft/deberta-v3-xsmall) y se reentrenó específicamente para la tarea de URL.

El modelo tiene 70.830.722 parámetros y un tamaño de repositorio de 0,3 GB, con soporte exclusivo para inglés. Su relevancia radica en que ofrece una señal rápida y ligera (basada solo en la estructura de la URL, sin renderizar la página) para pipelines de detección de phishing, con un ROC-AUC de 0,9912 y una precisión de 0,9850 en el conjunto de test de 133.218 URLs.

La entrada se construye como un par de secuencias (esquema y host, por un lado; path, por otro), truncadas a 64 tokens, excluyendo deliberadamente query y fragment para evitar sesgos aprendidos del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-xsmall (transformer encoder, fine-tune de microsoft/deberta-v3-xsmall) |
| Parametros totales | 70.830.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de entrada (truncado a 64 en el par esquema+host / path) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder DeBERTa-v3-xsmall con cabeza de clasificación de secuencias (2 clases), inicializado desde YahiaMahrous/phishing-deberta y reentrenado únicamente para clasificación de URLs. La entrada es un par de frases: `scheme://netloc` y `path` (o `/` si está vacío), truncado con `longest_first` a 64 tokens y padding a longitud máxima. La query (`?...`) y el fragment (`#...`) se descartan a propósito porque en los datos de entrenamiento casi ninguna URL legítima contiene query, lo que induciría el sesgo "tiene ? = phishing".

El entrenamiento usó el dataset PhreshPhish (Hugging Face, CC BY 4.0), con URLs recopiladas entre julio de 2024 y diciembre de 2025, solo páginas en inglés. El split oficial de test (fechas posteriores) se reservó como test; el split oficial de train se dividió 85/15 en train y validación, eliminando de ambos las URLs presentes en test. Filas de entrenamiento: 353.475; validación: 62.378. Hiperparámetros: AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10% de warm-up, batch 16, 3 épocas, gradient clipping 1,0, fp16, seed 42, mejor checkpoint por F1 de validación (mejor F1 de validación: 0,9858). Hardware: AMD Radeon RX 9060 XT (16 GB), PyTorch 2.11 (ROCm), Transformers 5.27.

## Capacidades

- Clasificación binaria de URLs en legítima (0) o phishing (1) a partir solo de la dirección.
- Clasificación de texto en inglés (pipeline `text-classification`).
- Entrada como par de secuencias (host + path) con truncado a 64 tokens.
- Compatible con `transformers`, `safetensors` y `text-embeddings-inference`; endpoints compatibles.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- No es multilingüe: solo inglés.

## Casos de uso

- Filtrado previo en pasarelas de correo y navegador: el modelo evalúa la URL de cada enlace entrante y marca como sospechosas las que superan un umbral de probabilidad, actuando como primera barrera antes de análisis más costosos (renderizado de página, sandboxing).
- Detección en tiempo real en navegadores o extensiones: al ser un modelo de 70,8 M de parámetros y 0,3 GB, puede ejecutarse en local y clasificar URLs antes de que el usuario haga clic, con latencia baja.
- Enriquecimiento de alertas SIEM/SOAR: se integra como paso de scoring en pipelines de seguridad para priorizar incidentes según la probabilidad de phishing de la URL implicada.
- Moderación de enlaces en foros, chats y plataformas UGC: clasifica URLs publicadas por usuarios y bloquea o revisa las marcadas como phishing.
- Análisis de campañas y threat intelligence: procesar lotes de URLs extraídas de correos o registros para agrupar y priorizar dominios sospechosos.
- Señal combinada con un modelo de página: la model card indica explícitamente que debe combinarse con un modelo que analice el contenido de la página, ya que este solo lee la dirección.
- Evaluación comparativa en investigación: sirve como baseline ligero (DeBERTa-v3-xsmall) frente a BERT-base y FNet-base entrenados con la misma configuración.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (133.218 URLs), según la model card:

| Metrica | DeBERTa-v3-xsmall (este modelo) | BERT-base | FNet-base |
|---|---|---|---|
| Accuracy | 94,85% | 94,79% | 94,30% |
| Precision | 0,9850 | 0,9855 | 0,9812 |
| Recall | 0,8819 | 0,8799 | 0,8711 |
| F1 | 0,9306 | 0,9297 | 0,9229 |
| ROC-AUC | 0,9912 | 0,9906 | 0,9878 |
| Falsos negativos | 6.164 | 6.266 | 6.728 |
| Falsas alarmas | 700 | 676 | 870 |
| Tiempo de entrenamiento (3 epocas, GPU) | 69 min | 87 min | 79 min |
| Accuracy en el test de correo tras el entrenamiento | 94,26% | 83,81% | 85,68% |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 70,8 M de parámetros y pesos en fp32 de aproximadamente 0,28 GB; en fp16 rondaría 0,14 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento se realizó en una AMD Radeon RX 9060 XT (16 GB) con ROCm. También funciona en CPU para inferencia de bajo volumen.
- Cabe en GPU consumer: sí, en prácticamente cualquier tarjeta (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (el repo está marcado como compatible) y endpoints compatibles del Hub. No se menciona soporte GGUF/llama.cpp ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test URLs) | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YahiaMahrous/phishing-url-deberta (este) | 70,8 M | 64 tokens | 0,9306 | 0,9912 | apache-2.0 | Hugging Face |
| YahiaMahrous/phishing-url-bert | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| YahiaMahrous/phishing-url-fnet | no disponible | no disponible | 0,9229 (FNet-base en la tabla comparativa) | 0,9878 | no disponible | Hugging Face |
| BERT-base (entrenado por los autores) | no disponible | no disponible | 0,9297 | 0,9906 | no disponible | no disponible |
| FNet-base (entrenado por los autores) | no disponible | no disponible | 0,9229 | 0,9878 | no disponible | no disponible |

Los modelos compañeros (phishing-url-bert, phishing-url-fnet) se entrenaron con la misma configuración; la model card indica que la tabla de resultados corresponde a las tres arquitecturas (DeBERTa-v3-xsmall, BERT-base, FNet-base).

## Limitaciones y advertencias

- Solo lee la dirección: una página de phishing alojada en una URL de aspecto legítimo no se detecta; debe combinarse con un modelo de contenido de página.
- Las páginas de test se recopilaron después de las de entrenamiento, por lo que la accuracy de test es inferior a la de validación (F1 de validación 0,9858 frente a F1 de test 0,9306).
- En tráfico real el phishing es raro, por lo que incluso una tasa baja de falsas alarmas produce muchos falsos positivos (700 falsas alarmas en el test).
- Tras este entrenamiento el modelo es mucho más débil en correos electrónicos (accuracy 94,26% en el test de correo frente a valores de referencia); para correos debe usarse YahiaMahrous/phishing-deberta.
- Solo inglés: no cubre URLs ni páginas en otros idiomas.
- Es una señal más entre varias y no una garantía; no debe usarse como único mecanismo de decisión.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución de dicha licencia.
- No se han publicado datos sobre sesgos específicos, latencia, throughput ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-url-deberta
- Modelo base (email phishing): https://huggingface.co/YahiaMahrous/phishing-deberta
- Modelo base original: https://huggingface.co/microsoft/deberta-v3-xsmall
- Modelos compañeros: https://huggingface.co/YahiaMahrous/phishing-url-bert y https://huggingface.co/YahiaMahrous/phishing-url-fnet
- Demo en vivo: https://phishing-bert-vs-fnet.streamlit.app/
- Código, notebooks y memoria: https://github.com/yahia-dev237/phishing-email-detection
- Dataset: https://huggingface.co/datasets/phreshphish/phreshphish
