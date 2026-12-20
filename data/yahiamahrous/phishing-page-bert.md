# YahiaMahrous/phishing-page-bert

## Resumen

YahiaMahrous/phishing-page-bert es un modelo de clasificación de texto basado en BERT-base que distingue páginas web legítimas (clase 0) de páginas de phishing (clase 1) a partir del título y el texto visible de la página. Lo desarrolla Yahia Mahrous (Alexandria National University) y parte de un modelo previo de detección de phishing en correos, YahiaMahrous/phishing-bert, a su vez ajustado desde bert-base-uncased, sobre el que se realizó un segundo ajuste fino específico para páginas web.

El modelo resuelve la tarea de web-page-classification en inglés: recibe un par de secuencias (título y texto visible, hasta 4.000 caracteres recortados a 256 tokens) y devuelve una probabilidad de phishing. Es relevante porque el phishing sigue siendo uno de los vectores de ataque más habituales y un clasificador ligero de 109 millones de parámetros (0,4 GB en el repositorio) puede integrarse en pipelines de navegación, filtros de correo o sistemas de alerta en tiempo real sin requerir GPU de gran tamaño.

La ficha se apoya en la model card del autor, que publica resultados sobre un conjunto de test retenido de 102.240 páginas y compara el modelo con dos alternativas de la misma familia (FNet-base y DeBERTa-v3-xsmall).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (bidireccional) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada truncada a 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otros datos técnicos: pipeline text-classification, modelo base YahiaMahrous/phishing-bert, tamaño del repositorio 0,4 GB, etiquetas de la Hub: transformers, safetensors, bert, text-classification, phishing-detection, web-page-classification, text-embeddings-inference, endpoints_compatible.

## Arquitectura y entrenamiento

El modelo es un encoder BERT-base (12 capas, 768 de dimensión oculta, 109,5 millones de parámetros) con una cabeza de clasificación binaria de dos clases. La entrada es un par de secuencias: primero el título de la página y después el texto visible (scripts, estilos y partes ocultas eliminados, enlaces escritos como `hxxp://` para que no sean clicables), con un máximo de 4.000 caracteres que se truncan o rellenan a 256 tokens. El extractor de texto está en `src/page_fetch.py` (función `page_features`) del repositorio de GitHub.

El ajuste fino se realizó sobre el dataset PhreshPhish (Hugging Face, licencia CC BY 4.0), solo páginas en inglés. El HTML se convirtió a título + texto visible en Google Colab y luego se descartó; se eliminaron páginas vacías, páginas con etiquetas contradictorias y duplicados (muchos kits de phishing son copias). El split oficial de test se usó como test (102.240 páginas) y el split oficial de train se dividió 85/15 en train (275.855 filas) y validación (48.681 filas). Los hiperparámetros, idénticos para los tres modelos comparados, fueron: AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10 % de warm-up, batch 16, 3 épocas, gradient clipping 1.0, fp16 mixed precision, semilla 42 y selección del mejor checkpoint por F1 de validación (mejor F1 de validación: 0,9726). El entrenamiento se hizo en una AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27.

## Capacidades

- Clasificación binaria de texto: etiqueta cada página como Legitimate (0) o Phishing (1) con probabilidad asociada.
- Detección de phishing en páginas web a partir de título y texto visible (no de HTML crudo).
- Trabajo con entradas en formato de par de secuencias (title, visible_text) mediante el tokenizador de BERT.
- Compatible con la librería transformers (`AutoTokenizer`, `AutoModelForSequenceClassification`) y con Text Embeddings Inference / endpoints compatibles.
- Capacidad multilingüe: no; solo inglés.
- Tool calling / function calling: no disponible (modelo de clasificación, no generativo).
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Filtrado de phishing en navegadores o extensiones: el modelo puede puntuar el título y el texto visible de una página antes de mostrarla o al cargarla, y mostrar un aviso si la probabilidad de phishing supera un umbral; su tamaño (0,4 GB, 109 M de parámetros) permite ejecutarlo en CPU o en GPU de consumo.
- Clasificación por lotes de páginas rastreadas: en un pipeline de crawling o de monitorización de dominios, se extrae título y texto visible con `page_features` y se clasifica cada URL; el modelo procesa 102.240 páginas de test en el benchmark publicado.
- Sistemas de alerta para equipos de seguridad (SOC): como una señal más en un conjunto de detectores (reputación de dominio, análisis de URL, reglas), el clasificador aporta una probabilidad de phishing basada en contenido textual.
- Moderación de enlaces enviados por usuarios: en foros, chats o formularios, se clasifica la página enlazada antes de publicarla, con la ventaja de que el modelo es ligero y no requiere un LLM generativo.
- Investigación y reproducción académica: el repositorio de GitHub incluye código, notebooks y el informe, y el dataset PhreshPhish está publicado, lo que permite reproducir el ajuste fino y comparar con FNet-base y DeBERTa-v3-xsmall.
- Detección de páginas clonadas de inicio de sesión: el par título + texto visible (por ejemplo, "Sign in to your account" + "Email or phone Password Forgot password? Sign in") es exactamente el tipo de entrada para el que el modelo fue entrenado, útil para detectar kits de phishing que replican portales de login.
- Integración vía API con Text Embeddings Inference: los tags `text-embeddings-inference` y `endpoints_compatible` indican que puede desplegarse como endpoint de clasificación en infraestructura estándar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test retenido (102.240 páginas):

