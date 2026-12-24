# phungthanhtu/rafdb-fer-adacm-blur-100

## Resumen

`rafdb-fer-adacm-blur-100` es un checkpoint de investigación para reconocimiento de expresiones faciales (FER) publicado por el usuario phungthanhtu. Se trata de las pesas finales (media exponencial, EMA) de un entrenamiento semi-supervisado con el método Ada-CM sobre el conjunto RAF-DB, en el que solo se emplean 100 imágenes etiquetadas junto a 12.171 imágenes sin etiquetar. El modelo añade un desenfoque gaussiano (sigma entre 0,1 y 1,0, con probabilidad 0,5) sobre la vista fuerte de las imágenes sin etiquetar, una técnica de regularización habitual en aprendizaje semi-supervisado.

El backbone es un ResNet-18 preentrenado en MS-Celeb-1M a resolución 224x224, con salida sobre las siete emociones clásicas de RAF-DB (Surprise, Fear, Disgust, Happiness, Sadness, Anger, Neutral). El checkpoint reporta una precisión de test del 65,09%, un macro-F1 del 54,29% y un ECE (10 bins) de 0,264, datos que lo sitúan como evidencia empírica del escenario de bajos recursos etiquetados del estudio del autor.

Su relevancia es metodológica más que de producto: forma parte de una familia de checkpoints por presupuesto de etiquetas (`{100,400,2000,4000}`) y semillas, publicada para reproducir curvas de rendimiento frente a número de etiquetas, no para despliegue en producción. El repositorio ocupa 0,0 GB según Hugging Face y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN) preentrenado en MS-Celeb-1M, entrada 224x224 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | other (RAF-DB bajo licencia de investigación no comercial, según la model card) |
| Formato de pesos | `model.pt` (PyTorch; pesos + config + nombres de clase + métricas, sin clases serializadas) |

## Arquitectura y entrenamiento

El modelo es una red convolucional ResNet-18 inicializada con pesos de MS-Celeb-1M y adaptada a clasificación de expresiones faciales en 7 clases. El preprocesado de inferencia consiste en redimensionar el lado corto a 224 píxeles, aplicar `ToTensor` y normalizar con `mean=[0.485, 0.456, 0.406]` y `std=[0.229, 0.224, 0.225]`. En entrenamiento se añadieron recortes aleatorios redimensionados y RandAugment; en inferencia no se aplica ninguno de los dos.

El entrenamiento es semi-supervisado con Ada-CM sobre el conjunto de entrenamiento de RAF-DB: 100 imágenes etiquetadas y 12.171 sin etiquetar. Sobre la vista fuerte de las imágenes no etiquetadas se aplica un desenfoque gaussiano con sigma en el rango 0,1-1,0 y probabilidad 0,5. La semilla utilizada es la 5, y el checkpoint corresponde a los pesos EMA finales. No se menciona en la información disponible el número de épocas, la composición por clase del subconjunto etiquetado, ni si hubo fases de ajuste fino adicionales.

## Capacidades

- Clasificación de expresiones faciales en 7 clases: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral.
- Procesamiento de imágenes de rostro alineadas y de tipo RAF-DB a 224x224.
- Aprendizaje con muy pocas etiquetas (100 imágenes etiquetadas) como demostración de método semi-supervisado.
- Soporte de tool calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no disponibles (no es modelo de texto).
- Modo thinking, visión generalista y audio: no disponibles.
- Carga sencilla mediante `model.load(repo_id)` y predicción con `model.predict(net, ruta_imagen)`, sin depender del pipeline de entrenamiento.

## Casos de uso

