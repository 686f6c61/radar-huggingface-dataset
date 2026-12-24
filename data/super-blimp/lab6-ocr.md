# super-blimp/lab6-ocr

## Resumen
lab6-ocr es un reconocedor de texto en escena (scene text recognition) de tipo CRNN con decodificación CTC, desarrollado por el usuario de Hugging Face super-blimp como parte de una asignatura universitaria de visión por computador (laboratorio 6). El modelo recibe una imagen RGB recortada de una palabra (48 × 160 píxeles) y devuelve su transcripción en mayúsculas alfanuméricas, usando una columna vertebral ResNet-34 inicializada con pesos ImageNet-1k de torchvision seguida de una BiLSTM y una cabeza clasificadora de 37 clases (blank CTC más 36 símbolos).

Con 21,82 millones de parámetros y un repositorio de 0,1 GB, está entrenado exclusivamente sobre las 2.000 imágenes de entrenamiento de IIIT 5K-word, sin datos sintéticos. Obtiene un 76,10 % de palabras exactamente correctas en el test oficial de IIIT5K (2.283 de 3.000, sin léxico y sin distinguir mayúsculas) y un 69,5 % en IC13-857. Es relevante como referencia reproducible y didáctica de un pipeline OCR mínimo, y como punto de partida del laboratorio 7 del mismo curso, centrado en optimización del modelo.

El modelo no está pensado para producción: su licencia no está declarada, no dispone de pipeline en el Hub y su evaluación no es un held-out independiente, ya que la configuración se eligió tras evaluar modelos previos sobre el mismo conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: ResNet-34 (torchvision, pesos ImageNet-1k) + LayerNorm + capa lineal 512 → 256 + BiLSTM de 1 capa (128 unidades por dirección) + capa lineal 256 → 37, con decodificación CTC greedy |
| Parametros totales | 21.838.821 (21,82 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen RGB de 48 × 160 píxeles y salida de 40 pasos temporales × 37 clases |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y ruso (ru) declarados en metadatos; el alfabeto del modelo son 36 símbolos alfanuméricos sin distinguir mayúsculas |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, `state_dict` con los nombres de claves del notebook del curso: `backbone.body.*`, `norm.*`, `projection.*`, `sequence.*`, `classifier.*`) |

## Arquitectura y entrenamiento
La entrada es una imagen RGB redimensionada a altura 48 manteniendo la relación de aspecto, con la anchura limitada al rango 64–160 píxeles y centrada sobre un lienzo de 160 píxeles cuyos márgenes repiten los píxeles del borde; se normaliza con media y desviación típica de ImageNet. La columna vertebral es ResNet-34 (de `conv1` a `layer4`), donde el max pool, `layer3` y `layer4` reducen la altura únicamente, de modo que la anchura se contrae 4 veces (40 columnas) y la altura 32 veces. Después se aplica un promedio sobre la altura, LayerNorm de 512 dimensiones, una capa lineal 512 → 256, una BiLSTM de una capa con 128 unidades por dirección y dropout 0,15, y una capa lineal 256 → 37. La salida son 40 pasos temporales por 37 clases: la clase 0 es el blank de CTC y las clases 1–36 corresponden a `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ`. La decodificación es greedy: se toma la mejor clase por paso, se fusionan repeticiones y se eliminan los blanks.

El entrenamiento consistió en 200 épocas sobre las 2.000 imágenes de entrenamiento de IIIT5K, con tamaño de lote 32, AdamW con weight decay 0,01 (sin decay en sesgos ni normalizaciones), tasa de aprendizaje de 1e-3 para la cabeza y 3e-4 para la columna vertebral (congelada las primeras 5 épocas), 5 épocas de warmup y esquema coseno hasta el 2 % del pico, recorte de gradiente en 5, autocast bf16, semilla 67 y una NVIDIA L4. La aumentación usa solo las imágenes de entrenamiento: hasta dos de escalado horizontal (0,8–1,2), rotación de hasta ±20°, perspectiva aleatoria, curvatura parabólica de la línea base y shear, además de color jitter, escala de grises, inversión, desenfoque gaussiano y compresión JPEG. Durante el entrenamiento se añadió una cabeza auxiliar de convolución 1 × 1 que clasificaba el carácter de cada celda de características (stride 8 × 4) que contenía un centro de carácter, usando las cajas de caracteres propias de IIIT5K (`trainCharBound.mat`), con peso de pérdida 0,5 en la primera mitad del entrenamiento y caída lineal hasta cero a los tres cuartos. Esa cabeza se eliminó tras el entrenamiento, por lo que la inferencia no requiere cajas.

## Capacidades
- Reconocimiento de texto en imágenes recortadas de palabras (scene text recognition), con salida de texto en mayúsculas.
- Alfabeto restringido a 36 símbolos alfanuméricos (`0-9`, `A-Z`), sin distinguir mayúsculas y minúsculas y sin signos de puntuación.
- Decodificación CTC greedy sin necesidad de segmentación previa por caracteres.
- Modelo de un solo uso (imagen de palabra → texto); no es un modelo generativo de lenguaje.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de visión general, audio ni modo de razonamiento.
- No dispone de pipeline declarado en el Hub ni de clases `Config`/`CRNN` empaquetadas junto a los pesos.

