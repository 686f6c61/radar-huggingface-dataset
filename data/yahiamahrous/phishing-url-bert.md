# YahiaMahrous/phishing-url-bert

## Resumen

`YahiaMahrous/phishing-url-bert` es un modelo de clasificación de texto basado en BERT-base-uncased, ajustado específicamente para detectar si una URL es legítima (clase 0) o de phishing (clase 1) a partir únicamente de la dirección web. Lo desarrollan Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed, del departamento de Ingeniería de Computación y Comunicaciones (CCE) de la Alexandria National University (ANU), bajo la supervisión de la Dra. Fatma Hossam.

El modelo parte de `YahiaMahrous/phishing-bert`, un clasificador previo de phishing en correos electrónicos, y se ha reajustado exclusivamente sobre la tarea de clasificación de URLs. La entrada se construye como un par de secuencias: el esquema y el host (`https://www.example.com`) por un lado, y la ruta (`/account/login`) por otro, truncados o rellenados a 64 tokens. Se excluyen deliberadamente la query (`?...`) y el fragmento (`#...`) para evitar que el modelo aprenda atajos espurios presentes en los datos de entrenamiento.

Su relevancia práctica reside en que ofrece un clasificador ligero, con licencia Apache 2.0 y publicado en Hugging Face, entrenado sobre el conjunto PhreshPhish (URLs recogidas entre julio de 2024 y diciembre de 2025, solo páginas en inglés) y con métricas reportadas sobre un conjunto de test de 133.218 URLs. Está pensado como una señal más dentro de un sistema antiphishing, no como una garantía aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base-uncased (transformer encoder, fine-tuned) |
| Parametros totales | ~110 millones (BERT-base estándar; no se indica un recuento explícito en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (entrada truncada o rellenada a 64) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Transformers (safetensors/PyTorch; no se detalla explícitamente en la model card) |

## Arquitectura y entrenamiento

El modelo es un `AutoModelForSequenceClassification` sobre `bert-base-uncased`, con una cabeza de clasificación binaria. La entrada se forma como un par de oraciones (esquema+host y ruta), con truncamiento `longest_first` y longitud máxima de 64 tokens. La query y el fragmento de la URL se descartan de forma intencionada porque, en los datos de entrenamiento, casi ninguna URL legítima contiene query, por lo que el modelo aprendería el atajo "tiene `?` = phishing".

El entrenamiento se realizó sobre el conjunto de datos PhreshPhish (CC BY 4.0), con URLs recogidas de julio de 2024 a diciembre de 2025 y solo páginas en inglés. El split oficial de test se usó como test; el split oficial de train se dividió 85/15 en train y validación, eliminando de ambos las URLs que también aparecían en test. Filas de entrenamiento: 353.475; filas de validación: 62.378. Configuración: AdamW, learning rate 2e-5, weight decay 0.01, decaimiento lineal con 10% de warm-up, batch 16, 3 épocas, gradient clipping 1.0, precisión mixta fp16, semilla 42, mejor checkpoint por F1 de validación (mejor F1 de validación: 0.9863). Hardware: AMD Radeon RX 9060 XT (16 GB), PyTorch 2.11 (ROCm), Transformers 5.27.

## Capacidades

- Clasificación binaria de URLs en legítima (0) o phishing (1) a partir de la dirección.
- Entrada en formato de par de secuencias (esquema+host y ruta), con truncamiento a 64 tokens.
- Salida de logits y probabilidades por clase mediante `softmax`.
- Compatible con la librería `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`).
- Uso como señal auxiliar en pipelines de detección de phishing; la model card indica que debe combinarse con un modelo de página para cubrir casos en los que la URL parece legítima.
- Solo inglés.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Filtrado previo de URLs en correos y mensajes: el modelo clasifica la dirección antes de que el usuario haga clic, aprovechando su bajo coste computacional (BERT-base, 64 tokens) para procesar grandes volúmenes en tiempo real.
- Análisis de enlaces en pasarelas de navegación web: integrado como paso previo a la carga de una página, marca URLs sospechosas para revisión adicional o bloqueo.
- Enriquecimiento de alertas de seguridad (SIEM/SOAR): se añade la probabilidad de phishing como campo adicional en las alertas, ayudando a priorizar la triage.
- Detección de phishing en registros de red o proxies: se aplica a las URLs observadas en logs para señalar dominios o rutas sospechosas en tráfico histórico.
- Componente de un ensemble con el modelo de página: la model card recomienda combinar esta señal (basada solo en la URL) con un modelo que analice el contenido de la página para reducir falsos negativos.
- Investigación y evaluación de modelos: sirve como baseline reproducible (semilla 42, hiperparámetros documentados) para comparar con FNet-base y DeBERTa-v3-xsmall en tareas de clasificación de URLs.
- Filtrado en formularios o APIs de compartición de enlaces: validación en tiempo real de URLs introducidas por usuarios antes de publicarlas o enviarlas.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (133.218 URLs):