- Reproducción de experimentos semi-supervisados: el checkpoint permite validar la fila de presupuesto 100 etiquetas del informe del autor comparando precisión, macro-F1 y ECE con las demás configuraciones (`{100,400,2000,4000}`).
- Línea base en investigación de FER con pocas etiquetas: sirve como punto de partida para cuantificar cuánto aporta añadir anotaciones o cambiar el método de pseudo-etiquetado.
- Estudio de calibración probabilística: al publicar su ECE (0,264 con 10 bins), es un caso de referencia para analizar sobreconfianza en modelos entrenados con pocos datos.
- Evaluación de la estrategia de aumento con desenfoque: la ruta `adacm-blur` permite aislar el efecto del desenfoque gaussiano sobre la robustez frente a imágenes borrosas o de baja calidad.
- Análisis de confusión entre clases: el autor señala que las clases más débiles son fear, sadness y neutral, por lo que el checkpoint es útil para estudiar qué pares de emociones se confunden y por qué.
- Docencia y prácticas de aprendizaje semi-supervisado: es un ejemplo pequeño y autocontenido (ResNet-18, 100 etiquetas) reproducible en una sola GPU de consumo.
- Prototipado de moderación o análisis afectivo en entornos controlados de laboratorio: solo con fines de investigación y sobre rostros alineados, nunca sobre personas reales en producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de test (RAF-DB) | 65,09% |
| Macro-F1 | 54,29% |
| ECE (10 bins) | 0,264 |
| Presupuesto de etiquetas | 100 imágenes etiquetadas + 12.171 sin etiquetar |
| Semilla | 5 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible; esos benchmarks no aplican a un modelo de clasificación facial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por arquitectura (ResNet-18, 224x224, batch 1) el uso debería situarse en el rango de 1 GB o menos, incluyendo el runtime de PyTorch.
- GPU recomendadas: no hay recomendación del autor. La arquitectura y el tamaño son compatibles con GPU de consumo (RTX 3060, RTX 4070, RTX 4090), así como con ejecución en CPU para programas puntuales.
- Cabida en consumer GPU: sí; el repo ocupa 0,0 GB según Hugging Face y la red es ResNet-18.
- Opciones de despliegue: la proporcionada por el autor es PyTorch puro (`model.py` + `model.pt`, con `example.py` como demo de línea de comandos). No se documentan exportaciones a ONNX, TorchScript, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Datos etiquetados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rafdb-fer-adacm-blur-100` (este) | ResNet-18, 224x224 | 100 | no aplica | other (investigación no comercial) | Hugging Face, semilla 5 |
| `rafdb-fer-adacm-blur-400` | ResNet-18, 224x224 | 400 | no aplica | other | Hugging Face |
| `rafdb-fer-adacm-blur-2000` | ResNet-18, 224x224 | 2.000 | no aplica | other | Hugging Face |
| `rafdb-fer-adacm-blur-4000` | ResNet-18, 224x224 | 4.000 | no aplica | other | Hugging Face |
| `rafdb-fer-checkpoints` | ResNet-18 (todas las semillas) | varios presupuestos | no aplica | other | Hugging Face |

Los cuatro presupuestos y el repo agregado de semillas pertenecen al mismo estudio y al mismo backbone, por lo que la comparación útil es directa entre presupuestos de etiquetas. El resto de modelos comparables de FER en RAF-DB (por ejemplo, modelos basados en VGG o transformers como ViT o Swin) no aparecen referenciados en la información proporcionada, por lo que su comparación detallada queda como "no disponible".

## Limitaciones y advertencias

- Entrenado con solo 100 imágenes etiquetadas: el rendimiento es bajo y las clases más débiles son fear, sadness y neutral, según indica el propio autor.
- Alta sobreconfianza: el ECE de 0,264 (10 bins) indica una calibración pobre de las probabilidades de salida; no conviene usar las confianzas directamente para umbrales en producción.
- Dominio restringido: requiere imágenes de rostro alineadas similares a las de RAF-DB; no se ha validado en otras distribuciones (webcam, vídeo, banquetes de luz, ángulos extremos).
- Licencia "other": RAF-DB está licenciada para investigación no comercial; el autor prohíbe explícitamente usar el checkpoint sobre personas en producción.
- Licencia de RAF-DB y obligaciones de atribución: al derivar de RAF-DB, se heredan sus condiciones de uso, no solo las de la licencia "other" del repositorio.
- Sin datos sobre sesgos por demografía, edad, género o etnia: no disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe el riesgo de falsas clasificaciones de emoción en imágenes fuera de distribución.
- Repositorio sin uso: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.
- No hay información sobre parámetros totales, cuantizaciones ni latencias, lo que dificulta planificar un despliegue real.
- El `README` muestra un ejemplo con el repo `phungthanhtu/rafdb-fer-adacm-100`, distinto del identificador publicado del repo (`.../rafdb-fer-adacm-blur-100`); conviene verificar la ruta antes de descargar.

## Enlaces

- [Hugging Face: phungthanhtu/rafdb-fer-adacm-blur-100](https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-100)
- Otros checkpoints citados en la model card (no verificados en la búsqueda): `phungthanhtu/rafdb-fer-adacm-blur-400`, `phungthanhtu/rafdb-fer-adacm-blur-2000`, `phungthanhtu/rafdb-fer-adacm-blur-4000`
- Repositorio de semillas citado en la model card (no verificado): `phungthanhtu/rafdb-fer-checkpoints`
- Papers, blogs, repos adicionales o demos: no disponibles en la información proporcionada.