| Metrica | BERT-base (este modelo) | FNet-base | DeBERTa-v3-xsmall |
|---|---|---|---|
| Accuracy | 95,07 % | 94,78 % | 95,56 % |
| Precision | 0,9571 | 0,9468 | 0,9559 |
| Recall | 0,8083 | 0,8039 | 0,8333 |
| F1 | 0,8764 | 0,8695 | 0,8904 |
| ROC-AUC | 0,9802 | 0,9761 | 0,9832 |
| Falsos negativos (phishing no detectado) | 4.239 | 4.338 | 3.686 |
| Falsas alarmas | 802 | 998 | 851 |
| Tiempo de entrenamiento (3 épocas, GPU) | 182 min | 177 min | 158 min |
| Accuracy en el test de correo propio tras el ajuste | 75,28 % | 78,08 % | 83,53 % |

Mejor F1 de validación durante el entrenamiento: 0,9726. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para los 109,5 millones de parámetros, más el overhead de activaciones; en fp16 alrededor de 0,25-0,5 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; el autor entrenó en una AMD Radeon RX 9060 XT (16 GB) con ROCm, y para inferencia bastan RTX 3060, RTX 4090, A100 o H100 (estas últimas muy sobredimensionadas para este modelo).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se publican pesos GGUF ni ONNX, por lo que llama.cpp u Ollama no están soportados de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles de forma explícita; el tiempo de entrenamiento (182 min para 3 épocas sobre 275.855 filas) da una referencia indirecta de coste, pero no se publican medidas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | F1 | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| YahiaMahrous/phishing-page-bert (este) | 109,5 M | 256 tokens | 95,07 % | 0,8764 | 0,9802 | Apache 2.0 | Hugging Face |
| YahiaMahrous/phishing-page-fnet | no disponible en la ficha (FNet-base) | 256 tokens | 94,78 % | 0,8695 | 0,9761 | no disponible | Hugging Face |
| YahiaMahrous/phishing-page-deberta | no disponible en la ficha (DeBERTa-v3-xsmall) | 256 tokens | 95,56 % | 0,8904 | 0,9832 | no disponible | Hugging Face |
| YahiaMahrous/phishing-bert (modelo de correo) | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Los tres modelos de página se entrenaron con los mismos datos e hiperparámetros; DeBERTa-v3-xsmall obtiene el mejor rendimiento en todas las métricas (F1 0,8904 frente a 0,8764 de BERT-base), mientras que FNet-base es el más rápido de entrenar (177 min) pero el peor en métricas. El modelo de correo original mantiene su precisión completa para correos, pero este modelo de página rinde mucho peor en correos (75,28 % de accuracy tras el ajuste), por lo que no son intercambiables.

## Limitaciones y advertencias

- Solo lee el texto visible: no analiza imágenes, diseño ni logotipos, por lo que una página predominantemente gráfica es difícil de clasificar.
- Páginas que muestran contenido distinto a visitantes automatizados pueden ocultarse al modelo (cloaking).
- Las páginas de test se recogieron después de las de entrenamiento, lo que introduce deriva temporal; el rendimiento en producción puede degradarse con el tiempo.
- Tras el ajuste fino en páginas, el modelo es mucho más débil en correos (75,28 % de accuracy): para correos debe usarse YahiaMahrous/phishing-bert.
- Solo inglés: no cubre páginas en otros idiomas.
- Es una señal más entre varias, no una garantía: no debe usarse como único mecanismo de decisión.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: 4.239 falsos negativos y 802 falsas alarmas en el test.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- Para producción conviene fijar un umbral de probabilidad ajustado al coste relativo de falsos positivos y falsos negativos, y combinar con reputación de dominio y análisis de URL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-page-bert
- Modelo base (correo): https://huggingface.co/YahiaMahrous/phishing-bert
- BERT-base original: https://huggingface.co/bert-base-uncased
- Modelo compañero FNet: https://huggingface.co/YahiaMahrous/phishing-page-fnet
- Modelo compañero DeBERTa: https://huggingface.co/YahiaMahrous/phishing-page-deberta
- Demo en vivo (Streamlit): https://phishing-bert-vs-fnet.streamlit.app/
- Código, notebooks y informe: https://github.com/yahia-dev237/phishing-email-detection
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