| Metrica | BERT-base (este modelo) | FNet-base | DeBERTa-v3-xsmall |
|---|---|---|---|
| Accuracy | 94.79% | 94.30% | 94.85% |
| Precision | 0.9855 | 0.9812 | 0.9850 |
| Recall | 0.8799 | 0.8711 | 0.8819 |
| F1 | 0.9297 | 0.9229 | 0.9306 |
| ROC-AUC | 0.9906 | 0.9878 | 0.9912 |
| Falsos negativos | 6.266 | 6.728 | 6.164 |
| Falsas alarmas | 676 | 870 | 700 |
| Tiempo de entrenamiento (3 épocas, GPU) | 87 min | 79 min | 69 min |
| Accuracy en el test de correos tras este entrenamiento | 83.81% | 85.68% | 94.26% |

Mejor F1 de validación durante el entrenamiento: 0.9863.

## Requisitos de hardware

- VRAM estimada para inferencia: no se detalla en la información proporcionada; por el tamaño de BERT-base (~110 M de parámetros) y la entrada de 64 tokens, la inferencia en fp16 requiere del orden de 1-2 GB de VRAM, aunque este dato no está confirmado en la model card.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una AMD Radeon RX 9060 XT (16 GB) con ROCm.
- Cabe en GPU de consumo: sí, por tamaño del modelo, aunque no se aporta una lista concreta de GPU verificadas.
- Opciones de despliegue: compatible con `transformers` (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YahiaMahrous/phishing-url-bert | ~110 M (BERT-base) | 64 tokens | 94.79% | 0.9297 | Apache 2.0 | Hugging Face |
| YahiaMahrous/phishing-url-fnet | No disponible | 64 tokens | 94.30% | 0.9229 | No disponible en la información | Hugging Face |
| YahiaMahrous/phishing-url-deberta | No disponible (DeBERTa-v3-xsmall) | 64 tokens | 94.85% | 0.9306 | No disponible en la información | Hugging Face |
| YahiaMahrous/phishing-bert (modelo de correo) | No disponible | No disponible | No disponible | No disponible | Apache 2.0 (según la model card del modelo base) | Hugging Face |

## Limitaciones y advertencias

- Solo lee la dirección: un phishing alojado en una URL de aspecto legítimo no se detecta; debe combinarse con un modelo de contenido de página.
- Las páginas de test se recogieron después de las de entrenamiento, lo que explica que la accuracy de test sea inferior a la de validación.
- En tráfico real el phishing es raro, por lo que incluso una tasa baja de falsas alarmas produce muchos falsos positivos (ver el informe del proyecto).
- Tras este entrenamiento el modelo es mucho más débil en correos (83.81% de accuracy en el test de correos): para correos debe usarse el modelo específico `YahiaMahrous/phishing-bert`.
- Solo inglés.
- Es una señal entre varias, no una garantía: no debe usarse de forma aislada.
- No se detallan sesgos conocidos ni riesgos de alucinación más allá de los falsos negativos y falsos positivos reportados.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-url-bert
- Modelo base (correo): https://huggingface.co/YahiaMahrous/phishing-bert
- Modelo companion FNet: https://huggingface.co/YahiaMahrous/phishing-url-fnet
- Modelo companion DeBERTa: https://huggingface.co/YahiaMahrous/phishing-url-deberta
- Demo en vivo (pestaña "Check a URL"): https://phishing-bert-vs-fnet.streamlit.app/
- Código, notebooks e informe: https://github.com/yahia-dev237/phishing-email-detection
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
- BERT-base-uncased: https://huggingface.co/bert-base-uncased
