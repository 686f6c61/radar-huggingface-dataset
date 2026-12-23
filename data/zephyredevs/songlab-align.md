# zephyredevs/songlab-align

## Resumen

songlab-align es un export en ONNX con cuantizacion dinamica int8 de wav2vec 2.0 base, el modelo de reconocimiento de voz de Facebook (Meta) AI entrenado de forma auto-supervisada y afinado sobre LibriSpeech 960 h. No es un modelo propio de zephyredevs: el autor lo empaqueta para su aplicacion Fretta con el objetivo de realizar alineamiento forzado (forced alignment) de letras de canciones ya conocidas sobre la pista vocal, de modo que cada acorde pueda colocarse sobre su palabra correspondiente.

El modelo recibe audio mono a 16 kHz sin normalizar y devuelve probabilidades logaritmicas por fotograma sobre un vocabulario de 29 etiquetas (caracteres A-Z, apostrofo, delimitador de palabra y blank de CTC). Con una ventana de 20 ms por fotograma (320 muestras, salvo el primero que necesita 400), permite obtener marcas temporales de inicio y fin de palabra con precision de un fotograma.

Su relevancia practica radica en que ofrece inferencia local (on-device) con un unico fichero de 122 MB, licencia MIT y sin dependencias de Python en tiempo de ejecucion, lo que facilita integrar alineamiento de letras en aplicaciones de escritorio o moviles. La verificacion publicada por el autor indica que la salida int8 coincide con la del modelo fp32 de torch y que los tiempos de inicio de palabra difieren como maximo en un fotograma (20 ms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 base (transformer con front-end convolucional y cabeza CTC) |
| Parametros totales | no disponible (wav2vec 2.0 base, del orden de 95 M en la version original; no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de inferencia de 20 s con 1 s de contexto a cada lado en la app) |
| Tipos de cuantizacion | int8 dinamica sobre pesos MatMul/Gemm; front-end convolucional en fp32 |
| Idiomas soportados | ingles (afinado sobre LibriSpeech 960 h) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), fichero wav2vec2-base-960h-r1-int8.onnx de 121 978 392 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es wav2vec 2.0 base de fairseq, presentado en el articulo de Baevski, Zhou, Mohamed y Auli (NeurIPS 2020). Combina un extractor de caracteristicas convolucional que convierte la onda de audio en representaciones latentes con un transformer que las procesa, y se entrena en dos fases: preentrenamiento auto-supervisado con objetivos contrastivos sobre audio sin etiquetar y afinado supervisado con una cabeza CTC sobre LibriSpeech 960 h en ingles.

El export realizado por zephyredevs anade una capa log-softmax a la salida, fija el grafo en ONNX opset 17 y aplica cuantizacion dinamica int8 a los pesos de las operaciones MatMul y Gemm con onnxruntime 1.20.1. El front-end convolucional se mantiene en fp32 para no degradar la extraccion de caracteristicas. Los pesos de partida proceden de torchaudio (torchaudio.pipelines.WAV2VEC2_ASR_BASE_960H, torchaudio 2.5.1).

## Capacidades

