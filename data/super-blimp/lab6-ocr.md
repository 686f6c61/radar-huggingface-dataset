# super-blimp/lab6-ocr

## Resumen

`super-blimp/lab6-ocr` es un reconocedor de palabras para texto en escena (scene text recognition) basado en una red convolucional recurrente (CRNN) con decodificacion CTC. Lo publica el usuario `super-blimp` como artefacto de la practica 6 de un curso universitario de vision por computador, y la practica 7 parte de este checkpoint para optimizacion. La parte convolucional es una ResNet-34 inicializada con pesos ImageNet-1k de torchvision; el resto de la red (LayerNorm, proyeccion lineal, BiLSTM y clasificador) se entrena unicamente sobre las 2.000 imagenes de entrenamiento de IIIT 5K-word, sin datos sinteticos.

Con 21,82 millones de parametros y un peso de repo de 0,1 GB, el modelo lee una imagen recortada de una palabra en RGB de 48 x 160 y devuelve su transcripcion en 36 simbolos alfanumericos sin distinguir mayusculas. Sobre el conjunto de test oficial de IIIT5K (3.000 palabras, sin lexico, insensible a mayusculas) acierta el 76,10 % de las palabras completas (2.283 de 3.000) con un CER del 9,88 %; en ICDAR 2013 (IC13-857) obtiene un 69,5 % de palabras exactas.

Su relevancia es acotada y de caracter docente o de linea base: es un punto de partida reproducible y ligero para tareas de OCR de palabras recortadas, con un rendimiento muy por debajo del estado del arte actual, pero con una arquitectura sencilla, un unico fichero `safetensors` y un coste de inferencia minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: ResNet-34 (conv1 a layer4) + mean pooling en altura + LayerNorm(512) + Linear(512 -> 256) + BiLSTM de 1 capa (128 unidades por direccion, dropout 0,15) + Linear(256 -> 37) |
| Parametros totales | 21.838.821 (21,82 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen RGB 48 x 160, salida de 40 pasos temporales x 37 clases |
| Tipos de cuantizacion | no disponible (solo se distribuye `model.safetensors` en precision de entrenamiento) |
| Idiomas soportados | en, ru (etiquetado en el Hub); en la practica solo reconoce 36 simbolos alfanumericos sin mayusculas |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, `state_dict` con los nombres de clave de la clase `CRNN` del cuaderno del curso) |

## Arquitectura y entrenamiento

La entrada es una imagen RGB de 48 x 160: se redimensiona a altura 48 manteniendo la relacion de aspecto, con la anchura limitada al rango 64-160, se centra en un lienzo de 160 px cuyos margenes repiten los pixeles del borde y se normaliza con media y desviacion tipica de ImageNet. El backbone es la ResNet-34 de torchvision (conv1 a layer4), en la que el max pool, layer3 y layer4 reducen solo la altura, de modo que la anchura se comprime 4x hasta 40 columnas y la altura 32x. Tras un promedio sobre la altura se aplica LayerNorm de 512, una proyeccion lineal 512 -> 256, un BiLSTM de una capa con 128 unidades por direccion y dropout 0,15, y un clasificador lineal 256 -> 37. La salida son 40 pasos temporales x 37 clases, donde la clase 0 es el simbolo en blanco de CTC y las clases 1-36 corresponden a `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ`. La decodificacion es voraz: se toma la mejor clase por paso, se fusionan repeticiones y se eliminan los blancos.

El entrenamiento consistio en 200 epocas sobre las 2.000 imagenes de entrenamiento de IIIT5K, con batch de 32, AdamW con weight decay 0,01 (sin decay en sesgos ni normalizaciones), learning rate de 1e-3 para la cabeza y 3e-4 para el backbone (congelado las 5 primeras epocas), 5 epocas de warmup y schedule coseno hasta el 2 % del pico, clipping de gradiente en 5, autocast en bf16, semilla 67 y una NVIDIA L4. El data augmentation se construye solo con las propias imagenes de entrenamiento: hasta dos de escalado horizontal (0,8-1,2), rotacion (hasta +-20 grados), perspectiva aleatoria, curvatura parabolica de la linea base y shear, ademas de color jitter, escala de grises, inversion, desenfoque gaussiano y compresion JPEG. Durante el entrenamiento se anadio una cabeza auxiliar de convolucion 1 x 1 que clasificaba el caracter de cada celda de caracteristica (stride 8 x 4) que contuviera un centro de caracter, usando las cajas de caracter de entrenamiento de IIIT5K (`trainCharBound.mat`); su peso de perdida fue 0,5 en la primera mitad y decrecio linealmente hasta cero a los tres cuartos. La cabeza se elimino tras el entrenamiento, por lo que la inferencia no necesita cajas.

