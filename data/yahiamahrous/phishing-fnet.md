# YahiaMahrous/phishing-fnet

## Resumen

`YahiaMahrous/phishing-fnet` es un modelo de clasificación de texto obtenido mediante fine-tuning de `google/fnet-base` para detectar correos de phishing. Lo desarrollan Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed, del departamento de Ingeniería de Computadores y Comunicaciones de la Alexandria National University (ANU), bajo la supervisión de la Dra. Fatma Hossam. El modelo recibe como entrada el asunto y el cuerpo de un correo y devuelve una probabilidad binaria: legítimo (0) o phishing (1).

La arquitectura subyacente es FNet, un transformer que sustituye la self-attention por una transformada de Fourier bidimensional fija sin pesos entrenables. Esto reduce el tamaño del modelo a 82,9 millones de parámetros (un 24 % menos que BERT-base) y disminuye el uso de memoria en entrenamiento, manteniendo una precisión prácticamente idéntica. El modelo tiene una ventana de entrada de 256 tokens y está entrenado exclusivamente en inglés.

Su relevancia práctica radica en que ofrece una alternativa más ligera y rápida que BERT para una tarea de seguridad concreta, con métricas muy altas sobre el conjunto de test del propio corpus (F1 de 0,9928 para la clase phishing). No obstante, el propio autor advierte de una caída notable de rendimiento (hasta el 83,2 % de accuracy) sobre correos más recientes y parcialmente generados por máquina, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FNet (transformer con transformada de Fourier 2D fija en lugar de self-attention) |
| Parametros totales | 82.862.594 (82,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (el modelo base admite hasta 512; el fine-tuning trunca a 256) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors fp32/fp16 es convertible a GGUF/ONNX con herramientas externas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

FNet sustituye las capas de self-attention por una transformada de Fourier bidimensional de parámetros fijos, de modo que no aprende pesos en ese bloque. El modelo resultante es un 24 % más pequeño que BERT-base y consumió un 14 % menos de memoria de GPU durante el entrenamiento. La model card indica que los pesos son idénticos independientemente de cómo se calcule la transformada: con `transformers` estándar se usa la FFT, mientras que el código del proyecto (`src/common.py`, con `FNET_FOURIER = "auto"`) elige el método más rápido en cada ejecución (multiplicaciones matriciales en 16 bits en GPU para entradas de hasta 512 tokens, con un 12 % más de velocidad de inferencia; FFT en CPU o entradas más largas). En pruebas de escalado de longitud solo de arquitectura, FNet entrenó 1,4 veces más rápido que BERT a 512 tokens y 2,6 veces más rápido a 2.048 tokens.

El entrenamiento se realizó sobre el corpus Phishing Email Curated Datasets (Champa, CC-BY-4.0), que agrupa nueve colecciones públicas (TREC-05/06/07, CEAS-08, Enron, Ling-Spam, Nazario, Nigerian Fraud y SpamAssassin). De 208.704 filas se limpiaron hasta 202.332 correos (eliminación de HTML, duplicados y etiquetas conflictivas) y se dividieron 70/15/15 de forma estratificada: 141.632 de entrenamiento, 30.350 de validación y 30.350 de test. Los hiperparámetros fueron AdamW, learning rate 2e-5, weight decay 0,01, decaimiento lineal con 10 % de warm-up, batch 16, 3 épocas, gradient clipping 1,0, precisión mixta fp16 y semilla 42, seleccionando el mejor checkpoint por F1 de validación. El entrenamiento se ejecutó en una AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27. No se menciona RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación binaria de correos de phishing frente a legítimos a partir de asunto y cuerpo.
- Salida de probabilidad calibrada mediante softmax sobre dos logits (legítimo/phishing).
- Procesamiento de pares de secuencias (asunto + cuerpo) con truncado a 256 tokens.
- Inferencia ligera: al no usar attention mask, simplifica el preprocesado (se elimina `attention_mask`).
- Compatible con el ecosistema `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`) y con endpoints del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Filtrado de correo entrante en pasarelas de correo: el modelo puede puntuar cada mensaje como señal adicional de phishing antes de aplicar reglas de bloqueo, aprovechando su bajo coste computacional (82,9 M de parámetros) para procesar lotes grandes.
- Segunda opinión en un sistema antispam existente: integrar la probabilidad del modelo como feature en un clasificador o motor de reglas, dado que su salida es una probabilidad continua y no solo una etiqueta.
- Análisis de bandejas de cuarentena: clasificar correos retenidos por otros filtros para priorizar la revisión humana de los que el modelo marque con alta probabilidad de phishing.
- Detección en entornos con recursos limitados: desplegar en CPU o en GPU de consumo (el modelo cabe holgadamente en menos de 1 GB en fp16) para organizaciones sin infraestructura dedicada.
- Investigación y docencia en seguridad del correo: usar el modelo y su gemelo `phishing-bert` como línea base reproducible para comparar arquitecturas (FNet frente a BERT) sobre el mismo corpus y configuración.
- Generación de alertas en herramientas de concienciación: clasificar correos de ejemplo en campañas de formación para mostrar a los usuarios por qué un mensaje se considera sospechoso, a partir del asunto y el cuerpo.
- Prototipado rápido con la demo de Streamlit: validar el comportamiento del modelo sobre correos concretos antes de integrarlo en un pipeline, usando el espacio desplegado por el autor.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido de 30.350 correos, según la model card:

