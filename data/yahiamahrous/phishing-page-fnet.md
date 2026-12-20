# YahiaMahrous/phishing-page-fnet

## Resumen

YahiaMahrous/phishing-page-fnet es un modelo de clasificación de texto basado en FNet-base, desarrollado por Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University, ANU) y supervisado por la Dra. Fatma Hossam. Su tarea es determinar si una página web es legítima (clase 0) o de phishing (clase 1) a partir del título y el texto visible de la página, sin analizar imágenes ni diseño.

El modelo parte de YahiaMahrous/phishing-fnet (un detector de phishing en correos electrónicos, a su vez ajustado desde google/fnet-base) y se ha ajustado específicamente para la clasificación de páginas web. FNet sustituye la autoatención por una transformada de Fourier unidimensional, lo que reduce el coste computacional respecto a BERT manteniendo una arquitectura de tipo transformer.

Con 82.862.594 parámetros (82,9 M), una ventana de 256 tokens y un tamaño de repositorio de 0,3 GB, el modelo está pensado como una señal ligera dentro de un sistema de detección de phishing, no como un clasificador autónomo. En el conjunto de test retenido de 102.240 páginas alcanza un 94,78 % de accuracy y un F1 de 0,8695.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FNet (transformer sin autoatención, con transformada de Fourier unidimensional) |
| Parametros totales | 82.862.594 (82,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada truncada o rellenada a 256) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors fp16/fp32 es convertible a int8 o 4 bits con herramientas estándar |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |
| Pipeline | text-classification |
| Modelo base | YahiaMahrous/phishing-fnet (ajustado desde google/fnet-base) |
| Entrada | Par de frases: título de la página + texto visible (máx. 4.000 caracteres, enlaces como hxxp://) |

## Arquitectura y entrenamiento

FNet es una variante de transformer que reemplaza las capas de autoatención por una transformada de Fourier unidimensional sin parámetros. Esto elimina la matriz de atención y, por tanto, la máscara de atención: el código de ejemplo del autor elimina explícitamente `attention_mask` antes de la inferencia. El resultado es un modelo con 82,9 M de parámetros, más ligero que BERT-base (110 M) y sin atención cuadrática.

El ajuste fino se realizó sobre el dataset PhreshPhish (Hugging Face, CC BY 4.0), restringido a páginas en inglés. El HTML se convirtió en título + texto visible y se descartó; se eliminaron páginas vacías, con etiquetas contradictorias y duplicadas. El split oficial de test se usó como test (102.240 páginas) y el de train se dividió 85/15 en train (275.855 filas) y validación (48.681 filas). Hiperparámetros: AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10 % de warm-up, batch 16, 3 épocas, gradient clipping 1,0, precisión mixta fp16, semilla 42 y mejor checkpoint por F1 de validación (0,9687). El entrenamiento se ejecutó en una AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27, durante 177 minutos.

## Capacidades

- Clasificación binaria de páginas web en legítima (0) o phishing (1) a partir de título y texto visible.
- Procesamiento de pares de frases (título + cuerpo) con truncado a 256 tokens.
- Inferencia en inglés únicamente.
- Compatible con el pipeline `text-classification` de transformers y con endpoints compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No está diseñado para clasificar correos electrónicos: tras el ajuste en páginas, su accuracy en el conjunto de test de correo cayó al 78,08 % (frente a la del modelo de correo original).

## Casos de uso

- Filtrado previo en navegadores o pasarelas web: el modelo puede evaluar el título y el texto visible de una página antes de mostrarla al usuario, aportando una señal de riesgo con coste computacional bajo (82,9 M de parámetros, 256 tokens).
- Sistemas de alerta temprana en proxies corporativos: integrado en un pipeline que extrae título y texto visible (función `page_features` de `src/page_fetch.py`), permite marcar páginas sospechosas antes de que el usuario introduzca credenciales.
- Enriquecimiento de alertas en un SOC: como una señal más junto a análisis de URL, reputación de dominio y certificados, el modelo aporta una probabilidad de phishing calculada sobre el contenido textual real de la página.
- Detección de kits de phishing reutilizados: al clasificar el texto visible, identifica páginas que replican formularios de inicio de sesión de marcas conocidas, un patrón habitual en kits copiados.
- Investigación y reproducción académica: el repositorio de GitHub incluye notebooks, código y el informe, lo que facilita reproducir el ajuste y comparar FNet con BERT y DeBERTa en la misma tarea.
- Demo interactiva para validación manual: la pestaña "Check a URL" del Streamlit permite comprobar URLs concretas y observar la probabilidad asignada antes de desplegar el modelo en producción.
- Base para ajustes adicionales en otros idiomas o dominios: al ser Apache 2.0 y safetensors, se puede reentrenar sobre corpus propios de páginas web.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (102.240 páginas), comparados con los modelos companion entrenados con la misma configuración:

| Metrica | FNet-base (este modelo) | BERT-base | DeBERTa-v3-xsmall |
|---|---|---|---|
| Accuracy | 94,78 % | 95,07 % | 95,56 % |
| Precision | 0,9468 | 0,9571 | 0,9559 |
| Recall | 0,8039 | 0,8083 | 0,8333 |
| F1 | 0,8695 | 0,8764 | 0,8904 |
| ROC-AUC | 0,9761 | 0,9802 | 0,9832 |
| Falsos negativos | 4.338 | 4.239 | 3.686 |
| Falsas alarmas | 998 | 802 | 851 |
| Tiempo de entrenamiento (3 épocas, GPU) | 177 min | 182 min | 158 min |
| Accuracy en el test de correo tras el ajuste | 78,08 % | 75,28 % | 83,53 % |

Mejor F1 de validación durante el entrenamiento: 0,9687.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 170-200 MB para los pesos, más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En cuantización int8: en torno a 85-100 MB; en 4 bits, unos 45-60 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU con latencias de decenas de milisegundos por muestra.
- Cabe en GPU consumer sin problema, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (código de ejemplo en la model card), endpoints compatibles del Hub, exportación a ONNX y despliegue con TGI o vLLM; no se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento de 3 épocas sobre 275.855 filas se completó en 177 minutos en una RX 9060 XT, lo que da una idea del coste de ajuste, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test) | F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YahiaMahrous/phishing-page-fnet | 82,9 M | 256 tokens | 94,78 % | 0,8695 | Apache 2.0 | Hugging Face |
| YahiaMahrous/phishing-page-bert | no disponible | no disponible | 95,07 % | 0,8764 | no disponible | Hugging Face |
| YahiaMahrous/phishing-page-deberta | no disponible | no disponible | 95,56 % | 0,8904 | no disponible | Hugging Face |
| YahiaMahrous/phishing-fnet (correo) | 82,9 M aprox. | 256 tokens (según modelo base) | no disponible para páginas | no disponible | Apache 2.0 | Hugging Face |

