# YahiaMahrous/phishing-fnet

## Resumen

`YahiaMahrous/phishing-fnet` es un modelo de clasificación de texto obtenido por ajuste fino de `google/fnet-base` para detectar correos de phishing y spam. Lo desarrollan Yahia Mahrous Mohammed Ahmed y Mohammed Nashaat Safwat Abdelmegeed (Alexandria National University), y clasifica un correo en dos clases a partir del asunto y el cuerpo: legítimo (0) o phishing (1).

La relevancia técnica del modelo está en su arquitectura: FNet sustituye la auto-atención de BERT por una transformada de Fourier 2-D fija, sin pesos entrenables, lo que reduce el tamaño del modelo un 24 % respecto a BERT y el uso de memoria en entrenamiento un 14 %, con una precisión prácticamente equivalente. El modelo tiene 82,9 M de parámetros, un contexto operativo de 256 tokens (el backbone admite hasta 512) y se distribuye en safetensors con licencia Apache 2.0.

Se publica junto a dos modelos compañeros (`phishing-bert` y `phishing-deberta`) entrenados con exactamente los mismos datos, partición y hiperparámetros, lo que permite una comparación controlada entre arquitecturas de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FNet (transformer con transformada de Fourier 2-D fija en lugar de auto-atención) |
| Parametros totales | 82.862.594 (82,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en el ajuste fino (backbone entrenado hasta 512; pruebas de escalado hasta 4.096) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp16 en entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `google/fnet-base`, un transformer en el que cada capa de auto-atención se reemplaza por una transformada de Fourier 2-D sin parámetros entrenables. En este repositorio los pesos son idénticos independientemente de cómo se calcule la transformada: con `transformers` estándar se usa FFT; el código del proyecto (`src/common.py`, variable `FNET_FOURIER = "auto"`) selecciona el método más rápido en cada ejecución, usando multiplicaciones de matrices en 16 bits en GPU para entradas de hasta 512 tokens (predicciones idénticas en los 30.350 correos de test, aproximadamente un 12 % más rápido) y FFT en CPU o para entradas más largas. En pruebas de escalado de longitud solo de arquitectura, FNet entrenó 1,4 veces más rápido que BERT a 512 tokens y 2,6 veces más rápido a 2.048 tokens, y operó a 4.096 tokens con 7 GB de memoria, donde BERT no cabe en 16 GB de GPU.

Los datos provienen de Phishing Email Curated Datasets (Champa, CC-BY-4.0), con nueve corpus públicos (TREC-05/06/07, CEAS-08, Enron, Ling-Spam, Nazario, Nigerian Fraud, SpamAssassin): 208.704 filas depuradas hasta 202.332 correos (HTML eliminado, duplicados y etiquetas contradictorias retirados) y divididas 70/15/15 de forma estratificada (141.632 de entrenamiento, 30.350 de validación, 30.350 de test). El ajuste fino usó AdamW, tasa de aprendizaje 2e-5, weight decay 0,01, decaimiento lineal con 10 % de warm-up, batch 16, 3 épocas, gradient clipping 1,0, precisión mixta fp16, semilla 42 y mejor checkpoint por F1 de validación. El hardware fue una AMD Radeon RX 9060 XT (16 GB) con PyTorch 2.11 (ROCm) y Transformers 5.27. No se documenta RLHF ni DPO: es un ajuste fino supervisado de clasificación.

## Capacidades

- Clasificación binaria de correos en legítimo (0) o phishing (1) a partir de un par de secuencias: asunto y cuerpo.
- Entrada en formato de par de frases con truncado `only_second` y `max_length=256`.
- Devuelve logits y probabilidades por clase mediante `AutoModelForSequenceClassification`.
- Compatible con la librería `transformers` y con endpoints de inferencia del Hub.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible; solo inglés.
- Capacidades especiales: ninguna declarada (sin modo thinking, visión ni audio).

## Casos de uso

- Filtrado de correo entrante en pasarelas SMTP: el modelo puntúa asunto y cuerpo en una sola pasada de 256 tokens y puede actuar como primera capa de cuarentena antes de los filtros de URL y de reputación del remitente.
- Señal adicional en un sistema antiphishing por consenso: combinado con el análisis de cabeceras, adjuntos y reputación de dominios, aporta una probabilidad calibrada (ROC-AUC 0,9996 en test) que se agrega a la decisión final.
- Moderación de formularios y mensajería web: el mismo pipeline de clasificación de texto se puede aplicar a mensajes de contacto o tickets para detectar intentos de ingeniería social.
- Etiquetado y triaje de buzones de soporte: clasificar automáticamente correos de usuarios para priorizar los que presentan indicios de suplantación de identidad.
- Investigación reproducible en detección de phishing: al compartir datos, partición e hiperparámetros con `phishing-bert` y `phishing-deberta`, sirve como referencia para comparar arquitecturas con y sin auto-atención.
- Despliegue en entornos con recursos limitados: con 82,9 M de parámetros y sin máscara de atención (se elimina `attention_mask` de la entrada), cabe en CPU y en GPU de gama media, con un coste de predicción de 4,18 ms por correo en GPU.
- Análisis de corpus históricos de spam: útil para clasificar conjuntos como Enron o SpamAssassin en tareas de auditoría, siempre que se tenga en cuenta el sesgo temporal del entrenamiento.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (30.350 correos), comparados con los modelos compañeros entrenados con los mismos datos y ajustes:

| Metrica | FNet (este modelo) | BERT | DeBERTa-v3-xsmall |
|---|---|---|---|
| Accuracy | 99,31 % | 99,45 % | 99,41 % |
| Precision | 0,9935 | 0,9955 | 0,9970 |
| Recall | 0,9922 | 0,9930 | 0,9907 |
| F1 (phishing) | 0,9928 | 0,9942 | 0,9938 |
| ROC-AUC | 0,9996 | 0,9998 | 0,9997 |
| Phishing no detectados | 114 | 102 | 136 |
| Falsas alarmas | 95 | 66 | 43 |
| Parametros | 82,9 M | 109,5 M | 70,8 M |
| Tiempo de entrenamiento (3 epocas, GPU) | 102 min | 99 min | 87 min |
| Tiempo de prediccion por correo (GPU) | 4,18 ms | 4,27 ms | 2,35 ms |

En un conjunto más reciente y parcialmente generado por máquina de 2.000 correos (Miltchev et al., 2024), la accuracy cae al 83,2 % (F1 0,822).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82,9 M de parámetros en fp16 el peso ronda los 166 MB, por lo que la inferencia cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia; el entrenamiento se realizó en una AMD Radeon RX 9060 XT de 16 GB con ROCm.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y media (por ejemplo, series RTX xx50/xx60); también es viable en CPU usando la ruta FFT.
- Opciones de despliegue: `transformers` (ruta de referencia), endpoints de inferencia del Hub (`endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput: 4,18 ms por correo en GPU según la model card; el uso de multiplicaciones en 16 bits en lugar de FFT aporta aproximadamente un 12 % de mejora en inferencia para entradas de hasta 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (phishing) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `YahiaMahrous/phishing-fnet` | 82,9 M | 256 tokens (ajuste fino) | 0,9928 | Apache 2.0 | Hugging Face |
| `YahiaMahrous/phishing-bert` | 109,5 M | no disponible | 0,9942 | no disponible | Hugging Face |
| `YahiaMahrous/phishing-deberta` | 70,8 M | no disponible | 0,9938 | no disponible | Hugging Face |

Los tres modelos comparten datos, partición y ajustes, por lo que la comparación es directa. FNet queda ligeramente por debajo en F1 y accuracy frente a BERT y DeBERTa-v3-xsmall, pero con menos parámetros que BERT y con la ventaja arquitectónica de escalar mejor en longitud de entrada en pruebas de arquitectura. No se dispone de datos de licencia ni de contexto de los modelos compañeros en la información proporcionada.

## Limitaciones y advertencias

- La etiqueta 1 agrupa phishing y otro spam, siguiendo el conjunto de datos original; el modelo no distingue entre ambas categorías.
- Sesgo temporal: la mayoría de los correos de entrenamiento son de aproximadamente 1998-2008, y en un conjunto más reciente y parcialmente generado por máquina la accuracy baja al 83,2 % (F1 0,822).
- Solo inglés; las entradas de más de 256 tokens se truncan.
- No utiliza remitente, cabeceras, adjuntos ni reputación de URL, que son señales habituales en la detección de phishing.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos (114 phishing no detectados en test) y falsos positivos (95 falsas alarmas): debe usarse como una señal entre varias, no como garantía.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; los datos de origen (Champa) son CC-BY-4.0 y requieren atribución.
- Para producción conviene recalibrar y validar con correos recientes del dominio objetivo, dado el desfase temporal del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YahiaMahrous/phishing-fnet
- Modelo base: https://huggingface.co/google/fnet-base
- Demo en vivo: https://phishing-bert-vs-fnet.streamlit.app/
- Codigo, notebooks, informe y paper: https://github.com/yahia-dev237/phishing-email-detection
- Modelo compañero BERT: https://huggingface.co/YahiaMahrous/phishing-bert
- Modelo compañero DeBERTa: https://huggingface.co/YahiaMahrous/phishing-deberta
- Conjunto de datos: https://zenodo.org/records/8339691