| Metrica | FNet (este modelo) | BERT (companero) |
|---|---|---|
| Accuracy | 99,31 % | 99,45 % |
| Precision | 0,9935 | 0,9955 |
| Recall | 0,9922 | 0,9930 |
| F1 (phishing) | 0,9928 | 0,9942 |
| ROC-AUC | 0,9996 | 0,9998 |
| Phishing no detectados / falsas alarmas | 114 / 95 | 102 / 66 |
| Parametros | 82,9 M | 109,5 M |

Sobre un conjunto más reciente y parcialmente generado por máquina de 2.000 correos (Miltchev et al., 2024), la accuracy cae al 83,2 % (F1 de 0,822), según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para los 82,9 M de parámetros; en fp32 alrededor de 0,35 GB solo de pesos, más activaciones mínimas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una AMD Radeon RX 9060 XT (16 GB) con ROCm, pero para inferencia basta una GPU de gama baja.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (referencia), vLLM no aplica de forma típica a clasificación, pero sí `transformers` con `pipeline`, ONNX Runtime, TorchScript o exportación a GGUF para llama.cpp/Ollama con conversión externa.
- Latencia y throughput: no se publican cifras absolutas; la model card indica que la variante con multiplicaciones matriciales en 16 bits es aproximadamente un 12 % más rápida en GPU que la FFT para entradas de hasta 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 phishing (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `YahiaMahrous/phishing-fnet` | 82,9 M | 256 tokens | 0,9928 | Apache 2.0 | Hugging Face |
| `YahiaMahrous/phishing-bert` | 109,5 M | 256 tokens (entrenado igual) | 0,9942 | no disponible en la información | Hugging Face |
| `google/fnet-base` (base) | 82,9 M | 512 tokens | no aplica (no clasificador) | Apache 2.0 | Hugging Face |
| BERT-base genérico | 109,5 M | 512 tokens | no aplica sin fine-tuning | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La etiqueta 1 agrupa phishing y otro spam, siguiendo el dataset de origen; no distingue entre ambas categorías.
- La mayoría de los correos de entrenamiento son de aproximadamente 1998-2008; sobre correos recientes y parcialmente generados por máquina la accuracy cae al 83,2 % (F1 0,822).
- Solo inglés; entradas de más de 256 tokens se truncan, por lo que correos largos pueden perder información relevante.
- No utiliza remitente, cabeceras, adjuntos ni reputación de URL, lo que limita la detección de campañas que dependen de esos indicadores.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos y falsos positivos (114 y 95 en el test, respectivamente).
- El autor advierte explícitamente de que el clasificador es una señal entre varias y no debe usarse de forma aislada.
- Sesgos conocidos: no se documentan análisis de sesgo por dominio, idioma o tipo de remitente.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantías del autor.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-fnet
- Modelo base: https://huggingface.co/google/fnet-base
- Modelo compañero BERT: https://huggingface.co/YahiaMahrous/phishing-bert
- Demo en Streamlit: https://phishing-bert-vs-fnet.streamlit.app/
- Código, notebooks, informe y paper: https://github.com/yahia-dev237/phishing-email-detection
- Dataset: https://zenodo.org/records/8339691