FNet-base es el más ligero de los tres clasificadores de páginas y el más rápido de entrenar en la comparativa del autor (177 min frente a 182 y 158 min, en el mismo hardware), a costa de un F1 ligeramente inferior (0,8695 frente a 0,8764 y 0,8904). La diferencia principal es el recall: FNet deja pasar 4.338 falsos negativos frente a 3.686 de DeBERTa-v3-xsmall.

## Limitaciones y advertencias

- Solo lee el texto visible: imágenes, diseño y logotipos no se analizan, por lo que las páginas mayoritariamente gráficas son difíciles de clasificar.
- Las páginas que muestran contenido distinto a visitantes automatizados pueden ocultarse al modelo.
- Las páginas de test se recogieron después de las de entrenamiento, lo que introduce un posible sesgo temporal en la evaluación.
- Tras el ajuste en páginas, el rendimiento en correos cae al 78,08 % de accuracy: para correos debe usarse YahiaMahrous/phishing-fnet.
- Solo inglés: no hay soporte multilingüe.
- Es una señal más entre varias, no una garantía: el autor advierte explícitamente de no confiar en él en solitario.
- El recall es moderado (0,8039), con 4.338 falsos negativos sobre el test: en producción conviene combinarlo con otras señales para reducir phishing no detectado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no se documentan garantías ni soporte.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-page-fnet
- Modelo base (correo): https://huggingface.co/YahiaMahrous/phishing-fnet
- Modelo original: https://huggingface.co/google/fnet-base
- Modelo companion BERT: https://huggingface.co/YahiaMahrous/phishing-page-bert
- Modelo companion DeBERTa: https://huggingface.co/YahiaMahrous/phishing-page-deberta
- Demo en Streamlit: https://phishing-bert-vs-fnet.streamlit.app/
- Código, notebooks e informe: https://github.com/yahia-dev237/phishing-email-detection
- Dataset PhreshPhish: https://huggingface.co/datasets/phreshphish/phreshphish