## Capacidades

- Reconocimiento de texto en imagenes recortadas de una sola palabra (scene text recognition), con salida de texto plano.
- Decodificacion CTC voraz integrada en el pipeline: no requiere alineamiento por caracter ni diccionario (modo lexicon-free).
- Alfabeto de 36 clases alfanumericas en mayusculas (0-9, A-Z), insensible a mayusculas: la salida se normaliza a mayusculas.
- No dispone de deteccion de texto: asume que la imagen ya contiene una palabra recortada y centrada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision general (VQA, captioning) ni de audio; solo OCR de palabras.
- Multilingue muy limitado: el Hub lo etiqueta como en y ru, pero el vocabulario de salida es unicamente alfanumerico latino, por lo que no cubre cirilico.

## Casos de uso

- Linea base docente y de investigacion en OCR: sirve como referencia reproducible para comparar tecnicas de reconocimiento de palabras (CRNN+CTC frente a enfoques con atencion o transformers), gracias a su arquitectura sencilla y a su coste de entrenamiento bajo (2.000 imagenes, 200 epocas en una GPU L4).
- Punto de partida para optimizacion de modelos: la model card indica explicitamente que la practica 7 parte de este checkpoint, por lo que es adecuado para experimentar con poda, cuantizacion, destilacion o cambios de backbone manteniendo una linea base conocida.
- Lectura de codigos y etiquetas alfanumericas en imagenes controladas: matriculas, numeros de serie, codigos de barras legibles o etiquetas de producto recortadas, donde el alfabeto de 36 simbolos es suficiente y las condiciones de captura son razonables.
- Extraccion de texto en pipelines de digitalizacion de documentos escaneados: si se dispone de un detector previo que recorte palabras, el modelo transcribe cada recorte; su tamano de 21,82 M permite ejecutarlo en CPU para volumenes moderados.
- Prototipado rapido de aplicaciones de accesibilidad: lectura en voz alta de palabras recortadas en senalizacion o carteles, en un entorno de demostracion con requisitos de precision laxos.
- Filtrado y anotacion preliminar de datasets de OCR: generar transcripciones iniciales sobre recortes de palabras para revision humana posterior, aprovechando la decodificacion CTC sin lexico.
- Benchmark interno de infraestructura de inferencia: por su reducido consumo de memoria y su salida de 40 x 37, es util para validar pipelines de despliegue (ONNX, TorchScript, servidores de inferencia) antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| IIIT5K test (3.000 palabras, lexicon-free, case-insensitive) | Precision de palabra exacta | 76,10 % (2.283 / 3.000) |
| IIIT5K test | Character error rate (CER) | 9,88 % |
| IIIT5K test (segunda ejecucion identica) | Precision de palabra exacta | 76,20 % (2.286 / 3.000) |
| ICDAR 2013 test (IC13-857, letras y digitos, palabras de 3 o mas caracteres) | Precision de palabra exacta | 69,5 % |

