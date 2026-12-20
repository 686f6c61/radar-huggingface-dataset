# Tesseract3D/AI-Music-and-Vocal-Detection

## Resumen

AI Music & Vocal Detection es un modelo de clasificacion de audio desarrollado por Sabian Hibbs (publicado bajo el usuario Tesseract3D) que estima si una grabacion procede de una fuente humana o de uno de tres generadores de musica con IA: Suno, Udio y Riff. El modelo devuelve, por un lado, una distribucion de probabilidad sobre cuatro etiquetas de fuente musical (`real`, `suno`, `udio`, `riff`) y, por otro, cuatro etiquetas de voz (`realVox`, `sunoVox`, `udioVox`, `riffVox`) que indican la presencia de voz cantada asociada a cada fuente. Se enmarca en el ambito de la forense de audio y la deteccion de contenido generado por IA.

Tecnicamente es una red convolucional de 34,8 millones de parametros con backbone timm ResNet-RS-50, que opera sobre espectrogramas mel de 512 bins calculados en ventanas de seis segundos a 32 kHz. El modelo fue entrenado sobre 16 millones de archivos de audio, con mas de 1.000 horas por clase en las ocho categorias. Su relevancia actual radica en la dificultad creciente de distinguir musica generada por IA de grabaciones humanas, y en que ofrece una salida con marcas temporales por segmentos que permite localizar que tramos de una pista son sinteticos.

El modelo se distribuye con pesos en safetensors, un runner de inferencia en Python y un mapa de etiquetas, e incluye un informe de clasificacion propio que reporta un 96% de accuracy sobre 5,16 millones de ejemplos etiquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (timm ResNet-RS-50) con global average pooling y cabezal clasificador de 512 y 256 unidades, 8 logits de salida |
| Parametros totales | 34.881.832 (34.826.920 segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de analisis de 6 segundos con stride de 6 segundos, pistas de cualquier duracion |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |
| Entrada | audio mono a 32 kHz; espectrograma mel HTK de 512 bins, 20 Hz-12 kHz, FFT de 1024 puntos, hop de 375 muestras, rango de 80 dB, reescalado a 512x512 y repetido en 3 canales |
| Salida | 4 etiquetas de fuente musical + 4 etiquetas de voz, con segmentos temporales (start/end en segundos, confianza 0-1) |

## Arquitectura y entrenamiento

El modelo utiliza un backbone ResNet-RS-50 de la libreria timm, seguido de global average pooling y un clasificador con capas ocultas de 512 y 256 unidades que produce ocho logits: cuatro para la fuente musical y cuatro para la voz. La entrada no es la forma de onda sino un espectrograma mel de potencia con 512 bins HTK entre 20 Hz y 12 kHz, FFT de 1024 puntos y hop de 375 muestras sin centrado; tras convertir a decibelios con rango de 80 dB, se estandariza cada ventana, se rellena a 512x512 y se replica en tres canales para alimentar la CNN.

El entrenamiento se realizo sobre 16 millones de archivos de audio, con mas de 1.000 horas por clase en las ocho categorias. No se detalla en la informacion disponible el numero total de tokens o muestras de audio procesadas, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables de forma directa a un clasificador). La innovacion tecnica destacable es el esquema de agregacion por ventanas: cada ventana de seis segundos contribuye por igual a la puntuacion final, y la salida vocal aplica un filtro que solo conserva la puntuacion vocal coincidente con la etiqueta musical dominante cuando supera 0,80. El runner fusiona ventanas consecutivas, une cambios breves de menos de 13 segundos y descarta segmentos de menos de 13 segundos.

## Capacidades

- Clasificacion de fuente musical en cuatro categorias: grabacion humana (`real`), Suno (`suno`), Udio (`udio`) y Riff (`riff`).
- Deteccion de voz cantada asociada a cada fuente: `realVox`, `sunoVox`, `udioVox`, `riffVox`.
- Analisis de audio por ventanas de seis segundos con stride de seis segundos, con soporte para pistas de cualquier duracion.
- Generacion de segmentos con marcas temporales (inicio, fin y confianza en escala 0-1) que permiten localizar tramos concretos de una pista.
- Procesamiento por lotes de directorios completos mediante el runner incluido (`--BulkDir`), con informe de archivos ilegibles.
- Inferencia en GPU CUDA o CPU, con seleccion automatica de dispositivo y control manual (`--device cpu`, `--device cuda:0`).
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de modelos de lenguaje; es un clasificador de audio puro.

## Casos de uso

- Moderacion de plataformas de streaming musical: el modelo permite clasificar automaticamente pistas subidas por usuarios y marcar aquellas con alta probabilidad de proceder de Suno, Udio o Riff, gracias a su ventana de analisis de seis segundos y a la salida de segmentos temporales que senalan los tramos sospechosos.
- Verificacion de derechos de autor y reclamaciones: ante una disputa sobre si una grabacion es humana o generada, el modelo aporta una estimacion cuantitativa por fuente y por segmento que puede servir como evidencia preliminar en un flujo de revision.
- Analisis forense de audio en investigaciones: el runner procesa directorios completos y genera un JSON maestro con resultados por archivo, lo que facilita el analisis de lotes grandes de grabaciones en un contexto pericial.
- Deteccion de voz sintetica en producciones musicales: la salida `*Vox` indica si la voz cantada de una pista es probablemente humana o generada por cada herramienta, util para sellos discograficos que quieran etiquetar contenido.
- Monitorizacion de contenido en redes sociales: integrado en un pipeline de ingestion, el modelo puede puntuar audios cortos subidos por usuarios y activar alertas cuando la confianza de una fuente IA supere un umbral configurable.
- Investigacion academica sobre generadores musicales: el modelo permite medir la proporcion de contenido generado por cada herramienta en un corpus y estudiar la evolucion temporal de la adopcion de Suno, Udio y Riff.
- Control de calidad en catalogos musicales: para editoriales y agregadores, el modelo ayuda a auditar catalogos heredados y detectar pistas etiquetadas como humanas que en realidad proceden de generadores.

