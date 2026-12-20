# YahiaMahrous/phishing-url-fnet

## Resumen

`YahiaMahrous/phishing-url-fnet` es un modelo de clasificación de texto en inglés especializado en detectar direcciones URL maliciosas de phishing. Lo desarrolla Yahia Mahrous (Alexandria National University) como parte de un proyecto comparativo de detección de phishing por correo electrónico y por URL, y se construye en dos pasos: parte de `YahiaMahrous/phishing-fnet` (un FNet-base ya ajustado para phishing en correos) y se vuelve a ajustar específicamente sobre direcciones web.

El modelo se apoya en la arquitectura FNet de Google, un transformer que sustituye la auto-atención por una transformada de Fourier no aprendida (Fourier transform layer), lo que reduce el coste computacional respecto a BERT manteniendo una precisión competitiva. Recibe la URL dividida en dos segmentos (esquema+host y ruta), con un máximo de 64 tokens, y devuelve una probabilidad binaria: 0 para legítima y 1 para phishing.

Su relevancia radica en que ofrece una alternativa ligera y rápida (79 minutos de entrenamiento en 3 épocas sobre una GPU de consumo) dentro de una familia de tres modelos comparables (FNet, BERT y DeBERTa-v3-xsmall), con métricas publicadas sobre un conjunto de test de 133.218 URLs y licencia Apache 2.0, lo que facilita su integración en pipelines de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FNet (transformer con capas de transformada de Fourier en lugar de auto-atención) |
| Parametros totales | no disponible (modelo base: google/fnet-base, ~82M segun la arquitectura FNet-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (truncado/padding a 64 en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en fp16 durante entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de Transformers; no se especifica explícitamente en la model card) |

## Arquitectura y entrenamiento

El modelo es un FNet-base de Google, una arquitectura transformer que reemplaza las capas de auto-atención por una transformada de Fourier discreta no aprendida. Esta decisión reduce el coste de cómputo y memoria frente a BERT, a cambio de una ligera pérdida de precisión (94,30 % frente a 94,79 % de BERT-base en este mismo conjunto de test). No tiene `attention_mask`, un detalle importante en la inferencia: el código de ejemplo elimina explícitamente esa clave antes de la llamada al modelo.

El entrenamiento se realizó sobre el dataset PhreshPhish (URLs recopiladas entre julio de 2024 y diciembre de 2025, solo páginas en inglés, licencia CC BY 4.0). El split oficial de test (fechas posteriores) se reservó como test; el split oficial de train se dividió 85/15 en train y validación, eliminando URLs que aparecían también en test. Resultado: 353.475 filas de entrenamiento y 62.378 de validación. Hiperparámetros: AdamW, lr 2e-5, weight decay 0.01, decaimiento lineal con 10 % de warm-up, batch 16, 3 épocas, gradient clipping 1.0, fp16, seed 42, mejor checkpoint por F1 de validación (0,9845). Hardware: AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27.

Una decisión de diseño destacable es que la query (`?...`) y el fragmento (`#...`) se eliminan de la entrada: en los datos de entrenamiento casi ninguna URL legítima lleva query, así que el modelo aprendería el atajo "tiene `?` = phishing". La entrada se construye como par de secuencias: `scheme://host` y `path`.

## Capacidades

- Clasificación binaria de URLs: legítima (0) o phishing (1), a partir únicamente de la dirección web.
- Detección basada en señales léxicas y estructurales de la URL (dominio, subdominio, ruta, esquema).
- Inferencia ligera y rápida gracias a la arquitectura FNet sin auto-atención.
- Compatible con la librería Transformers (`AutoModelForSequenceClassification`) y con endpoints compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- Capacidad multilingüe: no disponible; solo inglés.
- No tiene visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de enlaces en clientes de correo: el modelo puede puntuar cada URL extraída de un mensaje antes de que el usuario haga clic, usando la probabilidad de la clase 1 como umbral configurable.
- Protección en navegadores o extensiones: integrado como paso previo a la resolución DNS, permite bloquear dominios sospechosos con una latencia muy baja gracias al coste reducido de FNet.
- Análisis de logs y tráfico web: clasificación por lotes de URLs registradas en proxies o firewalls para marcar dominios candidatos a revisión manual.
- Enriquecimiento de alertas SOC: añadir una puntuación de phishing a indicadores de compromiso (IoC) tipo URL dentro de una plataforma SIEM/SOAR.
- Detección en formularios y chats: validar en tiempo real enlaces enviados por usuarios en plataformas de mensajería o comentarios.
- Pipeline de entrenamiento y comparación de modelos: sirve como referencia ligera frente a BERT y DeBERTa en experimentos de detección de phishing, con código y notebooks publicados en el repositorio del autor.
- Combinación con el modelo de correo (`YahiaMahrous/phishing-fnet`) y con un modelo de página para una defensa en profundidad: la URL se clasifica aquí y el contenido de la página en un segundo modelo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (133.218 URLs):

| Metrica | FNet-base (este modelo) | BERT-base | DeBERTa-v3-xsmall |
|---|---|---|---|
| Accuracy | 94,30 % | 94,79 % | 94,85 % |
| Precision | 0,9812 | 0,9855 | 0,9850 |
| Recall | 0,8711 | 0,8799 | 0,8819 |
| F1 | 0,9229 | 0,9297 | 0,9306 |
| ROC-AUC | 0,9878 | 0,9906 | 0,9912 |
| Falsos negativos | 6.728 | 6.266 | 6.164 |
| Falsas alarmas | 870 | 676 | 700 |
| Tiempo de entrenamiento (3 épocas, GPU) | 79 min | 87 min | 69 min |
| Accuracy en el test de correo tras este ajuste | 85,68 % | 83,81 % | 94,26 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (FNet-base, ~82M parámetros) cabe holgadamente en GPUs de consumo, y en CPU es viable para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se hizo en una AMD Radeon RX 9060 XT de 16 GB con ROCm.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o equivalentes AMD.
- Opciones de despliegue: Transformers con PyTorch, endpoints compatibles con la API de Hugging Face, exportación a ONNX no documentada; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador de este tipo).
- Latencia y throughput estimados: no disponibles; el entrenamiento de 3 épocas en 79 minutos sobre una GPU de consumo sugiere una inferencia muy rápida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FNet-base (este modelo) | ~82M (base) | 64 tokens | 94,30 % | 0,9229 | Apache 2.0 | Hugging Face |
| BERT-base (`phishing-url-bert`) | ~110M (base) | 64 tokens | 94,79 % | 0,9297 | Apache 2.0 | Hugging Face |
| DeBERTa-v3-xsmall (`phishing-url-deberta`) | ~22M (base) | 64 tokens | 94,85 % | 0,9306 | Apache 2.0 | Hugging Face |