## Casos de uso
- Práctica docente de OCR: el modelo sirve como referencia de un pipeline CRNN + CTC completo en una asignatura de visión por computador, ya que su arquitectura, hiperparámetros y semilla están documentados y el punto de partida del laboratorio 7 es este mismo checkpoint.
- Lectura de palabras recortadas en conjuntos de investigación: evaluación y comparación de métodos de reconocimiento sobre IIIT5K e IC13-857 en condiciones sin léxico, usando las métricas ya publicadas (76,10 % y 69,5 % de palabras exactas) como línea base.
- Prototipado de lectura de matrículas y etiquetas alfanuméricas: al trabajar solo con `0-9` y `A-Z`, encaja en tareas de identificación de códigos de longitud corta, siempre que se recorte previamente la región de texto y se valide el resultado.
- Extracción de texto en imágenes de bajo coste computacional: con 21,82 M de parámetros y una entrada de 48 × 160, puede ejecutarse en CPU o en GPU de gama baja para procesar lotes pequeños de recortes de palabras en tareas de docencia o prototipos.
- Módulo de reconocimiento dentro de un pipeline OCR en dos etapas: un detector de texto independiente localiza las palabras, se recortan y se pasan a lab6-ocr para la transcripción; su evaluación en IC13-857 (69,5 %) da una idea del rendimiento esperable en escenas reales.
- Estudio de ablaciones y optimización: al ser un checkpoint pequeño y con entrenamiento documentado, es adecuado para experimentos de cuantización, poda o destilación en laboratorio que midan la degradación del porcentaje de palabras exactas y del CER.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| IIIT5K test (3.000 palabras, sin lexico, sin distinguir mayusculas) | Palabras exactamente correctas | 76,10 % (2.283 / 3.000) |
| IIIT5K test | Character error rate (distancia de edicion) | 9,88 % |
| IIIT5K test (segunda ejecucion paralela con ajustes identicos) | Palabras exactamente correctas | 76,20 % (2.286 / 3.000) |
| ICDAR 2013 test (IC13-857, letras y digitos, palabras de 3 o mas caracteres) | Palabras exactamente correctas | 69,5 % |

No hay comparación con otros modelos publicada en la información disponible. El autor advierte que la configuración se eligió tras evaluar modelos anteriores sobre el mismo conjunto de test de IIIT5K, por lo que estas cifras no constituyen una evaluación independiente en held-out.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación. Con 21,82 M de parámetros en fp32 el peso ocupa unos 87 MB; en bf16/fp16, unos 44 MB, a lo que se suma el coste de activaciones de una entrada de 48 × 160, muy reducido.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una NVIDIA L4; para inferencia basta una GPU consumer de gama media o baja.
- Cabe en GPU consumer: sí, con gran margen, en cualquier tarjeta con al menos unos cientos de MB de VRAM libre.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. El uso previsto es cargar el `state_dict` con `safetensors.torch.load_file` sobre las clases `Config` y `CRNN` del notebook del curso (no incluidas en el repositorio) y ejecutar en PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lab6-ocr (super-blimp) | 21,82 M | Imagen 48 × 160, salida de 40 pasos × 37 clases | 76,10 % de palabras exactas | No disponible | Hugging Face: super-blimp/lab6-ocr |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se proporcionan en la información disponible modelos de referencia de la misma categoría (reconocedores CRNN + CTC entrenados sobre IIIT5K o conjuntos similares) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias
- Entrenado únicamente con 2.000 imágenes de IIIT5K y sin datos sintéticos, por lo que el texto decorativo y muy curvado sigue siendo un punto débil según el propio autor.
- El reconocimiento se limita a 36 símbolos alfanuméricos sin distinguir mayúsculas; no cubre puntuación, diacríticos, alfabetos no latinos ni caracteres cirílicos, pese a que los metadatos declaran inglés y ruso.
- Riesgo de alucinación de texto no presente en la imagen: el modelo es un reconocedor completo, no está entrenado para devolver una salida vacía cuando el recorte no contiene una palabra legítima, y no hay información disponible sobre umbrales de confianza.
- La licencia no está declarada; no debe asumirse uso comercial permitido. Las imágenes de IIIT5K proceden de búsquedas de Google, y el autor pide comprobar los términos del conjunto antes de cualquier uso más allá de la investigación y la docencia.
- La evaluación no es independiente: la configuración se eligió después de evaluar modelos previos sobre el mismo test de IIIT5K, por lo que las cifras están optimizadas sobre ese conjunto.
- El entrenamiento no es reproducible bit a bit: dos ejecuciones idénticas del notebook produjeron resultados distintos (2.283 frente a 2.286 palabras correctas de 3.000).
- Para usar el modelo hay que redefinir las clases `Config` y `CRNN` del notebook del curso, que no se distribuyen con los pesos, y construir la red descarga una vez los pesos ImageNet de torchvision.
- No hay pipeline, versión de librerías, ni guía de cuantización disponibles; el repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción.
- Es un reconocedor de palabras recortadas, no un sistema OCR de página completa: requiere un detector de texto previo y un recorte correcto de cada palabra.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/super-blimp/lab6-ocr
- Archivo de pesos: https://huggingface.co/super-blimp/lab6-ocr/blob/main/model.safetensors
- Repositorio espejo del conjunto IIIT5K: https://github.com/gsy-cv/IIIT5K
- Referencia del conjunto: Mishra et al., "Scene Text Recognition using Higher Order Language Priors", BMVC 2012 (no se proporciona URL en la información disponible)
