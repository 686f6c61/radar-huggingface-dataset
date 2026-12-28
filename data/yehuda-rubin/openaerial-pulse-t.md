# Yehuda-Rubin/OpenAerial-Pulse-T

## Resumen

OpenAerial-Pulse-T v2 es un clasificador de modulación intra-pulso para pulsos radar sintéticos, desarrollado por Yehuda Rubin dentro del proyecto OpenAerialAI Signals. El modelo recibe una única señal I/Q compleja de 1.000 muestras y la asigna a una de 30 clases de modulación, lo que lo convierte en una pieza para pipelines de reconocimiento de señales radar (ELINT/EW) en entornos simulados.

Con 160.975 parámetros, es un modelo "Tiny" diseñado para inferencia en CPU sin GPU. Combina un encoder temporal sobre las componentes I/Q con atención sobre dos ventanas STFT (32 y 64 muestras), de modo que aprovecha tanto información temporal cruda como representaciones espectrales. Está entrenado y evaluado sobre el conjunto AIMC-Spec v2, con un 69,0187 % de precisión media reportada por el autor.

Su relevancia actual es acotada pero clara: ocupa el nicho de modelos muy pequeños, verificables y de código abierto para clasificación de modulación radar, con código de replay reproducible y licencia Apache-2.0, lo que facilita su integración en prototipos de sistemas de guerra electrónica o investigación académica en procesado de señal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder temporal I/Q con atencion sobre dos ventanas STFT (32 y 64 muestras) |
| Parametros totales | 160.975 (metadatos Hub); 160.087 segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 1.000 muestras I/Q de entrada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, sin variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de senal, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo PyTorch) |

## Arquitectura y entrenamiento

El modelo procesa una señal compleja de 1.000 muestras, ya sea como vector NumPy complejo o como matriz real de forma (2, 1000) con I en la fila 0 y Q en la fila 1. El loader normaliza la señal por RMS sobre toda la ventana. La arquitectura combina un encoder temporal sobre las muestras I/Q con mecanismos de atención aplicados sobre dos representaciones STFT de 32 y 64 muestras, lo que permite capturar tanto estructura temporal fina como patrones espectrales de la modulación intra-pulso.

El entrenamiento se realizó sobre AIMC-Spec v2 con semilla 42: se seleccionaron 4.000 pulsos por clase de los ficheros de entrenamiento, divididos en 3.200 para entrenamiento y 800 para validación. La versión v2 es un fine-tuning de un modelo V1 entrenado desde cero sobre el mismo dataset. La selección de checkpoint en la época 26 combinó un 75 % de precisión media de validación y un 25 % de la media a -6 y -3 dB. El desplazamiento del pulso es uniforme sobre offsets que conservan el pulso completo, y el ruido gaussiano complejo se escala respecto a la potencia activa del pulso. Las semillas de ruido de validación y test fueron 4242 y 4343.

## Capacidades

- Clasificación de modulación intra-pulso en 30 clases sobre señales I/Q sintéticas de 1.000 muestras.
- Entrada flexible: vector complejo de longitud 1.000 o matriz real (2, 1000) con I/Q separadas.
- Normalización automática por RMS de la ventana completa.
- Salida de softmax con las tres mayores puntuaciones (no calibradas).
- Inferencia exclusivamente en CPU, sin dependencia de GPU.
- Pipeline de evaluación reproducible con `replay.py` y verificación de matrices de confusión.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un clasificador de señal, no un modelo generativo.

## Casos de uso