Los tres modelos se entrenaron con los mismos datos y ajustes, y los tres están publicados por el mismo autor. DeBERTa-v3-xsmall obtiene la mejor precisión y el mejor F1 con menos parámetros, mientras que FNet-base es el más rápido de entrenar y el que menos falsas alarmas produce (870 frente a 676 y 700, aunque con más falsos negativos).

## Limitaciones y advertencias

- Solo lee la dirección: un phishing alojado en una URL de aspecto normal no se detecta; debe combinarse con un modelo de contenido de página.
- El test se recopiló después del entrenamiento, por lo que la accuracy de test (94,30 %) es inferior a la de validación (F1 0,9845).
- En tráfico real el phishing es raro, así que incluso una tasa baja de falsas alarmas produce muchos falsos positivos en términos absolutos.
- Tras este ajuste el modelo es mucho más débil en correos (85,68 % de accuracy en el test de correo): para correos debe usarse `YahiaMahrous/phishing-fnet`.
- Solo inglés; no se ha evaluado en otros idiomas.
- Es una señal más entre varias, no una garantía: no debe usarse como único criterio de bloqueo.
- Riesgo de alucinación no aplica (es un clasificador), pero sí riesgo de sesgo hacia patrones léxicos aprendidos del dataset PhreshPhish.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (PhreshPhish) tiene licencia CC BY 4.0, con obligación de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-url-fnet
- Modelo base (correo): https://huggingface.co/YahiaMahrous/phishing-fnet
- Modelo base original: https://huggingface.co/google/fnet-base
- Modelo companion BERT: https://huggingface.co/YahiaMahrous/phishing-url-bert
- Modelo companion DeBERTa: https://huggingface.co/YahiaMahrous/phishing-url-deberta
- Demo en Streamlit: https://phishing-bert-vs-fnet.streamlit.app/
- Código, notebooks e informe: https://github.com/yahia-dev237/phishing-email-detection
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
