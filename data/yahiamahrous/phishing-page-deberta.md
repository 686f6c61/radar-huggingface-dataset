# YahiaMahrous/phishing-page-deberta

## Resumen

YahiaMahrous/phishing-page-deberta es un modelo de clasificación de texto en inglés, basado en DeBERTa-v3-xsmall, desarrollado por Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University) para detectar páginas web de phishing a partir de su título y texto visible. El modelo devuelve una etiqueta binaria: Legitimate (0) o Phishing (1).

Se trata de un fine-tuning en dos etapas: parte de microsoft/deberta-v3-xsmall, se ajusta primero para detección de phishing en correos (YahiaMahrous/phishing-deberta) y después se afina específicamente sobre páginas web usando el conjunto PhreshPhish. Con 70,8 millones de parámetros y un contexto de 256 tokens, es un modelo compacto orientado a inferencia de baja latencia en pipelines de seguridad web.

Su relevancia radica en que ofrece una alternativa ligera y desplegable (repo de 0,3 GB, licencia Apache 2.0) que supera en accuracy y F1 a BERT-base y FNet-base entrenados con la misma configuración, con un tiempo de entrenamiento menor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-xsmall (transformer encoder con disentangled attention) |
| Parámetros totales | 70.830.722 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado con `truncation="longest_first"`) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DeBERTa-v3-xsmall, un transformer encoder que introduce el mecanismo de disentangled attention y un tokenizador SentencePiece. Se utiliza como clasificador de secuencias binario (`AutoModelForSequenceClassification`), tomando como entrada un par de secuencias: el título de la página y su texto visible (scripts, estilos y partes ocultas eliminados, máximo 4.000 caracteres, enlaces escritos como `hxxp://`), truncado o rellenado a 256 tokens.

El entrenamiento se realizó sobre el dataset PhreshPhish (CC BY 4.0), solo páginas en inglés, tras eliminar páginas vacías, con etiquetas contradictorias y duplicados. Se usaron 275.855 filas de entrenamiento y 48.681 de validación (split oficial de train dividido 85/15), con el split oficial de test (102.240 páginas) como evaluación. Configuración: AdamW, learning rate 2e-5, weight decay 0.01, decaimiento lineal con 10% de warm-up, batch 16, 3 épocas, gradient clipping 1.0, fp16, semilla 42, selección del mejor checkpoint por F1 de validación (0.9705). Hardware: AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27. No se menciona RLHF ni DPO.

## Capacidades

- Clasificación binaria de texto: Legitimate (0) vs. Phishing (1) a partir de título y texto visible de una página web.
- Procesamiento de pares de secuencias (sentence pair): título como primera secuencia y cuerpo visible como segunda.
- Inferencia en inglés únicamente.
- Compatible con `text-embeddings-inference` y `endpoints_compatible` según los tags del Hub.
- No dispone de tool calling, capacidades de agente, razonamiento multi-step, visión, audio ni modo de pensamiento.

## Casos de uso

- Filtrado previo en navegadores o pasarelas web: clasificar el título y el texto visible de una URL antes de renderizarla, usando el pipeline de extracción (`page_features` en `src/page_fetch.py`) para obtener las dos secuencias de entrada.
- Sistemas de alerta anti-phishing en correo corporativo: como señal complementaria cuando el correo incluye enlaces a páginas sospechosas, combinando la salida del modelo con el modelo de correo `YahiaMahrous/phishing-deberta`.
- Monitorización de dominios recién registrados: ejecutar el clasificador sobre páginas recién creadas para priorizar revisiones manuales, aprovechando su bajo coste de inferencia (70,8 M de parámetros).
- Integración en pipelines de threat intelligence: enriquecer alertas con una probabilidad de phishing calculada sobre el texto de la página, con umbral ajustable según el ratio de falsos positivos tolerado.
- Detección en pasarelas de correo web (webmail): analizar el contenido textual de enlaces acortados o redirigidos antes de que el usuario acceda, dado que el modelo solo necesita título y texto.
- Evaluación comparativa de modelos de seguridad: usar este DeBERTa-v3-xsmall como referencia frente a BERT-base y FNet-base en experimentos de detección de phishing, con métricas reproducibles sobre PhreshPhish.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (102.240 páginas), según la model card:

| Métrica | DeBERTa-v3-xsmall (este modelo) | BERT-base | FNet-base |
|---|---|---|---|
| Accuracy | 95,56% | 95,07% | 94,78% |
| Precision | 0,9559 | 0,9571 | 0,9468 |
| Recall | 0,8333 | 0,8083 | 0,8039 |
| F1 | 0,8904 | 0,8764 | 0,8695 |
| ROC-AUC | 0,9832 | 0,9802 | 0,9761 |
| Falsos negativos | 3.686 | 4.239 | 4.338 |
| Falsos positivos | 851 | 802 | 998 |
| Tiempo de entrenamiento (3 épocas, GPU) | 158 min | 182 min | 177 min |
| Accuracy en el test de correo tras el fine-tuning | 83,53% | 75,28% | 78,08% |

Mejor F1 de validación durante el entrenamiento: 0,9705.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32 para los 70,8 M de parámetros, más el overhead de activaciones; cómodo en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una AMD Radeon RX 9060 XT (16 GB) con ROCm. Funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes, e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles del Hub; no se indica soporte explícito de vLLM, llama.cpp u Ollama (al no haber pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (test) | F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YahiaMahrous/phishing-page-deberta | 70,8 M | 256 tokens | 95,56% | 0,8904 | Apache 2.0 | Hugging Face |
| YahiaMahrous/phishing-page-bert | no disponible | no disponible | 95,07% | 0,8764 | no disponible | Hugging Face |
| YahiaMahrous/phishing-page-fnet | no disponible | no disponible | 94,78% | 0,8695 | no disponible | Hugging Face |
| YahiaMahrous/phishing-deberta (correo) | no disponible | no disponible | no disponible (83,53% en test de correo tras este fine-tuning) | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo lee texto visible: imágenes, diseño y logotipos no se analizan, por lo que las páginas predominantemente gráficas son difíciles de clasificar.
- Las páginas que muestran contenido distinto a visitantes automatizados pueden evadir la detección.
- Las páginas de test se recogieron después de las de entrenamiento, lo que puede introducir deriva temporal en la evaluación.
- Tras este fine-tuning, el rendimiento en correos cae notablemente (83,53% de accuracy): para correos debe usarse el modelo `YahiaMahrous/phishing-deberta`.
- Solo inglés; no se ha validado en otros idiomas.
- Recall relativamente bajo (0,8333) con 3.686 falsos negativos: es una señal entre varias, no una garantía, y no debe usarse como único criterio de decisión.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia del dataset PhreshPhish (CC BY 4.0) si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-page-deberta
- Modelo base (correo): https://huggingface.co/YahiaMahrous/phishing-deberta
- Modelo original: https://huggingface.co/microsoft/deberta-v3-xsmall
- Demo en vivo: https://phishing-bert-vs-fnet.streamlit.app/
- Código, notebooks e informe: https://github.com/yahia-dev237/phishing-email-detection
- Modelos comparables: https://huggingface.co/YahiaMahrous/phishing-page-bert y https://huggingface.co/YahiaMahrous/phishing-page-fnet
- Dataset: https://huggingface.co/datasets/phreshphish/phreshphish