## Benchmarks y rendimiento

El autor reporta un informe de clasificacion sobre 5.157.514 ejemplos etiquetados para la tarea de clasificacion en ocho clases:

| Clase | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| `real` | 0.95 | 0.95 | 0.95 | 1.315.424 |
| `suno` | 0.98 | 0.97 | 0.98 | 1.009.834 |
| `udio` | 0.95 | 0.95 | 0.95 | 1.027.280 |
| `riff` | 0.95 | 0.96 | 0.95 | 506.826 |
| `realVox` | 0.92 | 0.94 | 0.93 | 243.422 |
| `sunoVox` | 0.98 | 0.98 | 0.98 | 318.948 |
| `udioVox` | 0.98 | 0.97 | 0.97 | 304.446 |
| `riffVox` | 0.96 | 0.93 | 0.94 | 431.334 |
| **Macro average** | **0.96** | **0.96** | **0.96** | **5.157.514** |
| **Weighted average** | **0.96** | **0.96** | **0.96** | **5.157.514** |

El informe puntua una etiqueta predicha por ejemplo. La model card advierte que la accuracy por pista completa y la tasa de falsos positivos sobre grabaciones humanas no pueden inferirse de esta tabla, y que no se identifica el checkpoint exacto ni el esquema de particion de los datos de evaluacion.

En cuanto a velocidad, la model card menciona que una RTX 5090 proceso una hora completa de audio, pero el texto disponible se corta antes de indicar el tiempo total o el throughput resultante, por lo que no se puede reportar la cifra concreta.

No se han publicado resultados de benchmarks comparativos con otros modelos de deteccion de audio generado por IA en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 34,8 millones de parametros en precision completa el modelo ocupa aproximadamente 140 MB en pesos, mas las activaciones de los espectrogramas de 512x512x3 por lote. El runner usa un `--batch-size` por defecto de 8 y recomienda reducirlo si la memoria es limitada.
- GPU recomendadas: cualquier GPU CUDA con al menos unos pocos GB de VRAM; el autor menciona una RTX 5090 para el procesamiento de una hora de audio. No se especifican requisitos minimos ni modelos concretos como A100 o H100.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo; el runner selecciona automaticamente CUDA si esta disponible y recurre a CPU en caso contrario.
- Opciones de despliegue: el modelo se distribuye con un runner propio en PyTorch (`inference.py`), con soporte para inferencia por archivo individual, por lotes de directorio y mediante la clase `Runner` en Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma numerica; la model card menciona el procesamiento de una hora de audio en una RTX 5090 pero el dato de tiempo se corta en el texto disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de deteccion de musica o voz generada por IA con los que establecer una comparativa cuantitativa. Los datos disponibles se limitan al propio modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI Music & Vocal Detection (Tesseract3D) | 34,8 M | Ventana de 6 s, pistas de cualquier duracion | 96% accuracy en 8 clases (informe del autor) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo siempre debe elegir entre las cuatro fuentes, incluso ante generadores desconocidos, pistas editadas, audio mixto de origen humano y generado, o silencio; una puntuacion alta no establece por si sola quien hizo la grabacion ni con que herramienta.
- Las puntuaciones deben tratarse como estimaciones, segun advierte el propio autor.
- La salida vocal aplica un filtro que descarta las puntuaciones vocales que no coinciden con la etiqueta musical dominante o que no superan 0,80; una puntuacion vocal cero puede deberse a este filtro aunque haya voz audible. El runner no aisla stems vocales.
- El informe de clasificacion no identifica el checkpoint exacto ni el esquema de particion de los datos de evaluacion, y no permite inferir la accuracy por pista completa ni la tasa de falsos positivos sobre grabaciones humanas.
- Los clips cortos pueden devolver puntuaciones con listas de segmentos vacias, ya que el runner descarta segmentos de menos de 13 segundos.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si se permite uso comercial; conviene verificar la licencia antes de desplegar en produccion.
- No se documentan sesgos conocidos ni limitaciones de idioma, aunque al ser un modelo de audio su comportamiento depende de las caracteristicas acusticas del generador y no del idioma.
- El modelo esta entrenado especificamente contra Suno, Udio y Riff; su capacidad para detectar otros generadores no esta documentada y el propio autor advierte que forzara la asignacion a una de las cuatro fuentes conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tesseract3D/AI-Music-and-Vocal-Detection
- Runner de inferencia incluido en el repositorio: `inference.py` (referenciado en la model card)
- Configuracion del modelo: `config.json` (referenciado en la model card)
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos externos.
