# you25ssef/Daad-Aligner

## Resumen

Daad-Aligner es un modelo de alineamiento forzado (forced alignment) para arabe, desarrollado por el usuario de Hugging Face you25ssef. Su funcion es recibir un audio y su transcripcion en texto plano y devolver las marcas temporales de inicio y fin de cada palabra, es decir, el problema de sincronizar subtitulos con la locucion. El modelo tiene 9.001.767 parametros (36 MB en `model.safetensors` con pesos en coma flotante de 32 bits) y acepta texto sin diacriticos, sin diccionario de pronunciacion y sin configuracion de dialecto.

La arquitectura es una red convolucional pequena que puntua el audio cada 10 ms sobre 39 clases (silencio y 38 sonidos), combinada con una busqueda de la mejor ruta entre las pronunciaciones posibles de cada letra de la transcripcion. Incluye sonidos del arabe egipcio (por ejemplo, la letra yim como /g/ y la qaf como oclusion glotal) y marca las palabras dudosas para que el usuario sepa donde escuchar.

Es relevante porque cubre arabe estandar y egipcio con un modelo de 36 MB que, segun el autor, corre aproximadamente 7 veces mas rapido que el tiempo real en clips cortos, tanto en GPU como en CPU. Fue publicado el 29 de diciembre de 2026 y actualizado el 1 de enero de 2027, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) con 10 bloques residuales de 384 canales, combinada con busqueda de ruta sobre la transcripcion |
| Parametros totales | 9.001.767 (9,0 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de audio por ventanas de 25 ms con paso de 10 ms) |
| Tipos de cuantizacion | no disponible (pesos en coma flotante de 32 bits) |
| Idiomas soportados | arabe estandar (`ar`) y arabe egipcio (`arz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (36 MB, float32) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de alineamiento forzado hibrido entre una red neuronal acustica y una busqueda simbolica. La red recibe audio mono a 16 kHz representado como 80 bandas log-mel con ventanas de 25 ms y una trama cada 10 ms, y produce 39 puntuaciones por trama: una para silencio y 38 para sonidos. Internamente son 10 bloques residuales de 384 canales, lo que da lugar a los 9,0 M de parametros.

El proceso de alineamiento consta de cuatro pasos segun la model card: escuchar (la CNN puntua el audio), leer (cada letra de la transcripcion se expande a los sonidos que puede representar, con vocales cortas opcionales para no necesitar diacriticos), emparejar (busqueda de la mejor ruta a traves de esos sonidos) y depurar (los bordes de palabra junto a pausas se ajustan al punto real de inicio o fin del sonido). De forma adicional marca como dudosas las palabras con dos ubicaciones alternativas o con puntuacion baja. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor menciona un modelo base llamado Daad-MFA, entrenado con Montreal Forced Aligner sobre 18,8 horas de habla arabe, que no es una red neuronal, requiere diccionario de pronunciacion y no esta incluido en el repositorio.

## Capacidades

- Alineamiento forzado de audio y transcripcion con marcas temporales de inicio y fin por palabra.
- Entrada de texto plano sin diacriticos, sin diccionario de pronunciacion y sin seleccion de dialecto.
- Manejo de palabras en ingles insertadas dentro de frases en arabe.
- Exlcusion de interjecciones como "eeh" y "aah" cuando la transcripcion no las incluye.
- Deteccion de incertidumbre por palabra: el campo `check` se activa cuando hay dos ubicaciones alternativas y la puntuacion `score` baja indica mal ajuste con el sonido.
- Exportacion de resultados en subtitulos `.srt`, Praat `.TextGrid`, JSON o tabla.
- Cobertura de variantes del arabe egipcio en el inventario fonetico (yim como /g/, qaf como oclusion glotal).
- Interfaz de linea de comandos (`python -m arabic_aligner`) y API de Python (`load_aligner()`).

## Casos de uso

- Generacion de subtitulos sincronizados para video en arabe. El modelo produce directamente archivos `.srt` con inicio y fin por palabra, por lo que puede integrarse en un pipeline de postproduccion donde se disponga de la transcripcion y se necesite la sincronizacion.
- Analisis fonetico y estudios de lenguaje en Praat. La salida `.TextGrid` con marcas por palabra permite abrir el resultado en Praat sin postprocesado, util en investigacion de dialectologia arabe.
- Transcripcion de podcasts y entrevistas en egipcio. El modelo esta evaluado en clips de podcasts e entrevistas, con un 92,6 % de bordes de palabra dentro de 100 ms en el conjunto de podcasts.
- Verificacion de locucion o doblaje. Al marcar las palabras dudosas con `check`, un editor de audio puede localizar rapidamente los tramos que requieren escucha manual en lugar de revisar todo el audio.
- Indexacion temporal de archivos de audio en bases de datos. El JSON con marcas por palabra permite construir indices de posicion para busqueda dentro de un corpus hablado.
- Alineamiento en tiempo casi real en entornos sin GPU. Con 36 MB y una velocidad declarada de unas 7 veces el tiempo real en clips cortos, puede ejecutarse en CPU para transcripcion y subtitulado de bajo volumen.
- Generacion de datasets de entrenamiento para modelos de voz. Los alineamientos se pueden usar para segmentar audio en palabras antes de entrenar TTS o ASR en arabe.

## Benchmarks y rendimiento

Porcentaje de bordes de palabra (inicios y finales) dentro de una distancia determinada respecto a la referencia. Mayor es mejor, salvo en las columnas "over 200 ms" y "words stretched".

Arabe estandar (MSA), voces cotidianas (98 clips de WildPhonemes, 916 palabras, 1.832 bordes):

| Modelo | within 25 ms | within 50 ms | within 100 ms | over 200 ms |
|---|---|---|---|---|
| Daad-Aligner | 52,9 % | 76,2 % | 91,4 % | 2,1 % |
| BFA | 59,2 % | 79,3 % | 93,2 % | 1,6 % |
| Daad-MFA | 46,6 % | 73,8 % | 90,2 % | 2,6 % |
| ctc-forced-aligner | 41,5 % | 70,3 % | 88,0 % | 3,9 % |

Arabe estandar (MSA), locutor de estudio (100 clips del test set de Arabic Speech Corpus, 1.256 palabras, 2.387 bordes):

| Modelo | within 25 ms | within 50 ms | within 100 ms | over 200 ms |
|---|---|---|---|---|
| Daad-Aligner | 74,8 % | 87,6 % | 94,1 % | 2,3 % |
| BFA | 54,0 % | 79,9 % | 93,6 % | 2,7 % |
| Daad-MFA | 71,0 % | 86,1 % | 93,8 % | 3,7 % |
| ctc-forced-aligner | 45,7 % | 67,5 % | 83,3 % | 11,3 % |

Arabe egipcio, clips con marcas temporales (22 clips de podcast y entrevista, 188 palabras, 233 bordes):

| Modelo | within 25 ms | within 50 ms | within 100 ms | over 200 ms |
|---|---|---|---|---|
| Daad-Aligner | 72,1 % | 86,7 % | 94,8 % | 0,4 % |
| BFA | 59,7 % | 79,4 % | 90,6 % | 6,9 % |
| Daad-MFA | 53,6 % | 75,5 % | 85,8 % | 8,6 % |
| ctc-forced-aligner | 52,8 % | 73,0 % | 82,4 % | 7,3 % |

Arabe egipcio, pausas (143 pausas claras en 90 clips de entrevista, 1.689 palabras, 286 bordes):

| Modelo | within 25 ms | within 50 ms | within 100 ms | over 200 ms | words stretched |
|---|---|---|---|---|---|
| Daad-Aligner | 36,0 % | 47,9 % | 53,1 % | 38,5 % | 2,8 % |
| BFA | 41,3 % | 58,4 % | 65,4 % | 26,6 % | 0,0 % |
| Daad-MFA | 25,5 % | 47,6 % | 54,9 % | 32,5 % | 1,4 % |
| ctc-forced-aligner | 4,9 % | 11,9 % | 17,8 % | 58,4 % | 26,6 % |

Arabe egipcio, podcasts (47 clips, 719 palabras, 1.438 bordes; referencia corregida ligeramente a partir de salida de otro alineador):

| Modelo | within 25 ms | within 50 ms | within 100 ms | over 200 ms |
|---|---|---|---|---|
| Daad-Aligner | 61,4 % | 83,4 % | 92,6 % | 2,8 % |
| BFA | 42,9 % | 62,9 % | 77,4 % | 12,2 % |
| Daad-MFA | 52,8 % | 75,2 % | 86,2 % | 7,5 % |
| ctc-forced-aligner | 79,3 % | 86,8 % | 91,0 % | 3,6 % |

Tamanos de los modelos comparados: Daad-Aligner 36 MB (9,0 M parametros), BFA 59 MB (14,8 M, uso de diacriticos automaticos), Daad-MFA 61 MB (no es red neuronal) y ctc-forced-aligner 1,26 GB (315 M).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 36 MB en float32; con los buffers de audio y el grafo de PyTorch la huella en memoria es de unos cientos de megabytes, por lo que no requiere VRAM practicamente.
- GPU recomendadas: no disponible; cualquier GPU con soporte de PyTorch 2.0 o superior es suficiente, dado el tamano del modelo.
- Compatibilidad con GPU de consumo: si, cabe con holgura en cualquier GPU de consumo actual e incluso en GPU integradas, ya que el cuello de botella no es la memoria.
- Opciones de despliegue: el paquete se instala con `pip install git+https://huggingface.co/you25ssef/Daad-Aligner`, con los requisitos de Python 3.9 o superior y PyTorch 2.0 o superior. No se documentan exportaciones a otros runtimes (ONNX, llama.cpp, vLLM, TGI) ni integracion con Ollama.
- Latencia y throughput: segun el autor, aproximadamente 7 veces mas rapido que el tiempo real en clips cortos, tanto en GPU como en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Tipo | Requiere diccionario de pronunciacion | Diacriticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Daad-Aligner | 9,0 M | 36 MB | Red convolucional | No | No | Apache 2.0 | Hugging Face (`you25ssef/Daad-Aligner`) |
| BFA | 14,8 M | 59 MB | Red neuronal | no disponible | Si (automaticos) | no disponible | GitHub (`speech-industry/bournemouth-forced-aligner`) |
| Daad-MFA | no es red neuronal | 61 MB | Montreal Forced Aligner | Si | no disponible | no disponible | No incluido en el repositorio |
| ctc-forced-aligner | 315 M | 1,26 GB | Modelo CTC | no disponible | no disponible | no disponible | GitHub (`MahmoudAshraf97/ctc-forced-aligner`) |

Diferencia clave en rendimiento: Daad-Aligner es el mejor en el locutor de estudio de MSA (74,8 % dentro de 25 ms frente a 54,0 % de BFA y 71,0 % de Daad-MFA), en arabe egipcio con marcas temporales (72,1 % frente a 59,7 % de BFA) y en podcasts medidos dentro de 100 ms (92,6 % frente a 77,4 % de BFA). BFA supera a Daad-Aligner en voces cotidianas de MSA (59,2 % frente a 52,9 % dentro de 25 ms) y en el conjunto de pausas (41,3 % frente a 36,0 %). ctc-forced-aligner obtiene el mejor resultado en podcasts dentro de 25 ms (79,3 %) pero con un modelo 35 veces mayor.

## Limitaciones y advertencias

- El autor advierte explicitamente que no todos los errores se marcan: `check` y `score` solo senalan parte de los casos dudosos, por lo que no se debe asumir precision perfecta sin revision humana.
- El rendimiento en pausas es el punto debil: solo el 36,0 % de los bordes de palabra quedan dentro de 25 ms de la pausa y un 38,5 % superan los 200 ms de distancia; BFA obtiene resultados mejores en este conjunto.
- En voces cotidianas de arabe estandar, BFA supera al modelo en todas las metricas de precision (59,2 % frente a 52,9 % dentro de 25 ms).
- El conjunto de podcasts esta marcado por el autor como la prueba menos fiable, porque su referencia son salidas de alineador ligeramente corregidas.
- La cobertura linguistica se limita a `ar` y `arz`; no hay informacion sobre otras variedades del arabe ni sobre otros idiomas.
- El modelo mide 0 descargas y 0 likes en el momento de la consulta, y no tiene pipeline asignado en el Hub: no hay evidencia publica de uso en produccion ni de validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de PyTorch 2.0 o superior y de Python 3.9 o superior.
- La documentacion de entrenamiento es incompleta: no se detalla el corpus, el numero de horas de entrenamiento de la red ni si hubo validacion con hablantes fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/you25ssef/Daad-Aligner
- Notebook de inferencia: https://huggingface.co/you25ssef/Daad-Aligner/blob/main/daad_aligner_inference.ipynb
- BFA (Bournemouth Forced Aligner): https://github.com/speech-industry/bournemouth-forced-aligner
- Montreal Forced Aligner: https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner
- ctc-forced-aligner: https://github.com/MahmoudAshraf97/ctc-forced-aligner
- WildPhonemes (DOI): https://doi.org/10.5281/zenodo.24484757