- Reconocimiento de voz en ingles a nivel de caracter con salida CTC (29 etiquetas: blank, delimitador de palabra, A-Z y apostrofo).
- Alineamiento forzado de transcripciones conocidas sobre audio: dado un texto y un audio, calcula las marcas temporales de cada palabra.
- Salida por fotograma con resolucion de 20 ms (320 muestras de audio por fotograma).
- Inferencia local en ONNX Runtime, sin necesidad de GPU ni de framework de deep learning completo.
- Procesamiento por ventanas de 20 s con 1 s de contexto a cada lado, pensado para pistas largas.
- No soporta tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Sincronizacion de letras en reproductores de musica: el modelo alinea la letra ya transcrita de una cancion con la pista vocal para mostrar la linea o palabra activa en tiempo real, aprovechando la resolucion de 20 ms por fotograma.
- Colocacion de acordes sobre palabras en aplicaciones de acompanamiento musical (caso de Fretta): al conocer el instante de inicio de cada palabra, la app puede situar cada cambio de acorde sobre la palabra correspondiente.
- Generacion de karaoke o subtitulos palabra a palabra: a partir de una transcripcion existente se obtienen marcas de inicio y fin de cada palabra sin necesidad de un ASR completo en la nube.
- Edicion de audio basada en texto: localizar en la onda la posicion exacta de una palabra para cortar, mover o sustituir fragmentos de una locucion o vocal.
- Indexacion y busqueda de archivos de audio: alinear transcripciones para crear indices temporales que permitan saltar a la frase buscada dentro de un archivo largo.
- Transcripcion offline en aplicaciones de escritorio o moviles: el fichero ONNX de 122 MB con cuantizacion int8 permite ejecutar ASR en ingles sin conexion y sin GPU.
- Control de calidad de transcripciones: comparar la transcripcion propuesta con el audio y detectar segmentos donde el alineamiento falla, lo que sugiere errores de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada por el autor es cualitativa y de consistencia: sobre voz generada con `say` de macOS, el modelo int8 transcribe igual que el modelo fp32 de torch y los tiempos de inicio de palabra del alineamiento forzado coinciden dentro de un fotograma (20 ms), tanto en una pasada completa como en las ventanas de la aplicacion.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el fichero ONNX ocupa 122 MB y la cuantizacion int8 reduce el consumo de memoria frente al modelo fp32 original.
- GPU recomendadas: no disponible; al ser un modelo pequeno de 122 MB puede ejecutarse en CPU sin problema y, si se usa GPU, cualquier tarjeta con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU de consumo: si, cualquier GPU consumer actual; tambien en CPU de portatil.
- Opciones de despliegue: ONNX Runtime (verificado con onnxruntime 1.20.1), con soporte de ejecucion en CPU y GPU; no se documentan exportaciones a GGUF, llama.cpp, vLLM ni TGI.
- Latencia y throughput estimados: no disponible; el autor indica procesamiento por ventanas de 20 s con 1 s de contexto, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| songlab-align (este) | wav2vec 2.0 base (tamano exacto no disponible) | ventanas de 20 s con 1 s de contexto | ASR en ingles y alineamiento forzado CTC | MIT | ONNX int8 |
| wav2vec 2.0 base 960h (torchaudio) | del orden de 95 M (no confirmado) | no disponible | ASR en ingles y alineamiento forzado CTC | MIT | PyTorch |
| wav2vec 2.0 large 960h | no disponible | no disponible | ASR en ingles de mayor precision | MIT | PyTorch |
| Whisper small | no disponible | 30 s | ASR multilingue y traduccion | MIT | PyTorch, ONNX, GGUF |

La diferencia principal frente a wav2vec 2.0 base original es el empaquetado: songlab-align es un unico ONNX int8 listo para produccion, mientras que el original requiere torchaudio o fairseq. Frente a Whisper, songlab-align esta especializado en ingles y en alineamiento de transcripciones conocidas, con menor huella y sin decoder autoregresivo, pero sin capacidades multilingues ni de traduccion.

## Limitaciones y advertencias

- Solo soporta ingles: el vocabulario CTC es de caracteres A-Z, apostrofo y delimitador de palabra, por lo que no reconoce otros alfabetos ni caracteres acentuados.
- El modelo no es propio del autor del repositorio; la responsabilidad sobre sesgos y calidad recae en el modelo original de fairseq.
- Riesgo de alucinacion o errores de transcripcion en audio con ruido, musica de fondo o voces no nativas, ya que fue afinado sobre LibriSpeech (lectura limpia).
- El alineamiento forzado depende de que la transcripcion sea correcta; si la letra no coincide con lo cantado, las marcas temporales pueden desplazarse.
- La cuantizacion int8 puede introducir pequenas diferencias numericas frente al modelo fp32, aunque el autor reporta coincidencia dentro de un fotograma en sus pruebas.
- Licencia MIT: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo original de fairseq y de los pesos de torchaudio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Los ficheros no se reemplazan: las actualizaciones se publican con nuevos nombres (r2, r3...), lo que exige fijar versiones explicitamente en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zephyredevs/songlab-align
- Codigo original de wav2vec 2.0 en fairseq: https://github.com/facebookresearch/fairseq/tree/main/examples/wav2vec
- Articulo: Baevski, Zhou, Mohamed, Auli, "wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations", NeurIPS 2020 (no se proporciona URL en la informacion disponible)
- torchaudio (pipeline WAV2VEC2_ASR_BASE_960H, version 2.5.1): no se proporciona URL en la informacion disponible
- Repositorio de la aplicacion Fretta: no se proporciona URL en la informacion disponible