- Clasificación de pulsos radar en simulaciones de guerra electrónica: el modelo asigna cada pulso capturado a una de 30 modulaciones con 0,16 M de parámetros, lo que permite desplegarlo en estaciones de simulación o entornos de laboratorio sin GPU.
- Prototipado de pipelines ELINT en CPU: al requerir solo PyTorch en CPU (el autor reporta ejecución con tres hilos), encaja en equipos embebidos o portátiles para pruebas de concepto de reconocimiento de emisores.
- Generación de etiquetas sintéticas para entrenamiento: puede pre-etiquetar grandes volúmenes de pulsos simulados antes de un etiquetado manual o de entrenar un modelo mayor.
- Validación de cadenas de adquisición I/Q: la normalización por RMS y el formato de entrada (2, 1000) permiten usarlo como referencia para comprobar que un pipeline de captura entrega señales en el formato esperado.
- Investigación académica en clasificación de modulación: el código de replay reproducible con matrices de confusión por SNR facilita la comparación controlada entre arquitecturas bajo el mismo protocolo del autor.
- Detección de pulsos a SNR moderada en entornos simulados: con 77,64 % a +3 dB y 78,87 % a +6 dB, es adecuado para escenarios de simulación donde el SNR no cae por debajo de 0 dB.
- Evaluación comparativa de arquitecturas: sirve como línea base "tiny" frente a modelos sobre espectrograma del benchmark AIMC (requiere alinear protocolos de entrada para una comparación justa).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre AIMC-Spec v2, protocolo independiente de I/Q, 30.000 pulsos retenidos por nivel de SNR. Precisión media de test: **69,0187 %**.

| SNR (dB) | Pulse-T v2 |
|---:|---:|
| -6 | 48,81 % |
| -3 | 65,70 % |
| 0 | 74,07 % |
| +3 | 77,64 % |
| +6 | 78,87 % |

La reproducibilidad se verificó con un replay en CPU que reprodujo exactamente las cinco matrices de confusión con el mismo checkpoint, muestras y semilla (tres hilos, PyTorch 2.11.0+cpu, NumPy 2.1.3, h5py 3.14.0). No hay datos de comparación directa con otras arquitecturas en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; inferencia en CPU con ~161 K parámetros (menos de 1 MB de pesos en precisión completa).
- GPU: no necesaria; funciona en cualquier CPU. No hay benchmarks de GPU reportados.
- GPU de consumo: irrelevante; el modelo cabe holgadamente en CPU y en cualquier GPU consumer si se desea.
- Despliegue: script `predict.py` incluido en el repositorio; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de señal).
- Latencia y throughput: no disponibles; el autor indica ejecución CPU con tres hilos para la evaluación, pero no publica tiempos por pulso.

## Comparativa con modelos similares

No disponible. El modelo pertenece a una categoría muy específica (clasificación de modulación intra-pulso sobre I/Q sintético) y la información disponible no incluye comparativas con modelos de la misma tarea. El autor menciona el benchmark AIMC-Spec de Sebastian Cocks et al. sobre espectrogramas, pero señala que una comparación arquitectura-a-arquitectura requeriría alinear los protocolos de entrada.

## Limitaciones y advertencias

- Precisión baja a -6 dB (48,81 %): el propio autor la identifica como la mayor limitación del modelo.
- No evaluado en receptores reales: el rendimiento en señales reales de radar no está establecido.
- No validado para clases desconocidas (open-set): asume que todo pulso pertenece a una de las 30 clases.
- No validado para pulsos solapados ni condiciones de muestreo distintas a las del dataset.
- Las puntuaciones softmax no están calibradas; no deben usarse como probabilidades fiables sin post-procesado.
- Se conservan casos solo-ruido (153 registros de test por nivel sin pulso válido), lo que puede impactar la métrica en esos puntos.
- El test split ya había sido evaluado para V1, por lo que la métrica de v2 no es sobre datos completamente vírgenes.
- Diferencia menor en el recuento de parámetros entre la model card (160.087) y los metadatos del Hub (160.975); conviene verificarlo al integrarlo.
- Licencia Apache-2.0: permite uso comercial y modificaciones siempre que se incluya el aviso de copyright y la nota de cambios correspondiente. El dataset AIMC-Spec se distribuye bajo su propia licencia (ver `dataset-license.json` en el repo).
- Dependencia de versiones específicas de PyTorch, NumPy y h5py para reproducir exactamente los resultados; el autor advierte que los valores numéricos pueden variar según la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/Yehuda-Rubin/OpenAerial-Pulse-T
- Release GitHub: https://github.com/yehuda-rubin/OpenAerialAI/releases/tag/pulse-t-v2
- Dataset AIMC-Spec v2 (Kaggle): https://www.kaggle.com/datasets/sebastiancocks/aimc-spec-v2
- Paper AIMC-Spec (arXiv:2601.08265v2): https://arxiv.org/abs/2601.08265v2
- Benchmark AIMC-image-classification: https://github.com/seb-cocks/AIMC-image-classification