Notas de la model card: el checkpoint publicado es la ejecucion A de dos ejecuciones paralelas con ajustes identicos, elegida antes de puntuar ninguna; la otra alcanzo 76,20 %. Proviene de una segunda ronda de desarrollo declarada: una ronda anterior ya se habia evaluado sobre el mismo test de IIIT5K antes de disenar esta configuracion, por lo que la cifra de test no es una estimacion limpia de generalizacion. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (21,82 M de parametros, unos 87 MB de pesos) mas el coste de las activaciones de una unica imagen de 48 x 160, despreciable; en bf16 o fp16 el peso ronda los 44 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en una NVIDIA L4, y para inferencia son suficientes GPUs de gama baja o incluso integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3050, RTX 4090) y tambien en CPU.
- Opciones de despliegue: no hay pipeline declarado en el Hub; el checkpoint se carga con `safetensors.torch.load_file` sobre las clases `Config` y `CRNN` definidas en el cuaderno del curso, por lo que no es directamente compatible con vLLM, TGI, Ollama o llama.cpp. Es exportable a TorchScript u ONNX para servir con ONNX Runtime o Triton.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la resolucion de entrada, la inferencia por imagen es del orden de milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| super-blimp/lab6-ocr | 21,82 M | Imagen RGB 48 x 160, salida 40 x 37 | 76,10 % palabra exacta, CER 9,88 % | no disponible | Hugging Face (0 descargas, 0 likes) |
| CRNN original (Shi et al., 2015) | ~8,3 M | Imagen de palabra, salida CTC | ~78-81 % en IIIT5K segun configuracion | codigo de investigacion | Implementaciones publicas en repositorios academicos |
| TrOCR (Microsoft) | 62 M (small) / 334 M (base) | Imagen de linea o palabra, encoder-decoder transformer | Superior al 90 % en IIIT5K en configuraciones base | MIT (segun variante) | Hugging Face, ampliamente desplegado |
| PaddleOCR (reconocedores PP-OCRv4) | ~5-10 M | Imagen de linea de texto, CTC | >90 % en benchmarks propios y cercanos en IIIT5K | Apache 2.0 | Hugging Face / GitHub |

La comparativa con modelos de la misma categoria se limita a referencias genericas: en la informacion proporcionada no se incluyen resultados de benchmarks de terceros sobre IIIT5K, por lo que las cifras de las filas distintas de `lab6-ocr` deben tratarse como orientativas y no verificadas en esta ficha.

## Limitaciones y advertencias

- Entrenado solo con 2.000 imagenes de IIIT5K y sin datos sinteticos: el propio autor senala que el texto decorativo y el fuertemente curvado siguen siendo puntos debiles.
- Vocabulario cerrado de 36 simbolos alfanumericos en mayusculas: no reconoce minusculas, signos de puntuacion, acentos, cirilico ni otros alfabetos, pese a la etiqueta `ru` del Hub.
- No es reproducible bit a bit: una segunda ejecucion identica del cuaderno produjo un modelo que lee 2.286 de 3.000 palabras de test en lugar de 2.283.
- Riesgo de fuga en la evaluacion: la model card declara que una ronda anterior de desarrollo ya se evaluo sobre el mismo test de IIIT5K antes de disenar esta configuracion, de modo que la cifra de 76,10 % puede estar optimistamente sesgada.
- No detecta texto: requiere recortes previos de palabra; sobre imagenes con varias palabras o texto no centrado el resultado no es fiable.
- Licencia no disponible: no se especifican terminos de uso comercial, por lo que no debe asumirse permiso para produccion sin contactar con el autor.
- Los datos de IIIT5K provienen de busquedas de imagenes en Google; la model card advierte de comprobar los terminos del dataset antes de cualquier uso mas alla de investigacion y docencia.
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas: al ser un modelo CTC sin lexico, puede producir secuencias alfanumericas validas pero erroneas, especialmente en texto degradado o con perspectiva fuerte.
- Sin pipeline declarado en el Hub ni codigo de inferencia empaquetado: la carga exige reconstruir las clases `Config` y `CRNN` del cuaderno del curso y descargar una vez los pesos ImageNet de torchvision.
- Sin soporte de cuantizacion documentado ni formatos GGUF/ONNX publicados: el despliegue en entornos ligeros requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/super-blimp/lab6-ocr
- IIIT 5K-word (Mishra et al., BMVC 2012), espejo del archivo original: https://github.com/gsy-cv/IIIT5K
- Pesos ImageNet-1k de torchvision (ResNet-34): https://pytorch.org/vision/stable/models/generated/torchvision.models.resnet34.html
- Documentacion de safetensors: https://huggingface.co/docs/safetensors/index
